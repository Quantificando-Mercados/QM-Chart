# Comprueba que los valores públicos de enumeraciones se mantengan estables.

from qm_chart.core.enums import ChartType, ExportFormat


def test_chart_type_values() -> None:
    """Valida valores serializados de tipos de gráficos representativos."""

    assert ChartType.LINE.value == "line"
    assert ChartType.CANDLESTICK.value == "candlestick"


def test_export_format_values() -> None:
    """Valida valores serializados de formatos de exportación principales."""

    assert ExportFormat.HTML.value == "html"
    assert ExportFormat.JSON.value == "json"
