"""Cargadores de datos para QM Chart."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from qm_chart.core.config import DataConfig
from qm_chart.core.enums import DataSourceType
from qm_chart.core.errors import DataLoadError
from qm_chart.data.transformers import apply_filters, apply_transformations
from qm_chart.utils.paths import resolve_path


def load_csv(
    path: str | Path,
    *,
    date_columns: list[str] | None = None,
    parse_dates: bool = True,
) -> pd.DataFrame:
    """Carga un archivo CSV en un DataFrame."""

    try:
        parse_dates_arg = date_columns if parse_dates and date_columns else None
        return pd.read_csv(path, parse_dates=parse_dates_arg)
    except Exception as exc:  # noqa: BLE001 - normaliza errores del cargador.
        raise DataLoadError(f"No se pudieron cargar datos CSV desde {path}") from exc


def load_excel(
    path: str | Path,
    *,
    sheet_name: str | int | None = None,
    date_columns: list[str] | None = None,
    parse_dates: bool = True,
) -> pd.DataFrame:
    """Carga una hoja de Excel en un DataFrame."""

    try:
        parse_dates_arg = date_columns if parse_dates and date_columns else None
        return pd.read_excel(
            path, sheet_name=sheet_name or 0, parse_dates=parse_dates_arg
        )
    except Exception as exc:  # noqa: BLE001 - normaliza errores del cargador.
        raise DataLoadError(f"No se pudieron cargar datos Excel desde {path}") from exc


def load_json(path: str | Path) -> pd.DataFrame:
    """Carga registros JSON en un DataFrame."""

    try:
        raw = pd.read_json(path)
        if isinstance(raw, pd.DataFrame):
            return raw
    except ValueError:
        pass

    try:
        import json

        value = json.loads(Path(path).read_text(encoding="utf-8"))
        if isinstance(value, dict) and "data" in value:
            value = value["data"]
        return pd.DataFrame(value)
    except Exception as exc:  # noqa: BLE001 - normaliza errores del cargador.
        raise DataLoadError(f"No se pudieron cargar datos JSON desde {path}") from exc


def load_inline_data(data: list[dict[str, Any]] | dict[str, list[Any]]) -> pd.DataFrame:
    """Carga datos embebidos en la configuración en un DataFrame."""

    try:
        return pd.DataFrame(data)
    except Exception as exc:  # noqa: BLE001 - normaliza errores del cargador.
        raise DataLoadError("No se pudieron cargar datos embebidos.") from exc


def load_data_from_config(
    config: DataConfig, working_dir: str | Path | None = None
) -> pd.DataFrame:
    """Carga y transforma datos desde una DataConfig."""

    if config.source_type is DataSourceType.INLINE:
        inline_data = config.inline_data
        if inline_data is None:
            inline_data = [] if config.source is None else [{"value": config.source}]
        data = load_inline_data(inline_data)
    else:
        if not config.source:
            raise DataLoadError("Falta la ruta del origen de datos.")
        source_path = resolve_path(config.source, working_dir)
        if config.source_type is DataSourceType.CSV:
            data = load_csv(
                source_path,
                date_columns=config.date_columns,
                parse_dates=config.parse_dates,
            )
        elif config.source_type is DataSourceType.EXCEL:
            data = load_excel(
                source_path,
                sheet_name=config.sheet_name,
                date_columns=config.date_columns,
                parse_dates=config.parse_dates,
            )
        elif config.source_type is DataSourceType.JSON:
            data = load_json(source_path)
        else:
            raise DataLoadError(
                f"Tipo de origen de datos no compatible: {config.source_type}"
            )

    data = apply_filters(data, config.filters)
    data = apply_transformations(data, config.transformations)
    return data
