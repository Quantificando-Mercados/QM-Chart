"""Ayudantes de diseño de títulos."""

import plotly.graph_objects as go

from qm_chart.core.config import ChartConfig


def apply_titles(figure: go.Figure, config: ChartConfig) -> go.Figure:
    """Aplica título y subtítulo del gráfico."""

    title = config.title
    if config.subtitle:
        title = f"{config.title}<br><sup>{config.subtitle}</sup>"
    figure.update_layout(title={"text": title, "x": 0.02, "xanchor": "left"})
    return figure
