"""Excepciones personalizadas usadas por QM Chart."""


class QMChartError(Exception):
    """Excepción base para todos los errores de QM Chart."""


class ConfigurationError(QMChartError):
    """Se lanza cuando la configuración no se puede cargar o interpretar."""


class ConfigValidationError(ConfigurationError):
    """Se lanza cuando la configuración falla la validación de esquema o semántica."""


class DataLoadError(QMChartError):
    """Se lanza cuando los datos no se pueden cargar desde un origen configurado."""


class DataValidationError(QMChartError):
    """Se lanza cuando los datos cargados no cumplen los requisitos del gráfico."""


class ChartRenderError(QMChartError):
    """Se lanza cuando falla un constructor de gráficos."""


class UnsupportedChartTypeError(ChartRenderError):
    """Se lanza cuando no existe un constructor para un tipo de gráfico."""


class ThemeNotFoundError(QMChartError):
    """Se lanza cuando un tema solicitado no está registrado."""


class ExportError(QMChartError):
    """Se lanza cuando falla un exportador de salida."""


class MissingColumnError(DataValidationError):
    """Se lanza cuando a un DataFrame le faltan columnas requeridas."""
