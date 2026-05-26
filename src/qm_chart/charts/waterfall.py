"""Constructor de gráficos de cascada."""

import pandas as pd
import plotly.graph_objects as go

from qm_chart.charts.base import BaseChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme


class WaterfallChartBuilder(BaseChartBuilder):
    """Construye gráficos de cascada."""

    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        mapping = config.mapping
        return go.Figure(
            data=[
                go.Waterfall(
                    x=data[mapping.x],
                    y=data[mapping.y],
                    connector={"line": {"color": theme.grid_color}},
                    increasing={"marker": {"color": theme.secondary_color}},
                    decreasing={"marker": {"color": "#ef4444"}},
                    totals={"marker": {"color": theme.primary_color}},
                )
            ]
        )
