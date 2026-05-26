# Comprueba que el exportador HTML escriba una figura Plotly interactiva.

from pathlib import Path

import plotly.graph_objects as go

from qm_chart.exporters.html import export_html


def test_html_export(tmp_path: Path) -> None:
    """Valida que export_html cree un archivo HTML con contenido de Plotly."""

    path = export_html(
        go.Figure(data=[go.Scatter(x=[1], y=[2])]), tmp_path / "chart.html"
    )

    assert path.exists()
    assert "plotly" in path.read_text(encoding="utf-8").lower()
