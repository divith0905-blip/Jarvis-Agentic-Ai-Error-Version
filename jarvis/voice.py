"""
Voice — microphone input and text-to-speech output.
"""

import pyttsx3
import speech_recognition as sr
from rich.console import Console
import config

console = Console()

# ── TTS engine ────────────────────────────────────────────────────────────────
_engine = pyttsx3.init()
_engine.setProperty("rate",   config.VOICE_RATE)
_engine.setProperty("volume", config.VOICE_VOLUME)

_voices = _engine.getProperty("voices") or []
if _voices:
    # Prefer a male voice (David / Mark on Windows)
    preferred = [v for v in _voices if any(n in v.name.lower() for n in ("david", "mark", "male"))]
    _engine.setProperty("voice", (preferred or _voices)[0].id)

# ── Speech recogniser ─────────────────────────────────────────────────────────
_rec = sr.Recognizer()
_rec.energy_threshold      = config.ENERGY_THRESHOLD
_rec.pause_threshold       = config.PAUSE_THRESHOLD
_rec.dynamic_energy_threshold = True


# ── Public API ────────────────────────────────────────────────────────────────

def speak(text: str) -> None:
    """Print and speak a response."""
    console.print(f"[bold cyan]{config.JARVIS_NAME}:[/bold cyan] {text}")
    _engine.say(text)
    _engine.runAndWait()


def listen(timeout: int = config.LISTEN_TIMEOUT,
           phrase_limit: int = config.PHRASE_LIMIT) -> str | None:
    """
    Record from the microphone and return the recognised text (lowercase),
    or None if nothing was heard / recognition failed.
    """
    with sr.Microphone() as src:
        _rec.adjust_for_ambient_noise(src, duration=0.3)
        try:
            audio = _rec.listen(src, timeout=timeout, phrase_time_limit=phrase_limit)
        except sr.WaitTimeoutError:
            return None

    try:
        text = _rec.recognize_google(audio)
        return text.lower().strip()
    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        console.print(f"[red]Speech recognition error: {e}[/red]")
        return None


def list_voices() -> None:
    """Print all available TTS voices — useful for picking one."""
    for i, v in enumerate(_voices):
        print(f"[{i}] {v.name}  —  {v.id}")
