"""Configuración de Sphinx para QM Chart."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

project = "QM Chart"
author = "Quantificando Mercados"
copyright = "2026, Quantificando Mercados"
release = "0.1.1"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx_autodoc_typehints",
    "myst_parser",
]

templates_path = ["_templates"]
exclude_patterns: list[str] = []
html_theme = "alabaster"
html_static_path = ["_static"]
html_css_files = ["qm-brand.css"]
html_theme_options = {
    "description": "Documentación técnica",
    "github_user": "quantificando-mercados",
    "github_repo": "qm-chart",
    "github_button": False,
    "show_powered_by": False,
}
autodoc_typehints = "description"
suppress_warnings = ["sphinx_autodoc_typehints.forward_reference"]
