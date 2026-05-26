"""Implementaciones de comandos CLI."""

from __future__ import annotations

from pathlib import Path

import typer

from qm_chart._version import __version__
from qm_chart.charts.registry import default_chart_registry
from qm_chart.core.errors import QMChartError
from qm_chart.render.engine import ChartRenderEngine
from qm_chart.themes.registry import default_theme_registry


def _parse_formats(values: list[str] | None) -> list[str] | None:
    if not values:
        return None
    parsed: list[str] = []
    for value in values:
        parsed.extend(item.strip() for item in value.split(",") if item.strip())
    return parsed


def register_commands(app: typer.Typer) -> None:
    """Registra comandos CLI en una instancia de aplicación."""

    @app.command("render")
    def render_command(
        config_path: Path = typer.Argument(
            ..., help="Ruta a una configuración de gráfico JSON o YAML."
        ),
        output_dir: Path | None = typer.Option(
            None,
            "--output-dir",
            "-o",
            help="Sobrescribe el directorio de salida configurado.",
        ),
        formats: list[str] | None = typer.Option(
            None,
            "--format",
            "-f",
            help="Formato de salida. Repite la opción o pasa valores separados por comas.",
        ),
        overwrite: bool = typer.Option(True, "--overwrite/--no-overwrite"),
        strict: bool = typer.Option(False, "--strict/--no-strict"),
    ) -> None:
        """Renderiza una configuración de gráfico y escribe las salidas configuradas."""

        try:
            result = ChartRenderEngine().render(
                config_path,
                output_dir=output_dir,
                formats=_parse_formats(formats),
                strict_mode=strict,
                overwrite=overwrite,
            )
        except QMChartError as exc:
            typer.secho(f"Error: {exc}", fg=typer.colors.RED, err=True)
            raise typer.Exit(code=1) from exc

        typer.secho("Salidas de gráfico renderizadas:", fg=typer.colors.GREEN)
        for output_format, path in result.output_paths.items():
            typer.echo(f"- {output_format}: {path}")
        for warning in result.warnings:
            typer.secho(f"Advertencia: {warning}", fg=typer.colors.YELLOW, err=True)

    @app.command("validate")
    def validate_command(
        config_path: Path = typer.Argument(
            ..., help="Ruta a una configuración de gráfico JSON o YAML."
        ),
    ) -> None:
        """Valida una configuración de gráfico y sus columnas de datos mapeadas."""

        try:
            ChartRenderEngine().validate_config(config_path)
        except QMChartError as exc:
            typer.secho(f"Configuración inválida: {exc}", fg=typer.colors.RED, err=True)
            raise typer.Exit(code=1) from exc
        typer.secho("La configuración es válida.", fg=typer.colors.GREEN)

    @app.command("themes")
    def themes_command() -> None:
        """Lista los temas integrados."""

        for name in default_theme_registry().names():
            typer.echo(name)

    @app.command("chart-types")
    def chart_types_command() -> None:
        """Lista los tipos de gráficos compatibles."""

        for name in default_chart_registry().chart_types():
            typer.echo(name)

    @app.command("version")
    def version_command() -> None:
        """Imprime la versión instalada de QM Chart."""

        typer.echo(__version__)
