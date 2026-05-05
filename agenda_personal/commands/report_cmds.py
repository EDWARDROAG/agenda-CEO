# ======================================================
# ARCHIVO: report_cmds.py
# UBICACIÓN: agenda_personal/commands/report_cmds.py
# FASE: F5
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 13:00
#
# 🎯 PROPÓSITO:
# Comandos para exportar datos y generar resúmenes básicos.
#
# 📦 DEPENDENCIAS:
# - core.storage: persistencia de datos
#
# 🔗 RELACIONES:
# - Importa de: core.storage
# - Es importado por: ningún módulo actual
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 13:00
#    ✅ Implementación de comandos de reporte
# ======================================================

from typing import Any, Dict, List

from core.storage import Storage


storage = Storage(data_dir="data")


def export_data(format: str = "json") -> str:
    """Exporta los datos al formato solicitado."""
    return storage.export_data(format=format)


def generate_summary() -> Dict[str, Any]:
    """Genera un resumen básico de la información almacenada."""
    data = storage.load()
    tareas = data.get("tareas", [])
    habitos = data.get("habitos", [])
    return {
        "tareas_totales": len(tareas),
        "tareas_completadas": len([t for t in tareas if t.get("estado") == "completada"]),
        "habitos_totales": len(habitos),
        "proyectos_totales": len(data.get("proyectos", [])),
        "items_inbox": len(data.get("inbox_items", [])),
    }
