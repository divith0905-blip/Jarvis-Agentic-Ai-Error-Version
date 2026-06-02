"""
Jarvis Web Server — Flask backend for index.html
http://127.0.0.1:7477

Endpoints:
  GET  /api/status          — system info + tasks
  POST /api/chat            — send message, get reply (+ optional code block)
  POST /api/listen          — mic input → text
  POST /api/code/run        — run a saved Python file
  POST /api/task/complete   — toggle task done
  POST /api/task/delete     — delete task
"""

import datetime
import os
import platform
import subprocess
import sys
import threading
import time
import webbrowser

import psutil
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

import brain
import coder
import config
import skills

app = Flask(__name__, static_folder=".")
CORS(app)

# ── Task store ────────────────────────────────────────────────────────────────
_tasks: list[dict] = []
_task_id = 0


def _new_task(title: str) -> dict:
    global _task_id
    _task_id += 1
    return {"id": _task_id, "title": title, "done": False,
            "created": datetime.datetime.now().isoformat()}


# ── System snapshot ───────────────────────────────────────────────────────────
def _system_info() -> dict:
    cpu  = psutil.cpu_percent(interval=0.2)
    mem  = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    bat  = psutil.sensors_battery()
    info = {
        "cpu_percent":  cpu,
        "ram_percent":  mem.percent,
        "ram_used_gb":  round(mem.used / 1e9, 1),
        "ram_total_gb": round(mem.total / 1e9, 1),
        "disk_percent": disk.percent,
        "disk_free_gb": round(disk.free / 1e9, 1),
        "platform":     platform.system() + " " + platform.release(),
        "node":         platform.node(),
        "python":       f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
        "date":         datetime.datetime.now().strftime("%a %b %d %Y"),
    }
    if bat:
        info["battery"]  = round(bat.percent)
        info["charging"] = bat.power_plugged
    return info


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/api/status")
def api_status():
    return jsonify({"system": _system_info(), "tasks": _tasks})


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(silent=True) or {}
    msg  = (data.get("message") or "").strip()
    if not msg:
        return jsonify({"error": "empty message"}), 400

    lower = msg.lower()

    # ── Exit ──
    skill_resp = skills.route(msg)
    if skill_resp == "__EXIT__":
        return jsonify({"reply": f"Goodbye, {config.USER_NAME}.", "exit": True,
                        "system": _system_info(), "tasks": _tasks})
    if skill_resp == "__CLEAR__":
        brain.clear_history()
        return jsonify({"reply": "Memory cleared.", "system": _system_info(), "tasks": _tasks})

    # ── Task management ──
    if lower.startswith(("add task:", "add a task:")):
        title = msg.split(":", 1)[-1].strip()
        if title:
            _tasks.append(_new_task(title))
        return jsonify({"reply": f"Task added: {title}" if title else "What task?",
                        "system": _system_info(), "tasks": _tasks})

    if any(p in lower for p in ["show my tasks", "list tasks", "my tasks"]):
        if not _tasks:
            reply = "No tasks at the moment."
        else:
            pending = [t for t in _tasks if not t["done"]]
            done    = [t for t in _tasks if t["done"]]
            parts   = []
            if pending:
                parts.append(f"{len(pending)} pending: " + ", ".join(t["title"] for t in pending[:5]))
            if done:
                parts.append(f"{len(done)} completed")
            reply = ". ".join(parts) + "."
        return jsonify({"reply": reply, "system": _system_info(), "tasks": _tasks})

    # ── Code requests ──
    code_req = coder.parse_code_request(msg)
    if code_req:
        result = coder.handle_code_request(code_req)
        resp = {
            "reply":    result["reply"],
            "system":   _system_info(),
            "tasks":    _tasks,
        }
        if result.get("code"):
            resp["code"]     = result["code"]
            resp["language"] = result.get("language", "python")
            resp["filename"] = result.get("filename", "")
            resp["filepath"] = result.get("filepath", "")
            resp["action"]   = result.get("action", "create")
        return jsonify(resp)

    # ── Built-in skills ──
    if skill_resp:
        return jsonify({"reply": skill_resp, "system": _system_info(), "tasks": _tasks})

    # ── AI fallback ──
    reply = brain.think(msg)
    return jsonify({"reply": reply, "system": _system_info(), "tasks": _tasks})


@app.route("/api/setkey", methods=["POST"])
def api_setkey():
    """Save a new Gemini API key to .env and reload config."""
    data = request.get_json(silent=True) or {}
    key  = (data.get("key") or "").strip()
    if not key or not key.startswith("AIza"):
        return jsonify({"ok": False, "error": "That doesn't look like a valid Gemini key. It should start with AIza..."})
    try:
        # Read existing .env
        env_path = os.path.join(os.path.dirname(__file__), ".env")
        if os.path.exists(env_path):
            with open(env_path, "r") as f:
                lines = f.readlines()
            new_lines = []
            replaced = False
            for line in lines:
                if line.startswith("GEMINI_API_KEY="):
                    new_lines.append(f"GEMINI_API_KEY={key}\n")
                    replaced = True
                else:
                    new_lines.append(line)
            if not replaced:
                new_lines.append(f"GEMINI_API_KEY={key}\n")
        else:
            new_lines = [f"GEMINI_API_KEY={key}\n"]

        with open(env_path, "w") as f:
            f.writelines(new_lines)

        # Reload config and reset brain client
        import importlib
        from dotenv import load_dotenv
        load_dotenv(env_path, override=True)
        config.GEMINI_API_KEY = key
        brain._client = None  # force re-init with new key

        # Quick test
        test = brain.think("say: online")
        if "offline" in test.lower() or "invalid" in test.lower() or "api key" in test.lower():
            return jsonify({"ok": False, "error": "Key saved but still failing: " + test})

        brain.clear_history()
        return jsonify({"ok": True, "message": "API key saved and verified. Jarvis is now online."})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)})


@app.route("/api/testkey", methods=["POST"])
def api_testkey():
    """Test a Gemini API key without saving it."""
    data = request.get_json(silent=True) or {}
    key  = (data.get("key") or "").strip()
    if not key:
        return jsonify({"ok": False, "error": "No key provided"})
    try:
        from google import genai
        from google.genai import types
        client = genai.Client(api_key=key)
        
        # Try multiple models (with models/ prefix)
        models = ["models/gemini-2.5-flash", "models/gemini-2.0-flash", "models/gemini-flash-latest"]
        for model in models:
            try:
                r = client.models.generate_content(
                    model=model,
                    contents=[types.Content(role="user", parts=[types.Part(text="say: ok")])],
                    config=types.GenerateContentConfig(max_output_tokens=5),
                )
                return jsonify({"ok": True, "message": f"Key is valid. Using model: {model}"})
            except Exception as e:
                if "NOT_FOUND" in str(e):
                    continue
                raise
        return jsonify({"ok": False, "error": "Key works but no models are available."})
    except Exception as e:
        err = str(e)
        if "API_KEY_INVALID" in err or "not valid" in err.lower():
            return jsonify({"ok": False, "error": "Key is invalid. Generate a NEW key at aistudio.google.com/app/apikey"})
        return jsonify({"ok": False, "error": err})
def api_listen():
    try:
        import voice as v
        text = v.listen(timeout=6, phrase_limit=10)
        return jsonify({"text": text} if text else {"text": None, "error": "Nothing heard"})
    except ImportError:
        return jsonify({"text": None, "error": "PyAudio not installed"})
    except Exception as e:
        return jsonify({"text": None, "error": str(e)})


@app.route("/api/speak", methods=["POST"])
def api_speak():
    """Speak a text string using TTS."""
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"ok": False, "error": "no text"})
    try:
        import voice as v
        # Run TTS in a background thread so it doesn't block the response
        threading.Thread(target=v.speak, args=(text,), daemon=True).start()
        return jsonify({"ok": True})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)})


@app.route("/api/code/run", methods=["POST"])
def api_code_run():
    """Run a saved Python file and return stdout/stderr."""
    data     = request.get_json(silent=True) or {}
    filepath = data.get("filepath", "")
    if not filepath or not os.path.exists(filepath):
        return jsonify({"error": "File not found", "output": ""})
    if not filepath.endswith(".py"):
        return jsonify({"error": "Only Python files can be run here", "output": ""})
    try:
        result = subprocess.run(
            [sys.executable, filepath],
            capture_output=True, text=True, timeout=15
        )
        output = result.stdout + (("\n" + result.stderr) if result.stderr else "")
        return jsonify({"output": output.strip(), "returncode": result.returncode})
    except subprocess.TimeoutExpired:
        return jsonify({"error": "Execution timed out (15s limit)", "output": ""})
    except Exception as e:
        return jsonify({"error": str(e), "output": ""})


@app.route("/api/task/complete", methods=["POST"])
def api_task_complete():
    tid = (request.get_json(silent=True) or {}).get("id")
    for t in _tasks:
        if t["id"] == tid:
            t["done"] = not t["done"]
            break
    return jsonify({"tasks": _tasks})


@app.route("/api/task/delete", methods=["POST"])
def api_task_delete():
    global _tasks
    tid    = (request.get_json(silent=True) or {}).get("id")
    _tasks = [t for t in _tasks if t["id"] != tid]
    return jsonify({"tasks": _tasks})


# ── Launch ────────────────────────────────────────────────────────────────────

def _open_browser():
    time.sleep(1.2)
    webbrowser.open("http://127.0.0.1:7477")


def run(open_ui: bool = True):
    print(f"\n  JARVIS  →  http://127.0.0.1:7477")
    print(f"  Code output  →  {config.CODE_OUTPUT_DIR}")
    print(f"  Press Ctrl+C to stop.\n")
    if open_ui:
        threading.Thread(target=_open_browser, daemon=True).start()
    app.run(host="127.0.0.1", port=7477, debug=False, use_reloader=False)


if __name__ == "__main__":
    run()
