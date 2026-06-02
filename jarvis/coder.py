"""
Coder — handles all code generation, file writing, and code operations.
Jarvis can create files, write code, explain code, fix bugs, and review code.
"""

import os
import re
import datetime
import config
import brain
from rich.console import Console

console = Console()

# Map common language names to file extensions
LANG_EXT = {
    "python":     ".py",
    "py":         ".py",
    "javascript": ".js",
    "js":         ".js",
    "typescript": ".ts",
    "ts":         ".ts",
    "html":       ".html",
    "css":        ".css",
    "java":       ".java",
    "c":          ".c",
    "c++":        ".cpp",
    "cpp":        ".cpp",
    "csharp":     ".cs",
    "c#":         ".cs",
    "go":         ".go",
    "rust":       ".rs",
    "php":        ".php",
    "ruby":       ".rb",
    "swift":      ".swift",
    "kotlin":     ".kt",
    "bash":       ".sh",
    "shell":      ".sh",
    "sql":        ".sql",
    "json":       ".json",
    "yaml":       ".yaml",
    "xml":        ".xml",
    "markdown":   ".md",
    "text":       ".txt",
}


def _ensure_output_dir() -> str:
    """Create the output directory if it doesn't exist."""
    d = config.CODE_OUTPUT_DIR
    os.makedirs(d, exist_ok=True)
    return d


def _detect_language(description: str) -> str:
    """Guess the language from the description."""
    desc = description.lower()
    for lang in LANG_EXT:
        if lang in desc:
            return lang
    # Common keywords
    if any(w in desc for w in ["webpage", "website", "web page"]):
        return "html"
    if any(w in desc for w in ["script", "automate", "automation"]):
        return "python"
    if any(w in desc for w in ["style", "styling", "design"]):
        return "css"
    return "python"  # default


def _make_filename(description: str, language: str, custom_name: str = "") -> str:
    """Generate a clean filename from the description."""
    if custom_name:
        name = custom_name
        if not any(name.endswith(ext) for ext in LANG_EXT.values()):
            name += LANG_EXT.get(language, ".py")
        return name

    # Derive from description: take first 5 words, snake_case
    words = re.sub(r"[^a-z0-9 ]", "", description.lower()).split()[:5]
    name  = "_".join(words) or "jarvis_code"
    ext   = LANG_EXT.get(language, ".py")
    return name + ext


def generate_and_save(description: str, language: str = "", filename: str = "") -> dict:
    """
    Generate code for `description`, save it to a file, and return info.
    Returns: {success, filepath, filename, language, code, message}
    """
    if not language:
        language = _detect_language(description)

    language = language.lower().strip()
    code     = brain.write_code(description, language)

    if not code or "offline" in code.lower() or "api key" in code.lower():
        return {"success": False, "message": code, "code": ""}

    out_dir  = _ensure_output_dir()
    fname    = _make_filename(description, language, filename)
    filepath = os.path.join(out_dir, fname)

    # If file exists, add timestamp suffix
    if os.path.exists(filepath):
        ts       = datetime.datetime.now().strftime("%H%M%S")
        base, ext = os.path.splitext(fname)
        fname    = f"{base}_{ts}{ext}"
        filepath = os.path.join(out_dir, fname)

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(code)
        return {
            "success":  True,
            "filepath": filepath,
            "filename": fname,
            "language": language,
            "code":     code,
            "message":  f"Done. Saved as {fname} in {out_dir}",
        }
    except Exception as e:
        return {"success": False, "message": f"Could not save file: {e}", "code": code}


def write_to_path(filepath: str, description: str, language: str = "") -> dict:
    """Generate code and save to a specific path."""
    if not language:
        ext = os.path.splitext(filepath)[-1].lstrip(".")
        language = ext or _detect_language(description)

    code = brain.write_code(description, language)
    if not code or "offline" in code.lower():
        return {"success": False, "message": code, "code": ""}

    try:
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(code)
        return {
            "success":  True,
            "filepath": filepath,
            "filename": os.path.basename(filepath),
            "language": language,
            "code":     code,
            "message":  f"Saved to {filepath}",
        }
    except Exception as e:
        return {"success": False, "message": f"Could not save: {e}", "code": code}


def parse_code_request(msg: str) -> dict | None:
    """
    Parse a natural language message into a code request.
    Returns dict with keys: action, description, language, filename, filepath
    or None if not a code request.
    """
    m = msg.strip()
    ml = m.lower()

    # ── "create a file called X.py that does Y" ──
    pat = re.search(
        r"(?:create|make|write|generate)\s+(?:a\s+)?(?:file|script|program|code)\s+"
        r"(?:called|named|as)\s+['\"]?([^\s'\"]+)['\"]?\s+(?:that|which|to|for)?\s*(.*)",
        ml, re.IGNORECASE
    )
    if pat:
        fname = pat.group(1).strip()
        desc  = pat.group(2).strip() or m
        ext   = os.path.splitext(fname)[-1].lstrip(".")
        lang  = ext or _detect_language(desc)
        return {"action": "create", "description": desc, "language": lang, "filename": fname, "filepath": ""}

    # ── "write python code to / for / that ..." ──
    pat2 = re.search(
        r"(?:write|create|generate|make|build)\s+(?:a\s+)?(?:(\w+)\s+)?(?:code|script|program|function|class|app|application|website|webpage)\s+"
        r"(?:to|for|that|which|about)?\s*(.*)",
        ml, re.IGNORECASE
    )
    if pat2:
        lang = pat2.group(1) or ""
        desc = pat2.group(2).strip() or m
        if lang.lower() not in LANG_EXT and lang:
            desc = lang + " " + desc
            lang = ""
        return {"action": "create", "description": desc, "language": lang, "filename": "", "filepath": ""}

    # ── "code for X" / "code to X" ──
    pat3 = re.search(r"^code\s+(?:for|to|that)\s+(.*)", ml)
    if pat3:
        desc = pat3.group(1).strip()
        return {"action": "create", "description": desc, "language": "", "filename": "", "filepath": ""}

    # ── "explain this code: ..." ──
    if ml.startswith("explain") and ("code" in ml or ":" in ml):
        code_part = re.sub(r"explain\s+(?:this\s+)?(?:code\s*)?:?\s*", "", m, flags=re.IGNORECASE).strip()
        if code_part:
            return {"action": "explain", "code": code_part}

    # ── "fix this code: ..." ──
    if ml.startswith("fix") and ("code" in ml or ":" in ml or "bug" in ml):
        code_part = re.sub(r"fix\s+(?:this\s+)?(?:code\s*)?:?\s*", "", m, flags=re.IGNORECASE).strip()
        if code_part:
            return {"action": "fix", "code": code_part, "error": ""}

    # ── "review this code: ..." ──
    if ml.startswith("review") and "code" in ml:
        code_part = re.sub(r"review\s+(?:this\s+)?(?:code\s*)?:?\s*", "", m, flags=re.IGNORECASE).strip()
        if code_part:
            return {"action": "review", "code": code_part}

    return None


def handle_code_request(req: dict) -> dict:
    """
    Execute a parsed code request.
    Returns {success, reply (text), code, filename, filepath, action}
    """
    action = req.get("action")

    if action == "create":
        desc  = req.get("description", "")
        lang  = req.get("language", "")
        fname = req.get("filename", "")
        fpath = req.get("filepath", "")

        if fpath:
            result = write_to_path(fpath, desc, lang)
        else:
            result = generate_and_save(desc, lang, fname)

        if result["success"]:
            reply = (
                f"Done, {config.USER_NAME}. I've written the code and saved it as "
                f"{result['filename']}. You can find it at {result['filepath']}."
            )
        else:
            reply = result["message"]

        return {
            "success":  result["success"],
            "reply":    reply,
            "code":     result.get("code", ""),
            "filename": result.get("filename", ""),
            "filepath": result.get("filepath", ""),
            "language": result.get("language", lang),
            "action":   action,
        }

    elif action == "explain":
        explanation = brain.explain_code(req.get("code", ""))
        return {"success": True, "reply": explanation, "code": req.get("code", ""), "action": action}

    elif action == "fix":
        fixed = brain.fix_code(req.get("code", ""), req.get("error", ""))
        reply = f"Here's the fixed code, {config.USER_NAME}."
        return {"success": True, "reply": reply, "code": fixed, "action": action}

    elif action == "review":
        review = brain.review_code(req.get("code", ""))
        return {"success": True, "reply": review, "code": req.get("code", ""), "action": action}

    return {"success": False, "reply": "Unknown code action.", "code": "", "action": action}
