# Comprueba que el constructor de gráficos de barras produzca una figura Plotly básica.

from __future__ import annotations

import pandas as pd

from qm_chart.charts.bar import BarChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.registry import default_theme_registry


def test_bar_chart_builder() -> None:
    """Valida que BarChartBuilder cree una figura con una serie de datos."""

    config = ChartConfig.model_validate(
        {
            "chart_type": "bar",
            "title": "Barras",
            "data": {"source_type": "inline", "inline_data": [{"x": "a", "y": 2}]},
            "mapping": {"x": "x", "y": "y"},
        }
    )
    data = pd.DataFrame({"x": ["a", "b"], "y": [2, 3]})
    theme = default_theme_registry().resolve(config.theme)

    figure = BarChartBuilder().build(data, config, theme)

    assert len(figure.data) == 1
