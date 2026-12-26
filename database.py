import math
import re
import sqlite3
import sys
import threading
import time
from pathlib import Path

from config import IGNORED_DIRS, is_autostart_enabled, set_windows_autostart


class VocabDB:
    def __init__(self, db_path: Path):
        self.lock = threading.Lock()
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._file_cache = {}  # {path_str: (mtime_ns, size)} for low-CPU syncing
        self._init_schema()

    def _init_schema(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("PRAGMA journal_mode=WAL;")
            cur.execute("PRAGMA synchronous=NORMAL;")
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
                "interval_min": "8",
                "read_sec": "3",
                "bidirectional": "1",
                "auto_hide": "1",
                "default_front_lang": "en",
                "default_back_lang": "fa",
                "watch_folder": default_watch,
                "idle_limit_sec": "180",
                "next_popup_ts": "0",
                "autostart_initialized": "0",
            }
            for k, v in defaults.items():
                cur.execute("INSERT OR IGNORE INTO settings(key, value) VALUES (?, ?)", (k, v))

            # Enable Windows autostart by default on first run
            row_init = cur.execute("SELECT value FROM settings WHERE key='autostart_initialized'").fetchone()
            if row_init and row_init["value"] == "0":
                set_windows_autostart(True)
                cur.execute("REPLACE INTO settings(key, value) VALUES ('autostart_initialized', '1')")

            for r in cur.execute("SELECT DISTINCT tag FROM cards ORDER BY tag ASC").fetchall():
                self._ensure_deck_unlocked(cur, r["tag"])

            self.conn.commit()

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

    def list_decks(self) -> list:
        now = time.time()
        with self.lock:
            rows = self.conn.execute(
                """SELECT d.name, d.enabled, d.sort_order,
                          COUNT(c.id) AS total_cards,
                          SUM(CASE WHEN c.due_ts <= ? THEN 1 ELSE 0 END) AS due_cards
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
        front, back = front.strip(), back.strip()
        if not front or not back:
            return False
        extra = (extra or "").strip()
        synonyms = (synonyms or "").strip()
        example = (example or "").strip()
        tag = (tag or "Manual").strip() or "Manual"
        with self.lock:
            cur = self.conn.cursor()
            self._ensure_deck_unlocked(cur, tag)
            cur.execute(
                """INSERT INTO cards(front, back, extra, synonyms, example, front_lang, back_lang, tag, due_ts)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                   ON CONFLICT(front, back) DO UPDATE SET
                     extra = CASE WHEN excluded.extra != '' THEN excluded.extra ELSE cards.extra END,
                     synonyms = CASE WHEN excluded.synonyms != '' THEN excluded.synonyms ELSE cards.synonyms END,
                     example = CASE WHEN excluded.example != '' THEN excluded.example ELSE cards.example END
                """,
                (front, back, extra, synonyms, example, front_lang, back_lang, tag, time.time()),
            )
            self.conn.commit()
            return cur.rowcount > 0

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
        for raw in lines:
            line = raw.strip().lstrip("\ufeff")
            if not line or line.startswith("```"):
                continue
            if line.startswith("#"):
                low = line.lower()
                if "tab" in low:
                    sep = "\t"
                m = re.match(r"#lang\s*:\s*(en|de|fa)\s*[-–>]\s*(en|de|fa)", low)
                if m:
                    front_lang, back_lang = m.group(1), m.group(2)
                continue
            if sep in line:
                parts = [p.strip() for p in line.split(sep)]
            elif "\t" in line:
                parts = [p.strip() for p in line.split("\t")]
            elif "," in line:
                parts = [p.strip() for p in line.split(",")]
            else:
                continue

            if len(parts) >= 2:
                front = parts[0]
                back = parts[1]
                extra = parts[2] if len(parts) >= 3 else ""
                synonyms = parts[3] if len(parts) >= 4 else ""
                example = " | ".join(parts[4:]) if len(parts) >= 5 else ""
                if self.add_card(front, back, extra, front_lang, back_lang, tag, synonyms, example):
                    added += 1
        return added

    def create_deck_file_from_text(self, deck_name: str, content: str, front_lang: str, back_lang: str) -> dict:
        clean_name = re.sub(r'[<>:"/\\|?*]+', "_", (deck_name or "").strip()) or f"Level_{int(time.time())}"
        folder = Path(self.get_setting("watch_folder", ""))
        if not folder or not str(folder).strip():
            folder = Path.home() / "Documents" / "FlipPop_Lists"
        folder.mkdir(parents=True, exist_ok=True)

        # Clean markdown fences if user pasted directly from an AI chat
        raw_lines = [ln for ln in (content or "").splitlines() if not ln.strip().startswith("```")]
        has_header = any(ln.strip().lower().startswith("#lang:") for ln in raw_lines[:3])
        final_text = (f"#lang:{front_lang}>{back_lang}\n" if not has_header else "") + "\n".join(raw_lines).strip() + "\n"

        target_file = folder / f"{clean_name}.txt"
        target_file.write_text(final_text, encoding="utf-8")
        st = target_file.stat()
        self._file_cache[str(target_file)] = (st.st_mtime_ns, st.st_size)

        count = self.import_text_lines(final_text.splitlines(), clean_name, front_lang, back_lang)
        return {"count": count, "file": target_file.name, "deck": clean_name}

    def sync_watch_folder(self, force: bool = False) -> int:
        folder = Path(self.get_setting("watch_folder", ""))
        if not folder.exists() or not folder.is_dir():
            return 0
        fl = self.get_setting("default_front_lang", "de")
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
        """
        FSRS v4.5-inspired power-law forgetting curve:
          R(t, S) = (1 + t / (9 * S))^-1
          rating: 1=Again, 2=Hard, 3=Good, 4=Easy
        """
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
            bidir_row = self.conn.execute("SELECT value FROM settings WHERE key='bidirectional'").fetchone()
            bidir = (bidir_row["value"] == "1") if bidir_row else True

            # Difficulty update with mean reversion toward D0 = 5.0
            d_delta = {1: 1.35, 2: 0.55, 3: -0.10, 4: -0.75}[rating]
            d = 0.05 * 5.0 + 0.95 * (d + d_delta)
            d = max(1.0, min(10.0, d))

            if rating == 1:  # Again (lapse)
                lapses += 1
                reps = 0
                s = max(0.25, s * 0.28) if s > 0 else 0.25
                next_due = now + 8 * 60  # re-test in 8 minutes
            else:
                if reps == 0:
                    s = {2: 0.55, 3: 1.0, 4: 3.6}[rating]
                else:
                    elapsed = max(0.05, (now - float(row["last_review_ts"] or now)) / 86400.0)
                    retrievability = math.pow(1.0 + elapsed / (9.0 * max(0.25, s)), -1.0)
                    # Higher growth when recall succeeds near lower retrievability (desirable difficulty)
                    s_inc = (
                        math.exp(0.18 * (11.0 - d))
                        * math.pow(max(0.25, s), -0.15)
                        * (math.exp(0.95 * (1.0 - retrievability)) - 1.0)
                    )
                    rating_mult = {2: 0.72, 3: 1.0, 4: 1.35}[rating]
                    s = min(365.0, max(s + 0.4, s * (1.0 + s_inc * rating_mult)))
                reps += 1
                next_due = now + s * 86400.0

            next_rev = (1 - rev) if bidir else 0
            self.conn.execute(
                """UPDATE cards
                   SET stability=?, difficulty=?, reps=?, lapses=?, due_ts=?, last_review_ts=?, reverse=?
                   WHERE id=?""",
                (s, d, reps, lapses, next_due, now, next_rev, int(card_id)),
            )
            self.conn.commit()