# src/devlog/json_storage.py
import json
from pathlib import Path

from devlog.models import Entry


class JsonStorage:
    def __init__(self, path: Path) -> None:
        self._path = path
        self._path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> list[Entry]:
        if not self._path.exists():
            return []
        with open(self._path) as f:
            raw = json.load(f)
        return raw  # type: ignore[no-any-return]

    def save(self, entries: list[Entry]) -> None:
        with open(self._path, "w") as f:
            json.dump(list(entries), f, indent=2)

    def append(self, entry: Entry) -> None:
        entries = self.load()
        entries.append(entry)
        self.save(entries)
