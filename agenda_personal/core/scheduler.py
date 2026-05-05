# ======================================================
# ARCHIVO: scheduler.py
# UBICACIÓN: agenda_personal/core/scheduler.py
# FASE: F1
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:30
#
# 🎯 PROPÓSITO:
# Gestionar recurrencias, fechas y alertas de tareas vencidas.
#
# 📦 DEPENDENCIAS:
# - datetime: cálculo de fechas
# - typing: anotaciones de tipo
#
# 🔗 RELACIONES:
# - Importa de: ninguna
# - Es importado por: gui.main_window, core.prioritizer, tests
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:30
#    ✅ Implementación de calendario recurrente y filtros de vencimiento
# ======================================================

from datetime import date, datetime, timedelta
from typing import Any, List, Optional


def _get_attribute(item: Any, key: str) -> Any:
    if isinstance(item, dict):
        return item.get(key)
    return getattr(item, key, None)


def _copy_item_with_updates(item: Any, updates: dict) -> Any:
    if hasattr(item, "to_dict") and hasattr(item, "__class__"):
        data = item.to_dict()
        data.update(updates)
        return item.__class__.from_dict(data)
    if isinstance(item, dict):
        updated = item.copy()
        updated.update(updates)
        return updated
    return item


class Scheduler:
    """Maneja la lógica de programación."""

    @staticmethod
    def calcular_proxima_fecha(fecha_actual: date, pattern: str) -> Optional[date]:
        """Calcula la siguiente fecha según el patrón de recurrencia."""
        if pattern is None:
            return None

        pattern = pattern.strip().lower()
        if not pattern:
            return None

        if pattern == "diaria":
            return fecha_actual + timedelta(days=1)
        if pattern == "semanal":
            return fecha_actual + timedelta(weeks=1)
        if pattern == "mensual":
            return fecha_actual + timedelta(days=30)
        if pattern == "trimestral":
            return fecha_actual + timedelta(days=90)
        if pattern == "anual":
            return fecha_actual + timedelta(days=365)

        if pattern.startswith("cada "):
            try:
                days = int(pattern.split()[1])
                return fecha_actual + timedelta(days=days)
            except (ValueError, IndexError):
                return None

        return None

    @staticmethod
    def generar_tareas_recurrentes(tarea_base: Any) -> List[Any]:
        """Genera instancias de tareas recurrentes a partir de una tarea base."""
        recurrencia = _get_attribute(tarea_base, "recurrencia")
        fecha_limite = _get_attribute(tarea_base, "fecha_limite")
        if not recurrencia or not fecha_limite:
            return []

        siguiente_fecha = Scheduler.calcular_proxima_fecha(fecha_limite, recurrencia)
        if not siguiente_fecha:
            return []

        return [_copy_item_with_updates(tarea_base, {"id": f"{_get_attribute(tarea_base, 'id')}_next", "fecha_limite": siguiente_fecha})]

    @staticmethod
    def tareas_vencidas(tareas: List[Any]) -> List[Any]:
        """Retorna tareas vencidas según la fecha límite y el estado."""
        from datetime import date as date_type
        
        hoy = date.today()
        vencidas = []
        for tarea in tareas:
            fecha_limite = _get_attribute(tarea, "fecha_limite")
            estado = _get_attribute(tarea, "estado")
            
            # Convertir string a date si es necesario
            if isinstance(fecha_limite, str):
                try:
                    fecha_limite = date_type.fromisoformat(fecha_limite)
                except (ValueError, TypeError):
                    continue
            
            if fecha_limite and isinstance(fecha_limite, date_type) and fecha_limite < hoy:
                if not estado or str(estado).lower() not in ["completada", "estadotarea.completada"]:
                    vencidas.append(tarea)
        return vencidas

    @staticmethod
    def tareas_proximas(tareas: List[Any], dias: int = 3) -> List[Any]:
        """Retorna tareas próximas a vencer en los siguientes días."""
        from datetime import date as date_type
        
        hoy = date.today()
        limite = hoy + timedelta(days=dias)
        proximas = []
        for tarea in tareas:
            fecha_limite = _get_attribute(tarea, "fecha_limite")
            
            # Convertir string a date si es necesario
            if isinstance(fecha_limite, str):
                try:
                    fecha_limite = date_type.fromisoformat(fecha_limite)
                except (ValueError, TypeError):
                    continue
            
            if fecha_limite and isinstance(fecha_limite, date_type) and hoy <= fecha_limite <= limite:
                proximas.append(tarea)
        return proximas
