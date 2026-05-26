from qm_chart.core.config import ThemeConfig
from qm_chart.themes.registry import default_theme_registry


def test_theme_override() -> None:
    theme = default_theme_registry().resolve(
        ThemeConfig(name="default_light", primary_color="#000000")
    )

    assert theme.primary_color == "#000000"
