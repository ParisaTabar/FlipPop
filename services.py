import asyncio
import base64
import hashlib
import html
import json
import os
import re
import socket
import subprocess
import threading
import time
import urllib.parse
import urllib.request
from collections import OrderedDict

from config import (
    AUDIO_CACHE,
    LANGUAGES,
    MAX_AUDIO_CACHE_MB,
    VOICE_CACHE_VERSION,
    get_voice_profile,
    normalize_lang_code,
)

try:
    import edge_tts
except ImportError:
    edge_tts = None

_ONLINE_CACHE = {"ts": 0.0, "val": True}
_CACHE_LOCK = threading.Lock()

_MEM_AUDIO_LOCK = threading.Lock()
_MEM_AUDIO_CACHE = OrderedDict()  # In-memory LRU for 0ms repeat playback (word + example + 3rd lang)
_MEM_AUDIO_MAX = 64

_TR_CACHE_LOCK = threading.Lock()
_TR_CACHE = OrderedDict()         # Bounded translation cache (never caches None/offline failures)
_TR_CACHE_MAX = 512

_SAPI_LOCK = threading.Lock()
_SAPI_PROC = None


def is_online(ttl: float = 15.0, timeout: float = 1.2) -> bool:
    """Fast cached connectivity check so offline mode switches to SAPI5 instantly."""
    now = time.time()
    if now - _ONLINE_CACHE["ts"] < ttl:
        return _ONLINE_CACHE["val"]
    try:
        with socket.create_connection(("1.1.1.1", 53), timeout=timeout):
            _ONLINE_CACHE["val"] = True
    except OSError:
        _ONLINE_CACHE["val"] = False
    _ONLINE_CACHE["ts"] = now
    return _ONLINE_CACHE["val"]


def _mark_offline_briefly():
    """Avoids repeated network timeouts if internet just dropped."""
    _ONLINE_CACHE["val"] = False
    _ONLINE_CACHE["ts"] = time.time()


def _adjust_rate_percent(rate_str: str, delta: int) -> str:
    try:
        base = int(str(rate_str).replace("%", "").strip())
    except ValueError:
        base = 0
    val = max(-25, min(25, base + int(delta)))
    return f"{val:+d}%"


def clean_for_speech(text: str, is_sentence: bool = False) -> str:
    """
    Cleans text for natural TTS:
    - Words/terms: strips parenthetical grammar/plural/romanization tags like (-en), (m), (apāto).
    - Example sentences: preserves natural parenthetical context, removes only short grammar markers & quotes.
    """
    t = (text or "").strip()
    if not t:
        return ""
    t = t.strip(" \t\r\n\"'“”«»")
    t = re.sub(r"^[≈•\-–—]+\s*", "", t)

    if is_sentence:
        # Remove only short grammar markers like (-en), (pl.), (m), (f), (n)
        t = re.sub(r"\s*\((?:[-–][a-zA-ZäöüßÄÖÜ]{1,5}|[mfn]|pl\.?|sg\.?|-)\)", "", t, flags=re.IGNORECASE)
        t = re.sub(r"\s*\|\s*", ". ", t)
    else:
        t = re.sub(r"\([^)]*\)", "", t)
        t = re.sub(r"\[[^\]]*\]", "", t)
        t = re.sub(r"\s*[|/]\s*", ", ", t)

    t = re.sub(r"\s+", " ", t).strip()
    return t


def prepare_sentence_prosody(text: str, is_sentence: bool = False) -> str:
    """Normalizes punctuation spacing so neural & SAPI voices pause naturally in sentences."""
    t = clean_for_speech(text, is_sentence=is_sentence)
    if not t:
        return ""
    t = re.sub(r"\s*([,;،؛:])\s*", r"\1 ", t)
    t = re.sub(r"\s*([—–])\s*", ", ", t)
    t = re.sub(r"\s*([.!?؟])\s*", r"\1 ", t)
    t = re.sub(r"\s+", " ", t).strip()
    if (is_sentence or len(t.split()) >= 3) and t[-1] not in ".!?؟":
        t += "."
    return t


def _build_sapi_ssml_body(text: str) -> str:
    """Escapes text and inserts subtle natural pauses on clause punctuation for offline SAPI5."""
    escaped = html.escape(text).replace("'", "''")
    escaped = re.sub(r"([,;،؛:])\s+", r"\1<break time=''180ms''/> ", escaped)
    escaped = re.sub(r"([.!?؟])\s+", r"\1<break time=''320ms''/> ", escaped)
    return escaped


def _mem_cache_get(key: str):
    with _MEM_AUDIO_LOCK:
        val = _MEM_AUDIO_CACHE.get(key)
        if val is not None:
            _MEM_AUDIO_CACHE.move_to_end(key)
        return val


def _mem_cache_put(key: str, data_url: str):
    with _MEM_AUDIO_LOCK:
        _MEM_AUDIO_CACHE[key] = data_url
        _MEM_AUDIO_CACHE.move_to_end(key)
        while len(_MEM_AUDIO_CACHE) > _MEM_AUDIO_MAX:
            _MEM_AUDIO_CACHE.popitem(last=False)


def _enforce_audio_cache_limit():
    """LRU eviction & stale .tmp cleanup in background so audio_cache stays lean."""
    with _CACHE_LOCK:
        try:
            now = time.time()
            for tmp in AUDIO_CACHE.glob("*.tmp"):
                try:
                    if now - tmp.stat().st_mtime > 60:
                        tmp.unlink()
                except OSError:
                    pass

            limit_bytes = MAX_AUDIO_CACHE_MB * 1024 * 1024
            files = []
            total = 0
            for p in AUDIO_CACHE.glob("*.mp3"):
                if p.is_file():
                    st = p.stat()
                    total += st.st_size
                    files.append((st.st_atime, st.st_size, p))
            if total <= limit_bytes:
                return
            files.sort(key=lambda x: x[0])
            target = int(limit_bytes * 0.8)
            for _, sz, p in files:
                try:
                    p.unlink()
                    total -= sz
                    if total <= target:
                        break
                except OSError:
                    pass
        except Exception:
            pass


def _stop_active_sapi():
    global _SAPI_PROC
    with _SAPI_LOCK:
        if _SAPI_PROC is not None and _SAPI_PROC.poll() is None:
            try:
                _SAPI_PROC.terminate()
            except Exception:
                pass
        _SAPI_PROC = None


def speak_sapi_fallback(text: str, lang: str, persona: str = "female", is_sentence: bool = False):
    """100% Offline Windows SAPI5 fallback with smooth SSML prosody and no overlapping speech."""
    clean = prepare_sentence_prosody(text, is_sentence=is_sentence)
    if not clean:
        return
    prof = get_voice_profile(lang, persona)
    sapi_lang = prof["sapi"]
    gender = "Female" if prof["gender"] == "female" else "Male"
    sapi_rate = max(-10, min(10, int(prof["sapi_rate"]) - (1 if is_sentence else 0)))

    body = _build_sapi_ssml_body(clean)
    ssml = (
        f"<speak version=''1.0'' xmlns=''http://www.w3.org/2001/10/synthesis'' xml:lang=''{sapi_lang}''>"
        f"<prosody pitch=''{prof['sapi_pitch']}''>{body}</prosody></speak>"
    )
    ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$v = $s.GetInstalledVoices() | Where-Object {{ $_.VoiceInfo.Culture.Name -like '{sapi_lang}*' -and $_.VoiceInfo.Gender -eq '{gender}' }} | Select-Object -First 1; "
        f"if (-not $v) {{ $v = $s.GetInstalledVoices() | Where-Object {{ $_.VoiceInfo.Culture.Name -like '{sapi_lang}*' }} | Select-Object -First 1 }}; "
        "if ($v) { $s.SelectVoice($v.VoiceInfo.Name) }; "
        f"$s.Rate = {sapi_rate}; "
        f"$s.SpeakSsml('{ssml}');"
    )

    def _run():
        global _SAPI_PROC
        _stop_active_sapi()
        try:
            proc = subprocess.Popen(
                ["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps],
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            with _SAPI_LOCK:
                _SAPI_PROC = proc
            proc.wait(timeout=18 if is_sentence else 14)
        except Exception:
            _stop_active_sapi()

    threading.Thread(target=_run, daemon=True).start()


def _synthesize_edge_atomic(clean: str, voice: str, rate: str, pitch: str, mp3_path) -> bool:
    """Synthesizes neural TTS to a temp file and atomically moves into place."""
    if edge_tts is None:
        return False
    tmp_path = mp3_path.with_suffix(f".{threading.get_ident()}.tmp")
    loop = None
    try:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        comm = edge_tts.Communicate(clean, voice, rate=rate, pitch=pitch)
        loop.run_until_complete(asyncio.wait_for(comm.save(str(tmp_path)), timeout=8.0))
        if tmp_path.exists() and tmp_path.stat().st_size > 200:
            os.replace(tmp_path, mp3_path)
            return True
    except (OSError, asyncio.TimeoutError):
        _mark_offline_briefly()
    except Exception:
        pass
    finally:
        if loop is not None:
            try:
                loop.close()
            except Exception:
                pass
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
    return False


def get_audio_data_url(text: str, lang: str = "en", persona: str = "female", is_sentence: bool = False) -> dict:
    clean = prepare_sentence_prosody(text, is_sentence=is_sentence)
    if not clean:
        return {"ok": False}

    prof = get_voice_profile(lang, persona)
    canon_lang = prof["lang"]
    voice = prof["voice"]
    # Gently slow example sentences (-4%) for clear learner articulation & natural cadence
    eff_rate = _adjust_rate_percent(prof["rate"], -4) if is_sentence else prof["rate"]
    eff_pitch = prof["pitch"]
    mode_tag = "sent" if is_sentence else "word"

    key_raw = (
        f"{VOICE_CACHE_VERSION}|{mode_tag}|{canon_lang}|{prof['persona']}|"
        f"{voice}|{eff_rate}|{eff_pitch}|{clean.lower()}"
    )
    key = hashlib.sha1(key_raw.encode("utf-8")).hexdigest()[:18]

    # 1. Instant RAM cache hit
    cached_url = _mem_cache_get(key)
    if cached_url:
        return {"ok": True, "mode": "audio", "data_url": cached_url, "lang": canon_lang}

    mp3_path = AUDIO_CACHE / f"{key}.mp3"

    # 2. Disk cache miss -> online neural synthesis
    if not mp3_path.exists() and edge_tts is not None and is_online():
        ok = _synthesize_edge_atomic(clean, voice, eff_rate, eff_pitch, mp3_path)
        if not ok and is_online():
            fallback_voice = LANGUAGES[canon_lang].get(prof["gender"], LANGUAGES[canon_lang]["female"])
            if fallback_voice != voice:
                ok = _synthesize_edge_atomic(clean, fallback_voice, eff_rate, eff_pitch, mp3_path)
        if ok:
            threading.Thread(target=_enforce_audio_cache_limit, daemon=True).start()

    # 3. Serve from disk cache + promote to RAM cache
    if mp3_path.exists() and mp3_path.stat().st_size > 200:
        try:
            os.utime(mp3_path, None)
        except OSError:
            pass
        b64 = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
        data_url = f"data:audio/mpeg;base64,{b64}"
        _mem_cache_put(key, data_url)
        return {"ok": True, "mode": "audio", "data_url": data_url, "lang": canon_lang}

    # 4. Offline Windows SAPI5 fallback
    speak_sapi_fallback(clean, canon_lang, prof["persona"], is_sentence=is_sentence)
    return {"ok": True, "mode": "sapi", "lang": canon_lang}


def translate_text(text: str, sl: str = "en", tl: str = "fa"):
    clean = clean_for_speech(text, is_sentence=False)
    sl_c = normalize_lang_code(sl, "en")
    tl_c = normalize_lang_code(tl, "fa")
    if not clean or sl_c == tl_c:
        return clean

    cache_key = (clean.lower(), sl_c, tl_c)
    with _TR_CACHE_LOCK:
        hit = _TR_CACHE.get(cache_key)
        if hit is not None:
            _TR_CACHE.move_to_end(cache_key)
            return hit

    if not is_online():
        return None

    try:
        q = urllib.parse.quote(clean)
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={sl_c}&tl={tl_c}&dt=t&q={q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=4.5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            translated = "".join(seg[0] for seg in data[0] if seg and seg[0]).strip()
            if translated:
                with _TR_CACHE_LOCK:
                    _TR_CACHE[cache_key] = translated
                    _TR_CACHE.move_to_end(cache_key)
                    while len(_TR_CACHE) > _TR_CACHE_MAX:
                        _TR_CACHE.popitem(last=False)
                return translated
    except (OSError, TimeoutError):
        _mark_offline_briefly()
    except Exception:
        pass
    return None