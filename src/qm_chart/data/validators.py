"""Ayudantes de validación de datos."""

from __future__ import annotations

import pandas as pd

from qm_chart.core.config import ChartConfig
from qm_chart.core.enums import ChartType
from qm_chart.core.errors import MissingColumnError


def require_columns(data: pd.DataFrame, columns: list[str]) -> None:
    """Lanza MissingColumnError cuando faltan columnas requeridas."""

    missing = [column for column in columns if column and column not in data.columns]
    if missing:
        raise MissingColumnError(
            f"Faltan columnas de datos requeridas: {', '.join(missing)}"
        )


def _mapping_columns(config: ChartConfig) -> list[str]:
    mapping = config.mapping
    columns: list[str] = []
    for value in (
        mapping.x,
        mapping.color,
        mapping.size,
        mapping.text,
        mapping.category,
        mapping.open,
        mapping.high,
        mapping.low,
        mapping.close,
        mapping.index,
        mapping.columns,
    ):
        if value:
            columns.append(value)

    for maybe_list in (mapping.y, mapping.values):
        if isinstance(maybe_list, list):
            columns.extend(maybe_list)
        elif maybe_list:
            columns.append(maybe_list)

    if config.chart_type is ChartType.TABLE and mapping.values is None:
        return []
    return list(dict.fromkeys(columns))


def validate_mapping_columns(data: pd.DataFrame, config: ChartConfig) -> None:
    """Valida que los mapeos configurados referencien columnas presentes en los datos."""

    require_columns(data, _mapping_columns(config))
