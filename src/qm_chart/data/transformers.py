"""Transformaciones pequeñas de DataFrame usadas por la primera versión de QM Chart."""

from __future__ import annotations

from typing import Any

import pandas as pd

from qm_chart.core.enums import AggregationMethod, SortOrder
from qm_chart.core.errors import DataValidationError


def select_columns(data: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Devuelve un DataFrame con un conjunto seleccionado de columnas."""

    missing = [column for column in columns if column not in data.columns]
    if missing:
        raise DataValidationError(
            f"No se pueden seleccionar columnas faltantes: {', '.join(missing)}"
        )
    return data.loc[:, columns].copy()


def rename_columns(data: pd.DataFrame, columns: dict[str, str]) -> pd.DataFrame:
    """Renombra columnas de un DataFrame."""

    return data.rename(columns=columns)


def filter_rows(
    data: pd.DataFrame, field: str, operator: str, value: Any
) -> pd.DataFrame:
    """Filtra filas con un conjunto pequeño de operadores comunes."""

    if field not in data.columns:
        raise DataValidationError(
            f"No se puede filtrar por una columna faltante: {field}"
        )

    series = data[field]
    if operator in {"eq", "=="}:
        mask = series == value
    elif operator in {"ne", "!="}:
        mask = series != value
    elif operator in {"gt", ">"}:
        mask = series > value
    elif operator in {"gte", ">="}:
        mask = series >= value
    elif operator in {"lt", "<"}:
        mask = series < value
    elif operator in {"lte", "<="}:
        mask = series <= value
    elif operator == "in":
        mask = series.isin(value if isinstance(value, list) else [value])
    elif operator == "not_in":
        mask = ~series.isin(value if isinstance(value, list) else [value])
    elif operator == "contains":
        mask = series.astype(str).str.contains(str(value), na=False)
    else:
        raise DataValidationError(f"Operador de filtro no compatible: {operator}")
    return data.loc[mask].copy()


def apply_filters(data: pd.DataFrame, filters: list[dict[str, Any]]) -> pd.DataFrame:
    """Aplica filtros configurados en orden."""

    result = data
    for filter_config in filters:
        result = filter_rows(
            result,
            field=str(filter_config.get("field")),
            operator=str(filter_config.get("operator", "eq")),
            value=filter_config.get("value"),
        )
    return result


def sort_data(
    data: pd.DataFrame,
    by: str | list[str],
    order: SortOrder | str = SortOrder.ASCENDING,
) -> pd.DataFrame:
    """Ordena datos por una o más columnas."""

    columns = [by] if isinstance(by, str) else by
    missing = [column for column in columns if column not in data.columns]
    if missing:
        raise DataValidationError(
            f"No se puede ordenar por columnas faltantes: {', '.join(missing)}"
        )
    descending = (
        order == SortOrder.DESCENDING or str(order) == SortOrder.DESCENDING.value
    )
    return data.sort_values(columns, ascending=not descending)


def aggregate_data(
    data: pd.DataFrame,
    *,
    group_by: str | list[str],
    values: str | list[str],
    method: AggregationMethod | str = AggregationMethod.SUM,
) -> pd.DataFrame:
    """Agrega datos con una operación groupby simple."""

    group_columns = [group_by] if isinstance(group_by, str) else group_by
    value_columns = [values] if isinstance(values, str) else values
    agg_name = method.value if isinstance(method, AggregationMethod) else str(method)
    try:
        grouped = data.groupby(group_columns, dropna=False)[value_columns].agg(agg_name)
    except Exception as exc:  # noqa: BLE001 - normaliza errores de transformación.
        raise DataValidationError(
            f"No se pudieron agregar datos con el método '{agg_name}'."
        ) from exc
    return grouped.reset_index()


def apply_transformations(
    data: pd.DataFrame, transformations: list[dict[str, Any]]
) -> pd.DataFrame:
    """Aplica diccionarios de transformación simples.

    Pendiente: convertir esto en configuraciones de transformación tipadas cuando se estabilicen los primeros flujos de usuario.
    """

    result = data
    for transformation in transformations:
        transform_type = transformation.get("type")
        if transform_type == "select_columns":
            result = select_columns(result, list(transformation.get("columns", [])))
        elif transform_type == "rename_columns":
            result = rename_columns(result, dict(transformation.get("columns", {})))
        elif transform_type == "filter_rows":
            result = filter_rows(
                result,
                field=str(transformation.get("field")),
                operator=str(transformation.get("operator", "eq")),
                value=transformation.get("value"),
            )
        elif transform_type == "sort_data":
            result = sort_data(
                result,
                by=transformation.get("by", []),
                order=transformation.get("order", SortOrder.ASCENDING),
            )
        elif transform_type == "aggregate_data":
            result = aggregate_data(
                result,
                group_by=transformation.get("group_by", []),
                values=transformation.get("values", []),
                method=transformation.get("method", AggregationMethod.SUM),
            )
        else:
            raise DataValidationError(
                f"Tipo de transformación no compatible: {transform_type}"
            )
    return result
