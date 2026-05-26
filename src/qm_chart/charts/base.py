"""Abstracciones base para constructores de gráficos."""

from __future__ import annotations

from abc import ABC, abstractmethod

import pandas as pd
import plotly.graph_objects as go

from qm_chart.core.config import ChartConfig
from qm_chart.themes.base import Theme


class BaseChartBuilder(ABC):
    """Clase base abstracta para constructores de gráficos."""

    @abstractmethod
    def build(self, data: pd.DataFrame, config: ChartConfig, theme: Theme) -> go.Figure:
        """Construye una figura de Plotly desde datos y configuración de gráfico."""
