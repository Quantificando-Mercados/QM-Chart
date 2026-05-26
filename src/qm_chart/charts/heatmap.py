"""Constructor de mapas de calor."""

import pandas as pd
import plotly.graph_objects as go

from qm_chart.charts.base import BaseChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme


class HeatmapChartBuilder(BaseChartBuilder):
    """Construye mapas de calor."""

    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        mapping = config.mapping
        row = mapping.index or mapping.y
        column = mapping.columns or mapping.x
        values = (
            mapping.values[0] if isinstance(mapping.values, list) else mapping.values
        )
        pivot = data.pivot_table(
            index=row, columns=column, values=values, aggfunc="mean"
        )
        return go.Figure(
            data=[
                go.Heatmap(
                    z=pivot.values,
                    x=[str(item) for item in pivot.columns],
                    y=[str(item) for item in pivot.index],
                    colorscale=[
                        [0, theme.background_color],
                        [0.5, theme.secondary_color],
                        [1, theme.accent_color],
                    ],
                )
            ]
        )
