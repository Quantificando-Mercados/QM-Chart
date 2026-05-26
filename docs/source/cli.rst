CLI
===

Comandos:

.. code-block:: bash

   qm-chart render CONFIG_PATH
   qm-chart validate CONFIG_PATH
   qm-chart themes
   qm-chart chart-types
   qm-chart version

Opciones de renderizado:

.. code-block:: bash

   qm-chart render examples/configs/themed_chart.yaml \
     --output-dir examples/outputs \
     --format html \
     --format json \
     --overwrite \
     --no-strict
