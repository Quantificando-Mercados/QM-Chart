# Comprueba que el comando CLI de validación acepte una configuración de ejemplo.

from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from qm_chart.cli.app import app


def test_cli_validate(examples_dir: Path) -> None:
    """Valida que `qm-chart validate` termine correctamente para un ejemplo válido."""

    result = CliRunner().invoke(
        app, ["validate", str(examples_dir / "configs" / "line_chart.json")]
    )

    assert result.exit_code == 0
    assert "La configuración es válida" in result.output
