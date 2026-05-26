# Comprueba el flujo completo del motor de renderizado y sus salidas.

from __future__ import annotations

from pathlib import Path

from qm_chart.render.engine import ChartRenderEngine


def test_render_engine_outputs_html_and_metadata(
    examples_dir: Path, tmp_path: Path
) -> None:
    """Valida que ChartRenderEngine renderice HTML, metadatos y datos de resultado."""

    result = ChartRenderEngine().render(
        examples_dir / "configs" / "line_chart.json",
        output_dir=tmp_path,
        formats=["html", "json"],
    )

    assert result.output_paths["html"].exists()
    assert result.output_paths["json"].exists()
    assert result.metadata["chart_type"] == "line"
