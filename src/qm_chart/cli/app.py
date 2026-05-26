"""Punto de entrada de la aplicación Typer."""

import typer

from qm_chart.cli.commands import register_commands

app = typer.Typer(
    name="qm-chart",
    help="Genera gráficos de Plotly desde archivos de configuración JSON o YAML.",
    no_args_is_help=True,
)
register_commands(app)


def main() -> None:
    """Ejecuta la aplicación CLI."""

    app()


if __name__ == "__main__":
    main()
