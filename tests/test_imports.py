# Comprueba que la API pública del paquete se pueda importar desde la raíz.


def test_import_package() -> None:
    """Valida versión pública y disponibilidad de render_chart."""

    import qm_chart

    assert qm_chart.__version__ == "0.1.1"
    assert callable(qm_chart.render_chart)
