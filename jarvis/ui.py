"""
UI — terminal display using Rich.
"""

from rich.console import Console
from rich.panel   import Panel
from rich.text    import Text
from rich.align   import Align
import config

console = Console()


def print_banner() -> None:
    t = Text(justify="center")
    t.append("      ██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗\n", style="bold cyan")
    t.append("      ██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝\n", style="bold cyan")
    t.append("      ██║███████║██████╔╝██║   ██║██║███████╗\n", style="bold cyan")
    t.append("      ██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║\n", style="bold cyan")
    t.append("      ╚█████╔╝██║  ██║██║  ██║ ╚████╔╝ ██║███████║\n", style="bold cyan")
    t.append("       ╚════╝ ╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝\n", style="bold cyan")
    t.append("\n  Just A Rather Very Intelligent System\n", style="italic dim")
    t.append(f"  Serving: {config.USER_NAME}  |  AI: Gemini {config.GEMINI_MODEL}\n", style="dim")
    console.print(Panel(Align.center(t), border_style="cyan", padding=(1, 4)))


def print_status(msg: str, style: str = "green") -> None:
    console.print(f"[{style}]● {msg}[/{style}]")


def divider() -> None:
    console.print("[dim]" + "─" * 60 + "[/dim]")


def print_help() -> None:
    console.print(Panel(
        "\n"
        "[bold cyan]Built-in commands[/bold cyan]\n"
        "  [yellow]what time is it[/yellow]          current time\n"
        "  [yellow]what's the date[/yellow]          today's date\n"
        "  [yellow]weather in [city][/yellow]        live weather\n"
        "  [yellow]laptop temperature[/yellow]       CPU temp\n"
        "  [yellow]system info[/yellow]              CPU / RAM / disk\n"
        "  [yellow]battery[/yellow]                  battery level\n"
        "  [yellow]open [app][/yellow]               launch an app\n"
        "  [yellow]search for [query][/yellow]       Google search\n"
        "  [yellow]who is [person][/yellow]          Wikipedia lookup\n"
        "  [yellow]screenshot[/yellow]               capture screen\n"
        "  [yellow]clear history[/yellow]            reset AI memory\n"
        "  [yellow]goodbye[/yellow]                  shut down\n\n"
        "[dim]Anything else is sent to the Gemini AI brain.[/dim]\n",
        title="Help", border_style="dim cyan"
    ))
