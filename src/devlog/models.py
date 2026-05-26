# src/devlog/models.py
from typing import Literal, TypedDict, get_args

EntryKind = Literal["feature", "bug", "refactor", "note"]

VALID_KINDS: tuple[str, ...] = get_args(EntryKind)


class Entry(TypedDict):
    id: str
    title: str
    timestamp: str
    kind: EntryKind
    tags: list[str]
    body: str
