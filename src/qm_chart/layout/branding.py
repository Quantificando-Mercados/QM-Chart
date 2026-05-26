"""Ayudantes genéricos opcionales de marca."""

import plotly.graph_objects as go

from qm_chart.core.config import ChartConfig


def apply_branding(figure: go.Figure, config: ChartConfig) -> go.Figure:
    """Aplica una marca de agua opcional y un pie de fuente.

    Pendiente: agregar soporte de imagen de logo cuando se finalicen las reglas de manejo de recursos.
    """

    branding = config.layout.branding or {}
    annotations = list(figure.layout.annotations or [])

    watermark = branding.get("watermark")
    if watermark:
        annotations.append(
            {
                "text": str(watermark),
                "xref": "paper",
                "yref": "paper",
                "x": 0.5,
                "y": 0.5,
                "showarrow": False,
                "font": {"size": 40, "color": "rgba(128,128,128,0.18)"},
                "textangle": -25,
            }
        )

    source_footer = branding.get("source_footer") or config.metadata.source
    if source_footer:
        annotations.append(
            {
                "text": f"Fuente: {source_footer}",
                "xref": "paper",
                "yref": "paper",
                "x": 0,
                "y": -0.16,
                "showarrow": False,
                "font": {"size": 11},
                "xanchor": "left",
            }
        )

    if annotations:
        figure.update_layout(annotations=annotations)
    return figure
