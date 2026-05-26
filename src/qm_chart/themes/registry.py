"""Registro de temas."""

from __future__ import annotations

from dataclasses import dataclass, field

from qm_chart.core.config import ThemeConfig
from qm_chart.core.errors import ThemeNotFoundError
from qm_chart.themes.base import Theme
from qm_chart.themes.default_dark import THEME as DEFAULT_DARK_THEME
from qm_chart.themes.default_light import THEME as DEFAULT_LIGHT_THEME
from qm_chart.themes.financial_dark import THEME as FINANCIAL_DARK_THEME
from qm_chart.themes.financial_light import THEME as FINANCIAL_LIGHT_THEME
from qm_chart.themes.qm_dark import THEME as QM_DARK_THEME
from qm_chart.utils.serialization import enum_value


@dataclass
class ThemeRegistry:
    """Registro de temas disponibles."""

    themes: dict[str, Theme] = field(default_factory=dict)

    def register(self, theme: Theme) -> None:
        """Registra un tema por nombre."""

        self.themes[theme.name] = theme

    def get(self, name: str) -> Theme:
        """Devuelve un tema registrado."""

        try:
            return self.themes[name]
        except KeyError as exc:
            available = ", ".join(sorted(self.themes))
            raise ThemeNotFoundError(
                f"No se encontró el tema '{name}'. Disponibles: {available}"
            ) from exc

    def resolve(self, config: ThemeConfig | None = None) -> Theme:
        """Resuelve un tema y aplica sobrescrituras opcionales de configuración."""

        if config is None:
            return self.get("default_light")
        name = enum_value(config.name)
        return self.get(name).with_overrides(config)

    def names(self) -> list[str]:
        """Devuelve los nombres de temas registrados."""

        return sorted(self.themes)


def default_theme_registry() -> ThemeRegistry:
    """Crea un registro con temas integrados."""

    registry = ThemeRegistry()
    for theme in (
        DEFAULT_LIGHT_THEME,
        DEFAULT_DARK_THEME,
        FINANCIAL_LIGHT_THEME,
        FINANCIAL_DARK_THEME,
        QM_DARK_THEME,
    ):
        registry.register(theme)
    return registry
