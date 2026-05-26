"""Utilidades de registro."""

import logging


def get_logger(name: str = "qm_chart") -> logging.Logger:
    """Devuelve un registrador del paquete."""

    return logging.getLogger(name)
