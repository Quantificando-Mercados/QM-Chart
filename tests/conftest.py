# Define fixtures compartidas para localizar la raíz del proyecto y los ejemplos.

from __future__ import annotations

from pathlib import Path

import pytest


@pytest.fixture
def project_root() -> Path:
    """Devuelve la ruta absoluta a la raíz del proyecto."""

    return Path(__file__).resolve().parents[1]


@pytest.fixture
def examples_dir(project_root: Path) -> Path:
    """Devuelve la ruta al directorio de ejemplos usado por la suite."""

    return project_root / "examples"
