"""Exportador de metadatos."""

from pathlib import Path
from typing import Any

from qm_chart.utils.io import write_json
from qm_chart.utils.serialization import to_jsonable


def export_metadata_json(metadata: dict[str, Any], path: str | Path) -> Path:
    """Exporta metadatos de renderizado como JSON."""

    return write_json(path, to_jsonable(metadata))
