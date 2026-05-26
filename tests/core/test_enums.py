from qm_chart.core.enums import ChartType, ExportFormat


def test_chart_type_values() -> None:
    assert ChartType.LINE.value == "line"
    assert ChartType.CANDLESTICK.value == "candlestick"


def test_export_format_values() -> None:
    assert ExportFormat.HTML.value == "html"
    assert ExportFormat.JSON.value == "json"
