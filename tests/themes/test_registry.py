import pytest

from qm_chart.core.errors import ThemeNotFoundError
from qm_chart.themes.registry import default_theme_registry


def test_theme_registry_lists_builtins() -> None:
    names = default_theme_registry().names()

    assert "default_light" in names
    assert "qm_dark" in names


def test_unknown_theme_raises() -> None:
    with pytest.raises(ThemeNotFoundError):
        default_theme_registry().get("missing")
