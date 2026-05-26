"""Ayudantes de entrada/salida de archivos estructurados."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml

from qm_chart.core.errors import ConfigurationError


def read_text(path: str | Path) -> str:
    """Lee texto UTF-8 desde una ruta."""

    try:
        return Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise ConfigurationError(f"No se pudo leer el archivo: {path}") from exc


def load_structured_file(path: str | Path) -> dict[str, Any]:
    """Carga un mapeo JSON o YAML desde disco."""

    file_path = Path(path)
    raw = read_text(file_path)
    try:
        if file_path.suffix.lower() in {".yaml", ".yml"}:
            value = yaml.safe_load(raw)
        elif file_path.suffix.lower() == ".json":
            value = json.loads(raw)
        else:
            raise ConfigurationError(
                f"Extensión de archivo de configuración no compatible: '{file_path.suffix}'. Usa JSON o YAML."
            )
    except yaml.YAMLError as exc:
        raise ConfigurationError(f"Configuración YAML inválida: {file_path}") from exc
    except json.JSONDecodeError as exc:
        raise ConfigurationError(f"Configuración JSON inválida: {file_path}") from exc

    if not isinstance(value, dict):
        raise ConfigurationError(
            "La configuración del gráfico debe ser un mapeo/objeto."
        )
    return value


def write_json(path: str | Path, data: dict[str, Any]) -> Path:
    """Escribe datos JSON con formato estable."""

    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(
        json.dumps(data, indent=2, sort_keys=True, default=str, ensure_ascii=False),
        encoding="utf-8",
    )
    return file_path
