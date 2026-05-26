# src/devlog/utils.py


def first[T](items: list[T]) -> T | None:
    """Return the first item, or None if empty."""
    return items[0] if items else None
