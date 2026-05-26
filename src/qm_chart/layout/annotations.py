"""Ayudantes de anotaciones."""

import plotly.graph_objects as go

from qm_chart.core.config import ChartConfig


def apply_annotations(figure: go.Figure, config: ChartConfig) -> go.Figure:
    """Aplica las anotaciones de Plotly configuradas."""

    if config.layout.annotations:
        figure.update_layout(annotations=config.layout.annotations)
    return figure
