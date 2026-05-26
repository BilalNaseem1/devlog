# src/devlog/storage.py
from typing import Protocol

from devlog.models import Entry


class Storage(Protocol):
    def load(self) -> list[Entry]:
        pass

    def save(self, entries: list[Entry]) -> None:
        pass

    def append(self, entry: Entry) -> None:
        pass
