import json
import socket
import sys
import threading
import time
import webbrowser
from pathlib import Path

import webview

from config import (
    APP_AUTHOR,
    APP_NAME,
    DB_PATH,
    apply_window_icon,
    build_logo_data_url,
    build_yekan_bakh_font_css,
    ensure_clean_ico,
    get_idle_seconds,
    get_popup_position,
    pick_folder_powershell,
    set_app_user_model_id,
    set_windows_autostart,
)
from database import VocabDB
from services import get_audio_data_url, translate_text
from ui_templates import DASHBOARD_HTML, POPUP_HTML

IPC_HOST = "127.0.0.1"
IPC_PORT = 47831


def try_wake_existing_instance(silent: bool) -> bool:
    """If FlipPop is already running, ask it to show its dashboard and exit this duplicate launch."""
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
        self._popup_open = False
        self._stop_event = threading.Event()
        self._ipc_sock = None
        self._history = []
        self._history_pos = -1
        self._seen_in_cycle = set()

    def get_stats(self):
        self._db.sync_watch_folder()
        return self._db.stats()

    def get_settings(self):
        return self._db.get_all_settings()

    def _push_settings_to_popup(self):
        if self._popup_open and self._popup_win:
            cfg = {
                "ui_lang": self._db.get_setting("ui_lang", "en"),
                "read_sec": self._db.get_setting("read_sec", "3"),
                "auto_hide": self._db.get_setting("auto_hide", "1") == "1",
                "can_prev": self._history_pos > 0,
            }
            try:
                self._popup_win.evaluate_js(
                    f"if(window.applyLiveSettings) window.applyLiveSettings({json.dumps(cfg)});"
                )
            except Exception:
                pass

    def set_ui_lang(self, lang: str):
        val = lang if lang in ("en", "de", "fa") else "en"
        self._db.set_setting("ui_lang", val)
        self._push_settings_to_popup()
        return True

    def save_settings(self, cfg: dict):
        lang = cfg.get("ui_lang", "en")
        self._db.set_setting("ui_lang", lang if lang in ("en", "de", "fa") else "en")
        self._db.set_setting("interval_min", str(max(1, int(cfg.get("interval_min", 8)))))
        self._db.set_setting("read_sec", str(max(1, int(cfg.get("read_sec", 3)))))
        self._db.set_setting("auto_hide", "1" if str(cfg.get("auto_hide", "1")) == "1" else "0")
        self._db.set_setting("bidirectional", "1" if str(cfg.get("bidirectional")) == "1" else "0")
        if cfg.get("default_front_lang") in ("en", "de", "fa"):
            self._db.set_setting("default_front_lang", cfg["default_front_lang"])
        if cfg.get("default_back_lang") in ("en", "de", "fa"):
            self._db.set_setting("default_back_lang", cfg["default_back_lang"])
        set_windows_autostart(bool(cfg.get("autostart", True)))
        self._push_settings_to_popup()
        return True

    def list_decks(self):
        self._db.sync_watch_folder()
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
        return self._db.create_deck_file_from_text(deck_name, content, front_lang, back_lang)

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
        ok = self._db.add_card(front, back, extra, front_lang, back_lang, tag, synonyms, example)
        if ok:
            threading.Thread(target=get_audio_data_url, args=(front, front_lang), daemon=True).start()
        return ok

    def list_cards(self, query: str = "", deck_filter: str = ""):
        return self._db.list_cards(query, deck_filter)

    def delete_card(self, card_id: int):
        self._db.delete_card(card_id)
        return True

    def speak(self, text: str, lang: str = "en"):
        return get_audio_data_url(text, lang)

    def translate_multi(self, text: str, sl: str, tl: str):
        primary = translate_text(text, sl, tl)
        third = next((c for c in ("de", "en", "fa") if c not in (sl, tl)), None)
        secondary = translate_text(text, sl, third) if (primary and third) else ""
        return {"primary": primary, "secondary": secondary or ""}

    def import_text_content(self, filename: str, content: str, front_lang: str = "en", back_lang: str = "fa"):
        tag = Path(filename or "Imported").stem
        return self._db.import_text_lines((content or "").splitlines(), tag, front_lang, back_lang)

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
        self._db.sync_watch_folder(force=True)
        return selected

    def open_url(self, url: str):
        webbrowser.open(url)
        return True

    def _build_popup_payload(self, card: dict) -> dict:
        return {
            "card": card,
            "ui_lang": self._db.get_setting("ui_lang", "en"),
            "read_sec": self._db.get_setting("read_sec", "3"),
            "auto_hide": self._db.get_setting("auto_hide", "1") == "1",
            "can_prev": self._history_pos > 0,
        }

    def _record_history(self, card_id: int):
        if 0 <= self._history_pos < len(self._history) and self._history[self._history_pos] == card_id:
            return
        self._history = self._history[: self._history_pos + 1]
        self._history.append(card_id)
        if len(self._history) > 50:
            self._history.pop(0)
        self._history_pos = len(self._history) - 1

    def show_card_now(self):
        self._db.sync_watch_folder()
        if self._popup_open:
            self._push_settings_to_popup()
            return True
        card = self._db.pick_next_card()
        if not card:
            return False
        self._seen_in_cycle = {card["id"]}
        self._record_history(card["id"])
        self._display_popup(card)
        return True

    def prev_card(self):
        if self._history_pos <= 0:
            return None
        self._history_pos -= 1
        card = self._db.get_card_by_id(self._history[self._history_pos])
        return self._build_popup_payload(card) if card else None

    def next_card(self, current_id: int):
        if self._history_pos < len(self._history) - 1:
            self._history_pos += 1
            card = self._db.get_card_by_id(self._history[self._history_pos])
            if card:
                return self._build_popup_payload(card)

        self._seen_in_cycle.add(int(current_id))
        card = self._db.pick_next_card(exclude_ids=self._seen_in_cycle)
        if not card:
            self._seen_in_cycle = {int(current_id)}
            card = self._db.pick_next_card(exclude_ids=[int(current_id)])
        if not card:
            return None
        self._seen_in_cycle.add(card["id"])
        self._record_history(card["id"])
        return self._build_popup_payload(card)

    def _display_popup(self, card: dict):
        self._popup_open = True
        payload = self._build_popup_payload(card)
        self._popup_win.show()
        self._popup_win.evaluate_js(f"window.loadCard({json.dumps(payload, ensure_ascii=False)})")

    def submit_review(self, card_id: int, rating: int):
        self._db.review_card(card_id, int(rating))
        iv = max(1, int(self._db.get_setting("interval_min", "8")))
        self._db.set_setting("next_popup_ts", str(time.time() + iv * 60))
        auto_hide = self._db.get_setting("auto_hide", "1") == "1"
        if self._main_win:
            try:
                self._main_win.evaluate_js("if(window.refreshAll) refreshAll();")
            except Exception:
                pass
        if not auto_hide:
            nxt = self._db.pick_next_card()
            if nxt:
                self._seen_in_cycle.add(nxt["id"])
                self._record_history(nxt["id"])
            return {"auto_hide": False, "next_payload": self._build_popup_payload(nxt) if nxt else None}
        return {"auto_hide": True}

    def finish_popup(self):
        self._popup_open = False
        if self._popup_win:
            self._popup_win.hide()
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
        self._stop_event.set()
        if self._ipc_sock:
            try:
                self._ipc_sock.close()
            except Exception:
                pass
        if self._popup_win:
            self._popup_win.destroy()
        if self._main_win:
            self._main_win.destroy()

    def _ipc_listener(self):
        try:
            srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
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
                self._db.sync_watch_folder()
                now = time.time()
                next_ts = float(self._db.get_setting("next_popup_ts", "0"))
                idle_limit = float(self._db.get_setting("idle_limit_sec", "180"))
                if not self._popup_open and now >= next_ts and get_idle_seconds() < idle_limit:
                    card = self._db.pick_next_card()
                    if card:
                        self._seen_in_cycle = {card["id"]}
                        self._record_history(card["id"])
                        self._display_popup(card)
            except Exception:
                pass
            self._stop_event.wait(20)


def main():
    set_app_user_model_id()
    silent = "--silent" in sys.argv
    if try_wake_existing_instance(silent):
        sys.exit(0)

    db = VocabDB(DB_PATH)
    db.sync_watch_folder(force=True)
    api = FlipPopAPI(db)

    font_css = build_yekan_bakh_font_css()
    logo_url = build_logo_data_url()
    logo_html = f'<img src="{logo_url}" alt="FlipPop" />' if logo_url else "✦"
    ico_path = ensure_clean_ico()

    dash_html = DASHBOARD_HTML.replace("__FONT_FACE__", font_css).replace("__LOGO_HTML__", logo_html)
    pop_html = POPUP_HTML.replace("__FONT_FACE__", font_css)

    px, py = get_popup_position(455, 355)
    main_title = f"{APP_NAME} — by {APP_AUTHOR}"

    main_win = webview.create_window(
        main_title,
        html=dash_html,
        js_api=api,
        width=570,
        height=760,
        min_size=(490, 640),
        resizable=True,
        hidden=silent,
    )
    popup_win = webview.create_window(
        "FlipPop Card",
        html=pop_html,
        js_api=api,
        width=455,
        height=355,
        x=px,
        y=py,
        frameless=True,
        on_top=True,
        transparent=True,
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