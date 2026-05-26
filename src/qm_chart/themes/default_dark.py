"""Tema oscuro predeterminado."""

from qm_chart.themes.base import Theme

THEME = Theme(
    name="default_dark",
    font_family="Inter, Arial, sans-serif",
    background_color="#111827",
    paper_color="#0f172a",
    text_color="#f8fafc",
    primary_color="#60a5fa",
    secondary_color="#34d399",
    accent_color="#fbbf24",
    grid_color="#334155",
    color_sequence=["#60a5fa", "#34d399", "#fbbf24", "#fb7185", "#a78bfa", "#22d3ee"],
)
