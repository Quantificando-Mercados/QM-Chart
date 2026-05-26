"""Constructor de gráficos de líneas."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from qm_chart.charts.base import BaseChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme


class LineChartBuilder(BaseChartBuilder):
    """Construye gráficos de líneas."""

    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        mapping = config.mapping
        figure = px.line(
            data,
            x=mapping.x,
            y=mapping.y,
            color=mapping.color,
            text=mapping.text,
            color_discrete_sequence=theme.color_sequence,
        )
        if not mapping.color and isinstance(mapping.y, str):
            figure.update_traces(line={"color": theme.primary_color})
        return figure
