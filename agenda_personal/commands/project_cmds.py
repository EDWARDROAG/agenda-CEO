# ======================================================
# ARCHIVO: project_cmds.py
# UBICACIÓN: agenda_personal/commands/project_cmds.py
# FASE: F1
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 13:00
#
# 🎯 PROPÓSITO:
# Comandos básicos para crear y listar proyectos.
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
#    ✅ Implementación de comandos de proyectos
# ======================================================

import uuid
from typing import Any, Dict, List

from core.storage import Storage


storage = Storage(data_dir="data")


def add_project(nombre: str, descripcion: str = "", area: str = "") -> Dict[str, Any]:
    """Agrega un nuevo proyecto al almacenamiento."""
    data = storage.load()
    proyecto = {
        "id": str(uuid.uuid4()),
        "nombre": nombre,
        "descripcion": descripcion,
        "area": area,
        "proyecto_padre": None,
        "progreso": 0.0,
    }
    data.setdefault("proyectos", []).append(proyecto)
    storage.save(data)
    return proyecto


def list_projects() -> List[Dict[str, Any]]:
    """Devuelve la lista de proyectos guardados."""
    data = storage.load()
    return data.get("proyectos", [])
