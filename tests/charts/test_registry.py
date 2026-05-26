from qm_chart.charts.registry import default_chart_registry
from qm_chart.core.enums import ChartType


def test_default_registry_contains_core_charts() -> None:
    registry = default_chart_registry()

    assert registry.get_builder(ChartType.LINE)
    assert "candlestick" in registry.chart_types()
