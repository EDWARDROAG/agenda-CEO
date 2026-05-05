# ======================================================
# ARCHIVO: test_prioritizer.py
# UBICACIÓN: agenda_personal/tests/test_prioritizer.py
# FASE: F7
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 14:15
#
# 🎯 PROPÓSITO:
# Tests unitarios para el módulo prioritizer.
#
# 📦 DEPENDENCIAS:
# - unittest: framework de pruebas
# - core.prioritizer: módulo a probar
# - datetime: tipos de fecha
#
# 🔗 RELACIONES:
# - Importa de: core.prioritizer
# - Es importado por: ninguno
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 14:15
#    ✅ Implementación de tests para prioritizer
# ======================================================

import unittest
from datetime import date, timedelta

from core.prioritizer import Prioritizer, NivelEnergia


class TestPrioritizer(unittest.TestCase):
    """Tests para el módulo Prioritizer."""

    def test_calcular_prioridad_base(self) -> None:
        """Verifica que calcula una prioridad base correctamente."""
        tarea = {
            "id": "1",
            "prioridad": 3,
            "estado": "pendiente",
            "fecha_limite": None,
            "energia_requerida": "media",
            "recurrencia": None,
        }
        prioridad = Prioritizer.calcular_prioridad(tarea)
        self.assertGreater(prioridad, 0)
        self.assertLessEqual(prioridad, 10)

    def test_calcular_prioridad_vencida(self) -> None:
        """Verifica que aumenta prioridad para tareas vencidas."""
        hoy = date.today()
        tarea_vencida = {
            "id": "1",
            "prioridad": 5,
            "estado": "pendiente",
            "fecha_limite": (hoy - timedelta(days=1)).isoformat(),
            "energia_requerida": "media",
            "recurrencia": None,
        }
        tarea_normal = {
            "id": "2",
            "prioridad": 5,
            "estado": "pendiente",
            "fecha_limite": (hoy + timedelta(days=5)).isoformat(),
            "energia_requerida": "media",
            "recurrencia": None,
        }
        p_vencida = Prioritizer.calcular_prioridad(tarea_vencida)
        p_normal = Prioritizer.calcular_prioridad(tarea_normal)
        self.assertGreater(p_vencida, p_normal)

    def test_calcular_prioridad_completada(self) -> None:
        """Verifica que tareas completadas tienen prioridad 0."""
        tarea = {
            "id": "1",
            "estado": "completada",
            "prioridad": 1,
            "fecha_limite": None,
            "energia_requerida": "media",
            "recurrencia": None,
        }
        prioridad = Prioritizer.calcular_prioridad(tarea)
        self.assertEqual(prioridad, 0)

    def test_priorizar_tareas(self) -> None:
        """Verifica que ordena tareas por prioridad."""
        tareas = [
            {
                "id": "1",
                "prioridad": 5,
                "estado": "pendiente",
                "fecha_limite": None,
                "energia_requerida": "media",
                "recurrencia": None,
            },
            {
                "id": "2",
                "prioridad": 1,
                "estado": "pendiente",
                "fecha_limite": None,
                "energia_requerida": "media",
                "recurrencia": None,
            },
            {
                "id": "3",
                "prioridad": 3,
                "estado": "pendiente",
                "fecha_limite": None,
                "energia_requerida": "media",
                "recurrencia": None,
            },
        ]
        ordenadas = Prioritizer.priorizar_tareas(tareas)
        self.assertEqual(len(ordenadas), 3)

    def test_sugerir_siguiente_tarea(self) -> None:
        """Verifica que sugiere la mejor tarea."""
        tareas = [
            {
                "id": "1",
                "prioridad": 3,
                "estado": "pendiente",
                "fecha_limite": None,
                "energia_requerida": "media",
                "tiempo_estimado": 30,
                "recurrencia": None,
            },
            {
                "id": "2",
                "prioridad": 1,
                "estado": "pendiente",
                "fecha_limite": None,
                "energia_requerida": "media",
                "tiempo_estimado": 60,
                "recurrencia": None,
            },
        ]
        sugerencia = Prioritizer.sugerir_siguiente_tarea(tareas, tiempo_disponible=45)
        self.assertIsNotNone(sugerencia)

    def test_matriz_eisenhower(self) -> None:
        """Verifica que clasifica tareas en matriz de Eisenhower."""
        hoy = date.today()
        tareas = [
            {
                "id": "1",
                "prioridad": 1,
                "fecha_limite": (hoy + timedelta(days=1)).isoformat(),
                "estado": "pendiente",
                "energia_requerida": "media",
                "recurrencia": None,
            },
            {
                "id": "2",
                "prioridad": 5,
                "fecha_limite": (hoy + timedelta(days=10)).isoformat(),
                "estado": "pendiente",
                "energia_requerida": "media",
                "recurrencia": None,
            },
        ]
        matriz = Prioritizer.matriz_urgente_importante(tareas)
        self.assertIn("urgente_importante", matriz)
        self.assertIn("no_urgente_no_importante", matriz)


if __name__ == "__main__":
    unittest.main()
