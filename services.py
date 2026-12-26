import asyncio
import base64
import hashlib
import json
import re
import subprocess
import threading
import urllib.parse
import urllib.request

from config import AUDIO_CACHE, NEURAL_VOICES

try:
    import edge_tts
except ImportError:
    edge_tts = None


def clean_for_speech(text: str) -> str:
    return re.sub(r"\([^)]*\)", "", text or "").strip()


def speak_sapi_fallback(text: str, lang: str):
    clean = clean_for_speech(text)
    if not clean:
        return
    safe = clean.replace("'", "''")
    ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$v = $s.GetInstalledVoices() | Where-Object {{ $_.VoiceInfo.Culture.Name -like '{lang}*' }} | Select-Object -First 1; "
        "if ($v) { $s.SelectVoice($v.VoiceInfo.Name) }; "
        "$s.Rate = -1; "
        f"$s.Speak('{safe}');"
    )
    threading.Thread(
        target=lambda: subprocess.run(
            ["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps],
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            timeout=15,
        ),
        daemon=True,
    ).start()


def get_audio_data_url(text: str, lang: str = "en") -> dict:
    clean = clean_for_speech(text)
    if not clean:
        return {"ok": False}

    lang = lang if lang in NEURAL_VOICES else "en"
    key = hashlib.sha1(f"{lang}|{clean.lower()}".encode("utf-8")).hexdigest()[:16]
    mp3_path = AUDIO_CACHE / f"{key}.mp3"

    if not mp3_path.exists() and edge_tts is not None:
        voice = NEURAL_VOICES[lang]
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            comm = edge_tts.Communicate(clean, voice)
            loop.run_until_complete(comm.save(str(mp3_path)))
            loop.close()
        except Exception:
            if mp3_path.exists():
                try:
                    mp3_path.unlink()
                except Exception:
                    pass

    if mp3_path.exists() and mp3_path.stat().st_size > 200:
        b64 = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
        return {"ok": True, "mode": "audio", "data_url": f"data:audio/mpeg;base64,{b64}"}

    speak_sapi_fallback(clean, lang)
    return {"ok": True, "mode": "sapi"}


def translate_text(text: str, sl: str = "en", tl: str = "fa"):
    clean = clean_for_speech(text)
    if not clean or sl == tl:
        return clean
    try:
        q = urllib.parse.quote(clean)
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={sl}&tl={tl}&dt=t&q={q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return "".join(seg[0] for seg in data[0] if seg and seg[0])
    except Exception:
        return None