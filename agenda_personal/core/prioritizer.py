# ======================================================
# ARCHIVO: prioritizer.py
# UBICACIÓN: agenda_personal/core/prioritizer.py
# FASE: F1
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:30
#
# 🎯 PROPÓSITO:
# Calcular prioridades dinámicas y sugerir tareas según energía disponible.
#
# 📦 DEPENDENCIAS:
# - enum: definición de niveles de energía
# - typing: anotaciones de tipo
#
# 🔗 RELACIONES:
# - Importa de: ninguna
# - Es importado por: gui.main_window, tests
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:30
#    ✅ Implementación de algoritmo de priorización básica
# ======================================================

from datetime import date
from enum import Enum
from typing import Any, Dict, List, Optional


class NivelEnergia(Enum):
    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"


def _get_attribute(item: Any, key: str, default: Any = None) -> Any:
    if isinstance(item, dict):
        return item.get(key, default)
    return getattr(item, key, default)


def _to_date(value: Any) -> Optional[date]:
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except Exception:
        return None


def _clamp(value: int, minimum: int = 1, maximum: int = 10) -> int:
    return max(minimum, min(maximum, value))


class Prioritizer:
    """Calcula prioridades dinámicamente."""

    @staticmethod
    def calcular_prioridad(tarea: Any, energia_disponible: NivelEnergia = None) -> int:
        """Calcula una prioridad entre 1 y 10 para una tarea."""
        if tarea is None:
            return 1

        estado = str(_get_attribute(tarea, "estado", "pendiente")).lower()
        if estado == "completada":
            return 0

        prioridad_base = int(_get_attribute(tarea, "prioridad", 3))
        puntaje = 10 - prioridad_base

        fecha_limite = _to_date(_get_attribute(tarea, "fecha_limite"))
        if fecha_limite:
            hoy = date.today()
            dias_restantes = (fecha_limite - hoy).days
            if dias_restantes <= 0:
                puntaje += 5
            elif dias_restantes <= 3:
                puntaje += 3
            elif dias_restantes <= 7:
                puntaje += 1

        energia_tarea = str(_get_attribute(tarea, "energia_requerida", "media")).lower()
        if energia_disponible is not None:
            if energia_disponible == NivelEnergia.BAJA and energia_tarea == "alta":
                puntaje -= 2
            if energia_disponible == NivelEnergia.ALTA and energia_tarea == "alta":
                puntaje += 2

        if str(_get_attribute(tarea, "recurrencia", "")).strip():
            puntaje += 1

        return _clamp(puntaje)

    @staticmethod
    def priorizar_tareas(tareas: List[Any], energia_actual: NivelEnergia = NivelEnergia.MEDIA) -> List[Any]:
        """Ordena tareas por prioridad calculada de mayor a menor."""
        return sorted(
            tareas,
            key=lambda tarea: Prioritizer.calcular_prioridad(tarea, energia_actual),
            reverse=True,
        )

    @staticmethod
    def sugerir_siguiente_tarea(tareas: List[Any], tiempo_disponible: int = 60) -> Optional[Any]:
        """Sugiere la mejor tarea que se puede completar en el tiempo disponible."""
        candidatas = [tarea for tarea in tareas if int(_get_attribute(tarea, "tiempo_estimado", 0)) <= tiempo_disponible]
        if not candidatas:
            candidatas = tareas[:]
        ordenadas = Prioritizer.priorizar_tareas(candidatas)
        return ordenadas[0] if ordenadas else None

    @staticmethod
    def matriz_urgente_importante(tareas: List[Any]) -> Dict[str, List[Any]]:
        """Clasifica tareas según la matriz de Eisenhower."""
        hoy = date.today()
        matriz = {
            "urgente_importante": [],
            "importante_no_urgente": [],
            "urgente_no_importante": [],
            "no_urgente_no_importante": [],
        }

        for tarea in tareas:
            prioridad = int(_get_attribute(tarea, "prioridad", 3))
            fecha_limite = _to_date(_get_attribute(tarea, "fecha_limite"))
            es_urgente = fecha_limite is not None and (fecha_limite - hoy).days <= 3
            es_importante = prioridad <= 3

            if es_urgente and es_importante:
                matriz["urgente_importante"].append(tarea)
            elif es_importante:
                matriz["importante_no_urgente"].append(tarea)
            elif es_urgente:
                matriz["urgente_no_importante"].append(tarea)
            else:
                matriz["no_urgente_no_importante"].append(tarea)

        return matriz
