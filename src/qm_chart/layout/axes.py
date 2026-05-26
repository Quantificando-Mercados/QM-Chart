"""Ayudantes de diseño de ejes."""

import plotly.graph_objects as go

from qm_chart.core.config import ChartConfig
from qm_chart.utils.serialization import enum_value


def apply_axes(figure: go.Figure, config: ChartConfig) -> go.Figure:
    """Aplica títulos y tipos de ejes."""

    layout = config.layout
    xaxis: dict[str, object] = {}
    yaxis: dict[str, object] = {}

    if layout.xaxis_title:
        xaxis["title_text"] = layout.xaxis_title
    if layout.yaxis_title:
        yaxis["title_text"] = layout.yaxis_title
    if layout.xaxis_type:
        xaxis["type"] = enum_value(layout.xaxis_type)
    if layout.yaxis_type:
        yaxis["type"] = enum_value(layout.yaxis_type)

    if xaxis:
        figure.update_xaxes(**xaxis)
    if yaxis:
        figure.update_yaxes(**yaxis)
    return figure
