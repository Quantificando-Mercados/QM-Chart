Arquitectura
============

QM Chart está organizado como un paquete centrado primero en la biblioteca:

- ``core`` define modelos de configuración Pydantic, enumeraciones y excepciones.
- ``data`` carga y valida conjuntos de datos.
- ``charts`` contiene constructores pequeños de Plotly registrados por tipo de gráfico.
- ``themes`` resuelve presets visuales y sobrescrituras de configuración.
- ``layout`` aplica el diseño común de las figuras.
- ``exporters`` escribe salidas HTML, de imagen, SVG y de metadatos.
- ``render`` coordina el flujo completo.
- ``cli`` analiza argumentos de línea de comandos y delega en ``render``.

El paquete excluye deliberadamente frameworks de dashboards y aplicaciones web.
