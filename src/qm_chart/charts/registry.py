"""Registro de constructores de gráficos."""

from __future__ import annotations

from dataclasses import dataclass, field

from qm_chart.charts.area import AreaChartBuilder
from qm_chart.charts.bar import BarChartBuilder
from qm_chart.charts.base import BaseChartBuilder
from qm_chart.charts.candlestick import CandlestickChartBuilder
from qm_chart.charts.heatmap import HeatmapChartBuilder
from qm_chart.charts.histogram import HistogramChartBuilder
from qm_chart.charts.line import LineChartBuilder
from qm_chart.charts.scatter import ScatterChartBuilder
from qm_chart.charts.table import TableChartBuilder
from qm_chart.charts.waterfall import WaterfallChartBuilder
from qm_chart.core.enums import ChartType
from qm_chart.core.errors import UnsupportedChartTypeError


@dataclass
class ChartRegistry:
    """Registro de constructores de gráficos."""

    builders: dict[ChartType, BaseChartBuilder] = field(default_factory=dict)

    def register(self, chart_type: ChartType, builder: BaseChartBuilder) -> None:
        """Registra un constructor para un tipo de gráfico."""

        self.builders[chart_type] = builder

    def get_builder(self, chart_type: ChartType) -> BaseChartBuilder:
        """Devuelve el constructor para un tipo de gráfico."""

        try:
            return self.builders[chart_type]
        except KeyError as exc:
            raise UnsupportedChartTypeError(
                f"Tipo de gráfico no compatible: '{chart_type.value}'."
            ) from exc

    def chart_types(self) -> list[str]:
        """Devuelve los nombres de tipos de gráficos compatibles."""

        return sorted(chart_type.value for chart_type in self.builders)


def default_chart_registry() -> ChartRegistry:
    """Crea un registro con los constructores de gráficos integrados."""

    registry = ChartRegistry()
    registry.register(ChartType.LINE, LineChartBuilder())
    registry.register(ChartType.BAR, BarChartBuilder())
    registry.register(ChartType.SCATTER, ScatterChartBuilder())
    registry.register(ChartType.AREA, AreaChartBuilder())
    registry.register(ChartType.HISTOGRAM, HistogramChartBuilder())
    registry.register(ChartType.HEATMAP, HeatmapChartBuilder())
    registry.register(ChartType.CANDLESTICK, CandlestickChartBuilder())
    registry.register(ChartType.WATERFALL, WaterfallChartBuilder())
    registry.register(ChartType.TABLE, TableChartBuilder())
    return registry
