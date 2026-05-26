"""Ayudantes de validación."""

from collections.abc import Iterable


def as_list(value: object | Iterable[object] | None) -> list[object]:
    """Normaliza valores opcionales escalares o de lista a una lista."""

    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, Iterable):
        return list(value)
    return [value]
