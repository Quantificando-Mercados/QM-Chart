"""Constructor de tablas."""

import pandas as pd
import plotly.graph_objects as go

from qm_chart.charts.base import BaseChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme


class TableChartBuilder(BaseChartBuilder):
    """Construye figuras de tabla."""

    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        mapping = config.mapping
        if isinstance(mapping.values, list):
            columns = mapping.values
        elif isinstance(mapping.values, str):
            columns = [mapping.values]
        else:
            columns = list(data.columns)

        return go.Figure(
            data=[
                go.Table(
                    header={
                        "values": columns,
                        "fill_color": theme.primary_color,
                        "font": {"color": theme.paper_color},
                        "align": "left",
                    },
                    cells={
                        "values": [data[column].tolist() for column in columns],
                        "fill_color": theme.paper_color,
                        "font": {"color": theme.text_color},
                        "align": "left",
                    },
                )
            ]
        )
