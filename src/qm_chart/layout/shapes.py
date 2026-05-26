"""Ayudantes de formas."""

import plotly.graph_objects as go

from qm_chart.core.config import ChartConfig


def apply_shapes(figure: go.Figure, config: ChartConfig) -> go.Figure:
    """Aplica las formas de Plotly configuradas."""

    if config.layout.shapes:
        figure.update_layout(shapes=config.layout.shapes)
    return figure
