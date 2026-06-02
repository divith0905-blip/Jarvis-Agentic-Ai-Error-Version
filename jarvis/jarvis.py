"""
Jarvis — main entry point.

Usage:
    python jarvis.py              web UI  (opens index.html in browser)
    python jarvis.py --voice      voice mode in terminal
    python jarvis.py --text       text mode in terminal (no mic)
    python jarvis.py --voices     list TTS voices and exit
    python jarvis.py --no-wake    voice mode without wake word
"""

import argparse
import random
import sys

from rich.console import Console

import brain
import config
import skills
import ui
import voice

console = Console()

_ACKS = ["Yes?", "How can I help?", "At your service.", "Go ahead.", "Listening."]


# ── Command processor (shared by voice + text modes) ─────────────────────────

def handle(command: str) -> bool:
    """Process one command. Returns True to keep running, False to exit."""
    command = command.strip()
    if not command:
        return True

    if command.lower() in ("help", "?"):
        ui.print_help()
        return True
    
    # Check for agent mode commands
    if command.lower().startswith("agent mode"):
        import agent_core
        agent = agent_core.get_agent()
        voice.speak("Agentic AI mode activated. I can now autonomously plan and execute complex tasks.")
        return True
    
    if command.lower() == "agent status":
        import agent_core
        agent = agent_core.get_agent()
        status = agent.get_status()
        voice.speak(status)
        return True

    response = skills.route(command)

    if response == "__EXIT__":
        voice.speak(f"Goodbye, {config.USER_NAME}. Shutting down.")
        return False

    if response == "__CLEAR__":
        brain.clear_history()
        voice.speak("Memory cleared. Starting fresh.")
        return True

    if response is None:
        ui.print_status("Thinking...", "dim yellow")
        
        # Try agentic AI for complex queries
        try:
            import agent_core
            agent = agent_core.get_agent()
            response = agent.process(command)
        except Exception as e:
            # Fallback to regular brain
            console.print(f"[dim yellow]Agent processing failed, using standard mode: {e}[/dim yellow]")
            response = brain.think(command)

    voice.speak(response)
    ui.divider()
    return True


# ── Voice mode ────────────────────────────────────────────────────────────────

def run_voice_mode(use_wake_word: bool = True) -> None:
    voice.speak(
        f"Initializing. Good day, {config.USER_NAME}. "
        f"I am {config.JARVIS_NAME}. How may I assist you?"
    )

    wake = config.WAKE_WORD.lower() if use_wake_word else ""

    if wake:
        ui.print_status(f"Listening for wake word '{wake}'. Say it to activate me.", "green")
    else:
        ui.print_status("Always-on voice mode. Speak your command.", "green")

    ui.divider()

    while True:
        try:
            if wake:
                console.print(f"[dim]Waiting for '{wake}'...[/dim]", end="\r")
                heard = voice.listen(timeout=10, phrase_limit=5)
                if heard is None:
                    continue
                if wake not in heard:
                    continue

                # Strip wake word — use remainder as command if present
                leftover = heard
                for strip in (f"hey {wake}", f"ok {wake}", wake):
                    leftover = leftover.replace(strip, "").strip(" ,.")

                if leftover:
                    console.print(f"[bold yellow]{config.USER_NAME}:[/bold yellow] {leftover}")
                    command = leftover
                else:
                    voice.speak(random.choice(_ACKS))
                    console.print("[dim]Listening for command...[/dim]", end="\r")
                    command = voice.listen(timeout=config.LISTEN_TIMEOUT, phrase_limit=config.PHRASE_LIMIT)
                    if command is None:
                        voice.speak("I didn't catch that. Try again.")
                        continue
                    console.print(f"[bold yellow]{config.USER_NAME}:[/bold yellow] {command}")
            else:
                console.print("[dim]Listening...[/dim]", end="\r")
                command = voice.listen(timeout=config.LISTEN_TIMEOUT, phrase_limit=config.PHRASE_LIMIT)
                if command is None:
                    continue
                console.print(f"[bold yellow]{config.USER_NAME}:[/bold yellow] {command}")

            if not handle(command):
                break

        except KeyboardInterrupt:
            voice.speak(f"Interrupted. Goodbye, {config.USER_NAME}.")
            break


# ── Text mode ─────────────────────────────────────────────────────────────────

def run_text_mode() -> None:
    console.print(
        f"[bold cyan]{config.JARVIS_NAME}:[/bold cyan] "
        f"Good day, {config.USER_NAME}. Text mode active. Type [yellow]help[/yellow] for commands."
    )
    ui.divider()

    while True:
        try:
            command = console.input(f"[bold yellow]{config.USER_NAME}:[/bold yellow] ").strip()
            if not handle(command):
                break
        except (KeyboardInterrupt, EOFError):
            console.print(f"\n[bold cyan]{config.JARVIS_NAME}:[/bold cyan] Goodbye, {config.USER_NAME}.")
            break


# ── Entry point ───────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(description="Jarvis AI Assistant")
    parser.add_argument("--voice",   action="store_true", help="Terminal voice mode")
    parser.add_argument("--text",    action="store_true", help="Terminal text mode (no mic)")
    parser.add_argument("--voices",  action="store_true", help="List TTS voices and exit")
    parser.add_argument("--no-wake", action="store_true", help="Voice mode without wake word")
    args = parser.parse_args()

    if args.voices:
        voice.list_voices()
        return

    # Default (no flags) = web UI
    if not args.voice and not args.text:
        import server
        server.run(open_ui=True)
        return

    ui.print_banner()

    if args.text:
        run_text_mode()
        return

    # Voice mode
    try:
        import pyaudio  # noqa: F401
        run_voice_mode(use_wake_word=not args.no_wake)
    except ImportError:
        console.print("[yellow]PyAudio not found — falling back to text mode.[/yellow]")
        console.print("[dim]  pip install pipwin  then  pipwin install pyaudio[/dim]\n")
        run_text_mode()


if __name__ == "__main__":
    main()
