"""
skills.py — All built-in Jarvis skills.
route() returns a string, "__EXIT__", "__CLEAR__", or None (AI fallback).
"""

import datetime
import os
import platform
import random
import subprocess
import webbrowser

import psutil
import requests

import config
from rich.console import Console

console = Console()

# ─────────────────────────────────────────────────────────────────────────────
# TIME & DATE
# ─────────────────────────────────────────────────────────────────────────────

def get_time() -> str:
    return f"It is {datetime.datetime.now().strftime('%I:%M %p')}."

def get_date() -> str:
    return f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')}."

def get_day() -> str:
    return f"Today is {datetime.datetime.now().strftime('%A')}."

def get_year() -> str:
    return f"The current year is {datetime.datetime.now().year}."

def get_month() -> str:
    return f"We are in {datetime.datetime.now().strftime('%B %Y')}."

# ─────────────────────────────────────────────────────────────────────────────
# WEATHER
# ─────────────────────────────────────────────────────────────────────────────

def get_weather(city: str = "London") -> str:
    if not config.WEATHER_API_KEY or config.WEATHER_API_KEY == "your_weather_api_key_here":
        return (
            "I don't have a weather API key configured. "
            "Add WEATHER_API_KEY to your .env file. "
            "Get a free key at openweathermap.org/api"
        )
    try:
        url  = "https://api.openweathermap.org/data/2.5/weather"
        resp = requests.get(url, params={"q": city, "appid": config.WEATHER_API_KEY, "units": "metric"}, timeout=5)
        d    = resp.json()
        if resp.status_code != 200:
            return f"I couldn't get weather data for {city}."
        desc    = d["weather"][0]["description"]
        temp    = d["main"]["temp"]
        feels   = d["main"]["feels_like"]
        humidity= d["main"]["humidity"]
        wind    = d["wind"]["speed"]
        return (
            f"In {city}: {desc}, {temp:.0f}°C, feels like {feels:.0f}°C. "
            f"Humidity {humidity}%, wind {wind} m/s."
        )
    except Exception as e:
        return f"Weather lookup failed: {e}"

# ─────────────────────────────────────────────────────────────────────────────
# SYSTEM
# ─────────────────────────────────────────────────────────────────────────────

def get_system_info() -> str:
    cpu  = psutil.cpu_percent(interval=0.5)
    mem  = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    return (
        f"CPU at {cpu}%. "
        f"RAM: {mem.used/1e9:.1f} of {mem.total/1e9:.1f} GB used ({mem.percent}%). "
        f"Disk: {disk.used/1e9:.1f} of {disk.total/1e9:.1f} GB used."
    )

def get_battery() -> str:
    b = psutil.sensors_battery()
    if b is None:
        return "No battery detected — this appears to be a desktop system."
    status = "charging" if b.power_plugged else "on battery"
    mins   = int(b.secsleft / 60) if b.secsleft and b.secsleft > 0 and not b.power_plugged else None
    time_  = f", about {mins} minutes remaining" if mins else ""
    return f"Battery is at {b.percent:.0f}%{time_}, {status}."

def get_cpu_temp() -> str:
    try:
        temps = psutil.sensors_temperatures()
        if not temps:
            return (
                "Windows doesn't expose CPU temperature natively. "
                "Install HWiNFO or Open Hardware Monitor for live readings."
            )
        for name, entries in temps.items():
            for e in entries:
                if "cpu" in name.lower() or "core" in e.label.lower():
                    return f"CPU temperature is {e.current:.0f}°C."
        first_name, first_entries = next(iter(temps.items()))
        return f"{first_name}: {first_entries[0].current:.0f}°C."
    except AttributeError:
        return "Temperature sensors are not available on this platform."

def get_cpu_usage() -> str:
    per_core = psutil.cpu_percent(interval=0.5, percpu=True)
    avg      = sum(per_core) / len(per_core)
    return f"Average CPU usage: {avg:.0f}%. Cores: {', '.join(str(c)+'%' for c in per_core)}."

def get_ram_usage() -> str:
    m = psutil.virtual_memory()
    return f"RAM: {m.used/1e9:.1f} GB used of {m.total/1e9:.1f} GB ({m.percent}% full)."

def get_disk_usage() -> str:
    d = psutil.disk_usage("/")
    return (
        f"Disk: {d.used/1e9:.1f} GB used, "
        f"{d.free/1e9:.1f} GB free, "
        f"{d.total/1e9:.1f} GB total ({d.percent}% used)."
    )

def get_network_info() -> str:
    try:
        stats = psutil.net_io_counters()
        sent  = stats.bytes_sent / 1e6
        recv  = stats.bytes_recv / 1e6
        return f"Network — sent: {sent:.1f} MB, received: {recv:.1f} MB since last boot."
    except Exception:
        return "Could not retrieve network statistics."

def get_running_processes() -> str:
    procs = sorted(psutil.process_iter(["name", "cpu_percent"]), key=lambda p: p.info["cpu_percent"] or 0, reverse=True)[:5]
    names = [f"{p.info['name']} ({p.info['cpu_percent']}%)" for p in procs]
    return "Top processes by CPU: " + ", ".join(names) + "."

def get_uptime() -> str:
    boot  = datetime.datetime.fromtimestamp(psutil.boot_time())
    delta = datetime.datetime.now() - boot
    hours = int(delta.total_seconds() // 3600)
    mins  = int((delta.total_seconds() % 3600) // 60)
    return f"System has been running for {hours} hours and {mins} minutes."

# ─────────────────────────────────────────────────────────────────────────────
# APPS & FILES
# ─────────────────────────────────────────────────────────────────────────────

_APPS = {
    "notepad":      "notepad.exe",
    "calculator":   "calc.exe",
    "paint":        "mspaint.exe",
    "explorer":     "explorer.exe",
    "task manager": "taskmgr.exe",
    "chrome":       "start chrome",
    "browser":      "start chrome",
    "firefox":      "start firefox",
    "edge":         "start msedge",
    "spotify":      "start spotify",
    "vs code":      "code .",
    "vscode":       "code .",
    "terminal":     "start cmd",
    "cmd":          "start cmd",
    "powershell":   "start powershell",
    "word":         "start winword",
    "excel":        "start excel",
    "powerpoint":   "start powerpnt",
    "discord":      "start discord",
    "steam":        "start steam",
    "vlc":          "start vlc",
    "settings":     "start ms-settings:",
    "control panel":"control",
    "snipping tool":"snippingtool",
    "camera":       "start microsoft.windows.camera:",
    "maps":         "start bingmaps:",
    "mail":         "start outlookmail:",
}

def open_app(name: str) -> str:
    key = name.lower().strip()
    cmd = _APPS.get(key)
    if cmd:
        os.system(cmd)
        return f"Opening {name}."
    # Try to run it directly
    try:
        subprocess.Popen(name, shell=True)
        return f"Attempting to open {name}."
    except Exception:
        return f"I don't know how to open '{name}'. You can add it to skills.py."

def open_website(url: str) -> str:
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)
    return f"Opening {url}."

def search_web(query: str) -> str:
    webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
    return f"Searching Google for '{query}'."

def search_youtube(query: str) -> str:
    webbrowser.open(f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}")
    return f"Searching YouTube for '{query}'."

def open_youtube() -> str:
    webbrowser.open("https://www.youtube.com")
    return "Opening YouTube."

def open_github() -> str:
    webbrowser.open("https://github.com")
    return "Opening GitHub."

def wiki_lookup(query: str) -> str:
    try:
        import wikipedia
        summary = wikipedia.summary(query, sentences=2, auto_suggest=True)
        return summary
    except Exception:
        return f"I couldn't find a Wikipedia article for '{query}'."

def take_screenshot() -> str:
    try:
        import pyautogui
        fname = f"screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        path  = os.path.join(os.path.expanduser("~/Desktop"), fname)
        pyautogui.screenshot(path)
        return f"Screenshot saved to your Desktop as {fname}."
    except ImportError:
        return "pyautogui is not installed. Run: pip install pyautogui"
    except Exception as e:
        return f"Screenshot failed: {e}"

def list_desktop_files() -> str:
    desktop = os.path.expanduser("~/Desktop")
    try:
        files = os.listdir(desktop)
        if not files:
            return "Your Desktop is empty."
        return f"Desktop has {len(files)} items: " + ", ".join(files[:10]) + ("..." if len(files) > 10 else ".")
    except Exception as e:
        return f"Could not read Desktop: {e}"

def list_downloads() -> str:
    dl = os.path.join(os.path.expanduser("~"), "Downloads")
    try:
        files = sorted(os.listdir(dl), key=lambda f: os.path.getmtime(os.path.join(dl, f)), reverse=True)
        if not files:
            return "Your Downloads folder is empty."
        return f"Recent downloads: " + ", ".join(files[:8]) + ("..." if len(files) > 8 else ".")
    except Exception as e:
        return f"Could not read Downloads: {e}"

# ─────────────────────────────────────────────────────────────────────────────
# MATH & CONVERSIONS
# ─────────────────────────────────────────────────────────────────────────────

def calculate(expr: str) -> str:
    """Safe math evaluator."""
    import re
    # Only allow numbers and math operators
    clean = re.sub(r"[^0-9+\-*/().% ]", "", expr).strip()
    if not clean:
        return "I couldn't parse that expression."
    try:
        result = eval(clean, {"__builtins__": {}})
        return f"{clean} = {result}"
    except Exception:
        return f"I couldn't calculate '{expr}'."

def convert_units(value: float, from_unit: str, to_unit: str) -> str:
    conversions = {
        ("km", "miles"): 0.621371, ("miles", "km"): 1.60934,
        ("kg", "lbs"): 2.20462,   ("lbs", "kg"): 0.453592,
        ("c", "f"): None,          ("f", "c"): None,
        ("m", "ft"): 3.28084,      ("ft", "m"): 0.3048,
        ("cm", "inches"): 0.393701,("inches", "cm"): 2.54,
        ("gb", "mb"): 1024,        ("mb", "gb"): 1/1024,
        ("tb", "gb"): 1024,        ("gb", "tb"): 1/1024,
    }
    key = (from_unit.lower(), to_unit.lower())
    if key == ("c", "f"):
        result = (value * 9/5) + 32
        return f"{value}°C = {result:.2f}°F"
    if key == ("f", "c"):
        result = (value - 32) * 5/9
        return f"{value}°F = {result:.2f}°C"
    factor = conversions.get(key)
    if factor:
        return f"{value} {from_unit} = {value * factor:.4f} {to_unit}"
    return f"I don't know how to convert {from_unit} to {to_unit}."

# ─────────────────────────────────────────────────────────────────────────────
# FUN & PERSONALITY
# ─────────────────────────────────────────────────────────────────────────────

_JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
    "Why did the developer go broke? Because he used up all his cache.",
    "There are 10 types of people: those who understand binary, and those who don't.",
    "A SQL query walks into a bar, walks up to two tables and asks... can I join you?",
    "Why do Java developers wear glasses? Because they don't C sharp.",
    "How many programmers does it take to change a light bulb? None — that's a hardware problem.",
    "I would tell you a UDP joke, but you might not get it.",
    "Why was the JavaScript developer sad? Because he didn't Node how to Express himself.",
]

_COMPLIMENTS = [
    f"You have excellent taste in AI assistants, {config.USER_NAME}.",
    f"I must say, {config.USER_NAME}, your questions are always stimulating.",
    f"You're doing remarkably well today, {config.USER_NAME}.",
    f"A fine mind at work, {config.USER_NAME}.",
]

_MOTIVATIONS = [
    "The only way to do great work is to love what you do. Keep going.",
    "Every expert was once a beginner. You're doing fine.",
    "Progress, not perfection. One step at a time.",
    "The best time to start was yesterday. The second best time is now.",
    "You've got this. I have complete confidence in you.",
]

def tell_joke() -> str:
    return random.choice(_JOKES)

def give_compliment() -> str:
    return random.choice(_COMPLIMENTS)

def motivate() -> str:
    return random.choice(_MOTIVATIONS)

def flip_coin() -> str:
    return f"I flipped a coin... it's {random.choice(['Heads', 'Tails'])}."

def roll_dice(sides: int = 6) -> str:
    return f"I rolled a {sides}-sided die... you got {random.randint(1, sides)}."

def magic_8ball() -> str:
    answers = [
        "It is certain.", "Without a doubt.", "Yes, definitely.",
        "You may rely on it.", "As I see it, yes.", "Most likely.",
        "Outlook good.", "Signs point to yes.", "Reply hazy, try again.",
        "Ask again later.", "Better not tell you now.", "Cannot predict now.",
        "Don't count on it.", "My reply is no.", "My sources say no.",
        "Outlook not so good.", "Very doubtful.",
    ]
    return random.choice(answers)

def who_am_i() -> str:
    return (
        f"I am {config.JARVIS_NAME} — Just A Rather Very Intelligent System. "
        f"I serve {config.USER_NAME} with intelligence, wit, and unwavering loyalty. "
        "I can answer questions, write code, manage tasks, monitor your system, "
        "and much more. Think of me as your personal AI."
    )

# ─────────────────────────────────────────────────────────────────────────────
# CODING SHORTCUTS (quick answers without AI)
# ─────────────────────────────────────────────────────────────────────────────

_QUICK_CODE = {
    "hello world python":   'print("Hello, World!")',
    "hello world js":       'console.log("Hello, World!");',
    "hello world java":     'public class Main { public static void main(String[] args) { System.out.println("Hello, World!"); } }',
    "for loop python":      'for i in range(10):\n    print(i)',
    "list comprehension":   'squares = [x**2 for x in range(10)]',
    "read file python":     'with open("file.txt", "r") as f:\n    content = f.read()',
    "write file python":    'with open("file.txt", "w") as f:\n    f.write("Hello")',
    "http request python":  'import requests\nresponse = requests.get("https://api.example.com")\ndata = response.json()',
    "reverse string python":'s = "hello"\nreversed_s = s[::-1]',
    "sort list python":     'my_list = [3,1,4,1,5]\nmy_list.sort()\n# or: sorted_list = sorted(my_list)',
}

def quick_code(query: str) -> str | None:
    q = query.lower().strip()
    for key, code in _QUICK_CODE.items():
        if key in q:
            return f"Here's a quick snippet:\n```python\n{code}\n```"
    return None

# ─────────────────────────────────────────────────────────────────────────────
# ROUTER
# ─────────────────────────────────────────────────────────────────────────────

def route(cmd: str) -> str | None:
    c = cmd.lower().strip()

    # ── Time & date ──────────────────────────────────────────────────────────
    if any(p in c for p in ["what time", "current time", "tell me the time", "what's the time"]):
        return get_time()
    if any(p in c for p in ["what date", "today's date", "what's the date", "current date", "what is today"]):
        return get_date()
    if any(p in c for p in ["what day", "which day", "day is it", "day today"]):
        return get_day()
    if any(p in c for p in ["what year", "current year", "which year"]):
        return get_year()
    if any(p in c for p in ["what month", "current month", "which month"]):
        return get_month()

    # ── Weather ──────────────────────────────────────────────────────────────
    if "weather" in c:
        city = "London"
        for prep in ("in ", "for ", "at "):
            if prep in c:
                city = c.split(prep, 1)[-1].strip(" ?.")
                break
        return get_weather(city)

    # ── System ───────────────────────────────────────────────────────────────
    if any(p in c for p in ["system info", "system status", "full system"]):
        return get_system_info()
    if any(p in c for p in ["cpu usage", "processor usage", "cpu load"]):
        return get_cpu_usage()
    if any(p in c for p in ["ram usage", "memory usage", "ram status"]):
        return get_ram_usage()
    if any(p in c for p in ["disk space", "disk usage", "storage"]):
        return get_disk_usage()
    if any(p in c for p in ["battery", "charge level", "power level"]):
        return get_battery()
    if any(p in c for p in ["temperature", "cpu temp", "laptop temp", "how hot"]):
        return get_cpu_temp()
    if any(p in c for p in ["network", "internet usage", "data usage"]):
        return get_network_info()
    if any(p in c for p in ["running processes", "top processes", "what's running"]):
        return get_running_processes()
    if any(p in c for p in ["uptime", "how long running", "system uptime"]):
        return get_uptime()

    # ── Apps ─────────────────────────────────────────────────────────────────
    if c.startswith("open "):
        target = c[5:].strip()
        # Check if it looks like a URL
        if "." in target and " " not in target:
            return open_website(target)
        return open_app(target)

    # ── Web ──────────────────────────────────────────────────────────────────
    if c.startswith("search for ") or c.startswith("google "):
        q = c.replace("search for ", "").replace("google ", "").strip()
        return search_web(q)
    if c.startswith("youtube ") or c.startswith("search youtube for "):
        q = c.replace("youtube ", "").replace("search youtube for ", "").strip()
        return search_youtube(q) if q else open_youtube()
    if c in ("youtube", "open youtube"):
        return open_youtube()
    if c in ("github", "open github"):
        return open_github()
    if "wikipedia" in c:
        q = c.replace("wikipedia", "").replace("search", "").strip(" ?.")
        return wiki_lookup(q) if q else "What would you like me to look up on Wikipedia?"
    if c.startswith("who is ") or c.startswith("who was "):
        return wiki_lookup(c.split(" ", 2)[-1])

    # ── Files ────────────────────────────────────────────────────────────────
    if "screenshot" in c:
        return take_screenshot()
    if any(p in c for p in ["desktop files", "what's on my desktop", "list desktop"]):
        return list_desktop_files()
    if any(p in c for p in ["downloads", "recent downloads", "list downloads"]):
        return list_downloads()

    # ── Math ─────────────────────────────────────────────────────────────────
    if c.startswith("calculate ") or c.startswith("what is ") and any(op in c for op in ["+", "-", "*", "/", "plus", "minus", "times", "divided"]):
        expr = c.replace("calculate ", "").replace("what is ", "")
        expr = expr.replace("plus", "+").replace("minus", "-").replace("times", "*").replace("divided by", "/")
        return calculate(expr)

    # ── Conversions ──────────────────────────────────────────────────────────
    import re
    conv = re.search(r"convert\s+([\d.]+)\s+(\w+)\s+to\s+(\w+)", c)
    if conv:
        return convert_units(float(conv.group(1)), conv.group(2), conv.group(3))

    # ── Fun ──────────────────────────────────────────────────────────────────
    if any(p in c for p in ["tell me a joke", "say a joke", "joke", "make me laugh"]):
        return tell_joke()
    if any(p in c for p in ["compliment", "say something nice", "flatter me"]):
        return give_compliment()
    if any(p in c for p in ["motivate me", "motivation", "inspire me", "encouragement"]):
        return motivate()
    if any(p in c for p in ["flip a coin", "flip coin", "heads or tails"]):
        return flip_coin()
    if any(p in c for p in ["roll a dice", "roll dice", "roll the dice"]):
        sides = 6
        m = re.search(r"(\d+)\s*sided", c)
        if m:
            sides = int(m.group(1))
        return roll_dice(sides)
    if any(p in c for p in ["magic 8 ball", "8 ball", "magic ball", "will i", "should i"]):
        return magic_8ball()
    if any(p in c for p in ["who are you", "what are you", "introduce yourself", "about yourself"]):
        return who_am_i()

    # ── Greetings ────────────────────────────────────────────────────────────
    if c in ("hello", "hi", "hey", "hello jarvis", "hi jarvis", "hey jarvis", "good morning", "good evening", "good afternoon"):
        greets = [
            f"Hello, {config.USER_NAME}. How can I help?",
            f"Good to hear from you, {config.USER_NAME}. What do you need?",
            f"At your service, {config.USER_NAME}.",
            f"Always a pleasure, {config.USER_NAME}. What can I do for you?",
        ]
        return random.choice(greets)

    # ── Memory ───────────────────────────────────────────────────────────────
    if any(p in c for p in ["clear history", "reset memory", "forget everything", "clear memory", "new conversation"]):
        return "__CLEAR__"

    # ── Exit ─────────────────────────────────────────────────────────────────
    if any(p in c for p in ["goodbye", "bye", "shut down", "exit", "quit", "go to sleep", "power off", "see you later"]):
        return "__EXIT__"

    return None  # AI handles it
