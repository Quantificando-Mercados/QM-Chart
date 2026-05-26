Renderizado por Lotes
=====================

El renderizado por lotes es un flujo planificado. Por ahora, llama a la API de Python dentro de un bucle:

.. code-block:: python

   from qm_chart import render_chart

   for config_path in ["line_chart.json", "bar_chart.json"]:
       render_chart(config_path)
