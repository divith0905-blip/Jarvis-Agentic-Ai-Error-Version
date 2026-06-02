"""
Jarvis setup — run this once to configure your API keys.
Usage: python setup.py
"""

import subprocess
import sys
import os


def check_python():
    v = sys.version_info
    if v.major < 3 or (v.major == 3 and v.minor < 10):
        print(f"❌  Python 3.10+ required. You have {v.major}.{v.minor}")
        sys.exit(1)
    print(f"✅  Python {v.major}.{v.minor}.{v.micro}")


def install_requirements():
    print("\nInstalling dependencies...")
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
        check=False,
    )
    print("✅  Dependencies installed.")
    print()
    print("   Note: PyAudio on Windows sometimes needs a separate step:")
    print("     pip install pipwin")
    print("     pipwin install pyaudio")


def setup_env():
    if os.path.exists(".env"):
        overwrite = input("\n.env already exists. Overwrite? (y/N): ").strip().lower()
        if overwrite != "y":
            print("Keeping existing .env.")
            return

    print()
    print("=" * 55)
    print("  Gemini API key (FREE)")
    print("=" * 55)
    print("  1. Go to: https://aistudio.google.com/app/apikey")
    print("  2. Sign in with your Google account")
    print("  3. Click 'Create API key'")
    print("  4. Copy and paste it below")
    print()

    gemini_key  = input("Paste your Gemini API key (or Enter to skip): ").strip()
    weather_key = input("OpenWeatherMap key (optional, Enter to skip):  ").strip()
    user_name   = input("What should Jarvis call you? (default: Sir):   ").strip() or "Sir"

    lines = [
        "# Jarvis configuration\n",
        "\n",
        "# FREE Gemini key: https://aistudio.google.com/app/apikey\n",
        f"GEMINI_API_KEY={gemini_key or 'your_gemini_api_key_here'}\n",
        "\n",
        "# Optional weather: https://openweathermap.org/api\n",
        f"WEATHER_API_KEY={weather_key or 'your_weather_api_key_here'}\n",
        "\n",
        f"USER_NAME={user_name}\n",
    ]

    with open(".env", "w") as f:
        f.writelines(lines)

    if gemini_key:
        print("\n✅  .env saved with your Gemini key.")
    else:
        print("\n⚠️   .env saved — remember to add your GEMINI_API_KEY before running Jarvis.")


def main():
    print("=" * 55)
    print("  JARVIS — Setup")
    print("=" * 55)

    check_python()
    install_requirements()
    setup_env()

    print()
    print("=" * 55)
    print("  All done!")
    print("=" * 55)
    print()
    print("  Start Jarvis:")
    print("    python jarvis.py           (voice mode)")
    print("    python jarvis.py --text    (text mode, no mic)")
    print("    python jarvis.py --no-wake (voice, always listening)")
    print()


if __name__ == "__main__":
    main()
