# src/devlog/cli.py
import datetime
import uuid
from pathlib import Path

import rich
import typer

from devlog.filters import by_kind, filter_entries
from devlog.json_storage import JsonStorage
from devlog.models import VALID_KINDS, Entry, EntryKind
from devlog.storage import Storage

app = typer.Typer()


def get_storage() -> Storage:
    return JsonStorage(Path.home() / ".devlog" / "entries.json")


def validate_kind(raw: str) -> EntryKind:
    if raw not in VALID_KINDS:
        rich.print(
            f"[bold red]Error:[/] Invalid kind "
            f"[yellow]{raw!r}[/].\n"
            f"Valid: {list(VALID_KINDS)}"
        )
        raise typer.Exit(1)
    return raw  # type: ignore[return-value]


@app.command()
def add(
    title: str,
    kind: str = typer.Option("note", "--kind"),
    tags: str = typer.Option("", "--tags"),
    body: str = typer.Option("", "--body"),
) -> None:
    """Add a new entry to your devlog."""
    validated: EntryKind = validate_kind(kind)
    entry: Entry = {
        "id": str(uuid.uuid4()),
        "title": title,
        "timestamp": datetime.datetime.now(datetime.UTC).isoformat(),
        "kind": validated,
        "tags": [t.strip() for t in tags.split(",") if t.strip()],
        "body": body,
    }
    get_storage().append(entry)
    rich.print("[green]Added.[/]")


@app.command(name="list")
def list_entries(
    kind: str = typer.Option("", "--kind", help="Filter by entry kind"),
) -> None:
    """List recent devlog entries."""
    store = get_storage()
    entries = store.load()
    if kind:
        k = validate_kind(kind)
        entries = filter_entries(entries, by_kind(k))
    for e in entries:
        rich.print(f"[bold]{e['kind']:10}[/] {e['title']}")


if __name__ == "__main__":
    app()
