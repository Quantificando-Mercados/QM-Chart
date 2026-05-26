# Comprueba que el exportador de metadatos escriba JSON legible en UTF-8.

from pathlib import Path

from qm_chart.exporters.metadata import export_metadata_json


def test_metadata_export(tmp_path: Path) -> None:
    """Valida que export_metadata_json cree el archivo y conserve texto en español."""

    path = export_metadata_json({"title": "Gráfico"}, tmp_path / "metadata.json")

    assert path.exists()
    assert "Gráfico" in path.read_text(encoding="utf-8")
