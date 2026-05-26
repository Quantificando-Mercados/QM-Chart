"""Exportador de imágenes rasterizadas."""

from pathlib import Path

import plotly.graph_objects as go

from qm_chart.core.errors import ExportError
from qm_chart.utils.paths import ensure_parent


def export_png(
    figure: go.Figure,
    path: str | Path,
    *,
    scale: float = 2.0,
    width: int | None = None,
    height: int | None = None,
) -> Path:
    """Exporta una figura de Plotly como PNG usando Kaleido."""

    output_path = ensure_parent(path)
    try:
        figure.write_image(
            output_path, format="png", scale=scale, width=width, height=height
        )
    except Exception as exc:  # noqa: BLE001 - normaliza errores del exportador.
        raise ExportError(
            "No se pudo exportar PNG. Asegura que kaleido y sus dependencias de tiempo de ejecución estén instaladas."
        ) from exc
    return output_path
