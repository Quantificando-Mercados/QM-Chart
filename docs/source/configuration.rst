Configuración
=============

Los gráficos se describen con JSON o YAML. Una configuración incluye:

- ``chart_type``: uno de los tipos de gráficos compatibles.
- ``data``: ruta/tipo de origen y opciones de carga opcionales.
- ``mapping``: nombres de columnas usados por el constructor de gráficos.
- ``layout``: dimensiones, ejes, leyenda, anotaciones y formas.
- ``theme``: nombre de un tema integrado más sobrescrituras opcionales.
- ``export``: directorio de salida, nombre de archivo, formatos y opciones de imagen.
- ``metadata``: notas y etiquetas opcionales proporcionadas por el usuario.

Ejemplo:

.. code-block:: json

   {
     "chart_type": "line",
     "title": "Serie de Tiempo de Ejemplo",
     "data": {"source": "../data/sample_timeseries.csv", "source_type": "csv"},
     "mapping": {"x": "date", "y": "value"},
     "export": {"formats": ["html", "json"]}
   }
