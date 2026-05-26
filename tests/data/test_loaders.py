from __future__ import annotations

from pathlib import Path

from qm_chart.core.config import DataConfig
from qm_chart.data.loaders import load_csv, load_data_from_config, load_inline_data


def test_load_csv(examples_dir: Path) -> None:
    data = load_csv(examples_dir / "data" / "sample_timeseries.csv", date_columns=["date"])

    assert list(data.columns) == ["date", "value", "benchmark", "category"]
    assert len(data) == 8


def test_load_inline_data() -> None:
    data = load_inline_data([{"x": 1, "y": 2}])

    assert data.loc[0, "x"] == 1


def test_load_data_from_config_inline() -> None:
    config = DataConfig(source_type="inline", inline_data=[{"x": 1, "y": 2}])

    data = load_data_from_config(config)

    assert len(data) == 1
