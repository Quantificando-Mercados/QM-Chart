# Comprueba que el comando CLI de renderizado genere los archivos de salida esperados.

from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from qm_chart.cli.app import app


def test_cli_render(examples_dir: Path, tmp_path: Path) -> None:
    """Valida que `qm-chart render` escriba HTML y metadatos JSON."""

    result = CliRunner().invoke(
        app,
        [
            "render",
            str(examples_dir / "configs" / "line_chart.json"),
            "--output-dir",
            str(tmp_path),
            "--format",
            "html",
            "--format",
            "json",
        ],
    )

    assert result.exit_code == 0
    assert (tmp_path / "line_chart.html").exists()
    assert (tmp_path / "line_chart.metadata.json").exists()
