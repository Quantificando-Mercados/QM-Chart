"""Modelo de resultado de renderizado."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import plotly.graph_objects as go


@dataclass
class RenderResult:
    """Resultado devuelto por el renderizado de un gráfico."""

    figure: go.Figure
    output_paths: dict[str, Path] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
