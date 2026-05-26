"""Preajuste oscuro opcional inspirado en QM."""

from qm_chart.themes.base import Theme

THEME = Theme(
    name="qm_dark",
    font_family="Inter, IBM Plex Sans, Arial, sans-serif",
    background_color="#060b12",
    paper_color="#020617",
    text_color="#edf6ff",
    primary_color="#00d4ff",
    secondary_color="#31d07f",
    accent_color="#ffb020",
    grid_color="#173044",
    color_sequence=["#00d4ff", "#31d07f", "#ffb020", "#ff5c7a", "#9d7dff", "#4ade80"],
)
