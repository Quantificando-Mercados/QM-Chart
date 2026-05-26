"""Constructor de gráficos de barras."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from qm_chart.charts.base import BaseChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme
from qm_chart.utils.serialization import enum_value


class BarChartBuilder(BaseChartBuilder):
    """Construye gráficos de barras."""

    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        mapping = config.mapping
        figure = px.bar(
            data,
            x=mapping.x,
            y=mapping.y,
            color=mapping.color,
            text=mapping.text,
            orientation=enum_value(mapping.orientation),
            color_discrete_sequence=theme.color_sequence,
        )
        if not mapping.color:
            figure.update_traces(marker={"color": theme.primary_color})
        return figure
