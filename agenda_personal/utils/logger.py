# ======================================================
# ARCHIVO: logger.py
# UBICACIÓN: agenda_personal/utils/logger.py
# FASE: F0
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:00
#
# 🎯 PROPÓSITO:
# Configuración básica de logging para la aplicación.
#
# 📦 DEPENDENCIAS:
# - logging: registro de mensajes
# - logging.handlers: rotación básica de archivos
# - pathlib: gestión de rutas de archivos
#
# 🔗 RELACIONES:
# - Importa de: ninguna
# - Es importado por: core.storage, main.py, otros módulos
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:00
#    ✅ Implementación del logger con archivo rotativo
# ======================================================

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Optional


def setup_logger(name: str = "agenda_personal", log_dir: str = "logs", level: int = logging.INFO) -> logging.Logger:
    """Configura y devuelve un logger con manejo de archivo rotativo."""
    log_path = Path(log_dir)
    log_path.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
        file_handler = RotatingFileHandler(log_path / "agenda_personal.log", maxBytes=1_048_576, backupCount=3, encoding="utf-8")
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        console_handler = logging.StreamHandler()
        console_handler.setLevel(level)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    return logger


def get_logger(name: str = "agenda_personal") -> logging.Logger:
    """Devuelve un logger configurado con nivel INFO por defecto."""
    return setup_logger(name)
