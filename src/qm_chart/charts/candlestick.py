"""Constructor de gráficos de velas."""

import pandas as pd
import plotly.graph_objects as go

from qm_chart.charts.base import BaseChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme


class CandlestickChartBuilder(BaseChartBuilder):
    """Construye gráficos de velas."""

    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        mapping = config.mapping
        return go.Figure(
            data=[
                go.Candlestick(
                    x=data[mapping.x],
                    open=data[mapping.open],
                    high=data[mapping.high],
                    low=data[mapping.low],
                    close=data[mapping.close],
                    increasing_line_color=theme.secondary_color,
                    decreasing_line_color="#ef4444",
                )
            ]
        )
