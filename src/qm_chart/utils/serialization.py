"""Ayudantes de serialización."""

from enum import Enum
from pathlib import Path
from typing import Any


def to_jsonable(value: Any) -> Any:
    """Convierte objetos comunes de Python en valores aptos para JSON."""

    if isinstance(value, Enum):
        return value.value
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(key): to_jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [to_jsonable(item) for item in value]
    return value


def enum_value(value: Any) -> str:
    """Devuelve el valor de cadena de un objeto similar a enum."""

    return value.value if isinstance(value, Enum) else str(value)
