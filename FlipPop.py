import ctypes
import inspect
import json
import os
import socket
import sys
import threading
import time
import webbrowser
from pathlib import Path

import webview

from config import (
    APP_AUTHOR,
    APP_GITHUB,
    APP_MUTEX,
    APP_NAME,
    APP_PRO_URL,
    APP_VERSION,
    DB_PATH,
    DEFAULT_DESIRED_RETENTION,
    DEFAULT_MASTERY_DAYS,
    I18N,
    IPC_PORT,
    LANGUAGES,
    LEECH_LAPSE_THRESHOLD,
    LEITNER_CLASSIC_PROFILES,
    POPUP_COMPACT_SIZE,
    POPUP_CORNER_RADIUS,
    POPUP_EXPANDED_SIZE,
    THEME_BG_HEX,
    VOICE_PERSONAS,
    apply_window_icon,
    build_logo_data_url,
    build_yekan_bakh_font_css,
    detect_script_family,
    enable_dpi_awareness,
    ensure_clean_ico,
    find_hwnd_by_title,
    get_cursor_pos_physical,
    get_hwnd_rect,
    get_idle_seconds,
    get_optimal_dashboard_geometry,
    get_popup_position,
    is_pos_on_desktop,
    is_primary_mouse_button_down,
    is_text_lang_compatible,
    move_hwnd_clamped,
    normalize_lang_code,
    pick_folder_powershell,
    position_hwnd_safely,
    resize_and_clamp_hwnd,
    set_app_user_model_id,
    set_windows_autostart,
    style_popup_window_win32,
)
from database import VocabDB
from services import get_audio_data_url, translate_text
from ui_templates import DASHBOARD_HTML, POPUP_HTML

IPC_HOST = "127.0.0.1"
POPUP_TITLE = "FlipPop Card"
POPUP_W, POPUP_H = POPUP_COMPACT_SIZE
POPUP_MAX_W, POPUP_MAX_H = POPUP_EXPANDED_SIZE

_TTS_SUPPORTS_SENTENCE = "is_sentence" in inspect.signature(get_audio_data_url).parameters


def _call_tts(text: str, lang: str, persona: str, is_sentence: bool = False) -> dict:
    if _TTS_SUPPORTS_SENTENCE:
        return get_audio_data_url(text, lang, persona, is_sentence=is_sentence)
    return get_audio_data_url(text, lang, persona)


def try_wake_existing_instance(silent: bool) -> bool:
    try:
        with socket.create_connection((IPC_HOST, IPC_PORT), timeout=0.35) as sock:
            if not silent:
                sock.sendall(b"SHOW")
        return True
    except OSError:
        return False


class FlipPopAPI:
    def __init__(self, db: VocabDB):
        self._db = db
        self._main_win = None
        self._popup_win = None
        self._popup_hwnd = 0
        self._popup_open = False
        self._popup_expanded = False
        self._current_card_id = None
        self._card_shown_ts = 0.0
        self._stop_event = threading.Event()
        self._wake_event = threading.Event()
        self._ipc_sock = None
        self._last_sync_ts = 0.0
        self._dragging = False

        # Restore persisted session & scheduler state (zero-reset across pause/exit/reboot)
        sess = self._db.load_session_state()
        self._history = [int(i) for i in sess.get("history", []) if str(i).isdigit()][-50:]
        self._history_pos = min(len(self._history) - 1, max(-1, int(sess.get("history_pos", -1))))
        self._seen_in_cycle = {int(i) for i in sess.get("seen_in_cycle", []) if str(i).isdigit()}
        self._recent_ids = [int(i) for i in sess.get("recent_ids", []) if str(i).isdigit()][-12:]
        self._bidir_toggle = bool(sess.get("bidir_toggle", False))
        self._custom_popup_pos = self._load_saved_popup_pos()

        # On fresh app/Windows startup, auto-resume scheduler cleanly from remaining interval
        self._restore_scheduler_on_boot()

    def _restore_scheduler_on_boot(self):
        try:
            now = time.time()
            was_paused = self._db.get_setting("scheduler_paused", "0") == "1"
            rem = float(self._db.get_setting("scheduler_remaining_sec", "0") or 0.0)
            if was_paused:
                self._db.set_setting("scheduler_paused", "0")
                if rem > 0:
                    self._db.set_setting("next_popup_ts", str(now + rem))
                    self._db.set_setting("scheduler_remaining_sec", "0")
            elif rem > 0:
                next_ts = float(self._db.get_setting("next_popup_ts", "0") or 0.0)
                if next_ts <= 0:
                    self._db.set_setting("next_popup_ts", str(now + rem))
                self._db.set_setting("scheduler_remaining_sec", "0")
        except Exception:
            pass

    def _persist_session(self):
        self._db.save_session_state({
            "history": self._history[-50:],
            "history_pos": self._history_pos,
            "seen_in_cycle": list(self._seen_in_cycle)[-200:],
            "recent_ids": self._recent_ids[-12:],
            "bidir_toggle": self._bidir_toggle,
        })

    def _load_saved_popup_pos(self):
        try:
            px = self._db.get_setting("popup_x", "")
            py = self._db.get_setting("popup_y", "")
            if px != "" and py != "":
                x, y = int(px), int(py)
                if is_pos_on_desktop(x, y):
                    return (x, y)
        except Exception:
            pass
        return None

    def _ensure_popup_hwnd(self) -> int:
        if not self._popup_hwnd:
            self._popup_hwnd = find_hwnd_by_title(POPUP_TITLE, retries=10, delay=0.04)
        return self._popup_hwnd

    # -----------------------------------------------------------------------
    # Popup Native Win32 Drag & Double-Click Maximize / Restore
    # -----------------------------------------------------------------------
    def start_popup_drag(self):
        """Smooth 125Hz native Win32 drag anywhere on screen(s) without interfering with flip/dblclick."""
        if self._dragging or not self._popup_open:
            return False
        hwnd = self._ensure_popup_hwnd()
        if not hwnd:
            return False
        rect = get_hwnd_rect(hwnd)
        if not rect:
            return False

        self._dragging = True
        win_x, win_y, _, _ = rect
        start_cx, start_cy = get_cursor_pos_physical()

        def _drag_loop():
            last_pos = (win_x, win_y)
            try:
                while (
                    self._popup_open
                    and not self._stop_event.is_set()
                    and is_primary_mouse_button_down()
                ):
                    cx, cy = get_cursor_pos_physical()
                    nx = win_x + (cx - start_cx)
                    ny = win_y + (cy - start_cy)
                    if (nx, ny) != last_pos:
                        res = move_hwnd_clamped(hwnd, nx, ny, show=False)
                        if res:
                            last_pos = res
                    time.sleep(0.008)
            finally:
                self._dragging = False
                if not self._popup_expanded:
                    self._custom_popup_pos = last_pos
                    try:
                        self._db.set_setting("popup_x", str(last_pos[0]))
                        self._db.set_setting("popup_y", str(last_pos[1]))
                    except Exception:
                        pass

        threading.Thread(target=_drag_loop, daemon=True).start()
        return True

    def toggle_popup_expand(self, force_state=None):
        """Toggles floating card between compact default (424x338) and expanded view (660x490)."""
        if not self._popup_open:
            return {"expanded": False}
        hwnd = self._ensure_popup_hwnd()
        if not hwnd:
            return {"expanded": self._popup_expanded}

        target = (not self._popup_expanded) if force_state is None else bool(force_state)
        self._popup_expanded = target
        w, h = (POPUP_MAX_W, POPUP_MAX_H) if target else (POPUP_W, POPUP_H)
        resize_and_clamp_hwnd(hwnd, w, h, corner_radius_logical=POPUP_CORNER_RADIUS, anchor_center=True)
        return {"expanded": self._popup_expanded}

    def _sync_if_needed(self, force: bool = False):
        now = time.time()
        if force or (now - self._last_sync_ts) >= 6.0:
            self._last_sync_ts = now
            self._db.sync_watch_folder(force=force)

    # -----------------------------------------------------------------------
    # Stats, Leitner 6-Box Schematic & Safe Manual Controls
    # -----------------------------------------------------------------------
    def get_stats(self):
        self._sync_if_needed()
        return self._db.stats()

    def get_leitner_schematic(self, deck_filter: str = ""):
        self._sync_if_needed()
        return self._db.get_leitner_schematic(deck_filter)

    def estimate_daily_workload(self, desired_retention: float, daily_new_limit: int):
        return self._db.estimate_daily_workload(float(desired_retention), int(daily_new_limit))

    def manual_adjust_card_box(self, card_id: int, delta: int):
        res = self._db.manual_adjust_card_box(int(card_id), int(delta))
        if self._popup_open and self._current_card_id == int(card_id):
            self._push_settings_to_popup(reload_card=True)
        return res

    def reset_single_card(self, card_id: int):
        ok = self._db.reset_single_card(int(card_id))
        if ok and self._popup_open and self._current_card_id == int(card_id):
            self._push_settings_to_popup(reload_card=True)
        return ok

    def set_card_suspended(self, card_id: int, suspended: bool):
        ok = self._db.set_card_suspended(int(card_id), bool(suspended))
        if ok and suspended and self._popup_open and self._current_card_id == int(card_id):
            self.finish_popup()
        return ok

    # -----------------------------------------------------------------------
    # Settings & Scheduler Pause/Resume (Preserves Queue & Memory State)
    # -----------------------------------------------------------------------
    def get_settings(self):
        return self._db.get_all_settings()

    def set_scheduler_paused(self, paused: bool):
        """Pauses or resumes automatic popups without resetting FSRS/Leitner order or disabling autostart."""
        now = time.time()
        is_pause = bool(paused)
        if is_pause:
            next_ts = float(self._db.get_setting("next_popup_ts", "0") or 0.0)
            rem = max(0.0, next_ts - now)
            self._db.set_setting("scheduler_remaining_sec", str(int(rem)))
            self._db.set_setting("scheduler_paused", "1")
        else:
            rem = float(self._db.get_setting("scheduler_remaining_sec", "0") or 0.0)
            self._db.set_setting("scheduler_paused", "0")
            if rem > 0:
                self._db.set_setting("next_popup_ts", str(now + rem))
                self._db.set_setting("scheduler_remaining_sec", "0")
        self._wake_event.set()
        return {"paused": is_pause}

    def check_language_mismatch(self, front_lang: str = "", back_lang: str = ""):
        fl = normalize_lang_code(front_lang or self._db.get_setting("default_front_lang", "en"), "en")
        bl = normalize_lang_code(back_lang or self._db.get_setting("default_back_lang", "fa"), "fa")
        return self._db.check_language_mismatch(fl, bl)

    def check_input_mismatch(self, front_text: str, back_text: str, front_lang: str, back_lang: str):
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        return {
            "front_mismatch": bool(front_text.strip()) and not is_text_lang_compatible(front_text, fl),
            "back_mismatch": bool(back_text.strip()) and not is_text_lang_compatible(back_text, bl),
        }

    def _push_settings_to_popup(self, reload_card: bool = False):
        if self._popup_open and self._popup_win:
            if reload_card and self._current_card_id:
                fresh = self._db.get_card_by_id(self._current_card_id)
                if fresh:
                    payload = self._build_popup_payload(fresh, advance_bidir=False)
                    try:
                        self._popup_win.evaluate_js(
                            f"if(window.loadCard) window.loadCard({json.dumps(payload, ensure_ascii=False)});"
                        )
                    except Exception:
                        pass
                    return
            cfg = {
                "ui_lang": self._db.get_setting("ui_lang", "en"),
                "theme": self._db.get_setting("theme", "light"),
                "read_sec": self._db.get_setting("read_sec", "3"),
                "auto_hide": self._db.get_setting("auto_hide", "1") == "1",
                "third_lang_enabled": self._db.get_setting("third_lang_enabled", "0") == "1",
                "extra_lang": self._db.get_setting("default_extra_lang", "de"),
                "card_order": self._db.get_setting("card_order", "bidirectional"),
                "memory_mode": self._db.get_setting("memory_mode", "fsrs6"),
                "expanded": self._popup_expanded,
                "can_prev": self._history_pos > 0,
            }
            try:
                self._popup_win.evaluate_js(
                    f"if(window.applyLiveSettings) window.applyLiveSettings({json.dumps(cfg, ensure_ascii=False)});"
                )
            except Exception:
                pass

    def set_ui_lang(self, lang: str):
        val = lang if lang in ("en", "de", "fa") else "en"
        self._db.set_setting("ui_lang", val)
        self._push_settings_to_popup()
        return True

    def set_theme(self, theme: str):
        val = theme if theme in ("light", "dark") else "light"
        self._db.set_setting("theme", val)
        self._push_settings_to_popup()
        return val

    def save_settings(self, cfg: dict):
        prev_order = self._db.get_setting("card_order", "bidirectional")
        prev_mode = self._db.get_setting("memory_mode", "fsrs6")
        lang = cfg.get("ui_lang", "en")
        self._db.set_setting("ui_lang", lang if lang in ("en", "de", "fa") else "en")

        theme = cfg.get("theme", self._db.get_setting("theme", "light"))
        self._db.set_setting("theme", theme if theme in ("light", "dark") else "light")

        self._db.set_setting("interval_min", str(max(1, min(240, int(cfg.get("interval_min", 8))))))
        self._db.set_setting("read_sec", str(max(1, min(30, int(cfg.get("read_sec", 3))))))

        order = cfg.get("card_order", prev_order)
        if order in ("front_first", "back_first", "bidirectional"):
            self._db.set_setting("card_order", order)

        persona = cfg.get("voice_persona", "female")
        if persona in VOICE_PERSONAS:
            self._db.set_setting("voice_persona", persona)

        self._db.set_setting("auto_hide", "1" if str(cfg.get("auto_hide", "1")) in ("1", "True", "true") else "0")

        if "third_lang_enabled" in cfg:
            self._db.set_setting(
                "third_lang_enabled",
                "1" if str(cfg.get("third_lang_enabled")) in ("1", "True", "true") else "0",
            )

        if cfg.get("default_front_lang") in LANGUAGES:
            self._db.set_setting("default_front_lang", cfg["default_front_lang"])
        if cfg.get("default_back_lang") in LANGUAGES:
            self._db.set_setting("default_back_lang", cfg["default_back_lang"])
        if cfg.get("default_extra_lang") in LANGUAGES:
            self._db.set_setting("default_extra_lang", cfg["default_extra_lang"])

        # FSRS-6 & Leitner memory engine settings (never resets card progress)
        mem_mode = cfg.get("memory_mode", prev_mode)
        if mem_mode in ("fsrs6", "leitner_classic"):
            self._db.set_setting("memory_mode", mem_mode)

        c_prof = cfg.get("classic_profile")
        if c_prof in LEITNER_CLASSIC_PROFILES:
            self._db.set_setting("classic_profile", c_prof)

        if "desired_retention" in cfg:
            try:
                dr = float(cfg["desired_retention"])
                if dr > 1.0:
                    dr = dr / 100.0
                dr = max(0.75, min(0.96, dr))
                self._db.set_setting("desired_retention", f"{dr:.2f}")
            except Exception:
                self._db.set_setting("desired_retention", f"{DEFAULT_DESIRED_RETENTION:.2f}")

        if "mastery_days" in cfg:
            try:
                md = max(90, min(365, int(float(cfg["mastery_days"]))))
                self._db.set_setting("mastery_days", str(md))
            except Exception:
                self._db.set_setting("mastery_days", str(int(DEFAULT_MASTERY_DAYS)))

        if "daily_new_limit" in cfg:
            try:
                nl = max(0, min(200, int(cfg["daily_new_limit"])))
                self._db.set_setting("daily_new_limit", str(nl))
            except Exception:
                pass

        if "leech_threshold" in cfg:
            try:
                lt = max(3, min(20, int(cfg["leech_threshold"])))
                self._db.set_setting("leech_threshold", str(lt))
            except Exception:
                self._db.set_setting("leech_threshold", str(LEECH_LAPSE_THRESHOLD))

        if cfg.get("leech_action") in ("flag", "suspend"):
            self._db.set_setting("leech_action", cfg["leech_action"])

        if "scheduler_paused" in cfg:
            paused_val = str(cfg["scheduler_paused"]) in ("1", "True", "true")
            self.set_scheduler_paused(paused_val)

        if "autostart" in cfg:
            set_windows_autostart(bool(cfg.get("autostart", True)))

        should_reload = (order != prev_order) or (mem_mode != prev_mode)
        self._push_settings_to_popup(reload_card=should_reload)

        mismatched = self.check_language_mismatch()
        return {"ok": True, "mismatch": mismatched}

    def sync_active_decks_languages(self, front_lang: str, back_lang: str, deck_name: str = ""):
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        self._db.set_setting("default_front_lang", fl)
        self._db.set_setting("default_back_lang", bl)
        updated = self._db.update_deck_languages(fl, bl, deck_name)
        self._push_settings_to_popup(reload_card=True)
        return {"updated": updated, "mismatch": self.check_language_mismatch(fl, bl)}

    def auto_fix_voice_languages(self, deck_name: str = ""):
        res = self._db.auto_fix_deck_voice_languages(deck_name)
        if res.get("pair"):
            fl, bl = res["pair"]
            self._db.set_setting("default_front_lang", fl)
            self._db.set_setting("default_back_lang", bl)
        self._push_settings_to_popup(reload_card=True)
        if self._main_win:
            try:
                self._main_win.evaluate_js("if(window.refreshAll) refreshAll();")
            except Exception:
                pass
        return {"fixed": res.get("fixed", 0), "mismatch": self.check_language_mismatch()}

    def swap_active_decks_sides(self, deck_name: str = ""):
        swapped = self._db.swap_deck_front_back(deck_name)
        if not deck_name:
            fl = self._db.get_setting("default_front_lang", "en")
            bl = self._db.get_setting("default_back_lang", "fa")
            self._db.set_setting("default_front_lang", bl)
            self._db.set_setting("default_back_lang", fl)
        self._push_settings_to_popup(reload_card=True)
        return {"swapped": swapped, "mismatch": self.check_language_mismatch()}

    # -----------------------------------------------------------------------
    # Decks, Cards, Dynamic Multi-Field Audio & Translation
    # -----------------------------------------------------------------------
    def list_decks(self):
        self._sync_if_needed()
        return self._db.list_decks()

    def set_deck_enabled(self, name: str, enabled: bool):
        self._db.set_deck_enabled(name, bool(enabled))
        return True

    def move_deck(self, name: str, direction: int):
        self._db.move_deck(name, int(direction))
        return True

    def delete_deck(self, name: str):
        self._db.delete_deck(name)
        return True

    def create_deck_from_text(self, deck_name: str, content: str, front_lang: str, back_lang: str):
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        return self._db.create_deck_file_from_text(deck_name, content, fl, bl)

    def add_card(
        self,
        front: str,
        back: str,
        extra: str,
        front_lang: str,
        back_lang: str,
        synonyms: str = "",
        example: str = "",
        tag: str = "Manual",
    ):
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        ok = self._db.add_card(front, back, extra, fl, bl, tag, synonyms, example)
        if ok and is_text_lang_compatible(front, fl):
            persona = self._db.get_setting("voice_persona", "female")
            threading.Thread(target=_call_tts, args=(front, fl, persona, False), daemon=True).start()
        return ok

    def list_cards(self, query: str = "", deck_filter: str = "", box_filter: int = 0, status_filter: str = "all"):
        return self._db.list_cards(query, deck_filter, int(box_filter or 0), status_filter or "all")

    def delete_card(self, card_id: int):
        self._db.delete_card(card_id)
        return True

    def speak(self, text: str, lang: str = "en", force: bool = False, is_sentence: bool = False):
        canon_lang = normalize_lang_code(lang, self._db.get_setting("default_front_lang", "en"))
        if not force and not is_text_lang_compatible(text, canon_lang):
            return {
                "ok": False,
                "mismatch": True,
                "lang": canon_lang,
                "detected_script": detect_script_family(text),
            }
        persona = self._db.get_setting("voice_persona", "female")
        return _call_tts(text, canon_lang, persona, is_sentence=bool(is_sentence))

    def translate_multi(self, text: str, sl: str, tl: str, extra_l: str = ""):
        sl_c = normalize_lang_code(sl, "en")
        tl_c = normalize_lang_code(tl, "fa")
        primary = translate_text(text, sl_c, tl_c)
        secondary = ""
        third_enabled = self._db.get_setting("third_lang_enabled", "0") == "1"
        if primary and third_enabled and extra_l:
            ex_c = normalize_lang_code(extra_l, "")
            if ex_c and ex_c not in (sl_c, tl_c):
                secondary = translate_text(text, sl_c, ex_c) or ""
        return {"primary": primary, "secondary": secondary}

    def import_text_content(self, filename: str, content: str, front_lang: str = "en", back_lang: str = "fa"):
        tag = Path(filename or "Imported").stem
        fl = normalize_lang_code(front_lang, "en")
        bl = normalize_lang_code(back_lang, "fa")
        return self._db.import_text_lines((content or "").splitlines(), tag, fl, bl)

    def pick_watch_folder(self):
        selected = ""
        if self._main_win:
            try:
                dlg = webview.FileDialog.FOLDER if hasattr(webview, "FileDialog") else webview.FOLDER_DIALOG
                res = self._main_win.create_file_dialog(dlg)
                if res:
                    selected = res[0]
            except Exception:
                selected = ""
        if not selected:
            selected = pick_folder_powershell()
        if not selected:
            return ""
        self._db.set_setting("watch_folder", selected)
        self._sync_if_needed(force=True)
        return selected

    def open_url(self, url: str):
        webbrowser.open(url)
        return True

    # -----------------------------------------------------------------------
    # Popup Lifecycle, Queue Navigation & Review Submission
    # -----------------------------------------------------------------------
    def _build_popup_payload(self, card: dict, advance_bidir: bool = True) -> dict:
        card_order = self._db.get_setting("card_order", "bidirectional")
        if card_order == "front_first":
            show_back = False
        elif card_order == "back_first":
            show_back = True
        else:
            if int(card.get("reps", 0)) > 0:
                show_back = bool(card.get("reverse", 0))
            else:
                if advance_bidir:
                    self._bidir_toggle = not self._bidir_toggle
                show_back = self._bidir_toggle

        c_fl = normalize_lang_code(card.get("front_lang", "en"), "en")
        c_bl = normalize_lang_code(card.get("back_lang", "fa"), "fa")
        voice_mismatch = (not is_text_lang_compatible(card.get("front", ""), c_fl)) or (
            not is_text_lang_compatible(card.get("back", ""), c_bl)
        )

        return {
            "card": card,
            "show_back_first": show_back,
            "card_order": card_order,
            "voice_mismatch": voice_mismatch,
            "ui_lang": self._db.get_setting("ui_lang", "en"),
            "theme": self._db.get_setting("theme", "light"),
            "read_sec": self._db.get_setting("read_sec", "3"),
            "auto_hide": self._db.get_setting("auto_hide", "1") == "1",
            "third_lang_enabled": self._db.get_setting("third_lang_enabled", "0") == "1",
            "extra_lang": self._db.get_setting("default_extra_lang", "de"),
            "memory_mode": self._db.get_setting("memory_mode", "fsrs6"),
            "expanded": self._popup_expanded,
            "can_prev": self._history_pos > 0,
        }

    def _record_history(self, card_id: int):
        cid = int(card_id)
        if cid not in self._recent_ids[-3:]:
            self._recent_ids.append(cid)
            if len(self._recent_ids) > 12:
                self._recent_ids.pop(0)
        if 0 <= self._history_pos < len(self._history) and self._history[self._history_pos] == cid:
            self._persist_session()
            return
        self._history = self._history[: self._history_pos + 1]
        self._history.append(cid)
        if len(self._history) > 50:
            self._history.pop(0)
        self._history_pos = len(self._history) - 1
        self._persist_session()

    def _place_popup_window(self, hwnd: int):
        if not hwnd:
            return
        # Always start a newly popped card in compact default size
        if self._popup_expanded:
            self._popup_expanded = False
        resize_and_clamp_hwnd(hwnd, POPUP_W, POPUP_H, corner_radius_logical=POPUP_CORNER_RADIUS, anchor_center=False)
        if self._custom_popup_pos and is_pos_on_desktop(self._custom_popup_pos[0], self._custom_popup_pos[1]):
            move_hwnd_clamped(hwnd, self._custom_popup_pos[0], self._custom_popup_pos[1], show=True)
        else:
            position_hwnd_safely(hwnd, margin_logical=18)

    def show_card_now(self):
        self._sync_if_needed()
        if self._popup_open:
            self._push_settings_to_popup(reload_card=True)
            self._popup_win.show()
            hwnd = self._ensure_popup_hwnd()
            if hwnd:
                style_popup_window_win32(hwnd, corner_radius_logical=POPUP_CORNER_RADIUS)
            return True

        card = self._db.pick_next_card(
            exclude_ids=self._seen_in_cycle,
            recent_ids=self._recent_ids,
            respect_new_limit=True,
        )
        if not card:
            # Explicit user click: allow continuing into new cards even if daily auto-cap reached
            card = self._db.pick_next_card(
                exclude_ids=self._seen_in_cycle,
                recent_ids=self._recent_ids,
                respect_new_limit=False,
            )
        if not card:
            return False

        self._seen_in_cycle.add(card["id"])
        self._record_history(card["id"])
        self._display_popup(card)
        return True

    def prev_card(self):
        if self._history_pos <= 0:
            return None
        self._history_pos -= 1
        card = self._db.get_card_by_id(self._history[self._history_pos])
        if card:
            self._current_card_id = card["id"]
            self._card_shown_ts = time.time()
            self._persist_session()
            return self._build_popup_payload(card, advance_bidir=False)
        return None

    def next_card(self, current_id: int):
        if self._history_pos < len(self._history) - 1:
            self._history_pos += 1
            card = self._db.get_card_by_id(self._history[self._history_pos])
            if card:
                self._current_card_id = card["id"]
                self._card_shown_ts = time.time()
                self._persist_session()
                return self._build_popup_payload(card, advance_bidir=False)

        self._seen_in_cycle.add(int(current_id))
        card = self._db.pick_next_card(
            exclude_ids=self._seen_in_cycle,
            recent_ids=self._recent_ids,
            respect_new_limit=False,
        )
        if not card:
            self._seen_in_cycle = {int(current_id)}
            card = self._db.pick_next_card(
                exclude_ids=[int(current_id)],
                recent_ids=self._recent_ids,
                respect_new_limit=False,
            )
        if not card:
            return None
        self._seen_in_cycle.add(card["id"])
        self._record_history(card["id"])
        self._current_card_id = card["id"]
        self._card_shown_ts = time.time()
        return self._build_popup_payload(card)

    def _display_popup(self, card: dict):
        self._popup_open = True
        self._popup_expanded = False
        self._current_card_id = card["id"]
        self._card_shown_ts = time.time()
        payload = self._build_popup_payload(card)

        try:
            self._popup_win.evaluate_js(f"if(window.loadCard) window.loadCard({json.dumps(payload, ensure_ascii=False)});")
        except Exception:
            pass

        if self._custom_popup_pos and is_pos_on_desktop(self._custom_popup_pos[0], self._custom_popup_pos[1]):
            px, py = self._custom_popup_pos
        else:
            px, py = get_popup_position(POPUP_W, POPUP_H)
        try:
            self._popup_win.move(px, py)
        except Exception:
            pass

        self._popup_win.show()
        self._place_popup_window(self._ensure_popup_hwnd())

    def submit_review(self, card_id: int, rating: int, duration_ms: int = 0):
        dur = int(duration_ms or 0)
        if dur <= 0 and self._card_shown_ts > 0:
            dur = int(max(0.0, (time.time() - self._card_shown_ts) * 1000.0))

        rev_res = self._db.review_card(int(card_id), int(rating), duration_ms=dur)
        self._seen_in_cycle.discard(int(card_id))

        iv = max(1, int(self._db.get_setting("interval_min", "8")))
        self._db.set_setting("next_popup_ts", str(time.time() + iv * 60))
        self._db.set_setting("scheduler_remaining_sec", "0")
        self._persist_session()

        auto_hide = self._db.get_setting("auto_hide", "1") == "1"
        if self._main_win:
            try:
                self._main_win.evaluate_js("if(window.refreshAll) refreshAll();")
            except Exception:
                pass

        if not auto_hide:
            nxt = self._db.pick_next_card(
                exclude_ids=self._seen_in_cycle,
                recent_ids=self._recent_ids,
                respect_new_limit=False,
            )
            if nxt:
                self._seen_in_cycle.add(nxt["id"])
                self._record_history(nxt["id"])
                self._current_card_id = nxt["id"]
                self._card_shown_ts = time.time()
            return {
                "auto_hide": False,
                "review": rev_res,
                "next_payload": self._build_popup_payload(nxt) if nxt else None,
            }
        return {"auto_hide": True, "review": rev_res}

    def finish_popup(self):
        self._popup_open = False
        self._popup_expanded = False
        self._current_card_id = None
        if self._popup_win:
            try:
                self._popup_win.hide()
                self._popup_win.move(-32000, -32000)
            except Exception:
                pass
        if self._main_win:
            try:
                self._main_win.evaluate_js("if(window.refreshAll) refreshAll();")
            except Exception:
                pass
        return True

    def hide_dashboard(self):
        if self._main_win:
            self._main_win.hide()
        return True

    def open_dashboard(self):
        if self._main_win:
            try:
                self._main_win.restore()
            except Exception:
                pass
            self._main_win.show()
            try:
                self._main_win.evaluate_js("if(window.refreshAll) refreshAll();")
            except Exception:
                pass
        return True

    def quit_app(self):
        """Clean exit: persists exact queue & remaining timer WITHOUT resetting cards or Windows autostart."""
        self._stop_event.set()
        self._wake_event.set()
        self._popup_open = False

        try:
            now = time.time()
            next_ts = float(self._db.get_setting("next_popup_ts", "0") or 0.0)
            if next_ts > now:
                self._db.set_setting("scheduler_remaining_sec", str(int(next_ts - now)))
            self._persist_session()
        except Exception:
            pass

        if self._ipc_sock:
            try:
                self._ipc_sock.close()
            except Exception:
                pass
        self._db.close()
        for win in (self._popup_win, self._main_win):
            if win:
                try:
                    win.destroy()
                except Exception:
                    pass
        threading.Timer(0.25, lambda: os._exit(0)).start()
        return True

    # -----------------------------------------------------------------------
    # Background IPC & Resilient Scheduler Loop
    # -----------------------------------------------------------------------
    def _ipc_listener(self):
        try:
            srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            srv.bind((IPC_HOST, IPC_PORT))
            srv.listen(4)
            srv.settimeout(1.0)
            self._ipc_sock = srv
        except OSError:
            return

        while not self._stop_event.is_set():
            try:
                conn, _ = srv.accept()
                with conn:
                    data = conn.recv(32)
                    if data and b"SHOW" in data:
                        self.open_dashboard()
            except socket.timeout:
                continue
            except OSError:
                break

    def _scheduler_loop(self):
        if self._stop_event.wait(4):
            return
        while not self._stop_event.is_set():
            try:
                self._sync_if_needed()
                paused = self._db.get_setting("scheduler_paused", "0") == "1"
                if not paused and not self._popup_open:
                    now = time.time()
                    next_ts = float(self._db.get_setting("next_popup_ts", "0") or 0.0)
                    idle_limit = float(self._db.get_setting("idle_limit_sec", "180") or 180.0)
                    if now >= next_ts and get_idle_seconds() < idle_limit:
                        card = self._db.pick_next_card(
                            exclude_ids=self._seen_in_cycle,
                            recent_ids=self._recent_ids,
                            respect_new_limit=True,
                        )
                        if not card and self._seen_in_cycle:
                            self._seen_in_cycle.clear()
                            card = self._db.pick_next_card(
                                recent_ids=self._recent_ids,
                                respect_new_limit=True,
                            )
                        if card:
                            self._seen_in_cycle.add(card["id"])
                            self._record_history(card["id"])
                            self._display_popup(card)
            except Exception:
                pass
            self._wake_event.clear()
            self._wake_event.wait(15)


def main():
    enable_dpi_awareness()
    set_app_user_model_id()

    silent = "--silent" in sys.argv
    if try_wake_existing_instance(silent):
        sys.exit(0)

    _mutex = ctypes.windll.kernel32.CreateMutexW(None, False, APP_MUTEX)
    if ctypes.windll.kernel32.GetLastError() == 183:
        sys.exit(0)

    db = VocabDB(DB_PATH)
    # Respect persisted file signatures so restarts never force unnecessary re-imports
    db.sync_watch_folder(force=False)
    api = FlipPopAPI(db)

    initial_theme = db.get_setting("theme", "light")
    bg_hex = THEME_BG_HEX.get(initial_theme, THEME_BG_HEX["light"])

    font_css = build_yekan_bakh_font_css()
    logo_url = build_logo_data_url()
    logo_html = f'<img src="{logo_url}" alt="FlipPop" />' if logo_url else "✦"
    ico_path = ensure_clean_ico()
    langs_json = json.dumps(LANGUAGES, ensure_ascii=False)
    i18n_json = json.dumps(I18N, ensure_ascii=False)

    dash_html = (
        DASHBOARD_HTML
        .replace("__FONT_FACE__", font_css)
        .replace("__LOGO_HTML__", logo_html)
        .replace("__LANGUAGES_JSON__", langs_json)
        .replace("__I18N_JSON__", i18n_json)
        .replace("__GITHUB_URL__", APP_GITHUB)
        .replace("__PRO_URL__", APP_PRO_URL)
        .replace("__APP_VERSION__", APP_VERSION)
    )
    pop_html = (
        POPUP_HTML
        .replace("__FONT_FACE__", font_css)
        .replace("__I18N_JSON__", i18n_json)
    )

    main_title = f"{APP_NAME} — by {APP_AUTHOR}"
    dash_w, dash_h, dash_x, dash_y = get_optimal_dashboard_geometry(preferred_w=660, preferred_h=750)

    main_win = webview.create_window(
        main_title,
        html=dash_html,
        js_api=api,
        width=dash_w,
        height=dash_h,
        x=dash_x,
        y=dash_y,
        min_size=(min(560, dash_w), min(640, dash_h)),
        background_color=bg_hex,
        resizable=True,
        hidden=silent,
    )

    popup_win = webview.create_window(
        POPUP_TITLE,
        html=pop_html,
        js_api=api,
        width=POPUP_W,
        height=POPUP_H,
        x=-32000,
        y=-32000,
        frameless=True,
        on_top=True,
        transparent=False,
        background_color=bg_hex,
        resizable=False,
        easy_drag=False,
        hidden=True,
    )

    api._main_win = main_win
    api._popup_win = popup_win

    def on_main_closing():
        if not api._stop_event.is_set():
            main_win.hide()
            return False
        return True

    main_win.events.closing += on_main_closing

    def on_started():
        threading.Thread(target=apply_window_icon, args=(main_title, ico_path), daemon=True).start()
        threading.Thread(target=api._ipc_listener, daemon=True).start()
        threading.Thread(target=api._scheduler_loop, daemon=True).start()

    webview.start(on_started, gui="edgechromium")


if __name__ == "__main__":
    main()