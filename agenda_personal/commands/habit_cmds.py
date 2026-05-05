# ======================================================
# ARCHIVO: habit_cmds.py
# UBICACIÓN: agenda_personal/commands/habit_cmds.py
# FASE: F2
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 13:00
#
# 🎯 PROPÓSITO:
# Comandos para administrar hábitos desde CLI.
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
#    ✅ Implementación de comandos de hábitos
# ======================================================

import uuid
from typing import Any, Dict, List

from core.storage import Storage


storage = Storage(data_dir="data")


def add_habit(nombre: str, tipo: str, objetivo: float = 1.0) -> Dict[str, Any]:
    """Agrega un hábito a la lista de hábitos."""
    data = storage.load()
    habito = {
        "id": str(uuid.uuid4()),
        "nombre": nombre,
        "tipo": tipo,
        "objetivo": objetivo,
        "racha_actual": 0,
        "registros": [],
    }
    data.setdefault("habitos", []).append(habito)
    storage.save(data)
    return habito


def list_habits() -> List[Dict[str, Any]]:
    """Devuelve los hábitos registrados."""
    data = storage.load()
    return data.get("habitos", [])


def track_habit(habit_id: str, value: float = 1.0) -> bool:
    """Registra un avance en un hábito específico."""
    data = storage.load()
    habits = data.get("habitos", [])
    for habit in habits:
        if habit.get("id") == habit_id:
            habit["racha_actual"] = int(habit.get("racha_actual", 0)) + int(value)
            storage.save(data)
            return True
    return False
