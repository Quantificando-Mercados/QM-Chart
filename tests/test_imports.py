def test_import_package() -> None:
    import qm_chart

    assert qm_chart.__version__ == "0.1.0"
    assert callable(qm_chart.render_chart)
