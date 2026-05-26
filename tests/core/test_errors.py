# Comprueba la jerarquía base de excepciones personalizadas del paquete.

from qm_chart.core.errors import ConfigurationError, QMChartError


def test_custom_errors_inherit_base() -> None:
    """Valida que ConfigurationError herede de QMChartError."""

    assert issubclass(ConfigurationError, QMChartError)
