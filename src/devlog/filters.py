# src/devlog/filters.py
from collections.abc import Callable

from devlog.models import Entry, EntryKind

EntryFilter = Callable[[Entry], bool]


def by_kind(kind: EntryKind) -> EntryFilter:
    def _filter(entry: Entry) -> bool:
        return entry["kind"] == kind

    return _filter


def compose_filters(
    *filters: EntryFilter,
) -> EntryFilter:
    def _combined(entry: Entry) -> bool:
        return all(f(entry) for f in filters)

    return _combined


def filter_entries(
    entries: list[Entry],
    predicate: EntryFilter,
) -> list[Entry]:
    return [e for e in entries if predicate(e)]
