# ======================================================
# ARCHIVO: task_cmds.py
# UBICACIÓN: agenda_personal/commands/task_cmds.py
# FASE: F1
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 13:00
#
# 🎯 PROPÓSITO:
# Comandos básicos para crear, listar y completar tareas desde CLI.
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
#    ✅ Implementación de comandos de tareas básicos
# ======================================================

import uuid
from typing import Any, Dict, List

from core.storage import Storage


storage = Storage(data_dir="data")


def add_task(titulo: str, descripcion: str = "", prioridad: int = 3) -> Dict[str, Any]:
    """Agrega una nueva tarea al almacenamiento."""
    data = storage.load()
    tarea = {
        "id": str(uuid.uuid4()),
        "titulo": titulo,
        "descripcion": descripcion,
        "estado": "pendiente",
        "prioridad": prioridad,
        "energia_requerida": "media",
        "tiempo_estimado": 0,
        "tiempo_real": 0,
        "fecha_limite": "",
        "etiquetas": [],
        "recurrencia": None,
    }
    data.setdefault("tareas", []).append(tarea)
    storage.save(data)
    return tarea


def list_tasks() -> List[Dict[str, Any]]:
    """Devuelve la lista de tareas guardadas."""
    data = storage.load()
    return data.get("tareas", [])


def complete_task(task_id: str) -> bool:
    """Marca una tarea como completada."""
    data = storage.load()
    tareas = data.get("tareas", [])
    for tarea in tareas:
        if tarea.get("id") == task_id:
            tarea["estado"] = "completada"
            storage.save(data)
            return True
    return False
