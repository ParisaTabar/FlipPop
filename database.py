import json
import math
import re
import sqlite3
import sys
import threading
import time
from datetime import datetime, timedelta
from pathlib import Path

from config import (
    DEFAULT_DESIRED_RETENTION,
    DEFAULT_MASTERY_DAYS,
    FSRS6_DEFAULT_WEIGHTS,
    IGNORED_DIRS,
    LEECH_LAPSE_THRESHOLD,
    LEITNER_CLASSIC_PROFILES,
    MASTERY_BOX_META,
    fsrs6_interval_days,
    fsrs6_retrievability,
    is_autostart_enabled,
    is_text_lang_compatible,
    normalize_lang_code,
    set_windows_autostart,
    stability_to_mastery_box,
)

# Review log type constants (aligned with Anki / ts-fsrs / FSRS-7 migration spec)
REV_TYPE_LEARNING = 0
REV_TYPE_REVIEW = 1
REV_TYPE_RELEARNING = 2
REV_TYPE_CRAM = 3
REV_TYPE_MANUAL = 4


class VocabDB:
    def __init__(self, db_path: Path):
        self.lock = threading.Lock()
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._file_cache = {}
        self._init_schema()
        self._load_persisted_file_cache()

    def _init_schema(self):
        with self.lock:
            cur = self.conn.cursor()
            cur.execute("PRAGMA foreign_keys=ON;")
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
                    state TEXT DEFAULT 'new',
                    elapsed_days REAL DEFAULT 0.0,
                    scheduled_days REAL DEFAULT 0.0,
                    is_leech INTEGER DEFAULT 0,
                    is_suspended INTEGER DEFAULT 0,
                    classic_box INTEGER DEFAULT 1,
                    classic_slot INTEGER DEFAULT 1,
                    created_ts REAL DEFAULT 0.0,
                    UNIQUE(front, back)
                )
            """)

            # Safe incremental migrations for existing user databases
            cols = {r["name"] for r in cur.execute("PRAGMA table_info(cards)").fetchall()}
            migrations = [
                ("synonyms", "TEXT DEFAULT ''"),
                ("example", "TEXT DEFAULT ''"),
                ("state", "TEXT DEFAULT 'new'"),
                ("elapsed_days", "REAL DEFAULT 0.0"),
                ("scheduled_days", "REAL DEFAULT 0.0"),
                ("is_leech", "INTEGER DEFAULT 0"),
                ("is_suspended", "INTEGER DEFAULT 0"),
                ("classic_box", "INTEGER DEFAULT 1"),
                ("classic_slot", "INTEGER DEFAULT 1"),
                ("created_ts", "REAL DEFAULT 0.0"),
            ]
            added_cols = set()
            for col_name, col_def in migrations:
                if col_name not in cols:
                    cur.execute(f"ALTER TABLE cards ADD COLUMN {col_name} {col_def}")
                    added_cols.add(col_name)

            if "state" in added_cols:
                cur.execute("UPDATE cards SET state = 'review' WHERE reps > 0")
                cur.execute("UPDATE cards SET state = 'relearning' WHERE reps = 0 AND lapses > 0")
            if "is_leech" in added_cols:
                cur.execute("UPDATE cards SET is_leech = 1 WHERE lapses >= ?", (LEECH_LAPSE_THRESHOLD,))
            if "created_ts" in added_cols:
                cur.execute(
                    "UPDATE cards SET created_ts = CASE WHEN last_review_ts > 0 THEN last_review_ts ELSE due_ts END"
                )

            cur.execute("CREATE INDEX IF NOT EXISTS idx_cards_tag_due ON cards(tag, due_ts)")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_cards_due_state ON cards(is_suspended, state, due_ts)")

            cur.execute("""
                CREATE TABLE IF NOT EXISTS decks (
                    name TEXT PRIMARY KEY,
                    enabled INTEGER DEFAULT 1,
                    sort_order INTEGER DEFAULT 0
                )
            """)

            # Append-only review history table (FSRS-6 optimizer & FSRS-7 ready)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS review_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    card_id INTEGER NOT NULL,
                    rating INTEGER NOT NULL,
                    review_type INTEGER NOT NULL,
                    stability_before REAL DEFAULT 0.0,
                    difficulty_before REAL DEFAULT 5.0,
                    stability_after REAL DEFAULT 0.0,
                    difficulty_after REAL DEFAULT 5.0,
                    elapsed_days REAL DEFAULT 0.0,
                    scheduled_days REAL DEFAULT 0.0,
                    review_duration_ms INTEGER DEFAULT 0,
                    reviewed_at REAL NOT NULL,
                    FOREIGN KEY(card_id) REFERENCES cards(id) ON DELETE CASCADE
                )
            """)
            cur.execute("CREATE INDEX IF NOT EXISTS idx_revlogs_card_time ON review_logs(card_id, reviewed_at)")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_revlogs_time ON review_logs(reviewed_at)")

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
                "memory_mode": "fsrs6",                          # fsrs6 | leitner_classic
                "classic_profile": "extended",                   # extended (1-3-7-14-30-90) | traditional (1-2-4-8-16-32)
                "desired_retention": f"{DEFAULT_DESIRED_RETENTION:.2f}",
                "mastery_days": str(int(DEFAULT_MASTERY_DAYS)),
                "daily_new_limit": "20",
                "leech_threshold": str(LEECH_LAPSE_THRESHOLD),
                "leech_action": "flag",                          # flag | suspend
                "watch_folder": default_watch,
                "idle_limit_sec": "180",
                "next_popup_ts": "0",
                "scheduler_paused": "0",
                "scheduler_remaining_sec": "0",
                "popup_x": "",
                "popup_y": "",
                "session_state_json": "{}",
                "file_sync_cache_json": "{}",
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

    def _load_persisted_file_cache(self):
        raw = self.get_setting("file_sync_cache_json", "{}")
        try:
            parsed = json.loads(raw)
            if isinstance(parsed, dict):
                self._file_cache = {k: tuple(v) for k, v in parsed.items() if isinstance(v, list) and len(v) == 2}
        except Exception:
            self._file_cache = {}

    def _persist_file_cache_unlocked(self):
        try:
            payload = json.dumps({k: list(v) for k, v in self._file_cache.items()}, ensure_ascii=False)
            self.conn.execute("REPLACE INTO settings(key, value) VALUES ('file_sync_cache_json', ?)", (payload,))
        except Exception:
            pass

    def close(self):
        with self.lock:
            try:
                self._persist_file_cache_unlocked()
                self.conn.commit()
                self.conn.execute("PRAGMA wal_checkpoint(TRUNCATE);")
                self.conn.close()
            except Exception:
                pass

    def _ensure_deck_unlocked(self, cur, name: str):
        name = (name or "General").strip() or "General"
        if not cur.execute("SELECT 1 FROM decks WHERE name=?", (name,)).fetchone():
            mx = cur.execute("SELECT COALESCE(MAX(sort_order), 0) FROM decks").fetchone()[0]
            cur.execute("INSERT INTO decks(name, enabled, sort_order) VALUES (?, 1, ?)", (name, mx + 1))

    # -----------------------------------------------------------------------
    # Settings & Persistent Session State (Zero-Reset Across Pause / Reboot)
    # -----------------------------------------------------------------------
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

    def save_session_state(self, state: dict):
        """Persists queue cursor, history & bidirectional toggle so restart/pause never resets progress."""
        try:
            blob = json.dumps(state, ensure_ascii=False)
            self.set_setting("session_state_json", blob)
        except Exception:
            pass

    def load_session_state(self) -> dict:
        raw = self.get_setting("session_state_json", "{}")
        try:
            data = json.loads(raw)
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}

    def _get_memory_config_unlocked(self) -> dict:
        rows = self.conn.execute(
            """SELECT key, value FROM settings
               WHERE key IN ('memory_mode', 'classic_profile', 'desired_retention',
                             'mastery_days', 'daily_new_limit', 'leech_threshold',
                             'leech_action', 'card_order')"""
        ).fetchall()
        m = {r["key"]: r["value"] for r in rows}
        return {
            "memory_mode": m.get("memory_mode", "fsrs6") if m.get("memory_mode") in ("fsrs6", "leitner_classic") else "fsrs6",
            "classic_profile": m.get("classic_profile", "extended") if m.get("classic_profile") in LEITNER_CLASSIC_PROFILES else "extended",
            "desired_retention": max(0.75, min(0.96, float(m.get("desired_retention", DEFAULT_DESIRED_RETENTION)))),
            "mastery_days": max(90.0, min(365.0, float(m.get("mastery_days", DEFAULT_MASTERY_DAYS)))),
            "daily_new_limit": max(0, min(200, int(m.get("daily_new_limit", 20)))),
            "leech_threshold": max(3, min(20, int(m.get("leech_threshold", LEECH_LAPSE_THRESHOLD)))),
            "leech_action": m.get("leech_action", "flag") if m.get("leech_action") in ("flag", "suspend") else "flag",
            "card_order": m.get("card_order", "bidirectional"),
        }

    # -----------------------------------------------------------------------
    # Language Mismatch Detection & Deck Management
    # -----------------------------------------------------------------------
    def check_language_mismatch(self, front_lang: str, back_lang: str) -> dict:
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        meta_set = set()
        content_set = set()
        with self.lock:
            rows = self.conn.execute(
                """SELECT c.tag, c.front, c.back, c.front_lang, c.back_lang
                   FROM cards c
                   LEFT JOIN decks d ON c.tag = d.name
                   WHERE COALESCE(d.enabled, 1) = 1 AND COALESCE(c.is_suspended, 0) = 0"""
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
            with self.lock:
                self._file_cache[str(target)] = (st.st_mtime_ns, st.st_size)
                self._persist_file_cache_unlocked()
                self.conn.commit()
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
                          SUM(CASE WHEN c.due_ts <= ? AND COALESCE(c.is_suspended, 0) = 0 THEN 1 ELSE 0 END) AS due_cards,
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

    # -----------------------------------------------------------------------
    # Card CRUD, Import & Safe Watch-Folder Sync (Preserves All Memory State)
    # -----------------------------------------------------------------------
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
        # Strictly preserve FSRS-6 & Leitner memory progress on conflict
        cur.execute(
            """INSERT INTO cards(
                   front, back, extra, synonyms, example, front_lang, back_lang, tag,
                   due_ts, state, created_ts
               )
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'new', ?)
               ON CONFLICT(front, back) DO UPDATE SET
                 front_lang = excluded.front_lang,
                 back_lang = excluded.back_lang,
                 extra = CASE WHEN excluded.extra != '' THEN excluded.extra ELSE cards.extra END,
                 synonyms = CASE WHEN excluded.synonyms != '' THEN excluded.synonyms ELSE cards.synonyms END,
                 example = CASE WHEN excluded.example != '' THEN excluded.example ELSE cards.example END
            """,
            (front, back, extra, synonyms, example, fl, bl, tag, now_ts, now_ts),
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
            if not row:
                return None
            cfg = self._get_memory_config_unlocked()
            return self._enrich_card_dict(dict(row), time.time(), cfg)

    def import_text_lines(self, lines: list, tag: str, front_lang: str = "en", back_lang: str = "fa") -> int:
        added = 0
        sep = ";"
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        base_ts = time.time()
        with self.lock:
            cur = self.conn.cursor()
            for idx, raw in enumerate(lines):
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
                    # Slight deterministic stagger keeps import order stable across restarts
                    stagger_ts = base_ts + idx * 0.001
                    if self._add_card_unlocked(cur, front, back, extra, fl, bl, tag, synonyms, example, stagger_ts):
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
        with self.lock:
            self._file_cache[str(target_file)] = (st.st_mtime_ns, st.st_size)
            self._persist_file_cache_unlocked()
            self.conn.commit()

        count = self.import_text_lines(body_lines, clean_name, fl, bl)
        return {"count": count, "file": target_file.name, "deck": clean_name}

    def sync_watch_folder(self, force: bool = False) -> int:
        folder = Path(self.get_setting("watch_folder", ""))
        if not folder.exists() or not folder.is_dir():
            return 0
        fl = self.get_setting("default_front_lang", "en")
        bl = self.get_setting("default_back_lang", "fa")
        total = 0
        cache_dirty = False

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
                cache_dirty = True
                lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
                total += self.import_text_lines(lines, deck_tag, fl, bl)
            except Exception:
                continue

        if cache_dirty:
            with self.lock:
                self._persist_file_cache_unlocked()
                self.conn.commit()
        return total

    # -----------------------------------------------------------------------
    # Enrichment, Forgetting Curve & 6-Box Leitner Visual Schematic
    # -----------------------------------------------------------------------
    def _derive_card_box(self, card: dict, cfg: dict) -> int:
        if cfg["memory_mode"] == "leitner_classic":
            return max(1, min(6, int(card.get("classic_box") or 1)))
        return stability_to_mastery_box(
            float(card.get("stability") or 0.0),
            int(card.get("reps") or 0),
            str(card.get("state") or "new"),
            cfg["mastery_days"],
        )

    def _compute_card_retrievability(self, card: dict, now: float) -> float:
        s = float(card.get("stability") or 0.0)
        last_ts = float(card.get("last_review_ts") or 0.0)
        if s <= 0.0 or last_ts <= 0.0:
            return 0.0
        elapsed = max(0.0, (now - last_ts) / 86400.0)
        return fsrs6_retrievability(elapsed, s)

    def _build_forgetting_curve(self, stability: float) -> list:
        """Returns 7 normalized (x_ratio, y_prob) points for mini SVG forgetting curve sparkline."""
        s = max(0.5, float(stability or 0.5))
        horizon = max(7.0, min(365.0, s * 2.5))
        pts = []
        for step in range(7):
            frac = step / 6.0
            t = horizon * frac
            r = fsrs6_retrievability(t, s)
            pts.append([round(frac, 3), round(r, 3)])
        return pts

    def _enrich_card_dict(self, card: dict, now: float, cfg: dict) -> dict:
        s = float(card.get("stability") or 0.0)
        d = float(card.get("difficulty") or 5.0)
        due_ts = float(card.get("due_ts") or 0.0)
        r = self._compute_card_retrievability(card, now)
        box = self._derive_card_box(card, cfg)
        card["box"] = box
        card["stability"] = round(s, 2)
        card["difficulty"] = round(d, 2)
        card["retrievability"] = round(r, 4)
        card["retrievability_pct"] = int(round(r * 100)) if s > 0 else 0
        card["due_in_sec"] = int(due_ts - now)
        card["is_due"] = (due_ts <= now) and (int(card.get("is_suspended") or 0) == 0)
        card["is_at_risk"] = (s > 0.0) and (r < 0.85) and (int(card.get("is_suspended") or 0) == 0)
        card["is_leech"] = bool(int(card.get("is_leech") or 0))
        card["is_suspended"] = bool(int(card.get("is_suspended") or 0))
        card["curve_points"] = self._build_forgetting_curve(s) if s > 0 else []
        return card

    def _today_start_ts(self) -> float:
        dt = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        return dt.timestamp()

    def _compute_streak_and_today_unlocked(self, now: float) -> dict:
        today_ts = self._today_start_ts()
        reviewed_today = self.conn.execute(
            "SELECT COUNT(*) FROM review_logs WHERE reviewed_at >= ? AND rating > 0",
            (today_ts,),
        ).fetchone()[0]
        new_today = self.conn.execute(
            """SELECT COUNT(DISTINCT card_id) FROM review_logs
               WHERE reviewed_at >= ? AND rating > 0 AND review_type = ? AND stability_before <= 0""",
            (today_ts, REV_TYPE_LEARNING),
        ).fetchone()[0]

        # True retention over last 30 days (reviews in review/relearning states)
        since_30d = now - 30 * 86400.0
        ret_row = self.conn.execute(
            """SELECT COUNT(*) AS cnt,
                      SUM(CASE WHEN rating >= 2 THEN 1 ELSE 0 END) AS passed
               FROM review_logs
               WHERE reviewed_at >= ? AND rating > 0 AND review_type IN (?, ?)""",
            (since_30d, REV_TYPE_REVIEW, REV_TYPE_RELEARNING),
        ).fetchone()
        true_ret = int(round((ret_row["passed"] / ret_row["cnt"]) * 100)) if ret_row and ret_row["cnt"] else 0

        # Daily streak from distinct calendar days in review_logs
        day_rows = self.conn.execute(
            """SELECT DISTINCT date(reviewed_at, 'unixepoch', 'localtime') AS d
               FROM review_logs
               WHERE rating > 0
               ORDER BY d DESC LIMIT 120"""
        ).fetchall()
        days_set = {r["d"] for r in day_rows if r["d"]}
        streak = 0
        cursor = datetime.now().date()
        if cursor.isoformat() not in days_set:
            cursor = cursor - timedelta(days=1)
        while cursor.isoformat() in days_set:
            streak += 1
            cursor = cursor - timedelta(days=1)

        return {
            "reviewed_today": int(reviewed_today or 0),
            "new_today": int(new_today or 0),
            "true_retention_pct": true_ret,
            "streak_days": streak,
        }

    def stats(self) -> dict:
        now = time.time()
        with self.lock:
            cfg = self._get_memory_config_unlocked()
            rows = self.conn.execute(
                """SELECT c.stability, c.reps, c.state, c.due_ts, c.last_review_ts,
                          c.is_suspended, c.is_leech, c.classic_box, COALESCE(d.enabled, 1) AS deck_on
                   FROM cards c
                   LEFT JOIN decks d ON c.tag = d.name"""
            ).fetchall()
            total = len(rows)
            due = 0
            mastered = 0
            r_vals = []
            for r in rows:
                d_row = dict(r)
                is_susp = int(d_row["is_suspended"] or 0) == 1
                if not is_susp and int(d_row["deck_on"]) == 1 and float(d_row["due_ts"] or 0.0) <= now:
                    due += 1
                box = self._derive_card_box(d_row, cfg)
                if box >= 6 and not is_susp:
                    mastered += 1
                if not is_susp and float(d_row["stability"] or 0.0) > 0 and float(d_row["last_review_ts"] or 0.0) > 0:
                    r_vals.append(self._compute_card_retrievability(d_row, now))
            avg_r = int(round((sum(r_vals) / len(r_vals)) * 100)) if r_vals else 0
            return {"total": total, "due": due, "mastered": mastered, "avg_retrievability_pct": avg_r}

    def get_leitner_schematic(self, deck_filter: str = "") -> dict:
        """Returns 6-box mastery distribution + deep retention/leech/streak analytics."""
        now = time.time()
        with self.lock:
            cfg = self._get_memory_config_unlocked()
            if deck_filter:
                rows = self.conn.execute(
                    """SELECT c.*, COALESCE(d.enabled, 1) AS deck_on
                       FROM cards c
                       LEFT JOIN decks d ON c.tag = d.name
                       WHERE c.tag = ?""",
                    (deck_filter,),
                ).fetchall()
            else:
                rows = self.conn.execute(
                    """SELECT c.*, COALESCE(d.enabled, 1) AS deck_on
                       FROM cards c
                       LEFT JOIN decks d ON c.tag = d.name"""
                ).fetchall()

            boxes = []
            for meta in MASTERY_BOX_META:
                b_num = meta["box"]
                min_s = meta["min_s"]
                max_s = cfg["mastery_days"] if b_num == 5 else meta["max_s"]
                if b_num == 6:
                    min_s = cfg["mastery_days"]
                boxes.append({
                    "box": b_num,
                    "min_s": min_s,
                    "max_s": max_s,
                    "color": meta["color"],
                    "total": 0,
                    "due": 0,
                    "at_risk": 0,
                    "pct": 0,
                })

            total = len(rows)
            active_total = 0
            due_total = 0
            at_risk_total = 0
            leech_total = 0
            suspended_total = 0
            new_total = 0
            r_vals = []

            for raw in rows:
                c = dict(raw)
                is_susp = int(c.get("is_suspended") or 0) == 1
                if is_susp:
                    suspended_total += 1
                    continue
                active_total += 1
                box = self._derive_card_box(c, cfg)
                b_obj = boxes[box - 1]
                b_obj["total"] += 1

                if str(c.get("state") or "new") == "new" and int(c.get("reps") or 0) == 0:
                    new_total += 1
                if int(c.get("is_leech") or 0) == 1:
                    leech_total += 1
                if float(c.get("due_ts") or 0.0) <= now and int(c.get("deck_on", 1)) == 1:
                    b_obj["due"] += 1
                    due_total += 1
                if float(c.get("stability") or 0.0) > 0 and float(c.get("last_review_ts") or 0.0) > 0:
                    r_val = self._compute_card_retrievability(c, now)
                    r_vals.append(r_val)
                    if r_val < 0.85:
                        b_obj["at_risk"] += 1
                        at_risk_total += 1

            for b_obj in boxes:
                b_obj["pct"] = int(round((b_obj["total"] / active_total) * 100)) if active_total > 0 else 0

            avg_r = int(round((sum(r_vals) / len(r_vals)) * 100)) if r_vals else 0
            activity = self._compute_streak_and_today_unlocked(now)
            classic_days = LEITNER_CLASSIC_PROFILES.get(cfg["classic_profile"], LEITNER_CLASSIC_PROFILES["extended"])

            return {
                "boxes": boxes,
                "memory_mode": cfg["memory_mode"],
                "classic_profile": cfg["classic_profile"],
                "classic_days": list(classic_days),
                "desired_retention_pct": int(round(cfg["desired_retention"] * 100)),
                "mastery_days": int(cfg["mastery_days"]),
                "summary": {
                    "total": total,
                    "active_total": active_total,
                    "due": due_total,
                    "mastered": boxes[5]["total"],
                    "at_risk": at_risk_total,
                    "leeches": leech_total,
                    "suspended": suspended_total,
                    "new_cards": new_total,
                    "avg_retrievability_pct": avg_r,
                    "daily_new_limit": cfg["daily_new_limit"],
                    **activity,
                },
            }

    def list_cards(
        self,
        query: str = "",
        deck_filter: str = "",
        box_filter: int = 0,
        status_filter: str = "all",
        limit: int = 400,
    ) -> list:
        now = time.time()
        with self.lock:
            cfg = self._get_memory_config_unlocked()
            q = f"%{query.strip()}%"
            if deck_filter:
                rows = self.conn.execute(
                    """SELECT * FROM cards
                       WHERE tag = ?
                         AND (front LIKE ? OR back LIKE ? OR extra LIKE ? OR synonyms LIKE ? OR example LIKE ?)
                       ORDER BY id DESC""",
                    (deck_filter, q, q, q, q, q),
                ).fetchall()
            else:
                rows = self.conn.execute(
                    """SELECT * FROM cards
                       WHERE front LIKE ? OR back LIKE ? OR extra LIKE ? OR synonyms LIKE ? OR example LIKE ? OR tag LIKE ?
                       ORDER BY id DESC""",
                    (q, q, q, q, q, q),
                ).fetchall()

            b_filter = int(box_filter or 0)
            s_filter = (status_filter or "all").strip().lower()
            out = []
            for r in rows:
                c = self._enrich_card_dict(dict(r), now, cfg)
                if s_filter == "suspended":
                    if not c["is_suspended"]:
                        continue
                else:
                    if c["is_suspended"] and s_filter != "all":
                        continue
                    if s_filter == "due" and not c["is_due"]:
                        continue
                    if s_filter == "at_risk" and not c["is_at_risk"]:
                        continue
                    if s_filter == "leech" and not c["is_leech"]:
                        continue
                    if s_filter == "new" and c["state"] != "new":
                        continue
                    if s_filter == "mastered" and c["box"] < 6:
                        continue

                if b_filter in (1, 2, 3, 4, 5, 6):
                    if c["is_suspended"] or c["box"] != b_filter:
                        continue

                out.append(c)
                if len(out) >= limit:
                    break
            return out

    # -----------------------------------------------------------------------
    # Safe Manual Controls (Logged as Rating.Manual / review_type = 4)
    # -----------------------------------------------------------------------
    def _insert_review_log_unlocked(
        self,
        card_id: int,
        rating: int,
        review_type: int,
        s_before: float,
        d_before: float,
        s_after: float,
        d_after: float,
        elapsed_days: float,
        scheduled_days: float,
        duration_ms: int,
        reviewed_at: float,
    ):
        capped_ms = max(0, min(60000, int(duration_ms or 0)))
        self.conn.execute(
            """INSERT INTO review_logs(
                   card_id, rating, review_type,
                   stability_before, difficulty_before, stability_after, difficulty_after,
                   elapsed_days, scheduled_days, review_duration_ms, reviewed_at
               ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                int(card_id), int(rating), int(review_type),
                float(s_before), float(d_before), float(s_after), float(d_after),
                round(float(elapsed_days), 4), round(float(scheduled_days), 4),
                capped_ms, float(reviewed_at),
            ),
        )

    def manual_adjust_card_box(self, card_id: int, delta: int) -> dict:
        """Manually promotes (+1) or demotes (-1) a card without polluting FSRS optimizer data."""
        now = time.time()
        with self.lock:
            row = self.conn.execute("SELECT * FROM cards WHERE id=?", (int(card_id),)).fetchone()
            if not row:
                return {"ok": False}
            cfg = self._get_memory_config_unlocked()
            c = dict(row)
            cur_box = self._derive_card_box(c, cfg)
            new_box = max(1, min(6, cur_box + int(delta)))
            s_before = float(c["stability"] or 0.0)
            d_before = float(c["difficulty"] or 5.0)
            elapsed = max(0.0, (now - float(c["last_review_ts"] or now)) / 86400.0) if c["last_review_ts"] else 0.0

            if cfg["memory_mode"] == "leitner_classic":
                intervals = LEITNER_CLASSIC_PROFILES[cfg["classic_profile"]]
                sched_days = float(intervals[new_box - 1])
                new_s = sched_days
            else:
                target_s = MASTERY_BOX_META[new_box - 1]["target_s"]
                if new_box == 6:
                    target_s = max(cfg["mastery_days"] + 15.0, target_s)
                new_s = float(target_s)
                sched_days = max(0.5, fsrs6_interval_days(cfg["desired_retention"], new_s))

            new_state = "learning" if new_box == 1 else "review"
            new_reps = max(1, int(c["reps"] or 0))
            next_due = now + sched_days * 86400.0

            self.conn.execute(
                """UPDATE cards
                   SET stability=?, scheduled_days=?, due_ts=?, last_review_ts=?,
                       reps=?, state=?, classic_box=?, classic_slot=1, is_suspended=0
                   WHERE id=?""",
                (new_s, sched_days, next_due, now, new_reps, new_state, new_box, int(card_id)),
            )
            self._insert_review_log_unlocked(
                card_id, 0, REV_TYPE_MANUAL, s_before, d_before, new_s, d_before, elapsed, sched_days, 0, now
            )
            self.conn.commit()
            return {"ok": True, "box": new_box, "stability": round(new_s, 1)}

    def reset_single_card(self, card_id: int) -> bool:
        """Resets ONLY one specific card to New state and logs as Manual (never affects other cards)."""
        now = time.time()
        with self.lock:
            row = self.conn.execute("SELECT * FROM cards WHERE id=?", (int(card_id),)).fetchone()
            if not row:
                return False
            s_before = float(row["stability"] or 0.0)
            d_before = float(row["difficulty"] or 5.0)
            self.conn.execute(
                """UPDATE cards
                   SET stability=0.0, difficulty=5.0, reps=0, lapses=0,
                       due_ts=?, last_review_ts=0.0, elapsed_days=0.0, scheduled_days=0.0,
                       state='new', is_leech=0, is_suspended=0, classic_box=1, classic_slot=1
                   WHERE id=?""",
                (now, int(card_id)),
            )
            self._insert_review_log_unlocked(
                card_id, 0, REV_TYPE_MANUAL, s_before, d_before, 0.0, 5.0, 0.0, 0.0, 0, now
            )
            self.conn.commit()
            return True

    def set_card_suspended(self, card_id: int, suspended: bool) -> bool:
        """Archives/suspends or restores a single card, logged safely as Manual."""
        now = time.time()
        with self.lock:
            row = self.conn.execute("SELECT * FROM cards WHERE id=?", (int(card_id),)).fetchone()
            if not row:
                return False
            s_before = float(row["stability"] or 0.0)
            d_before = float(row["difficulty"] or 5.0)
            self.conn.execute(
                "UPDATE cards SET is_suspended=? WHERE id=?",
                (1 if suspended else 0, int(card_id)),
            )
            self._insert_review_log_unlocked(
                card_id, 0, REV_TYPE_MANUAL, s_before, d_before, s_before, d_before, 0.0, 0.0, 0, now
            )
            self.conn.commit()
            return True

    # -----------------------------------------------------------------------
    # Retention-Workload Simulator & Smart Load Balancing (Fuzz)
    # -----------------------------------------------------------------------
    def estimate_daily_workload(self, desired_retention: float, daily_new_limit: int) -> dict:
        """Lightweight workload preview for Settings (replaces deprecated CMRR)."""
        dr = max(0.75, min(0.96, float(desired_retention)))
        new_lim = max(0, min(200, int(daily_new_limit)))
        with self.lock:
            active_cnt = self.conn.execute(
                """SELECT COUNT(*) FROM cards c
                   LEFT JOIN decks d ON c.tag = d.name
                   WHERE COALESCE(d.enabled, 1) = 1 AND COALESCE(c.is_suspended, 0) = 0"""
            ).fetchone()[0]
        # Empirical FSRS-6 workload scaling curve relative to DR=0.85 baseline (~7.5x new/day)
        ratio = fsrs6_interval_days(0.85, 30.0) / max(1.0, fsrs6_interval_days(dr, 30.0))
        steady_reviews = int(round((new_lim * 7.5 + min(active_cnt, 500) * 0.04) * ratio))
        est_minutes = max(2, int(round(steady_reviews * 0.14)))
        return {
            "desired_retention_pct": int(round(dr * 100)),
            "daily_new_limit": new_lim,
            "est_daily_reviews": steady_reviews,
            "est_minutes": est_minutes,
        }

    def _apply_load_balancing_fuzz_unlocked(self, now: float, raw_days: float) -> float:
        """Distributes intervals >= 2.5d within +-6% fuzz window onto the least-loaded upcoming day."""
        if raw_days < 2.5:
            return raw_days
        fuzz = max(1, min(7, int(round(raw_days * 0.06))))
        center_day = int(round(raw_days))
        min_d = max(2, center_day - fuzz)
        max_d = center_day + fuzz

        start_ts = now + (min_d - 0.5) * 86400.0
        end_ts = now + (max_d + 0.5) * 86400.0
        rows = self.conn.execute(
            """SELECT CAST((due_ts - ?) / 86400.0 AS INTEGER) AS day_off, COUNT(*) AS cnt
               FROM cards
               WHERE COALESCE(is_suspended, 0) = 0 AND due_ts BETWEEN ? AND ?
               GROUP BY day_off""",
            (now, start_ts, end_ts),
        ).fetchall()
        counts = {int(r["day_off"]): int(r["cnt"]) for r in rows}

        best_day = center_day
        best_score = (counts.get(center_day, 0), 0)
        for d in range(min_d, max_d + 1):
            score = (counts.get(d, 0), abs(d - center_day))
            if score < best_score:
                best_score = score
                best_day = d
        return float(best_day)

    # -----------------------------------------------------------------------
    # Anti-Burnout & Anti-Semantic-Interference Card Selection
    # -----------------------------------------------------------------------
    def _tokenize_semantic(self, card: dict) -> set:
        text = f"{card.get('front', '')} {card.get('synonyms', '')}".lower()
        return {tok for tok in re.findall(r"[a-zA-ZäöüßÄÖÜ\u0600-\u06FF]{3,}", text)}

    def pick_next_card(self, exclude_ids=None, recent_ids=None, respect_new_limit: bool = True):
        """
        Language-aware queue selection:
        1) Due learning/relearning cards (short-term steps)
        2) Due review cards ordered by deck priority & DESCENDING retrievability (backlog protection)
        3) New cards (respecting daily_new_limit + anti-semantic-interference against recent_ids)
        """
        now = time.time()
        exclude_set = {int(i) for i in (exclude_ids or [])}
        recent_list = [int(i) for i in (recent_ids or [])][-4:]

        with self.lock:
            cfg = self._get_memory_config_unlocked()
            rows = self.conn.execute(
                """SELECT c.*, COALESCE(d.sort_order, 9999) AS deck_order
                   FROM cards c
                   LEFT JOIN decks d ON c.tag = d.name
                   WHERE c.due_ts <= ?
                     AND COALESCE(d.enabled, 1) = 1
                     AND COALESCE(c.is_suspended, 0) = 0""",
                (now,),
            ).fetchall()

            candidates = [dict(r) for r in rows if r["id"] not in exclude_set]
            if not candidates and exclude_set:
                candidates = [dict(r) for r in rows]
            if not candidates:
                return None

            # Collect semantic tokens from recently shown cards to prevent semantic interference
            recent_tokens = set()
            if recent_list:
                ph = ",".join("?" for _ in recent_list)
                for rr in self.conn.execute(f"SELECT front, synonyms FROM cards WHERE id IN ({ph})", recent_list).fetchall():
                    recent_tokens |= self._tokenize_semantic(dict(rr))

            learning_due = []
            review_due = []
            new_due = []

            for c in candidates:
                st = str(c.get("state") or "new")
                if st in ("learning", "relearning"):
                    learning_due.append(c)
                elif st == "review" or int(c.get("reps") or 0) > 0:
                    review_due.append(c)
                else:
                    new_due.append(c)

            if learning_due:
                learning_due.sort(key=lambda c: (c["deck_order"], float(c["due_ts"] or 0.0)))
                chosen = learning_due[0]
                return self._enrich_card_dict(chosen, now, cfg)

            if review_due:
                # Descending Retrievability (rescue high-R overdue cards first to prevent backlog snowball)
                review_due.sort(
                    key=lambda c: (
                        c["deck_order"],
                        -self._compute_card_retrievability(c, now),
                        float(c["due_ts"] or 0.0),
                    )
                )
                chosen = review_due[0]
                return self._enrich_card_dict(chosen, now, cfg)

            if new_due:
                if respect_new_limit and cfg["daily_new_limit"] > 0:
                    activity = self._compute_streak_and_today_unlocked(now)
                    if activity["new_today"] >= cfg["daily_new_limit"]:
                        return None
                # Sort by deck order, deprioritize semantic overlap with recent cards, then stable due_ts/id
                new_due.sort(
                    key=lambda c: (
                        c["deck_order"],
                        1 if (recent_tokens and (self._tokenize_semantic(c) & recent_tokens)) else 0,
                        float(c["due_ts"] or 0.0),
                        int(c["id"]),
                    )
                )
                chosen = new_due[0]
                return self._enrich_card_dict(chosen, now, cfg)

            return None

    # -----------------------------------------------------------------------
    # FSRS-6 (21-Parameter) & Classic Leitner Review Execution
    # -----------------------------------------------------------------------
    def review_card(self, card_id: int, rating: int, duration_ms: int = 0) -> dict:
        """
        Executes FSRS-6 (default) or Classic Leitner review and appends immutable record to review_logs.
        rating: 1=Again, 2=Hard, 3=Good, 4=Easy
        """
        rating = max(1, min(4, int(rating)))
        now = time.time()
        w = FSRS6_DEFAULT_WEIGHTS
        w20 = w[20]

        with self.lock:
            row = self.conn.execute("SELECT * FROM cards WHERE id=?", (int(card_id),)).fetchone()
            if not row:
                return {"ok": False}

            cfg = self._get_memory_config_unlocked()
            s_before = float(row["stability"] or 0.0)
            d_before = float(row["difficulty"] or 5.0)
            reps = int(row["reps"] or 0)
            lapses = int(row["lapses"] or 0)
            rev = int(row["reverse"] or 0)
            prev_state = str(row["state"] or ("review" if reps > 0 else "new"))
            last_ts = float(row["last_review_ts"] or 0.0)
            c_box = max(1, min(6, int(row["classic_box"] or 1)))
            c_slot = max(1, int(row["classic_slot"] or 1))
            is_leech = int(row["is_leech"] or 0)
            is_suspended = int(row["is_suspended"] or 0)

            elapsed_days = max(0.0, (now - last_ts) / 86400.0) if last_ts > 0.0 else 0.0

            if prev_state == "new":
                rev_type = REV_TYPE_LEARNING
            elif prev_state == "relearning":
                rev_type = REV_TYPE_RELEARNING
            elif prev_state == "learning":
                rev_type = REV_TYPE_LEARNING
            else:
                rev_type = REV_TYPE_REVIEW

            # --- FSRS-6 21-parameter DSR computation (always kept accurate) ---
            def d0_fn(g: int) -> float:
                return max(1.0, min(10.0, w[4] - math.exp(w[5] * (g - 1)) + 1.0))

            if prev_state == "new" or (reps == 0 and s_before <= 0.0):
                s_new = max(0.1, w[rating - 1])
                d_new = d0_fn(rating)
                if rating == 1:
                    lapses += 1
                    new_state = "learning"
                else:
                    new_state = "review"
            elif elapsed_days < 1.0 and last_ts > 0.0:
                # FSRS-6 convergent same-day stability formula (w17, w18, w19)
                s_base = max(0.1, s_before)
                s_new = s_base * math.exp(w[17] * (rating - 3 + w[18])) * math.pow(s_base, -w[19])
                if rating >= 3:
                    s_new = max(s_base, s_new)
                delta_d = -w[6] * (rating - 3)
                d_step = d_before + delta_d * ((10.0 - d_before) / 9.0)
                d_new = max(1.0, min(10.0, w[7] * d0_fn(4) + (1.0 - w[7]) * d_step))
                if rating == 1:
                    lapses += 1
                    new_state = "relearning"
                else:
                    new_state = "review"
            else:
                # Standard long-term FSRS-6 update
                s_base = max(0.1, s_before)
                r = fsrs6_retrievability(elapsed_days, s_base, w20)
                delta_d = -w[6] * (rating - 3)
                d_step = d_before + delta_d * ((10.0 - d_before) / 9.0)
                d_new = max(1.0, min(10.0, w[7] * d0_fn(4) + (1.0 - w[7]) * d_step))

                if rating == 1:
                    lapses += 1
                    s_f = (
                        w[11] *
                        math.pow(d_new, -w[12]) *
                        (math.pow(s_base + 1.0, w[13]) - 1.0) *
                        math.exp(w[14] * (1.0 - r))
                    )
                    s_new = min(s_base, max(0.1, s_f))
                    new_state = "relearning"
                else:
                    hard_penalty = w[15] if rating == 2 else 1.0
                    easy_bonus = w[16] if rating == 4 else 1.0
                    s_inc = (
                        math.exp(w[8]) *
                        (11.0 - d_new) *
                        math.pow(s_base, -w[9]) *
                        (math.exp(w[10] * (1.0 - r)) - 1.0) *
                        hard_penalty *
                        easy_bonus
                    )
                    s_new = s_base * (1.0 + max(0.0, s_inc))
                    new_state = "review"

            s_new = min(3650.0, max(0.1, round(s_new, 4)))
            d_new = round(d_new, 4)
            reps += 1

            # --- Scheduling decision: FSRS-6 vs Optional Isolated Classic Leitner ---
            if cfg["memory_mode"] == "leitner_classic":
                intervals = LEITNER_CLASSIC_PROFILES[cfg["classic_profile"]]
                if rating == 1:
                    c_box = 1 if c_box <= 3 else max(1, c_box - 2)
                    c_slot = 1
                    scheduled_days = 10.0 / 1440.0
                    next_due = now + 600.0
                elif rating == 2:
                    c_slot = 1
                    scheduled_days = max(0.5, float(intervals[c_box - 1]) * 0.7)
                    next_due = now + scheduled_days * 86400.0
                elif rating == 3:
                    c_box = min(6, c_box + 1)
                    c_slot = 1
                    scheduled_days = float(intervals[c_box - 1])
                    next_due = now + scheduled_days * 86400.0
                else:
                    c_box = min(6, c_box + 2)
                    c_slot = 1
                    scheduled_days = float(intervals[c_box - 1])
                    next_due = now + scheduled_days * 86400.0
            else:
                if rating == 1:
                    # Short 10-minute relearning step (does NOT reset reps or destroy FSRS stability)
                    scheduled_days = 10.0 / 1440.0
                    next_due = now + 600.0
                else:
                    raw_days = max(0.25, fsrs6_interval_days(cfg["desired_retention"], s_new, w20))
                    scheduled_days = self._apply_load_balancing_fuzz_unlocked(now, raw_days)
                    next_due = now + scheduled_days * 86400.0
                # Keep classic_box cleanly synced with derived mastery level for seamless mode switch
                c_box = stability_to_mastery_box(s_new, reps, new_state, cfg["mastery_days"])

            # Leech Guard
            if lapses >= cfg["leech_threshold"]:
                is_leech = 1
                if cfg["leech_action"] == "suspend":
                    is_suspended = 1

            card_order = cfg["card_order"]
            if card_order == "bidirectional":
                next_rev = 1 - rev
            elif card_order == "back_first":
                next_rev = 1
            else:
                next_rev = 0

            self.conn.execute(
                """UPDATE cards
                   SET stability=?, difficulty=?, reps=?, lapses=?, due_ts=?, last_review_ts=?,
                       reverse=?, state=?, elapsed_days=?, scheduled_days=?,
                       is_leech=?, is_suspended=?, classic_box=?, classic_slot=?
                   WHERE id=?""",
                (
                    s_new, d_new, reps, lapses, next_due, now,
                    next_rev, new_state, round(elapsed_days, 4), round(scheduled_days, 4),
                    is_leech, is_suspended, c_box, c_slot, int(card_id),
                ),
            )
            self._insert_review_log_unlocked(
                card_id, rating, rev_type, s_before, d_before, s_new, d_new,
                elapsed_days, scheduled_days, duration_ms, now,
            )
            self.conn.commit()
            return {
                "ok": True,
                "box": c_box,
                "stability": round(s_new, 2),
                "scheduled_days": round(scheduled_days, 2),
                "is_leech": bool(is_leech),
            }