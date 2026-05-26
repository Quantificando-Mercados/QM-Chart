Inicio Rápido
=============

Valida y renderiza una configuración de ejemplo:

.. code-block:: bash

   qm-chart validate examples/configs/line_chart.json
   qm-chart render examples/configs/line_chart.json

Usa QM Chart como biblioteca de Python:

.. code-block:: python

   from qm_chart import render_chart

   result = render_chart("examples/configs/line_chart.json")
   print(result.output_paths)
