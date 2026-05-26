"""Tema claro predeterminado."""

from qm_chart.themes.base import Theme

THEME = Theme(
    name="default_light",
    font_family="Inter, Arial, sans-serif",
    background_color="#ffffff",
    paper_color="#ffffff",
    text_color="#1f2937",
    primary_color="#2563eb",
    secondary_color="#10b981",
    accent_color="#f59e0b",
    grid_color="#e5e7eb",
    color_sequence=["#2563eb", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6", "#06b6d4"],
)
