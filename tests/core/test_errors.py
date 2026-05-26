from qm_chart.core.errors import ConfigurationError, QMChartError


def test_custom_errors_inherit_base() -> None:
    assert issubclass(ConfigurationError, QMChartError)
