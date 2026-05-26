"""Motor de renderizado de gráficos."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from qm_chart._version import __version__
from qm_chart.charts.registry import ChartRegistry, default_chart_registry
from qm_chart.core.config import ChartConfig
from qm_chart.core.enums import ExportFormat
from qm_chart.core.errors import ChartRenderError, ConfigValidationError, ExportError
from qm_chart.data.loaders import load_data_from_config
from qm_chart.data.validators import validate_mapping_columns
from qm_chart.exporters.html import export_html
from qm_chart.exporters.image import export_png
from qm_chart.exporters.metadata import export_metadata_json
from qm_chart.exporters.svg import export_svg
from qm_chart.layout import (
    apply_annotations,
    apply_axes,
    apply_branding,
    apply_legend,
    apply_shapes,
    apply_titles,
)
from qm_chart.render.context import RenderContext
from qm_chart.render.result import RenderResult
from qm_chart.themes.registry import ThemeRegistry, default_theme_registry
from qm_chart.utils.io import load_structured_file
from qm_chart.utils.paths import resolve_path, slugify
from qm_chart.utils.serialization import to_jsonable


class ChartRenderEngine:
    """Coordina la carga de configuración, carga de datos, renderizado, diseño y exportación."""

    def __init__(
        self,
        *,
        chart_registry: ChartRegistry | None = None,
        theme_registry: ThemeRegistry | None = None,
    ) -> None:
        self.chart_registry = chart_registry or default_chart_registry()
        self.theme_registry = theme_registry or default_theme_registry()

    def validate_config(self, config_path: str | Path) -> ChartConfig:
        """Carga configuración, carga datos y valida columnas mapeadas."""

        path = Path(config_path)
        config = load_chart_config(path)
        data = load_data_from_config(config.data, working_dir=path.parent)
        validate_mapping_columns(data, config)
        return config

    def render(
        self,
        config_path: str | Path,
        *,
        output_dir: str | Path | None = None,
        formats: list[str | ExportFormat] | None = None,
        strict_mode: bool = False,
        overwrite: bool = True,
    ) -> RenderResult:
        """Renderiza un gráfico desde un archivo de configuración JSON o YAML."""

        path = Path(config_path)
        config = load_chart_config(path)
        context = RenderContext(
            working_dir=path.parent,
            output_dir=Path(output_dir) if output_dir is not None else None,
            strict_mode=strict_mode,
            overwrite=overwrite,
        )
        return self.render_config(config, context=context, formats=formats)

    def render_config(
        self,
        config: ChartConfig,
        *,
        context: RenderContext,
        formats: list[str | ExportFormat] | None = None,
    ) -> RenderResult:
        """Renderiza un gráfico desde una ChartConfig ya cargada."""

        data = load_data_from_config(config.data, working_dir=context.working_dir)
        validate_mapping_columns(data, config)

        theme = self.theme_registry.resolve(config.theme)
        builder = self.chart_registry.get_builder(config.chart_type)

        try:
            figure = builder.build(data, config, theme)
        except Exception as exc:  # noqa: BLE001 - normaliza errores del constructor.
            raise ChartRenderError(
                f"No se pudo renderizar el gráfico {config.chart_type.value}."
            ) from exc

        theme.apply_to_figure(figure)
        self._apply_layout(figure, config)

        result = RenderResult(figure=figure)
        output_formats = self._normalize_formats(formats or config.export.formats)
        if ExportFormat.JSON not in output_formats:
            output_formats.append(ExportFormat.JSON)

        output_dir = self._resolve_output_dir(config, context)
        filename = config.export.filename or slugify(
            config.title, fallback=config.chart_type.value
        )

        for output_format in output_formats:
            if output_format is ExportFormat.JSON:
                continue
            output_path = self._output_path(
                output_dir,
                filename,
                output_format.value,
                overwrite=context.overwrite,
            )
            try:
                if output_format is ExportFormat.HTML:
                    result.output_paths["html"] = export_html(figure, output_path)
                elif output_format is ExportFormat.PNG:
                    result.output_paths["png"] = export_png(
                        figure,
                        output_path,
                        scale=config.export.scale,
                        width=config.export.width or config.layout.width,
                        height=config.export.height or config.layout.height,
                    )
                elif output_format is ExportFormat.SVG:
                    result.output_paths["svg"] = export_svg(
                        figure,
                        output_path,
                        scale=config.export.scale,
                        width=config.export.width or config.layout.width,
                        height=config.export.height or config.layout.height,
                    )
            except ExportError as exc:
                if context.strict_mode:
                    raise
                result.warnings.append(str(exc))

        metadata_path = self._output_path(
            output_dir, f"{filename}.metadata", "json", overwrite=True
        )
        result.output_paths["json"] = metadata_path
        result.metadata = self._build_metadata(
            config=config,
            output_paths=result.output_paths,
            warnings=result.warnings,
            row_count=len(data),
            columns=list(data.columns),
        )
        export_metadata_json(result.metadata, metadata_path)
        return result

    def _apply_layout(self, figure: Any, config: ChartConfig) -> None:
        layout = config.layout
        figure.update_layout(
            width=layout.width,
            height=layout.height,
            template=layout.template,
            margin=layout.margins or {"l": 60, "r": 40, "t": 80, "b": 60},
        )
        apply_titles(figure, config)
        apply_axes(figure, config)
        apply_legend(figure, config)
        apply_annotations(figure, config)
        apply_shapes(figure, config)
        apply_branding(figure, config)

    @staticmethod
    def _normalize_formats(values: list[str | ExportFormat]) -> list[ExportFormat]:
        formats: list[ExportFormat] = []
        for value in values:
            if isinstance(value, ExportFormat):
                output_format = value
            else:
                try:
                    output_format = ExportFormat(str(value).strip().lower())
                except ValueError as exc:
                    allowed = ", ".join(item.value for item in ExportFormat)
                    raise ConfigValidationError(
                        f"Formato de exportación no compatible: '{value}'. Permitidos: {allowed}"
                    ) from exc
            if output_format not in formats:
                formats.append(output_format)
        return formats

    @staticmethod
    def _resolve_output_dir(config: ChartConfig, context: RenderContext) -> Path:
        if context.output_dir is not None:
            return resolve_path(context.output_dir)
        return resolve_path(config.export.output_dir, context.working_dir)

    @staticmethod
    def _output_path(
        output_dir: Path,
        filename: str,
        suffix: str,
        *,
        overwrite: bool,
    ) -> Path:
        path = output_dir / f"{filename}.{suffix}"
        if path.exists() and not overwrite:
            raise ExportError(f"El archivo de salida ya existe: {path}")
        path.parent.mkdir(parents=True, exist_ok=True)
        return path

    @staticmethod
    def _build_metadata(
        *,
        config: ChartConfig,
        output_paths: dict[str, Path],
        warnings: list[str],
        row_count: int,
        columns: list[str],
    ) -> dict[str, Any]:
        return to_jsonable(
            {
                "chart_type": config.chart_type,
                "title": config.title,
                "theme": config.theme.name,
                "source": config.data.source or "inline",
                "output_files": output_paths,
                "render_timestamp": datetime.now(UTC).isoformat(),
                "qm_chart_version": __version__,
                "metadata": config.metadata.model_dump(),
                "warnings": warnings,
                "data": {"rows": row_count, "columns": columns},
            }
        )


def load_chart_config(config_path: str | Path) -> ChartConfig:
    """Carga una ChartConfig desde JSON o YAML."""

    try:
        return ChartConfig.model_validate(load_structured_file(config_path))
    except ValidationError as exc:
        raise ConfigValidationError(str(exc)) from exc


def validate_config(config_path: str | Path) -> ChartConfig:
    """Carga una configuración y valida que existan las columnas de datos requeridas."""

    return ChartRenderEngine().validate_config(config_path)


def render_chart(
    config_path: str | Path,
    output_dir: str | Path | None = None,
) -> RenderResult:
    """Renderiza un gráfico desde una ruta de configuración y devuelve un RenderResult."""

    return ChartRenderEngine().render(config_path, output_dir=output_dir)
