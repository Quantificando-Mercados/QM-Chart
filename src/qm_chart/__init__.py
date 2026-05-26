"""API pública de QM Chart."""

from qm_chart._version import __version__
from qm_chart.render.engine import load_chart_config, render_chart, validate_config
from qm_chart.render.result import RenderResult

__all__ = [
    "__version__",
    "RenderResult",
    "load_chart_config",
    "render_chart",
    "validate_config",
]
