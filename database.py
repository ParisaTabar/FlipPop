import math
import re
import sqlite3
import sys
import threading
import time
from pathlib import Path

from config import (
    IGNORED_DIRS,
    is_autostart_enabled,
    is_text_lang_compatible,
    normalize_lang_code,
    set_windows_autostart,
)

# FSRS-5 default optimized weights (19 parameters)
FSRS_W = (
    0.40255, 1.18385, 3.173, 15.69105, 7.1949, 0.5345, 1.4604, 0.0046,
    1.54575, 0.1192, 1.01925, 1.9395, 0.11, 0.29605, 2.2698, 0.2315,
    2.9898, 0.51655, 0.6621,
)
FSRS_DECAY = -0.5
FSRS_FACTOR = 19.0 / 81.0


class VocabDB:
    def __init__(self, db_path: Path):
        self.lock = threading.Lock()
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._file_cache = {}
        self._init_schema()

    def _init_schema(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("PRAGMA journal_mode=WAL;")
            cur.execute("PRAGMA synchronous=NORMAL;")
            cur.execute("PRAGMA temp_store=MEMORY;")
            cur.execute("PRAGMA cache_size=-8000;")
            cur.execute("""
                CREATE TABLE IF NOT EXISTS cards (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    front TEXT NOT NULL,
                    back TEXT NOT NULL,
                    extra TEXT DEFAULT '',
                    synonyms TEXT DEFAULT '',
                    example TEXT DEFAULT '',
                    front_lang TEXT DEFAULT 'en',
                    back_lang TEXT DEFAULT 'fa',
                    tag TEXT DEFAULT 'General',
                    stability REAL DEFAULT 0.0,
                    difficulty REAL DEFAULT 5.0,
                    reps INTEGER DEFAULT 0,
                    lapses INTEGER DEFAULT 0,
                    due_ts REAL DEFAULT 0.0,
                    last_review_ts REAL DEFAULT 0.0,
                    reverse INTEGER DEFAULT 0,
                    UNIQUE(front, back)
                )
            """)
            cols = {r["name"] for r in cur.execute("PRAGMA table_info(cards)").fetchall()}
            if "synonyms" not in cols:
                cur.execute("ALTER TABLE cards ADD COLUMN synonyms TEXT DEFAULT ''")
            if "example" not in cols:
                cur.execute("ALTER TABLE cards ADD COLUMN example TEXT DEFAULT ''")

            cur.execute("CREATE INDEX IF NOT EXISTS idx_cards_tag_due ON cards(tag, due_ts)")
            cur.execute("""
                CREATE TABLE IF NOT EXISTS decks (
                    name TEXT PRIMARY KEY,
                    enabled INTEGER DEFAULT 1,
                    sort_order INTEGER DEFAULT 0
                )
            """)
            cur.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")

            default_watch = str(Path.home() / "Documents" / "FlipPop_Lists")
            if not getattr(sys, "frozen", False):
                default_watch = str(Path(__file__).resolve().parent)

            defaults = {
                "ui_lang": "en",
                "theme": "light",
                "interval_min": "8",
                "read_sec": "3",
                "card_order": "bidirectional",
                "voice_persona": "female",
                "auto_hide": "1",
                "default_front_lang": "en",
                "default_back_lang": "fa",
                "third_lang_enabled": "0",
                "default_extra_lang": "de",
                "desired_retention": "0.90",
                "watch_folder": default_watch,
                "idle_limit_sec": "180",
                "next_popup_ts": "0",
                "popup_x": "",
                "popup_y": "",
                "autostart_initialized": "0",
            }
            for k, v in defaults.items():
                cur.execute("INSERT OR IGNORE INTO settings(key, value) VALUES (?, ?)", (k, v))

            row_init = cur.execute("SELECT value FROM settings WHERE key='autostart_initialized'").fetchone()
            if row_init and row_init["value"] == "0":
                set_windows_autostart(True)
                cur.execute("REPLACE INTO settings(key, value) VALUES ('autostart_initialized', '1')")

            for r in cur.execute("SELECT DISTINCT tag FROM cards ORDER BY tag ASC").fetchall():
                self._ensure_deck_unlocked(cur, r["tag"])

            self.conn.commit()

    def close(self):
        with self.lock:
            try:
                self.conn.execute("PRAGMA wal_checkpoint(TRUNCATE);")
                self.conn.close()
            except Exception:
                pass

    def _ensure_deck_unlocked(self, cur, name: str):
        name = (name or "General").strip() or "General"
        if not cur.execute("SELECT 1 FROM decks WHERE name=?", (name,)).fetchone():
            mx = cur.execute("SELECT COALESCE(MAX(sort_order), 0) FROM decks").fetchone()[0]
            cur.execute("INSERT INTO decks(name, enabled, sort_order) VALUES (?, 1, ?)", (name, mx + 1))

    def get_all_settings(self) -> dict:
        with self.lock:
            rows = self.conn.execute("SELECT key, value FROM settings").fetchall()
            data = {r["key"]: r["value"] for r in rows}
            data["autostart"] = is_autostart_enabled()
            return data

    def get_setting(self, key: str, default: str = "") -> str:
        with self.lock:
            row = self.conn.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
            return row["value"] if row else default

    def set_setting(self, key: str, value: str):
        with self.lock:
            self.conn.execute("REPLACE INTO settings(key, value) VALUES (?, ?)", (key, str(value)))
            self.conn.commit()

    def check_language_mismatch(self, front_lang: str, back_lang: str) -> dict:
        """
        Detects BOTH:
        1) meta_decks: enabled decks whose stored front_lang/back_lang differ from selected settings
        2) content_decks: enabled decks whose actual card text script conflicts with card's language
           (e.g., German Latin word stored under Persian 'fa' language -> wrong accent!)
        """
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        meta_set = set()
        content_set = set()
        with self.lock:
            rows = self.conn.execute(
                """SELECT c.tag, c.front, c.back, c.front_lang, c.back_lang
                   FROM cards c
                   LEFT JOIN decks d ON c.tag = d.name
                   WHERE COALESCE(d.enabled, 1) = 1"""
            ).fetchall()
            for r in rows:
                tag = r["tag"]
                c_fl = normalize_lang_code(r["front_lang"], "en")
                c_bl = normalize_lang_code(r["back_lang"], "fa")
                if c_fl.lower() != fl.lower() or c_bl.lower() != bl.lower():
                    meta_set.add(tag)
                if (not is_text_lang_compatible(r["front"], c_fl)) or (not is_text_lang_compatible(r["back"], c_bl)):
                    content_set.add(tag)
        all_decks = sorted(meta_set | content_set)
        return {
            "meta_decks": sorted(meta_set),
            "content_decks": sorted(content_set),
            "all_decks": all_decks,
            "has_mismatch": bool(all_decks),
        }

    def _update_watch_file_lang_header(self, deck_name: str, front_lang: str, back_lang: str):
        try:
            folder = Path(self.get_setting("watch_folder", ""))
            if not folder.exists() or not folder.is_dir():
                return
            if " / " in deck_name:
                sub, stem = deck_name.split(" / ", 1)
                target = folder / sub / f"{stem}.txt"
            else:
                target = folder / f"{deck_name}.txt"
            if not target.exists():
                return
            lines = target.read_text(encoding="utf-8", errors="ignore").splitlines()
            new_header = f"#lang:{front_lang}>{back_lang}"
            if lines and lines[0].strip().lower().startswith("#lang:"):
                lines[0] = new_header
            else:
                lines.insert(0, new_header)
            target.write_text("\n".join(lines) + "\n", encoding="utf-8")
            st = target.stat()
            self._file_cache[str(target)] = (st.st_mtime_ns, st.st_size)
        except Exception:
            pass

    def update_deck_languages(self, front_lang: str, back_lang: str, deck_name: str = "") -> int:
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        affected_decks = []
        with self.lock:
            if deck_name:
                cur = self.conn.execute(
                    "UPDATE cards SET front_lang=?, back_lang=? WHERE tag=?",
                    (fl, bl, deck_name),
                )
                affected_decks = [deck_name]
            else:
                rows = self.conn.execute("SELECT name FROM decks WHERE enabled=1").fetchall()
                affected_decks = [r["name"] for r in rows]
                cur = self.conn.execute(
                    """UPDATE cards
                       SET front_lang=?, back_lang=?
                       WHERE tag IN (SELECT name FROM decks WHERE enabled=1)""",
                    (fl, bl),
                )
            updated = cur.rowcount
            self.conn.commit()
        for dn in affected_decks:
            self._update_watch_file_lang_header(dn, fl, bl)
        return updated

    def auto_fix_deck_voice_languages(self, deck_name: str = "") -> dict:
        """
        Smartly fixes cards whose front/back text scripts are inverted relative to front_lang/back_lang
        (e.g. German word stored with front_lang='fa' and back_lang='de' -> flips languages to de>fa).
        """
        fixed = 0
        fixed_pair = None
        affected_decks = set()
        with self.lock:
            if deck_name:
                rows = self.conn.execute(
                    "SELECT id, tag, front, back, front_lang, back_lang FROM cards WHERE tag=?",
                    (deck_name,),
                ).fetchall()
            else:
                rows = self.conn.execute(
                    """SELECT c.id, c.tag, c.front, c.back, c.front_lang, c.back_lang
                       FROM cards c
                       LEFT JOIN decks d ON c.tag = d.name
                       WHERE COALESCE(d.enabled, 1) = 1"""
                ).fetchall()
            for r in rows:
                c_fl = normalize_lang_code(r["front_lang"], "en")
                c_bl = normalize_lang_code(r["back_lang"], "fa")
                front_ok = is_text_lang_compatible(r["front"], c_fl)
                back_ok = is_text_lang_compatible(r["back"], c_bl)
                if (not front_ok) or (not back_ok):
                    # Check if swapping front_lang <-> back_lang resolves the script mismatch
                    if is_text_lang_compatible(r["front"], c_bl) and is_text_lang_compatible(r["back"], c_fl):
                        self.conn.execute(
                            "UPDATE cards SET front_lang=?, back_lang=? WHERE id=?",
                            (c_bl, c_fl, r["id"]),
                        )
                        fixed += 1
                        fixed_pair = (c_bl, c_fl)
                        affected_decks.add((r["tag"], c_bl, c_fl))
            self.conn.commit()
        for dn, fl, bl in affected_decks:
            self._update_watch_file_lang_header(dn, fl, bl)
        return {"fixed": fixed, "pair": fixed_pair}

    def swap_deck_front_back(self, deck_name: str = "") -> int:
        swapped = 0
        with self.lock:
            if deck_name:
                rows = self.conn.execute(
                    "SELECT id, front, back, front_lang, back_lang FROM cards WHERE tag=?",
                    (deck_name,),
                ).fetchall()
            else:
                rows = self.conn.execute(
                    """SELECT c.id, c.front, c.back, c.front_lang, c.back_lang
                       FROM cards c
                       LEFT JOIN decks d ON c.tag = d.name
                       WHERE COALESCE(d.enabled, 1) = 1"""
                ).fetchall()
            for r in rows:
                try:
                    self.conn.execute(
                        """UPDATE cards
                           SET front=?, back=?, front_lang=?, back_lang=?
                           WHERE id=?""",
                        (r["back"], r["front"], r["back_lang"], r["front_lang"], r["id"]),
                    )
                    swapped += 1
                except sqlite3.IntegrityError:
                    continue
            self.conn.commit()
        return swapped

    def list_decks(self) -> list:
        now = time.time()
        with self.lock:
            rows = self.conn.execute(
                """SELECT d.name, d.enabled, d.sort_order,
                          COUNT(c.id) AS total_cards,
                          SUM(CASE WHEN c.due_ts <= ? THEN 1 ELSE 0 END) AS due_cards,
                          MIN(c.front_lang) AS front_lang,
                          MIN(c.back_lang) AS back_lang
                   FROM decks d
                   LEFT JOIN cards c ON c.tag = d.name
                   GROUP BY d.name
                   HAVING total_cards > 0
                   ORDER BY d.sort_order ASC, d.name ASC""",
                (now,),
            ).fetchall()
            return [
                {
                    "name": r["name"],
                    "enabled": bool(r["enabled"]),
                    "sort_order": r["sort_order"],
                    "total": r["total_cards"] or 0,
                    "due": r["due_cards"] or 0,
                    "front_lang": r["front_lang"] or "en",
                    "back_lang": r["back_lang"] or "fa",
                }
                for r in rows
            ]

    def set_deck_enabled(self, name: str, enabled: bool):
        with self.lock:
            self.conn.execute("UPDATE decks SET enabled=? WHERE name=?", (1 if enabled else 0, name))
            self.conn.commit()

    def move_deck(self, name: str, direction: int):
        with self.lock:
            rows = self.conn.execute(
                """SELECT d.name FROM decks d
                   WHERE EXISTS (SELECT 1 FROM cards c WHERE c.tag = d.name)
                   ORDER BY d.sort_order ASC, d.name ASC"""
            ).fetchall()
            names = [r["name"] for r in rows]
            if name not in names:
                return
            idx = names.index(name)
            target = idx + direction
            if target < 0 or target >= len(names):
                return
            names[idx], names[target] = names[target], names[idx]
            for order_i, deck_name in enumerate(names, start=1):
                self.conn.execute("UPDATE decks SET sort_order=? WHERE name=?", (order_i, deck_name))
            self.conn.commit()

    def delete_deck(self, name: str):
        with self.lock:
            self.conn.execute("DELETE FROM cards WHERE tag=?", (name,))
            self.conn.execute("DELETE FROM decks WHERE name=?", (name,))
            self.conn.commit()

    def _add_card_unlocked(
        self, cur, front: str, back: str, extra: str, front_lang: str,
        back_lang: str, tag: str, synonyms: str, example: str, now_ts: float
    ) -> bool:
        front, back = front.strip(), back.strip()
        if not front or not back:
            return False
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        extra = (extra or "").strip()
        synonyms = (synonyms or "").strip()
        example = (example or "").strip()
        tag = (tag or "Manual").strip() or "Manual"
        self._ensure_deck_unlocked(cur, tag)
        cur.execute(
            """INSERT INTO cards(front, back, extra, synonyms, example, front_lang, back_lang, tag, due_ts)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
               ON CONFLICT(front, back) DO UPDATE SET
                 front_lang = excluded.front_lang,
                 back_lang = excluded.back_lang,
                 extra = CASE WHEN excluded.extra != '' THEN excluded.extra ELSE cards.extra END,
                 synonyms = CASE WHEN excluded.synonyms != '' THEN excluded.synonyms ELSE cards.synonyms END,
                 example = CASE WHEN excluded.example != '' THEN excluded.example ELSE cards.example END
            """,
            (front, back, extra, synonyms, example, fl, bl, tag, now_ts),
        )
        return cur.rowcount > 0

    def add_card(
        self,
        front: str,
        back: str,
        extra: str = "",
        front_lang: str = "en",
        back_lang: str = "fa",
        tag: str = "Manual",
        synonyms: str = "",
        example: str = "",
    ) -> bool:
        with self.lock:
            cur = self.conn.cursor()
            ok = self._add_card_unlocked(
                cur, front, back, extra, front_lang, back_lang, tag, synonyms, example, time.time()
            )
            self.conn.commit()
            return ok

    def delete_card(self, card_id: int):
        with self.lock:
            self.conn.execute("DELETE FROM cards WHERE id=?", (int(card_id),))
            self.conn.commit()

    def get_card_by_id(self, card_id: int):
        with self.lock:
            row = self.conn.execute("SELECT * FROM cards WHERE id=?", (int(card_id),)).fetchone()
            return dict(row) if row else None

    def list_cards(self, query: str = "", deck_filter: str = "") -> list:
        with self.lock:
            q = f"%{query.strip()}%"
            if deck_filter:
                rows = self.conn.execute(
                    """SELECT id, front, back, extra, synonyms, example, front_lang, back_lang, tag, reps, stability
                       FROM cards
                       WHERE tag = ?
                         AND (front LIKE ? OR back LIKE ? OR extra LIKE ? OR synonyms LIKE ?)
                       ORDER BY id DESC LIMIT 300""",
                    (deck_filter, q, q, q, q),
                ).fetchall()
            else:
                rows = self.conn.execute(
                    """SELECT id, front, back, extra, synonyms, example, front_lang, back_lang, tag, reps, stability
                       FROM cards
                       WHERE front LIKE ? OR back LIKE ? OR extra LIKE ? OR synonyms LIKE ? OR tag LIKE ?
                       ORDER BY id DESC LIMIT 300""",
                    (q, q, q, q, q),
                ).fetchall()
            return [dict(r) for r in rows]

    def import_text_lines(self, lines: list, tag: str, front_lang: str = "en", back_lang: str = "fa") -> int:
        added = 0
        sep = ";"
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        now_ts = time.time()
        with self.lock:
            cur = self.conn.cursor()
            for raw in lines:
                line = raw.strip().lstrip("\ufeff")
                if not line or line.startswith("```") or set(line) <= {"-", "_", "="}:
                    continue
                if line.startswith("#"):
                    low = line.lower()
                    if "tab" in low:
                        sep = "\t"
                    m = re.match(r"#lang\s*:\s*([a-zA-Z\-]+)\s*[-–>]\s*([a-zA-Z\-]+)", line, re.IGNORECASE)
                    if m:
                        fl = normalize_lang_code(m.group(1), fl)
                        bl = normalize_lang_code(m.group(2), bl)
                    continue

                cleaned_line = re.sub(r"^(?:\d+[\.\)]\s+|[-•]\s+)", "", line)

                if sep in cleaned_line:
                    parts = [p.strip() for p in cleaned_line.split(sep)]
                elif "\t" in cleaned_line:
                    parts = [p.strip() for p in cleaned_line.split("\t")]
                elif "|" in cleaned_line:
                    parts = [p.strip() for p in cleaned_line.split("|")]
                elif "," in cleaned_line:
                    parts = [p.strip() for p in cleaned_line.split(",")]
                else:
                    continue

                if len(parts) >= 2:
                    front = parts[0]
                    back = parts[1]
                    if front.lower() in ("word", "front", "term", "source") and back.lower() in ("meaning", "back", "translation", "target"):
                        continue
                    extra = parts[2] if len(parts) >= 3 else ""
                    synonyms = parts[3] if len(parts) >= 4 else ""
                    example = " | ".join(parts[4:]) if len(parts) >= 5 else ""
                    if self._add_card_unlocked(cur, front, back, extra, fl, bl, tag, synonyms, example, now_ts):
                        added += 1
            self.conn.commit()
        return added

    def create_deck_file_from_text(self, deck_name: str, content: str, front_lang: str, back_lang: str) -> dict:
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        clean_name = re.sub(r'[<>:"/\\|?*]+', "_", (deck_name or "").strip()) or f"Level_{int(time.time())}"
        folder = Path(self.get_setting("watch_folder", ""))
        if not folder or not str(folder).strip():
            folder = Path.home() / "Documents" / "FlipPop_Lists"
        folder.mkdir(parents=True, exist_ok=True)

        raw_lines = [ln for ln in (content or "").splitlines() if not ln.strip().startswith("```")]
        body_lines = [ln for ln in raw_lines if not ln.strip().lower().startswith("#lang:")]
        final_text = f"#lang:{fl}>{bl}\n" + "\n".join(body_lines).strip() + "\n"

        target_file = folder / f"{clean_name}.txt"
        target_file.write_text(final_text, encoding="utf-8")
        st = target_file.stat()
        self._file_cache[str(target_file)] = (st.st_mtime_ns, st.st_size)

        count = self.import_text_lines(body_lines, clean_name, fl, bl)
        return {"count": count, "file": target_file.name, "deck": clean_name}

    def sync_watch_folder(self, force: bool = False) -> int:
        folder = Path(self.get_setting("watch_folder", ""))
        if not folder.exists() or not folder.is_dir():
            return 0
        fl = self.get_setting("default_front_lang", "en")
        bl = self.get_setting("default_back_lang", "fa")
        total = 0

        candidates = []
        for p in sorted(folder.glob("*.txt")):
            if not p.name.startswith("_"):
                candidates.append((p, p.stem))
        for sub in sorted(folder.iterdir()):
            if sub.is_dir() and sub.name.lower() not in IGNORED_DIRS and not sub.name.startswith("."):
                for p in sorted(sub.glob("*.txt")):
                    if not p.name.startswith("_"):
                        candidates.append((p, f"{sub.name} / {p.stem}"))

        for p, deck_tag in candidates:
            try:
                st = p.stat()
                sig = (st.st_mtime_ns, st.st_size)
                key = str(p)
                if not force and self._file_cache.get(key) == sig:
                    continue
                self._file_cache[key] = sig
                lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
                total += self.import_text_lines(lines, deck_tag, fl, bl)
            except Exception:
                continue
        return total

    def stats(self) -> dict:
        now = time.time()
        with self.lock:
            total = self.conn.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
            due = self.conn.execute(
                """SELECT COUNT(*) FROM cards c
                   LEFT JOIN decks d ON c.tag = d.name
                   WHERE c.due_ts <= ? AND COALESCE(d.enabled, 1) = 1""",
                (now,),
            ).fetchone()[0]
            mastered = self.conn.execute("SELECT COUNT(*) FROM cards WHERE stability >= 7").fetchone()[0]
            return {"total": total, "due": due, "mastered": mastered}

    def pick_next_card(self, exclude_ids=None):
        now = time.time()
        exclude_ids = [int(i) for i in (exclude_ids or [])]
        with self.lock:
            if exclude_ids:
                placeholders = ",".join("?" for _ in exclude_ids)
                row = self.conn.execute(
                    f"""SELECT c.* FROM cards c
                        LEFT JOIN decks d ON c.tag = d.name
                        WHERE c.due_ts <= ? AND COALESCE(d.enabled, 1) = 1
                          AND c.id NOT IN ({placeholders})
                        ORDER BY COALESCE(d.sort_order, 9999) ASC,
                                 CASE WHEN c.lapses > 0 AND c.reps = 0 THEN 0
                                      WHEN c.reps > 0 THEN 1 ELSE 2 END ASC,
                                 c.due_ts ASC
                        LIMIT 1""",
                    [now, *exclude_ids],
                ).fetchone()
                if row:
                    return dict(row)

            row = self.conn.execute(
                """SELECT c.* FROM cards c
                   LEFT JOIN decks d ON c.tag = d.name
                   WHERE c.due_ts <= ? AND COALESCE(d.enabled, 1) = 1
                   ORDER BY COALESCE(d.sort_order, 9999) ASC,
                            CASE WHEN c.lapses > 0 AND c.reps = 0 THEN 0
                                 WHEN c.reps > 0 THEN 1 ELSE 2 END ASC,
                            c.due_ts ASC
                   LIMIT 1""",
                (now,),
            ).fetchone()
            return dict(row) if row else None

    def review_card(self, card_id: int, rating: int):
        rating = max(1, min(4, int(rating)))
        with self.lock:
            row = self.conn.execute("SELECT * FROM cards WHERE id=?", (int(card_id),)).fetchone()
            if not row:
                return
            now = time.time()
            s = float(row["stability"])
            d = float(row["difficulty"])
            reps = int(row["reps"])
            lapses = int(row["lapses"])
            rev = int(row["reverse"])

            order_row = self.conn.execute("SELECT value FROM settings WHERE key='card_order'").fetchone()
            card_order = order_row["value"] if order_row else "bidirectional"
            ret_row = self.conn.execute("SELECT value FROM settings WHERE key='desired_retention'").fetchone()
            desired_retention = max(0.75, min(0.97, float(ret_row["value"]) if ret_row else 0.90))

            if reps == 0:
                s = FSRS_W[rating - 1]
                d = min(10.0, max(1.0, FSRS_W[4] - math.exp(FSRS_W[5] * (rating - 1)) + 1.0))
            else:
                elapsed_days = max(0.0, (now - float(row["last_review_ts"] or now)) / 86400.0)
                r = math.pow(1.0 + FSRS_FACTOR * elapsed_days / max(0.1, s), FSRS_DECAY)
                d_init = FSRS_W[4] - math.exp(FSRS_W[5] * 2) + 1.0
                d = d - FSRS_W[6] * (rating - 3)
                d = FSRS_W[7] * d_init + (1.0 - FSRS_W[7]) * d
                d = min(10.0, max(1.0, d))

                if rating == 1:
                    lapses += 1
                    s = (
                        FSRS_W[11] *
                        math.pow(d, -FSRS_W[12]) *
                        (math.pow(s + 1.0, FSRS_W[13]) - 1.0) *
                        math.exp(FSRS_W[14] * (1.0 - r))
                    )
                else:
                    hard_penalty = FSRS_W[15] if rating == 2 else 1.0
                    easy_bonus = FSRS_W[16] if rating == 4 else 1.0
                    s = s * (
                        1.0 +
                        math.exp(FSRS_W[8]) *
                        (11.0 - d) *
                        math.pow(max(0.1, s), -FSRS_W[9]) *
                        (math.exp(FSRS_W[10] * (1.0 - r)) - 1.0) *
                        hard_penalty *
                        easy_bonus
                    )

            s = min(365.0, max(0.1, round(s, 4)))
            if rating == 1:
                reps = 0
                next_due = now + 5 * 60
            else:
                reps += 1
                interval_days = (s / FSRS_FACTOR) * (math.pow(desired_retention, 1.0 / FSRS_DECAY) - 1.0)
                next_due = now + max(300.0, interval_days * 86400.0)

            if card_order == "bidirectional":
                next_rev = 1 - rev
            elif card_order == "back_first":
                next_rev = 1
            else:
                next_rev = 0

            self.conn.execute(
                """UPDATE cards
                   SET stability=?, difficulty=?, reps=?, lapses=?, due_ts=?, last_review_ts=?, reverse=?
                   WHERE id=?""",
                (s, d, reps, lapses, next_due, now, next_rev, int(card_id)),
            )
            self.conn.commit()