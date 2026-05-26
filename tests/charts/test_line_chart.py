# Comprueba que el constructor de gráficos de líneas produzca una figura Plotly básica.

from __future__ import annotations

import pandas as pd

from qm_chart.charts.line import LineChartBuilder
from qm_chart.core.config import ChartConfig
from qm_chart.themes.registry import default_theme_registry


def test_line_chart_builder() -> None:
    """Valida que LineChartBuilder cree una figura con una serie de datos."""

    config = ChartConfig.model_validate(
        {
            "chart_type": "line",
            "title": "Líneas",
            "data": {"source_type": "inline", "inline_data": [{"x": 1, "y": 2}]},
            "mapping": {"x": "x", "y": "y"},
        }
    )
    data = pd.DataFrame({"x": [1, 2], "y": [2, 3]})
    theme = default_theme_registry().resolve(config.theme)

    figure = LineChartBuilder().build(data, config, theme)

    assert len(figure.data) == 1
