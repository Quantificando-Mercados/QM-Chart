"""Tema financiero oscuro."""

from qm_chart.themes.base import Theme

THEME = Theme(
    name="financial_dark",
    font_family="IBM Plex Sans, Arial, sans-serif",
    background_color="#0b1120",
    paper_color="#020617",
    text_color="#e2e8f0",
    primary_color="#38bdf8",
    secondary_color="#22c55e",
    accent_color="#f59e0b",
    grid_color="#1e293b",
    color_sequence=["#38bdf8", "#22c55e", "#f59e0b", "#f43f5e", "#c084fc", "#14b8a6"],
)
