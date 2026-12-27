import base64
import ctypes
import ctypes.wintypes
import io
import math
import os
import subprocess
import sys
import time
from collections import deque
from functools import lru_cache
from pathlib import Path

try:
    import winreg
except ImportError:
    winreg = None

try:
    from PIL import Image
except ImportError:
    Image = None

APP_NAME = "FlipPop"
APP_VERSION = "1.4.0"
APP_AUTHOR = "Parisa Tabar"
APP_GITHUB = "https://github.com/ParisaTabar/FlipPop"
APP_PRO_URL = "https://github.com/ParisaTabar/FlipPop#flippop-pro"
APP_USER_MODEL_ID = "ParisaTabar.FlipPop.Desktop.1"
APP_MUTEX = "Global\\FlipPop_SingleInstance_Mutex_v1"
IPC_PORT = 47831
MAX_AUDIO_CACHE_MB = 80
VOICE_CACHE_VERSION = "v4"

# Popup sizes (logical px) for default compact view & double-click maximized view
POPUP_COMPACT_SIZE = (424, 338)
POPUP_EXPANDED_SIZE = (660, 490)
POPUP_CORNER_RADIUS = 14  # Matches CSS border-radius to eliminate corner artifacts

THEME_BG_HEX = {
    "light": "#FAF8FF",
    "dark": "#141026",
}

# Official FSRS-6 default 21-parameter vector (w0..w20, trained on Open Spaced Repetition benchmark)
FSRS6_DEFAULT_WEIGHTS = (
    0.212, 1.2931, 2.3065, 8.2956,
    6.4133, 0.8334, 3.0194, 0.001,
    1.8722, 0.1666, 0.796, 1.4835,
    0.0614, 0.2629, 1.6483, 0.6014,
    1.8729, 0.5425, 0.0912, 0.0658,
    0.1542,
)
DEFAULT_DESIRED_RETENTION = 0.85   # Optimal vocabulary retention-workload balance
DEFAULT_MASTERY_DAYS = 180.0       # Stability (days) threshold for Box 6 (Mastered)
LEECH_LAPSE_THRESHOLD = 6          # Auto-flag cards with >= 6 lapses as leeches

# 6-Tier Visual Mastery Boxes (Single Source of Truth: dynamically derived from FSRS-6 Stability S)
MASTERY_BOX_META = (
    {"box": 1, "min_s": 0.0,   "max_s": 3.0,   "target_s": 1.2,   "color": "#ef4444"},
    {"box": 2, "min_s": 3.0,   "max_s": 10.0,  "target_s": 5.5,   "color": "#f59e0b"},
    {"box": 3, "min_s": 10.0,  "max_s": 30.0,  "target_s": 18.0,  "color": "#eab308"},
    {"box": 4, "min_s": 30.0,  "max_s": 90.0,  "target_s": 50.0,  "color": "#10b981"},
    {"box": 5, "min_s": 90.0,  "max_s": 180.0, "target_s": 125.0, "color": "#0ea5e9"},
    {"box": 6, "min_s": 180.0, "max_s": None,  "target_s": 210.0, "color": "#8b5cf6"},
)

# Isolated Classic Leitner profiles (optional mode)
LEITNER_CLASSIC_PROFILES = {
    "extended":    (1, 3, 7, 14, 30, 90),  # Recommended classic spacing
    "traditional": (1, 2, 4, 8, 16, 32),   # Traditional 1-2-4-8-16 + light maintenance
}

APP_DIR = Path(os.environ.get("LOCALAPPDATA", Path.home())) / APP_NAME
AUDIO_CACHE = APP_DIR / "audio_cache"
APP_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_CACHE.mkdir(parents=True, exist_ok=True)
DB_PATH = APP_DIR / "flippop.db"

IGNORED_DIRS = {"build", "dist", "installer", "__pycache__", ".git", "venv", ".venv", "node_modules"}

LANGUAGES = {
    "en": {"name": "English", "native": "English", "rtl": False, "script": "latin", "female": "en-US-AriaNeural", "male": "en-US-GuyNeural", "mature_f": "en-GB-LibbyNeural", "mature_m": "en-GB-RyanNeural", "child": "en-US-AnaNeural", "sapi": "en"},
    "de": {"name": "German", "native": "Deutsch", "rtl": False, "script": "latin", "female": "de-DE-KatjaNeural", "male": "de-DE-ConradNeural", "mature_f": "de-AT-IngridNeural", "mature_m": "de-CH-JanNeural", "child": "de-DE-GiselaNeural", "sapi": "de"},
    "fa": {"name": "Persian", "native": "فارسی", "rtl": True, "script": "arabic", "female": "fa-IR-DilaraNeural", "male": "fa-IR-FaridNeural", "sapi": "fa"},
    "fr": {"name": "French", "native": "Français", "rtl": False, "script": "latin", "female": "fr-FR-DeniseNeural", "male": "fr-FR-HenriNeural", "mature_f": "fr-CA-SylvieNeural", "mature_m": "fr-CH-FabriceNeural", "child": "fr-FR-EloiseNeural", "sapi": "fr"},
    "es": {"name": "Spanish", "native": "Español", "rtl": False, "script": "latin", "female": "es-ES-ElviraNeural", "male": "es-ES-AlvaroNeural", "mature_f": "es-MX-DaliaNeural", "mature_m": "es-AR-TomasNeural", "sapi": "es"},
    "it": {"name": "Italian", "native": "Italiano", "rtl": False, "script": "latin", "female": "it-IT-ElsaNeural", "male": "it-IT-DiegoNeural", "mature_f": "it-IT-IsabellaNeural", "sapi": "it"},
    "tr": {"name": "Turkish", "native": "Türkçe", "rtl": False, "script": "latin", "female": "tr-TR-EmelNeural", "male": "tr-TR-AhmetNeural", "sapi": "tr"},
    "ar": {"name": "Arabic", "native": "العربية", "rtl": True, "script": "arabic", "female": "ar-SA-ZariyahNeural", "male": "ar-SA-HamedNeural", "mature_f": "ar-EG-SalmaNeural", "mature_m": "ar-EG-ShakirNeural", "sapi": "ar"},
    "ru": {"name": "Russian", "native": "Русский", "rtl": False, "script": "cyrillic", "female": "ru-RU-SvetlanaNeural", "male": "ru-RU-DmitryNeural", "sapi": "ru"},
    "zh-CN": {"name": "Chinese", "native": "中文", "rtl": False, "script": "cjk", "female": "zh-CN-XiaoxiaoNeural", "male": "zh-CN-YunxiNeural", "mature_f": "zh-CN-XiaoyiNeural", "mature_m": "zh-CN-YunjianNeural", "child": "zh-CN-XiaoshuangNeural", "sapi": "zh"},
    "ja": {"name": "Japanese", "native": "日本語", "rtl": False, "script": "japanese", "female": "ja-JP-NanamiNeural", "male": "ja-JP-KeitaNeural", "sapi": "ja"},
    "ko": {"name": "Korean", "native": "한국어", "rtl": False, "script": "hangul", "female": "ko-KR-SunHiNeural", "male": "ko-KR-InJoonNeural", "sapi": "ko"},
    "pt": {"name": "Portuguese", "native": "Português", "rtl": False, "script": "latin", "female": "pt-BR-FranciscaNeural", "male": "pt-BR-AntonioNeural", "sapi": "pt"},
    "nl": {"name": "Dutch", "native": "Nederlands", "rtl": False, "script": "latin", "female": "nl-NL-ColetteNeural", "male": "nl-NL-MaartenNeural", "sapi": "nl"},
    "sv": {"name": "Swedish", "native": "Svenska", "rtl": False, "script": "latin", "female": "sv-SE-SofieNeural", "male": "sv-SE-MattiasNeural", "sapi": "sv"},
    "pl": {"name": "Polish", "native": "Polski", "rtl": False, "script": "latin", "female": "pl-PL-ZofiaNeural", "male": "pl-PL-MarekNeural", "sapi": "pl"},
    "hi": {"name": "Hindi", "native": "हिन्दी", "rtl": False, "script": "devanagari", "female": "hi-IN-SwaraNeural", "male": "hi-IN-MadhurNeural", "sapi": "hi"},
    "ur": {"name": "Urdu", "native": "اردو", "rtl": True, "script": "arabic", "female": "ur-PK-UzmaNeural", "male": "ur-PK-AsadNeural", "sapi": "ur"},
    "el": {"name": "Greek", "native": "Ελληνικά", "rtl": False, "script": "greek", "female": "el-GR-AthinaNeural", "male": "el-GR-NestorasNeural", "sapi": "el"},
    "he": {"name": "Hebrew", "native": "עברית", "rtl": True, "script": "hebrew", "female": "he-IL-HilaNeural", "male": "he-IL-AvriNeural", "sapi": "he"},
}

VOICE_PERSONAS = {
    "female":    {"gender": "female", "voice_key": "female",   "rate": "+0%",  "pitch": "+0Hz", "sapi_rate": 0,  "sapi_pitch": "medium"},
    "male":      {"gender": "male",   "voice_key": "male",     "rate": "+0%",  "pitch": "+0Hz", "sapi_rate": 0,  "sapi_pitch": "medium"},
    "child":     {"gender": "female", "voice_key": "child",    "rate": "+4%",  "pitch": "+4Hz", "sapi_rate": 1,  "sapi_pitch": "high"},
    "old_woman": {"gender": "female", "voice_key": "mature_f", "rate": "-9%",  "pitch": "-2Hz", "sapi_rate": -1, "sapi_pitch": "low"},
    "old_man":   {"gender": "male",   "voice_key": "mature_m", "rate": "-10%", "pitch": "-4Hz", "sapi_rate": -2, "sapi_pitch": "low"},
}

I18N = {
    "en": {"dir": "ltr", "meaning": "Meaning"},
    "de": {"dir": "ltr", "meaning": "Bedeutung"},
    "fa": {"dir": "rtl", "meaning": "معنی"},
}


# ---------------------------------------------------------------------------
# FSRS-6 Pure Math & Visual Mastery Box Helpers (Single Source of Truth)
# ---------------------------------------------------------------------------
def fsrs6_factor(w20: float = FSRS6_DEFAULT_WEIGHTS[20]) -> float:
    decay = max(0.01, float(w20))
    return math.pow(0.9, -1.0 / decay) - 1.0


def fsrs6_retrievability(elapsed_days: float, stability: float, w20: float = FSRS6_DEFAULT_WEIGHTS[20]) -> float:
    """Instantaneous recall probability R(t, S) in [0.0, 1.0] under FSRS-6."""
    s = float(stability or 0.0)
    if s <= 0.0:
        return 0.0
    t = max(0.0, float(elapsed_days))
    decay = max(0.01, float(w20))
    factor = fsrs6_factor(decay)
    return max(0.0, min(1.0, math.pow(1.0 + factor * t / s, -decay)))


def fsrs6_interval_days(desired_retention: float, stability: float, w20: float = FSRS6_DEFAULT_WEIGHTS[20]) -> float:
    """Next review interval I(r, S) in days under FSRS-6."""
    s = max(0.05, float(stability or 0.05))
    r = max(0.70, min(0.98, float(desired_retention)))
    decay = max(0.01, float(w20))
    factor = fsrs6_factor(decay)
    return max(0.0, (s / factor) * (math.pow(r, -1.0 / decay) - 1.0))


def stability_to_mastery_box(
    stability: float,
    reps: int = 1,
    state: str = "review",
    mastery_days: float = DEFAULT_MASTERY_DAYS,
) -> int:
    """Derives visual mastery box (1..6) strictly from FSRS-6 stability without state drift."""
    s = float(stability or 0.0)
    m_days = max(90.0, float(mastery_days or DEFAULT_MASTERY_DAYS))
    if reps <= 0 or state in ("new", "learning") or s < 3.0:
        return 1
    if s < 10.0:
        return 2
    if s < 30.0:
        return 3
    if s < 90.0:
        return 4
    if s < m_days:
        return 5
    return 6


# ---------------------------------------------------------------------------
# Language Normalization, Script Detection & Voice Profiles
# ---------------------------------------------------------------------------
def normalize_lang_code(lang_code: str, fallback: str = "en") -> str:
    if not lang_code:
        return fallback
    if lang_code in LANGUAGES:
        return lang_code
    low = lang_code.strip().lower()
    for k in LANGUAGES:
        if k.lower() == low:
            return k
    return fallback


def detect_script_family(text: str) -> str:
    """Offline script detector to catch language/accent mismatches (e.g. German word tagged as Persian)."""
    if not text:
        return "unknown"
    counts = {
        "latin": 0,
        "arabic": 0,
        "cyrillic": 0,
        "cjk": 0,
        "kana": 0,
        "hangul": 0,
        "devanagari": 0,
        "greek": 0,
        "hebrew": 0,
    }
    for ch in text:
        cp = ord(ch)
        if (0x0041 <= cp <= 0x005A) or (0x0061 <= cp <= 0x007A) or (0x00C0 <= cp <= 0x024F) or (0x1E00 <= cp <= 0x1EFF):
            counts["latin"] += 1
        elif (0x0600 <= cp <= 0x06FF) or (0x0750 <= cp <= 0x077F) or (0xFB50 <= cp <= 0xFDFF) or (0xFE70 <= cp <= 0xFEFF):
            counts["arabic"] += 1
        elif 0x0400 <= cp <= 0x04FF:
            counts["cyrillic"] += 1
        elif 0x3040 <= cp <= 0x30FF:
            counts["kana"] += 1
        elif 0x4E00 <= cp <= 0x9FFF:
            counts["cjk"] += 1
        elif (0xAC00 <= cp <= 0xD7AF) or (0x1100 <= cp <= 0x11FF):
            counts["hangul"] += 1
        elif 0x0900 <= cp <= 0x097F:
            counts["devanagari"] += 1
        elif 0x0370 <= cp <= 0x03FF:
            counts["greek"] += 1
        elif 0x0590 <= cp <= 0x05FF:
            counts["hebrew"] += 1

    total = sum(counts.values())
    if total < 2:
        return "unknown"
    if counts["kana"] > 0 and (counts["kana"] + counts["cjk"]) / total >= 0.5:
        return "japanese"
    best_script, best_cnt = max(counts.items(), key=lambda kv: kv[1])
    if best_cnt / total < 0.6:
        return "unknown"
    return best_script


def is_text_lang_compatible(text: str, lang_code: str) -> bool:
    """Returns False when the actual text script clearly conflicts with declared lang_code."""
    detected = detect_script_family(text)
    if detected == "unknown":
        return True
    canon = normalize_lang_code(lang_code, "en")
    expected = LANGUAGES[canon].get("script", "latin")
    if expected == "japanese" and detected in ("japanese", "cjk"):
        return True
    if expected == "cjk" and detected in ("cjk", "japanese"):
        return True
    return detected == expected


def get_voice_profile(lang_code: str, persona: str = "female") -> dict:
    canon_lang = normalize_lang_code(lang_code, "en")
    lang_info = LANGUAGES[canon_lang]
    p_key = persona if persona in VOICE_PERSONAS else "female"
    p_cfg = VOICE_PERSONAS[p_key]
    voice = lang_info.get(p_cfg["voice_key"]) or lang_info.get(p_cfg["gender"]) or lang_info["female"]
    return {
        "lang": canon_lang,
        "persona": p_key,
        "voice": voice,
        "gender": p_cfg["gender"],
        "rate": p_cfg["rate"],
        "pitch": p_cfg["pitch"],
        "sapi": lang_info["sapi"],
        "sapi_rate": p_cfg["sapi_rate"],
        "sapi_pitch": p_cfg["sapi_pitch"],
    }


# ---------------------------------------------------------------------------
# Paths, DPI Awareness & Multi-Monitor Safe Win32 Geometry
# ---------------------------------------------------------------------------
def resource_path(filename: str) -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / filename
    return Path(__file__).resolve().parent / filename


def set_app_user_model_id():
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_USER_MODEL_ID)
    except Exception:
        pass


def enable_dpi_awareness():
    try:
        ctypes.windll.user32.SetProcessDpiAwarenessContext.argtypes = [ctypes.c_void_p]
        ctypes.windll.user32.SetProcessDpiAwarenessContext.restype = ctypes.wintypes.BOOL
        ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    except Exception:
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


def get_dpi_scale(hwnd: int = 0) -> float:
    try:
        user32 = ctypes.windll.user32
        if hwnd and hasattr(user32, "GetDpiForWindow"):
            user32.GetDpiForWindow.argtypes = [ctypes.wintypes.HWND]
            user32.GetDpiForWindow.restype = ctypes.wintypes.UINT
            dpi = user32.GetDpiForWindow(hwnd)
            if dpi:
                return max(1.0, dpi / 96.0)
        dpi = user32.GetDpiForSystem()
        return max(1.0, dpi / 96.0)
    except Exception:
        return 1.0


class MONITORINFO(ctypes.Structure):
    _fields_ = [
        ("cbSize", ctypes.wintypes.DWORD),
        ("rcMonitor", ctypes.wintypes.RECT),
        ("rcWork", ctypes.wintypes.RECT),
        ("dwFlags", ctypes.wintypes.DWORD),
    ]


def get_work_area_physical():
    user32 = ctypes.windll.user32
    user32.SystemParametersInfoW.argtypes = [
        ctypes.wintypes.UINT,
        ctypes.wintypes.UINT,
        ctypes.c_void_p,
        ctypes.wintypes.UINT,
    ]
    user32.SystemParametersInfoW.restype = ctypes.wintypes.BOOL
    rect = ctypes.wintypes.RECT()
    user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(rect), 0)
    return int(rect.left), int(rect.top), int(rect.right), int(rect.bottom)


def get_monitor_work_area_for_hwnd(hwnd: int):
    """Returns work area (left, top, right, bottom) in physical px for the monitor hosting hwnd."""
    if not hwnd:
        return get_work_area_physical()
    try:
        user32 = ctypes.windll.user32
        user32.MonitorFromWindow.argtypes = [ctypes.wintypes.HWND, ctypes.wintypes.DWORD]
        user32.MonitorFromWindow.restype = ctypes.wintypes.HMONITOR
        user32.GetMonitorInfoW.argtypes = [ctypes.wintypes.HMONITOR, ctypes.POINTER(MONITORINFO)]
        user32.GetMonitorInfoW.restype = ctypes.wintypes.BOOL
        hmon = user32.MonitorFromWindow(hwnd, 2)  # MONITOR_DEFAULTTONEAREST
        if hmon:
            mi = MONITORINFO()
            mi.cbSize = ctypes.sizeof(MONITORINFO)
            if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
                r = mi.rcWork
                return int(r.left), int(r.top), int(r.right), int(r.bottom)
    except Exception:
        pass
    return get_work_area_physical()


def get_virtual_screen_physical():
    """Returns (left, top, right, bottom) across all connected monitors in physical pixels."""
    user32 = ctypes.windll.user32
    user32.GetSystemMetrics.argtypes = [ctypes.c_int]
    user32.GetSystemMetrics.restype = ctypes.c_int
    vx = user32.GetSystemMetrics(76)  # SM_XVIRTUALSCREEN
    vy = user32.GetSystemMetrics(77)  # SM_YVIRTUALSCREEN
    vw = user32.GetSystemMetrics(78)  # SM_CXVIRTUALSCREEN
    vh = user32.GetSystemMetrics(79)  # SM_CYVIRTUALSCREEN
    if vw <= 0 or vh <= 0:
        return get_work_area_physical()
    return int(vx), int(vy), int(vx + vw), int(vy + vh)


def get_work_area_logical():
    left, top, right, bottom = get_work_area_physical()
    scale = get_dpi_scale()
    return (
        int(left / scale),
        int(top / scale),
        int(right / scale),
        int(bottom / scale),
    )


def get_optimal_dashboard_geometry(preferred_w: int = 660, preferred_h: int = 750):
    left, top, right, bottom = get_work_area_logical()
    avail_w = max(540, right - left - 28)
    avail_h = max(620, bottom - top - 28)
    w = min(preferred_w, avail_w)
    h = min(preferred_h, avail_h)
    x = left + max(12, (avail_w - w) // 2)
    y = top + max(12, (avail_h - h) // 2)
    return int(w), int(h), int(x), int(y)


def clamp_window_position(x: int, y: int, win_w: int, win_h: int, margin: int = 16):
    try:
        left, top, right, bottom = get_work_area_logical()
        max_x = max(left + margin, right - win_w - margin)
        max_y = max(top + margin, bottom - win_h - margin)
        cx = min(max(int(x), left + margin), max_x)
        cy = min(max(int(y), top + margin), max_y)
        return cx, cy
    except Exception:
        return max(20, int(x)), max(20, int(y))


def get_popup_position(win_w: int, win_h: int):
    try:
        left, top, right, bottom = get_work_area_physical()
        scale = get_dpi_scale()
        w_phys = int(win_w * scale)
        h_phys = int(win_h * scale)
        margin = int(18 * scale)
        x = max(left + margin, right - w_phys - margin)
        y = max(top + margin, bottom - h_phys - margin)
        return int(x), int(y)
    except Exception:
        return 800, 420


def find_hwnd_by_title(window_title: str, retries: int = 15, delay: float = 0.06) -> int:
    try:
        user32 = ctypes.windll.user32
        user32.FindWindowW.argtypes = [ctypes.wintypes.LPCWSTR, ctypes.wintypes.LPCWSTR]
        user32.FindWindowW.restype = ctypes.wintypes.HWND
        for _ in range(retries):
            hwnd = user32.FindWindowW(None, window_title)
            if hwnd:
                return int(hwnd)
            time.sleep(delay)
    except Exception:
        pass
    return 0


def get_cursor_pos_physical():
    user32 = ctypes.windll.user32
    user32.GetCursorPos.argtypes = [ctypes.POINTER(ctypes.wintypes.POINT)]
    user32.GetCursorPos.restype = ctypes.wintypes.BOOL
    pt = ctypes.wintypes.POINT()
    if user32.GetCursorPos(ctypes.byref(pt)):
        return int(pt.x), int(pt.y)
    return 0, 0


def is_primary_mouse_button_down() -> bool:
    user32 = ctypes.windll.user32
    user32.GetSystemMetrics.argtypes = [ctypes.c_int]
    user32.GetSystemMetrics.restype = ctypes.c_int
    user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
    user32.GetAsyncKeyState.restype = ctypes.c_short
    vk = 0x02 if user32.GetSystemMetrics(23) else 0x01  # SM_SWAPBUTTON
    return bool(user32.GetAsyncKeyState(vk) & 0x8000)


def get_hwnd_rect(hwnd: int):
    if not hwnd:
        return None
    user32 = ctypes.windll.user32
    user32.GetWindowRect.argtypes = [ctypes.wintypes.HWND, ctypes.POINTER(ctypes.wintypes.RECT)]
    user32.GetWindowRect.restype = ctypes.wintypes.BOOL
    rect = ctypes.wintypes.RECT()
    if user32.GetWindowRect(hwnd, ctypes.byref(rect)):
        return int(rect.left), int(rect.top), max(1, int(rect.right - rect.left)), max(1, int(rect.bottom - rect.top))
    return None


def _set_window_pos_typed(hwnd: int, x: int, y: int, w: int, h: int, flags: int) -> bool:
    user32 = ctypes.windll.user32
    user32.SetWindowPos.argtypes = [
        ctypes.wintypes.HWND,
        ctypes.wintypes.HWND,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.wintypes.UINT,
    ]
    user32.SetWindowPos.restype = ctypes.wintypes.BOOL
    HWND_TOPMOST = ctypes.wintypes.HWND(-1)
    return bool(user32.SetWindowPos(hwnd, HWND_TOPMOST, int(x), int(y), int(w), int(h), flags))


def move_hwnd_clamped(hwnd: int, x: int, y: int, show: bool = False):
    """Moves hwnd cleanly inside virtual desktop bounds using 64-bit safe SetWindowPos."""
    if not hwnd:
        return None
    try:
        info = get_hwnd_rect(hwnd)
        if not info:
            return None
        _, _, w, h = info
        vleft, vtop, vright, vbottom = get_virtual_screen_physical()
        nx = min(max(int(x), vleft), max(vleft, vright - w))
        ny = min(max(int(y), vtop), max(vtop, vbottom - h))

        flags = 0x0001 | 0x0010  # SWP_NOSIZE | SWP_NOACTIVATE
        if show:
            flags |= 0x0040  # SWP_SHOWWINDOW
        _set_window_pos_typed(hwnd, nx, ny, 0, 0, flags)
        return nx, ny
    except Exception:
        return None


def resize_and_clamp_hwnd(
    hwnd: int,
    logical_w: int,
    logical_h: int,
    corner_radius_logical: int = POPUP_CORNER_RADIUS,
    anchor_center: bool = True,
):
    """
    Smoothly resizes popup window (e.g. double-click maximize/restore), keeps it strictly inside
    its current monitor's work area, and reapplies rounded corners cleanly without black artifacts.
    """
    if not hwnd:
        return None
    try:
        info = get_hwnd_rect(hwnd)
        if not info:
            return None
        cur_x, cur_y, cur_w, cur_h = info
        scale = get_dpi_scale(hwnd)
        m_left, m_top, m_right, m_bottom = get_monitor_work_area_for_hwnd(hwnd)
        margin = int(14 * scale)

        max_w = max(320, (m_right - m_left) - margin * 2)
        max_h = max(240, (m_bottom - m_top) - margin * 2)
        nw = min(int(logical_w * scale), max_w)
        nh = min(int(logical_h * scale), max_h)

        if anchor_center:
            nx = cur_x + (cur_w - nw) // 2
            ny = cur_y + (cur_h - nh) // 2
        else:
            nx = cur_x + (cur_w - nw)
            ny = cur_y + (cur_h - nh)

        nx = min(max(int(nx), m_left + margin), max(m_left + margin, m_right - nw - margin))
        ny = min(max(int(ny), m_top + margin), max(m_top + margin, m_bottom - nh - margin))

        flags = 0x0010 | 0x0040  # SWP_NOACTIVATE | SWP_SHOWWINDOW
        _set_window_pos_typed(hwnd, nx, ny, nw, nh, flags)
        style_popup_window_win32(hwnd, corner_radius_logical=corner_radius_logical)
        return nx, ny, nw, nh
    except Exception:
        return None


def is_pos_on_desktop(x: int, y: int, w: int = 300, h: int = 200) -> bool:
    vleft, vtop, vright, vbottom = get_virtual_screen_physical()
    return (vleft <= x <= vright - 100) and (vtop <= y <= vbottom - 100)


def style_popup_window_win32(hwnd: int, corner_radius_logical: int = POPUP_CORNER_RADIUS):
    if not hwnd:
        return
    try:
        user32 = ctypes.windll.user32
        dwmapi = ctypes.windll.dwmapi
        gdi32 = ctypes.windll.gdi32

        user32.GetWindowLongW.argtypes = [ctypes.wintypes.HWND, ctypes.c_int]
        user32.GetWindowLongW.restype = ctypes.c_long
        user32.SetWindowLongW.argtypes = [ctypes.wintypes.HWND, ctypes.c_int, ctypes.c_long]
        user32.SetWindowLongW.restype = ctypes.c_long
        user32.GetWindowRect.argtypes = [ctypes.wintypes.HWND, ctypes.POINTER(ctypes.wintypes.RECT)]
        user32.GetWindowRect.restype = ctypes.wintypes.BOOL
        dwmapi.DwmSetWindowAttribute.argtypes = [
            ctypes.wintypes.HWND,
            ctypes.wintypes.DWORD,
            ctypes.c_void_p,
            ctypes.wintypes.DWORD,
        ]
        dwmapi.DwmSetWindowAttribute.restype = ctypes.c_long

        GWL_EXSTYLE = -20
        WS_EX_TOOLWINDOW = 0x00000080
        WS_EX_APPWINDOW = 0x00040000

        ex_style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        ex_style = (ex_style | WS_EX_TOOLWINDOW) & ~WS_EX_APPWINDOW
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, ex_style)

        # Disable DWM open/close transition animation flash
        val_one = ctypes.c_int(1)
        dwmapi.DwmSetWindowAttribute(hwnd, 3, ctypes.byref(val_one), ctypes.sizeof(val_one))

        # Remove dark Win11 default border frame (DWMWA_BORDER_COLOR = 34, DWMWA_COLOR_NONE = 0xFFFFFFFE)
        no_border = ctypes.c_uint(0xFFFFFFFE)
        dwmapi.DwmSetWindowAttribute(hwnd, 34, ctypes.byref(no_border), ctypes.sizeof(no_border))

        # Native Windows 11 rounded corners (DWMWA_WINDOW_CORNER_PREFERENCE = 33, DWMWCP_ROUND = 2)
        val_round = ctypes.c_int(2)
        res = dwmapi.DwmSetWindowAttribute(hwnd, 33, ctypes.byref(val_round), ctypes.sizeof(val_round))

        # Windows 10 fallback: exact rounded HRGN clip matching CSS border-radius
        if res != 0:
            rect = ctypes.wintypes.RECT()
            if user32.GetWindowRect(hwnd, ctypes.byref(rect)):
                w = rect.right - rect.left
                h = rect.bottom - rect.top
                if w > 120 and h > 120:
                    gdi32.CreateRoundRectRgn.argtypes = [
                        ctypes.c_int, ctypes.c_int, ctypes.c_int,
                        ctypes.c_int, ctypes.c_int, ctypes.c_int,
                    ]
                    gdi32.CreateRoundRectRgn.restype = ctypes.wintypes.HRGN
                    user32.SetWindowRgn.argtypes = [
                        ctypes.wintypes.HWND, ctypes.wintypes.HRGN, ctypes.wintypes.BOOL,
                    ]
                    user32.SetWindowRgn.restype = ctypes.c_int
                    r = int(corner_radius_logical * get_dpi_scale(hwnd))
                    rgn = gdi32.CreateRoundRectRgn(0, 0, w + 1, h + 1, r * 2, r * 2)
                    if rgn:
                        user32.SetWindowRgn(hwnd, rgn, True)
    except Exception:
        pass


def position_hwnd_safely(hwnd: int, margin_logical: int = 18) -> bool:
    if not hwnd:
        return False
    try:
        info = get_hwnd_rect(hwnd)
        if not info:
            return False
        _, _, w, h = info
        left, top, right, bottom = get_work_area_physical()
        margin = int(margin_logical * get_dpi_scale(hwnd))
        x = max(left + margin, right - w - margin)
        y = max(top + margin, bottom - h - margin)
        return move_hwnd_clamped(hwnd, x, y, show=True) is not None
    except Exception:
        return False


# ---------------------------------------------------------------------------
# Logo, Icons, Fonts, Idle Detection & Windows Autostart
# ---------------------------------------------------------------------------
def _strip_outer_white_bg(img):
    rgba = img.convert("RGBA")
    rgba.thumbnail((256, 256))
    w, h = rgba.size
    px = rgba.load()

    def is_bg(r, g, b, a):
        return a > 0 and r >= 236 and g >= 236 and b >= 236

    corners = [px[0, 0], px[w - 1, 0], px[0, h - 1], px[w - 1, h - 1]]
    if sum(1 for c in corners if is_bg(*c)) < 3:
        return rgba

    visited = bytearray(w * h)
    q = deque()
    for x in range(w):
        q.append((x, 0))
        q.append((x, h - 1))
    for y in range(h):
        q.append((0, y))
        q.append((w - 1, y))

    while q:
        x, y = q.popleft()
        idx = y * w + x
        if visited[idx]:
            continue
        visited[idx] = 1
        r, g, b, a = px[x, y]
        if is_bg(r, g, b, a):
            px[x, y] = (r, g, b, 0)
            if x > 0:
                q.append((x - 1, y))
            if x + 1 < w:
                q.append((x + 1, y))
            if y > 0:
                q.append((x, y - 1))
            if y + 1 < h:
                q.append((x, y + 1))
    return rgba


@lru_cache(maxsize=1)
def build_logo_data_url() -> str:
    p = resource_path("logo.png")
    if not p.exists():
        return ""
    try:
        if Image is not None:
            with Image.open(p) as im:
                clean = _strip_outer_white_bg(im)
                buf = io.BytesIO()
                clean.save(buf, format="PNG")
                b64 = base64.b64encode(buf.getvalue()).decode("ascii")
                return f"data:image/png;base64,{b64}"
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        return f"data:image/png;base64,{b64}"
    except Exception:
        return ""


def ensure_clean_ico() -> Path:
    ico = resource_path("logo.ico")
    png = resource_path("logo.png")
    cached_ico = APP_DIR / "flippop_icon.ico"
    if Image is not None and png.exists():
        try:
            if not cached_ico.exists() or cached_ico.stat().st_mtime < png.stat().st_mtime:
                with Image.open(png) as im:
                    clean = _strip_outer_white_bg(im)
                    clean.save(
                        cached_ico,
                        format="ICO",
                        sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)],
                    )
            return cached_ico
        except Exception:
            pass
    return ico


def apply_window_icon(window_title: str, ico_path: Path):
    if not ico_path or not ico_path.exists():
        return
    try:
        user32 = ctypes.windll.user32
        user32.LoadImageW.argtypes = [
            ctypes.wintypes.HINSTANCE,
            ctypes.wintypes.LPCWSTR,
            ctypes.wintypes.UINT,
            ctypes.c_int,
            ctypes.c_int,
            ctypes.wintypes.UINT,
        ]
        user32.LoadImageW.restype = ctypes.wintypes.HANDLE
        user32.SendMessageW.argtypes = [
            ctypes.wintypes.HWND,
            ctypes.wintypes.UINT,
            ctypes.wintypes.WPARAM,
            ctypes.wintypes.LPARAM,
        ]
        user32.SendMessageW.restype = ctypes.c_ssize_t

        hwnd = find_hwnd_by_title(window_title, retries=25, delay=0.12)
        if not hwnd:
            return

        h_big = user32.LoadImageW(None, str(ico_path), 1, 64, 64, 0x0010)
        h_small = user32.LoadImageW(None, str(ico_path), 1, 32, 32, 0x0010)
        if h_big:
            user32.SendMessageW(hwnd, 0x0080, 1, h_big)
        if h_small:
            user32.SendMessageW(hwnd, 0x0080, 0, h_small)
    except Exception:
        pass


class LASTINPUTINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]


def get_idle_seconds() -> float:
    try:
        user32 = ctypes.windll.user32
        kernel32 = ctypes.windll.kernel32
        user32.GetLastInputInfo.argtypes = [ctypes.POINTER(LASTINPUTINFO)]
        user32.GetLastInputInfo.restype = ctypes.wintypes.BOOL
        kernel32.GetTickCount.restype = ctypes.wintypes.DWORD
        lii = LASTINPUTINFO()
        lii.cbSize = ctypes.sizeof(LASTINPUTINFO)
        if user32.GetLastInputInfo(ctypes.byref(lii)):
            tick = kernel32.GetTickCount()
            return ((tick - lii.dwTime) & 0xFFFFFFFF) / 1000.0
    except Exception:
        pass
    return 0.0


def _font_file_to_src(p: Path) -> str:
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    ext = p.suffix.lower().lstrip(".")
    mime = {"woff2": "font/woff2", "ttf": "font/ttf", "otf": "font/otf"}.get(ext, "font/ttf")
    fmt = {"woff2": "woff2", "ttf": "truetype", "otf": "opentype"}.get(ext, "truetype")
    return f"url('data:{mime};base64,{b64}') format('{fmt}')"


@lru_cache(maxsize=1)
def build_yekan_bakh_font_css() -> str:
    search_dirs = [
        resource_path("."),
        Path(__file__).resolve().parent,
        Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts",
        Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts",
    ]
    candidates = []
    seen = set()
    for d in search_dirs:
        if not d.exists():
            continue
        for ext in ("*.woff2", "*.ttf", "*.otf"):
            for f in d.glob(ext):
                low = f.name.lower().replace(" ", "").replace("-", "").replace("_", "")
                if "yekanbakh" in low and str(f).lower() not in seen:
                    seen.add(str(f).lower())
                    candidates.append(f)

    if not candidates:
        return ""

    def reg_score(p: Path):
        n = p.name.lower()
        s = 0
        if "regular" in n or "medium" in n:
            s -= 6
        if "noen" in n:
            s -= 2
        if any(k in n for k in ("bold", "black", "fat", "heavy", "thin", "hairline", "light")):
            s += 5
        if p.suffix.lower() == ".woff2":
            s -= 2
        return s

    candidates.sort(key=reg_score)
    reg_file = candidates[0]
    fa_range = "U+0600-06FF, U+0750-077F, U+08A0-08FF, U+FB50-FDFF, U+FE70-FEFF, U+200C-200D"
    try:
        reg_src = _font_file_to_src(reg_file)
        return (
            f"@font-face {{ font-family: 'YekanBakhFA'; src: {reg_src}; font-weight: 400; font-style: normal; unicode-range: {fa_range}; }}\n"
            f"@font-face {{ font-family: 'YekanBakhFull'; src: {reg_src}; font-weight: 400; font-style: normal; }}"
        )
    except Exception:
        return ""


def pick_folder_powershell() -> str:
    ps = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$f = New-Object System.Windows.Forms.FolderBrowserDialog; "
        "$f.Description = 'Select FlipPop Auto-Sync Folder'; "
        "if ($f.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) { Write-Output $f.SelectedPath }"
    )
    try:
        out = subprocess.check_output(
            ["powershell", "-NoProfile", "-STA", "-WindowStyle", "Hidden", "-Command", ps],
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            timeout=120,
        )
        return out.decode("utf-8", errors="ignore").strip()
    except Exception:
        return ""


def set_windows_autostart(enable: bool) -> bool:
    if not winreg:
        return False
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_SET_VALUE) as key:
            if enable:
                if getattr(sys, "frozen", False):
                    cmd = f'"{sys.executable}" --silent'
                else:
                    pyw = Path(sys.executable).with_name("pythonw.exe")
                    exe = str(pyw if pyw.exists() else sys.executable)
                    entry = Path(__file__).resolve().with_name("FlipPop.py")
                    cmd = f'"{exe}" "{entry}" --silent'
                winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, cmd)
            else:
                try:
                    winreg.DeleteValue(key, APP_NAME)
                except FileNotFoundError:
                    pass
        return True
    except Exception:
        return False


def is_autostart_enabled() -> bool:
    if not winreg:
        return False
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_READ) as key:
            winreg.QueryValueEx(key, APP_NAME)
            return True
    except Exception:
        return False