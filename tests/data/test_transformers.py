# Comprueba transformaciones básicas de DataFrame usadas por el flujo de datos.

import pandas as pd

from qm_chart.data.transformers import aggregate_data, filter_rows, sort_data


def test_filter_rows() -> None:
    """Valida que filter_rows aplique operadores comparativos simples."""

    data = pd.DataFrame({"x": [1, 2, 3]})

    filtered = filter_rows(data, "x", "gt", 1)

    assert filtered["x"].tolist() == [2, 3]


def test_sort_data_descending() -> None:
    """Valida que sort_data ordene datos en forma descendente."""

    data = pd.DataFrame({"x": [1, 3, 2]})

    sorted_data = sort_data(data, "x", "descending")

    assert sorted_data["x"].tolist() == [3, 2, 1]


def test_aggregate_data() -> None:
    """Valida que aggregate_data agrupe y sume valores por categoría."""

    data = pd.DataFrame({"group": ["a", "a", "b"], "value": [1, 2, 3]})

    aggregated = aggregate_data(data, group_by="group", values="value", method="sum")

    assert aggregated.loc[aggregated["group"] == "a", "value"].iloc[0] == 3
