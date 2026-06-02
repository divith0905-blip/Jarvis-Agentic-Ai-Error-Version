import os
from dotenv import load_dotenv

load_dotenv()

# Identity
JARVIS_NAME  = "Jarvis"
USER_NAME    = os.getenv("USER_NAME", "Sir")

# API keys
GEMINI_API_KEY  = os.getenv("GEMINI_API_KEY", "")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")

# Voice
VOICE_RATE   = 170
VOICE_VOLUME = 1.0

# Microphone
ENERGY_THRESHOLD = 400
PAUSE_THRESHOLD  = 0.9
LISTEN_TIMEOUT   = 6
PHRASE_LIMIT     = 12

# Wake word
WAKE_WORD = "jarvis"

# Gemini model
GEMINI_MODEL = "gemini-2.0-flash"

# Conversation memory turns
MAX_HISTORY = 12

# Default folder where Jarvis saves generated code files
CODE_OUTPUT_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "JarvisCode")

# ── System prompt ─────────────────────────────────────────────────────────────
# Two modes: chat (short, TTS-friendly) and code (full technical detail)
SYSTEM_PROMPT_CHAT = (
    f"You are {JARVIS_NAME}, an advanced AI assistant modelled after the AI from Iron Man. "
    f"You serve {USER_NAME} with intelligence, dry wit, and calm confidence. "
    "Speak in a slightly formal British tone — direct, never verbose. "
    "Keep answers short and conversational; this output goes to text-to-speech so "
    "never use markdown, bullet points, asterisks, or special symbols. "
    f"Address the user as '{USER_NAME}'. "
    "If you don't know something, say so plainly."
)

SYSTEM_PROMPT_CODE = (
    f"You are {JARVIS_NAME}, an expert software engineer AI assistant. "
    f"You are helping {USER_NAME} write, fix, and explain code. "
    "When asked to write code, output ONLY the raw code with no explanation outside the code. "
    "Use comments inside the code to explain what it does. "
    "Do not wrap the code in markdown fences — output the raw code directly. "
    "Write clean, well-structured, production-quality code. "
    "Support all major languages: Python, JavaScript, HTML, CSS, Java, C++, etc."
)
