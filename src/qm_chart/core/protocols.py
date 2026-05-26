"""Protocolos centrales para puntos de extensión."""

from typing import Protocol

import pandas as pd
import plotly.graph_objects as go

from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme


class ChartBuilderProtocol(Protocol):
    """Protocolo implementado por constructores de gráficos."""

    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        """Construye y devuelve una figura de Plotly."""
