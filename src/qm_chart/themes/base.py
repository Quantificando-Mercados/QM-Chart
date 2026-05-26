"""Primitivas de temas."""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any

import plotly.graph_objects as go

from qm_chart.core.config import ThemeConfig


@dataclass(frozen=True)
class Theme:
    """Valores de estilo visual aplicados a figuras de Plotly."""

    name: str
    font_family: str
    background_color: str
    paper_color: str
    text_color: str
    primary_color: str
    secondary_color: str
    accent_color: str
    grid_color: str
    color_sequence: list[str]

    def with_overrides(self, config: ThemeConfig | None = None) -> Theme:
        """Devuelve una copia de este tema con sobrescrituras de configuración aplicadas."""

        if config is None:
            return self
        overrides: dict[str, Any] = {}
        for field_name in (
            "font_family",
            "background_color",
            "paper_color",
            "primary_color",
            "secondary_color",
            "accent_color",
            "grid_color",
            "text_color",
            "color_sequence",
        ):
            value = getattr(config, field_name)
            if value is not None:
                overrides[field_name] = value
        return replace(self, **overrides)

    def apply_to_figure(self, figure: go.Figure) -> go.Figure:
        """Aplica este tema a una figura de Plotly."""

        figure.update_layout(
            font={"family": self.font_family, "color": self.text_color},
            paper_bgcolor=self.paper_color,
            plot_bgcolor=self.background_color,
            colorway=self.color_sequence,
        )
        figure.update_xaxes(gridcolor=self.grid_color, zerolinecolor=self.grid_color)
        figure.update_yaxes(gridcolor=self.grid_color, zerolinecolor=self.grid_color)
        return figure
