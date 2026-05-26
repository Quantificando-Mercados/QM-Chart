"""Ayudantes de diseño de leyendas."""

import plotly.graph_objects as go

from qm_chart.core.config import ChartConfig
from qm_chart.core.enums import LegendPosition


def apply_legend(figure: go.Figure, config: ChartConfig) -> go.Figure:
    """Aplica visibilidad y posición de la leyenda."""

    position = config.layout.legend_position
    if position is LegendPosition.NONE or not config.layout.show_legend:
        figure.update_layout(showlegend=False)
        return figure

    settings = {
        LegendPosition.RIGHT: {"x": 1.02, "y": 1, "xanchor": "left", "yanchor": "top"},
        LegendPosition.LEFT: {"x": -0.02, "y": 1, "xanchor": "right", "yanchor": "top"},
        LegendPosition.TOP: {
            "x": 0,
            "y": 1.12,
            "xanchor": "left",
            "yanchor": "bottom",
            "orientation": "h",
        },
        LegendPosition.BOTTOM: {
            "x": 0,
            "y": -0.18,
            "xanchor": "left",
            "yanchor": "top",
            "orientation": "h",
        },
    }
    figure.update_layout(
        showlegend=True, legend=settings.get(position, settings[LegendPosition.RIGHT])
    )
    return figure
