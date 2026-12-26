import base64
import ctypes
import ctypes.wintypes
import io
import os
import subprocess
import sys
import time
from collections import deque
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
APP_VERSION = "1.1.0"
APP_AUTHOR = "Parisa Tabar"
APP_GITHUB = "https://github.com/ParisaTabar"
APP_USER_MODEL_ID = "ParisaTabar.FlipPop.Desktop.1"

APP_DIR = Path(os.environ.get("LOCALAPPDATA", Path.home())) / APP_NAME
AUDIO_CACHE = APP_DIR / "audio_cache"
APP_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_CACHE.mkdir(parents=True, exist_ok=True)
DB_PATH = APP_DIR / "flippop.db"

NEURAL_VOICES = {
    "en": "en-US-AriaNeural",
    "de": "de-DE-KatjaNeural",
    "fa": "fa-IR-DilaraNeural",
}

IGNORED_DIRS = {"build", "dist", "installer", "__pycache__", ".git", "venv", ".venv", "node_modules"}


def resource_path(filename: str) -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / filename
    return Path(__file__).resolve().parent / filename


def set_app_user_model_id():
    """Separates FlipPop from python.exe in the Windows taskbar so its own icon appears."""
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_USER_MODEL_ID)
    except Exception:
        pass


def _strip_outer_white_bg(img):
    """Flood-fills near-white background connected to image borders to transparency."""
    rgba = img.convert("RGBA")
    rgba.thumbnail((256, 256))
    w, h = rgba.size
    px = rgba.load()

    def is_bg(r, g, b, a):
        return a > 0 and r >= 236 and g >= 236 and b >= 236

    # Only run if corners look like solid white background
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
    """Returns a valid transparent .ico path for taskbar & titlebar."""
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
    """Applies logo.ico to both the titlebar and Windows taskbar button via Win32 API."""
    if not ico_path or not ico_path.exists():
        return
    try:
        user32 = ctypes.windll.user32
        user32.FindWindowW.argtypes = [ctypes.wintypes.LPCWSTR, ctypes.wintypes.LPCWSTR]
        user32.FindWindowW.restype = ctypes.wintypes.HWND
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

        hwnd = 0
        for _ in range(20):
            hwnd = user32.FindWindowW(None, window_title)
            if hwnd:
                break
            time.sleep(0.15)
        if not hwnd:
            return

        IMAGE_ICON = 1
        LR_LOADFROMFILE = 0x0010
        WM_SETICON = 0x0080
        h_big = user32.LoadImageW(None, str(ico_path), IMAGE_ICON, 64, 64, LR_LOADFROMFILE)
        h_small = user32.LoadImageW(None, str(ico_path), IMAGE_ICON, 32, 32, LR_LOADFROMFILE)
        if h_big:
            user32.SendMessageW(hwnd, WM_SETICON, 1, h_big)
        if h_small:
            user32.SendMessageW(hwnd, WM_SETICON, 0, h_small)
    except Exception:
        pass


class LASTINPUTINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]


def get_idle_seconds() -> float:
    try:
        lii = LASTINPUTINFO()
        lii.cbSize = ctypes.sizeof(LASTINPUTINFO)
        if ctypes.windll.user32.GetLastInputInfo(ctypes.byref(lii)):
            tick = ctypes.windll.kernel32.GetTickCount()
            return ((tick - lii.dwTime) & 0xFFFFFFFF) / 1000.0
    except Exception:
        pass
    return 0.0


def get_popup_position(win_w: int, win_h: int):
    try:
        rect = ctypes.wintypes.RECT()
        ctypes.windll.user32.SystemParametersInfoW(48, 0, ctypes.byref(rect), 0)
        x = max(20, rect.right - win_w - 18)
        y = max(20, rect.bottom - win_h - 14)
        return int(x), int(y)
    except Exception:
        return 900, 480


def _font_file_to_src(p: Path) -> str:
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    ext = p.suffix.lower().lstrip(".")
    mime = {"woff2": "font/woff2", "ttf": "font/ttf", "otf": "font/otf"}.get(ext, "font/ttf")
    fmt = {"woff2": "woff2", "ttf": "truetype", "otf": "opentype"}.get(ext, "truetype")
    return f"url('data:{mime};base64,{b64}') format('{fmt}')"


def build_yekan_bakh_font_css() -> str:
    """
    Loads Yekan Bakh properly so bold weights render crisply:
    - Uses font-weight: 400 for single-file fonts so Chromium synthesizes true bold for <b> / 700+.
    - Uses dedicated Bold file when present.
    """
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

    def bold_score(p: Path):
        n = p.name.lower()
        s = 0
        if "bold" in n and "extra" not in n and "semi" not in n:
            s -= 8
        elif any(k in n for k in ("semibold", "demibold", "extrabold", "heavy", "black")):
            s -= 5
        else:
            s += 8
        if "noen" in n:
            s -= 2
        if p.suffix.lower() == ".woff2":
            s -= 2
        return s

    candidates.sort(key=reg_score)
    reg_file = candidates[0]
    bold_candidates = sorted(candidates, key=bold_score)
    top_bold = bold_candidates[0]
    has_bold = top_bold != reg_file and any(
        k in top_bold.name.lower() for k in ("bold", "heavy", "black")
    )

    fa_range = "U+0600-06FF, U+0750-077F, U+08A0-08FF, U+FB50-FDFF, U+FE70-FEFF, U+200C-200D"
    rules = []
    try:
        reg_src = _font_file_to_src(reg_file)
        if has_bold:
            bold_src = _font_file_to_src(top_bold)
            rules.append(f"@font-face {{ font-family: 'YekanBakhFA'; src: {reg_src}; font-weight: 400; font-style: normal; unicode-range: {fa_range}; }}")
            rules.append(f"@font-face {{ font-family: 'YekanBakhFA'; src: {bold_src}; font-weight: 700; font-style: normal; unicode-range: {fa_range}; }}")
            rules.append(f"@font-face {{ font-family: 'YekanBakhFull'; src: {reg_src}; font-weight: 400; font-style: normal; }}")
            rules.append(f"@font-face {{ font-family: 'YekanBakhFull'; src: {bold_src}; font-weight: 700; font-style: normal; }}")
        else:
            # Declaring weight 400 only lets WebView2 synthesize crisp bold for 700/800/<b>
            rules.append(f"@font-face {{ font-family: 'YekanBakhFA'; src: {reg_src}; font-weight: 400; font-style: normal; unicode-range: {fa_range}; }}")
            rules.append(f"@font-face {{ font-family: 'YekanBakhFull'; src: {reg_src}; font-weight: 400; font-style: normal; }}")
    except Exception:
        return ""
    return "\n".join(rules)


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