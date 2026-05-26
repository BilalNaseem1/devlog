from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import TypedDict

import typer
from rich.console import Console
from rich.table import Table


class Entry(TypedDict):
    timestamp: str
    text: str


DEVLOG_DIR: Path = Path.home() / ".devlog"
ENTRIES_FILE: Path = DEVLOG_DIR / "entries.json"


def load_entries() -> list[Entry]:
    if ENTRIES_FILE.exists():
        return json.loads(ENTRIES_FILE.read_text(encoding="utf-8"))  # type: ignore[no-any-return]
    return []


def save_entries(entries: list[Entry]) -> None:
    DEVLOG_DIR.mkdir(exist_ok=True, parents=True)
    ENTRIES_FILE.write_text(json.dumps(entries, indent=2), encoding="utf-8")


app = typer.Typer(
    name="devlog",
    help="A command line tool for logging what you worked on, with timestamps.",
    no_args_is_help=True,
)

console = Console()


@app.command()
def add(text: str = typer.Argument(..., help="Text to log")) -> None:
    entry: Entry = {
        "timestamp": datetime.now(UTC).isoformat(),
        "text": text,
    }

    entries = load_entries()
    entries.append(entry)
    save_entries(entries)
    console.print(f"[green]Added:[/green] {text}")


@app.command()
def list_entries(
    n: int = typer.Option(10, "--last", "-n", help="Number of entries to show."),
) -> None:
    """List recent devlog entries."""
    entries = load_entries()
    if not entries:
        console.print("[yellow]No entries yet. Use 'devlog add' to start.[/yellow]")
        return

    recent = entries[-n:]
    table = Table(title="Recent Entries", show_header=True)
    table.add_column("Timestamp", style="dim", width=26)
    table.add_column("Entry")

    for entry in reversed(recent):
        table.add_row(entry["timestamp"], entry["text"])

    console.print(table)


if __name__ == "__main__":
    app()
