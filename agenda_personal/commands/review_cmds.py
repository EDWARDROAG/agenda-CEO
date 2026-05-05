# ======================================================
# ARCHIVO: review_cmds.py
# UBICACIÓN: agenda_personal/commands/review_cmds.py
# FASE: F5
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 13:00
#
# 🎯 PROPÓSITO:
# Comandos para gestionar revisiones periódicas.
#
# 📦 DEPENDENCIAS:
# - core.storage: persistencia de datos
# - uuid: generación de identificadores
#
# 🔗 RELACIONES:
# - Importa de: core.storage
# - Es importado por: ningún módulo actual
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 13:00
#    ✅ Implementación de comandos de revisión
# ======================================================

import uuid
from datetime import date
from typing import Any, Dict, List

from core.storage import Storage


storage = Storage(data_dir="data")


def add_review(review_type: str, logros: List[str], dificultades: List[str]) -> Dict[str, Any]:
    """Agrega una revisión al almacenamiento."""
    data = storage.load()
    review = {
        "id": str(uuid.uuid4()),
        "tipo": review_type,
        "fecha": date.today().isoformat(),
        "logros": logros,
        "dificultades": dificultades,
    }
    data.setdefault("reviews", []).append(review)
    storage.save(data)
    return review


def list_reviews() -> List[Dict[str, Any]]:
    """Devuelve las revisiones guardadas."""
    data = storage.load()
    return data.get("reviews", [])
