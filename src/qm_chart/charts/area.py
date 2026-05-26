"""Constructor de gráficos de área."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from qm_chart.charts.base import BaseChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme


class AreaChartBuilder(BaseChartBuilder):
    """Construye gráficos de área."""

    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        mapping = config.mapping
        return px.area(
            data,
            x=mapping.x,
            y=mapping.y,
            color=mapping.color,
            color_discrete_sequence=theme.color_sequence,
        )
