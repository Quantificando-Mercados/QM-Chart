# Contribuir a QM Chart

Gracias por considerar una contribución. QM Chart está en una etapa temprana, por lo que los pull requests pequeños y enfocados son la mejor forma de ayudar.

## Preparación del Entorno de Desarrollo

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Controles de Calidad

```bash
ruff check .
ruff format --check .
pytest
sphinx-build -b html docs/source docs/_build/html
```

## Principios de Diseño

- Mantener la biblioteca central de renderizado independiente de la CLI.
- Mantener dashboards y frameworks de aplicaciones web fuera del paquete.
- Preferir archivos de configuración y constructores pequeños y componibles.
- Agregar pruebas para el comportamiento, no para detalles de implementación.
- Usar errores claros para fallas de configuración, datos, renderizado y exportación.
