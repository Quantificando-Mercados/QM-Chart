"""Enumeraciones compartidas de QM Chart."""

from enum import StrEnum


class ChartType(StrEnum):
    """Constructores de gráficos compatibles."""

    LINE = "line"
    BAR = "bar"
    SCATTER = "scatter"
    AREA = "area"
    HISTOGRAM = "histogram"
    HEATMAP = "heatmap"
    CANDLESTICK = "candlestick"
    WATERFALL = "waterfall"
    TABLE = "table"


class ExportFormat(StrEnum):
    """Formatos de salida de renderizado compatibles."""

    HTML = "html"
    PNG = "png"
    SVG = "svg"
    JSON = "json"


class DataSourceType(StrEnum):
    """Tipos de origen de datos compatibles."""

    CSV = "csv"
    EXCEL = "excel"
    JSON = "json"
    INLINE = "inline"


class Orientation(StrEnum):
    """Orientación del gráfico."""

    VERTICAL = "v"
    HORIZONTAL = "h"


class ThemeName(StrEnum):
    """Nombres de temas integrados."""

    DEFAULT_LIGHT = "default_light"
    DEFAULT_DARK = "default_dark"
    FINANCIAL_LIGHT = "financial_light"
    FINANCIAL_DARK = "financial_dark"
    QM_DARK = "qm_dark"


class AxisScale(StrEnum):
    """Valores de escala de ejes compatibles con Plotly."""

    LINEAR = "linear"
    LOG = "log"
    DATE = "date"
    CATEGORY = "category"


class AggregationMethod(StrEnum):
    """Métodos de agregación simple compatibles."""

    SUM = "sum"
    MEAN = "mean"
    MEDIAN = "median"
    MIN = "min"
    MAX = "max"
    COUNT = "count"


class SortOrder(StrEnum):
    """Dirección de ordenamiento."""

    ASCENDING = "ascending"
    DESCENDING = "descending"


class LegendPosition(StrEnum):
    """Posiciones de leyenda con nombre."""

    RIGHT = "right"
    LEFT = "left"
    TOP = "top"
    BOTTOM = "bottom"
    NONE = "none"


class OutputFormat(StrEnum):
    """Enumeración alias para futuras distinciones de flujos de salida."""

    HTML = "html"
    PNG = "png"
    SVG = "svg"
    JSON = "json"
