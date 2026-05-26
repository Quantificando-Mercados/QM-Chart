"""Modelos de configuración Pydantic para QM Chart."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from qm_chart.core.enums import (
    AxisScale,
    ChartType,
    DataSourceType,
    ExportFormat,
    LegendPosition,
    Orientation,
    ThemeName,
)


class QMBaseModel(BaseModel):
    """Modelo base que rechaza campos desconocidos."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True)


class DataConfig(QMBaseModel):
    """Configuración de origen de datos."""

    source: str | None = None
    source_type: DataSourceType
    sheet_name: str | int | None = None
    date_columns: list[str] = Field(default_factory=list)
    parse_dates: bool = True
    filters: list[dict[str, Any]] = Field(default_factory=list)
    transformations: list[dict[str, Any]] = Field(default_factory=list)
    inline_data: list[dict[str, Any]] | dict[str, list[Any]] | None = None

    @model_validator(mode="after")
    def validate_source(self) -> DataConfig:
        """Asegura que los orígenes no embebidos tengan ruta y los embebidos tengan datos."""

        if self.source_type is DataSourceType.INLINE:
            if self.inline_data is None and self.source is None:
                raise ValueError(
                    "Los datos embebidos requieren 'inline_data' o un objeto source."
                )
        elif not self.source:
            raise ValueError(
                f"El origen de datos es requerido para datos '{self.source_type.value}'."
            )
        return self


class MappingConfig(QMBaseModel):
    """Configuración de mapeo de columnas."""

    x: str | None = None
    y: str | list[str] | None = None
    color: str | None = None
    size: str | None = None
    text: str | None = None
    category: str | None = None
    orientation: Orientation = Orientation.VERTICAL
    open: str | None = None
    high: str | None = None
    low: str | None = None
    close: str | None = None
    values: str | list[str] | None = None
    index: str | None = None
    columns: str | None = None


class LayoutConfig(QMBaseModel):
    """Configuración de diseño del gráfico."""

    width: int = Field(default=1000, gt=0)
    height: int = Field(default=600, gt=0)
    template: str | None = None
    xaxis_title: str | None = None
    yaxis_title: str | None = None
    xaxis_type: AxisScale | None = None
    yaxis_type: AxisScale | None = None
    show_legend: bool = True
    legend_position: LegendPosition = LegendPosition.RIGHT
    annotations: list[dict[str, Any]] = Field(default_factory=list)
    shapes: list[dict[str, Any]] = Field(default_factory=list)
    margins: dict[str, int] | None = None
    branding: dict[str, Any] | None = None


class ThemeConfig(QMBaseModel):
    """Selección de tema y sobrescrituras opcionales."""

    name: ThemeName | str = ThemeName.DEFAULT_LIGHT
    font_family: str | None = None
    background_color: str | None = None
    paper_color: str | None = None
    primary_color: str | None = None
    secondary_color: str | None = None
    accent_color: str | None = None
    grid_color: str | None = None
    text_color: str | None = None
    color_sequence: list[str] | None = None


class ExportConfig(QMBaseModel):
    """Configuración de exportación de salida."""

    output_dir: str = "outputs"
    filename: str | None = None
    formats: list[ExportFormat] = Field(
        default_factory=lambda: [ExportFormat.HTML, ExportFormat.JSON]
    )
    scale: float = Field(default=2.0, gt=0)
    width: int | None = Field(default=None, gt=0)
    height: int | None = Field(default=None, gt=0)

    @field_validator("formats", mode="before")
    @classmethod
    def parse_formats(cls, value: Any) -> Any:
        """Acepta una lista o una cadena separada por comas."""

        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


class MetadataConfig(QMBaseModel):
    """Metadatos de renderizado proporcionados por el usuario."""

    source: str | None = None
    author: str | None = None
    created_by: str | None = None
    notes: str | None = None
    tags: list[str] = Field(default_factory=list)


class ChartConfig(QMBaseModel):
    """Configuración principal del gráfico."""

    chart_type: ChartType
    title: str
    subtitle: str | None = None
    description: str | None = None
    data: DataConfig
    mapping: MappingConfig
    layout: LayoutConfig = Field(default_factory=LayoutConfig)
    theme: ThemeConfig = Field(default_factory=ThemeConfig)
    export: ExportConfig = Field(default_factory=ExportConfig)
    metadata: MetadataConfig = Field(default_factory=MetadataConfig)

    @model_validator(mode="after")
    def validate_mapping_for_chart_type(self) -> ChartConfig:
        """Comprueba los requisitos básicos de mapeo para cada tipo de gráfico."""

        mapping = self.mapping
        if self.chart_type in {
            ChartType.LINE,
            ChartType.BAR,
            ChartType.SCATTER,
            ChartType.AREA,
            ChartType.WATERFALL,
        }:
            self._require_mapping("x", mapping.x)
            self._require_mapping("y", mapping.y)
        elif self.chart_type is ChartType.HISTOGRAM:
            if mapping.x is None and mapping.y is None:
                raise ValueError(
                    "Los histogramas requieren al menos mapping.x o mapping.y."
                )
        elif self.chart_type is ChartType.HEATMAP:
            self._require_mapping("values", mapping.values)
            if not ((mapping.x and mapping.y) or (mapping.index and mapping.columns)):
                raise ValueError(
                    "Los mapas de calor requieren mapping.values más x/y o index/columns."
                )
        elif self.chart_type is ChartType.CANDLESTICK:
            for field_name in ("x", "open", "high", "low", "close"):
                self._require_mapping(field_name, getattr(mapping, field_name))
        return self

    @staticmethod
    def _require_mapping(field_name: str, value: Any) -> None:
        if value is None or value == []:
            raise ValueError(f"El mapeo del gráfico requiere '{field_name}'.")
