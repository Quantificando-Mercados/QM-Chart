# Comprueba el registro de temas integrados y el manejo de temas inexistentes.

import pytest

from qm_chart.core.errors import ThemeNotFoundError
from qm_chart.themes.registry import default_theme_registry


def test_theme_registry_lists_builtins() -> None:
    """Valida que el registro predeterminado liste temas integrados clave."""

    names = default_theme_registry().names()

    assert "default_light" in names
    assert "qm_dark" in names


def test_unknown_theme_raises() -> None:
    """Valida que solicitar un tema inexistente lance ThemeNotFoundError."""

    with pytest.raises(ThemeNotFoundError):
        default_theme_registry().get("missing")
