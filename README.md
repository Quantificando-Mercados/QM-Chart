# QM Chart

QM Chart es una biblioteca y CLI de Python, de código abierto y en etapa temprana, para generar gráficos financieros, económicos y cuantitativos desde archivos de configuración JSON o YAML. Usa Plotly como motor principal de renderizado y admite salidas estáticas e interactivas.

## Estado

Desarrollo inicial. La primera versión se enfoca en una arquitectura clara, tipos básicos de gráficos, validación de configuración, carga de datos, temas, exportaciones, ejemplos, pruebas y estructura de documentación.

## Instalación

```bash
python -m pip install -e ".[dev]"
```

Las dependencias en tiempo de ejecución incluyen Plotly, pandas, Pydantic, Typer, PyYAML, Kaleido y openpyxl.

## Inicio Rápido con CLI

```bash
qm-chart validate examples/configs/line_chart.json
qm-chart render examples/configs/line_chart.json
qm-chart render examples/configs/themed_chart.yaml --output-dir examples/outputs --format html --format json
```

## Inicio Rápido con Python

```python
from qm_chart import render_chart

result = render_chart("examples/configs/line_chart.json")
print(result.output_paths)
```

## Configuración de Ejemplo

```json
{
  "chart_type": "line",
  "title": "Serie de Tiempo de Ejemplo",
  "data": {
    "source": "../data/sample_timeseries.csv",
    "source_type": "csv",
    "date_columns": ["date"]
  },
  "mapping": {
    "x": "date",
    "y": "value"
  },
  "theme": {
    "name": "financial_dark"
  },
  "export": {
    "output_dir": "../outputs",
    "filename": "line_chart",
    "formats": ["html", "png", "json"]
  }
}
```

## Tipos de Gráficos Compatibles

- line
- bar
- scatter
- area
- histogram
- heatmap
- candlestick
- waterfall
- table

## Fuentes de Datos Compatibles

- CSV
- Excel
- JSON
- Datos embebidos en la configuración

## Formatos de Exportación Compatibles

- HTML
- PNG
- SVG
- Metadatos JSON

Las exportaciones PNG y SVG usan Kaleido. Si la exportación de imágenes no está disponible en un entorno local, el renderizado no estricto puede producir HTML y metadatos igualmente, devolviendo advertencias.

## Desarrollo

```bash
python -m pip install -e ".[dev]"
ruff check .
ruff format --check .
pytest
sphinx-build -b html docs/source docs/_build/html
```

## Arquitectura

La CLI es deliberadamente liviana. Analiza las entradas de línea de comandos y delega en `qm_chart.render.ChartRenderEngine`. La biblioteca central se encarga de validar la configuración, cargar datos, buscar el constructor de gráficos, resolver temas, aplicar el diseño y exportar resultados.

QM Chart no depende de QM Studio. Más adelante se puede agregar una integración opcional con QM Quant, pero no es obligatoria.

## Licencia

MIT. Consulta [LICENSE](LICENSE).
