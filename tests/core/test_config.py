# Comprueba la carga y validación de configuraciones JSON/YAML y errores semánticos.

from __future__ import annotations

import json
from pathlib import Path

import pytest

from qm_chart.core.config import ChartConfig
from qm_chart.core.enums import ChartType
from qm_chart.core.errors import ConfigValidationError, MissingColumnError
from qm_chart.render.engine import load_chart_config, validate_config


def test_config_loading_from_json(examples_dir: Path) -> None:
    """Valida que una configuración JSON de ejemplo se cargue como ChartConfig."""

    config = load_chart_config(examples_dir / "configs" / "line_chart.json")

    assert isinstance(config, ChartConfig)
    assert config.chart_type is ChartType.LINE
    assert config.mapping.x == "date"


def test_config_loading_from_yaml(examples_dir: Path) -> None:
    """Valida que una configuración YAML de ejemplo preserve tipo de gráfico y tema."""

    config = load_chart_config(examples_dir / "configs" / "themed_chart.yaml")

    assert config.chart_type is ChartType.LINE
    assert config.theme.name == "qm_dark"


def test_invalid_chart_type(tmp_path: Path) -> None:
    """Valida que un tipo de gráfico desconocido produzca un error de configuración."""

    path = tmp_path / "invalid.json"
    path.write_text(
        json.dumps(
            {
                "chart_type": "bubble",
                "title": "Inválido",
                "data": {"source_type": "inline", "inline_data": [{"x": 1, "y": 2}]},
                "mapping": {"x": "x", "y": "y"},
            }
        ),
        encoding="utf-8",
    )

    with pytest.raises(ConfigValidationError):
        load_chart_config(path)


def test_missing_column_validation(tmp_path: Path) -> None:
    """Valida que se reporte un error cuando el mapeo referencia columnas ausentes."""

    data_path = tmp_path / "data.csv"
    data_path.write_text("x,y\n1,2\n", encoding="utf-8")
    config_path = tmp_path / "config.json"
    config_path.write_text(
        json.dumps(
            {
                "chart_type": "line",
                "title": "Columna Faltante",
                "data": {"source": "data.csv", "source_type": "csv"},
                "mapping": {"x": "x", "y": "missing"},
            }
        ),
        encoding="utf-8",
    )

    with pytest.raises(MissingColumnError):
        validate_config(config_path)
