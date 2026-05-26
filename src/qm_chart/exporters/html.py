"""Exportador HTML."""

from pathlib import Path

import plotly.graph_objects as go

from qm_chart.core.errors import ExportError
from qm_chart.utils.paths import ensure_parent


def export_html(figure: go.Figure, path: str | Path) -> Path:
    """Exporta una figura de Plotly como archivo HTML interactivo."""

    output_path = ensure_parent(path)
    try:
        figure.write_html(output_path, include_plotlyjs="cdn", full_html=True)
    except Exception as exc:  # noqa: BLE001 - normaliza errores del exportador.
        raise ExportError(f"No se pudo exportar HTML a {output_path}") from exc
    return output_path
