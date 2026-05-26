"""Contexto de renderizado."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RenderContext:
    """Opciones de renderizado en tiempo de ejecución que no pertenecen a la configuración del gráfico."""

    working_dir: Path
    output_dir: Path | None = None
    strict_mode: bool = False
    overwrite: bool = True
