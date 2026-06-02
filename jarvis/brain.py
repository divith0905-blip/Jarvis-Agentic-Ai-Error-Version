"""
Brain — Google Gemini AI (google-genai SDK v2+)
Get a FREE key: https://aistudio.google.com/app/apikey
"""

from google import genai
from google.genai import types
from rich.console import Console
import config

console = Console()

_client  = None
_history: list[dict] = []


def _get_client():
    global _client
    if _client is not None:
        return _client
    key = config.GEMINI_API_KEY.strip()
    if not key or key == "your_gemini_api_key_here":
        return None
    try:
        _client = genai.Client(api_key=key)
        return _client
    except Exception as e:
        console.print(f"[bold red]Gemini init error:[/bold red] {e}")
        return None


def _call(prompt: str, system: str, temperature: float = 0.7, max_tokens: int = 400) -> str:
    """Low-level call — single turn, no history."""
    client = _get_client()
    if client is None:
        return _offline_msg()
    
    # Try multiple model names (with models/ prefix)
    models_to_try = [
        "models/gemini-2.5-flash",
        "models/gemini-2.0-flash",
        "models/gemini-flash-latest",
        "models/gemini-pro-latest",
    ]
    
    for model in models_to_try:
        try:
            response = client.models.generate_content(
                model=model,
                contents=[types.Content(role="user", parts=[types.Part(text=prompt)])],
                config=types.GenerateContentConfig(
                    system_instruction=system,
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                ),
            )
            return response.text.strip()
        except Exception as e:
            err = str(e)
            if "NOT_FOUND" in err or "not found" in err.lower():
                continue
            return _handle_error(e)
    
    return "All Gemini models are unavailable. Please check your API key."


def think(user_input: str) -> str:
    """Multi-turn chat — uses conversation history."""
    global _history

    client = _get_client()
    if client is None:
        return _offline_msg()

    _history.append({"role": "user", "parts": [user_input]})
    if len(_history) > config.MAX_HISTORY * 2:
        _history = _history[-(config.MAX_HISTORY * 2):]

    contents = [
        types.Content(role=m["role"], parts=[types.Part(text=m["parts"][0])])
        for m in _history
    ]

    # Try multiple models (with models/ prefix)
    models_to_try = [
        "models/gemini-2.5-flash",
        "models/gemini-2.0-flash",
        "models/gemini-flash-latest",
        "models/gemini-pro-latest",
    ]
    
    for model in models_to_try:
        try:
            response = client.models.generate_content(
                model=model,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=config.SYSTEM_PROMPT_CHAT,
                    temperature=0.7,
                    max_output_tokens=400,
                ),
            )
            reply = response.text.strip()
            # Strip markdown for TTS
            for ch in ["*", "#", "`", "_"]:
                reply = reply.replace(ch, "")
            _history.append({"role": "model", "parts": [reply]})
            return reply
        except Exception as e:
            err = str(e)
            if "NOT_FOUND" in err or "not found" in err.lower():
                continue  # try next model
            _history.pop()
            return _handle_error(e)
    
    _history.pop()
    return "All Gemini models are unavailable. Please check your API key."


def write_code(description: str, language: str = "python") -> str:
    """
    Generate code for a given description.
    Returns raw code string (no markdown fences).
    """
    prompt = (
        f"Write {language} code that does the following:\n{description}\n\n"
        "Output ONLY the raw code. No explanations outside the code. "
        "Use inline comments to explain key parts."
    )
    code = _call(prompt, config.SYSTEM_PROMPT_CODE, temperature=0.2, max_tokens=2000)
    # Strip any accidental markdown fences
    code = _strip_fences(code)
    return code


def explain_code(code: str) -> str:
    """Explain what a piece of code does."""
    prompt = f"Explain what this code does in clear, plain English:\n\n{code}"
    return _call(prompt, config.SYSTEM_PROMPT_CODE, temperature=0.3, max_tokens=600)


def fix_code(code: str, error: str = "") -> str:
    """Fix broken code, optionally with an error message."""
    if error:
        prompt = f"Fix this code. The error is: {error}\n\nCode:\n{code}\n\nReturn only the fixed code."
    else:
        prompt = f"Fix any bugs in this code and return only the corrected code:\n\n{code}"
    fixed = _call(prompt, config.SYSTEM_PROMPT_CODE, temperature=0.2, max_tokens=2000)
    return _strip_fences(fixed)


def review_code(code: str) -> str:
    """Review code and suggest improvements."""
    prompt = (
        f"Review this code and give concise, actionable feedback. "
        f"Focus on bugs, security issues, and improvements:\n\n{code}"
    )
    return _call(prompt, config.SYSTEM_PROMPT_CODE, temperature=0.4, max_tokens=600)


def clear_history():
    global _history
    _history = []


# ── Helpers ───────────────────────────────────────────────────────────────────

def _offline_msg() -> str:
    return (
        f"My AI core is offline, {config.USER_NAME}. "
        "Please add a valid GEMINI_API_KEY to the .env file. "
        "Get a free key at: aistudio.google.com/app/apikey"
    )


def _handle_error(e: Exception) -> str:
    err = str(e)
    if "API_KEY_INVALID" in err or "not valid" in err.lower() or "401" in err:
        console.print("[bold red]Gemini: Invalid API key.[/bold red]")
        return f"My API key is invalid, {config.USER_NAME}. Please update GEMINI_API_KEY in the .env file."
    if "NOT_FOUND" in err and "models/" in err:
        console.print("[bold red]Gemini: API not enabled for this key.[/bold red]")
        return (
            f"The Gemini API is not enabled for this key, {config.USER_NAME}. "
            "Go to aistudio.google.com/app/apikey, DELETE your current key, "
            "create a NEW key with a NEW project, then paste it in the yellow banner above."
        )
    if "quota" in err.lower() or "429" in err:
        return "I've hit my API quota. Please wait a moment and try again."
    if "connection" in err.lower() or "timeout" in err.lower():
        return "I can't reach the AI servers. Please check your internet connection."
    console.print(f"[bold red]Gemini error:[/bold red] {err}")
    return f"Unexpected error: {err}"


def _strip_fences(text: str) -> str:
    """Remove ```lang ... ``` markdown fences from code output."""
    lines = text.splitlines()
    if lines and lines[0].startswith("```"):
        lines = lines[1:]
    if lines and lines[-1].strip() == "```":
        lines = lines[:-1]
    return "\n".join(lines)
