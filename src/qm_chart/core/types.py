"""Alias de tipos reutilizables."""

from pathlib import Path
from typing import Any, TypeAlias

JSONValue: TypeAlias = str | int | float | bool | None | dict[str, Any] | list[Any]
PathLike: TypeAlias = str | Path
Metadata: TypeAlias = dict[str, JSONValue]
