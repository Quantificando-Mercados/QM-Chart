"""Ayudantes de rutas."""

from __future__ import annotations

import re
from pathlib import Path


def resolve_path(path: str | Path, base_dir: str | Path | None = None) -> Path:
    """Resuelve una ruta contra un directorio base cuando es relativa."""

    candidate = Path(path).expanduser()
    if candidate.is_absolute():
        return candidate
    base = Path(base_dir).expanduser() if base_dir is not None else Path.cwd()
    return (base / candidate).resolve()


def slugify(value: str, fallback: str = "chart") -> str:
    """Convierte un valor similar a título en un slug apto para el sistema de archivos."""

    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or fallback


def ensure_parent(path: str | Path) -> Path:
    """Crea el directorio padre de una ruta y devuelve la ruta."""

    resolved = Path(path)
    resolved.parent.mkdir(parents=True, exist_ok=True)
    return resolved
