# ======================================================
# ARCHIVO: test_scheduler.py
# UBICACIÓN: agenda_personal/tests/test_scheduler.py
# FASE: F7
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 14:15
#
# 🎯 PROPÓSITO:
# Tests unitarios para el módulo scheduler.
#
# 📦 DEPENDENCIAS:
# - unittest: framework de pruebas
# - core.scheduler: módulo a probar
# - datetime: tipos de fecha
#
# 🔗 RELACIONES:
# - Importa de: core.scheduler
# - Es importado por: ninguno
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 14:15
#    ✅ Implementación de tests para scheduler
# ======================================================

import unittest
from datetime import date, timedelta

from core.scheduler import Scheduler


class TestScheduler(unittest.TestCase):
    """Tests para el módulo Scheduler."""

    def test_calcular_proxima_fecha_diaria(self) -> None:
        """Verifica que calcula la próxima fecha para recurrencia diaria."""
        hoy = date.today()
        proxima = Scheduler.calcular_proxima_fecha(hoy, "diaria")
        self.assertEqual(proxima, hoy + timedelta(days=1))

    def test_calcular_proxima_fecha_semanal(self) -> None:
        """Verifica que calcula la próxima fecha para recurrencia semanal."""
        hoy = date.today()
        proxima = Scheduler.calcular_proxima_fecha(hoy, "semanal")
        self.assertEqual(proxima, hoy + timedelta(weeks=1))

    def test_calcular_proxima_fecha_mensual(self) -> None:
        """Verifica que calcula la próxima fecha para recurrencia mensual."""
        hoy = date.today()
        proxima = Scheduler.calcular_proxima_fecha(hoy, "mensual")
        self.assertEqual(proxima, hoy + timedelta(days=30))

    def test_calcular_proxima_fecha_anual(self) -> None:
        """Verifica que calcula la próxima fecha para recurrencia anual."""
        hoy = date.today()
        proxima = Scheduler.calcular_proxima_fecha(hoy, "anual")
        self.assertEqual(proxima, hoy + timedelta(days=365))

    def test_calcular_proxima_fecha_none(self) -> None:
        """Verifica que devuelve None para patrón inválido."""
        hoy = date.today()
        proxima = Scheduler.calcular_proxima_fecha(hoy, "invalid")
        self.assertIsNone(proxima)

    def test_tareas_vencidas(self) -> None:
        """Verifica que identifica tareas vencidas."""
        hoy = date.today()
        tareas = [
            {"id": "1", "fecha_limite": (hoy - timedelta(days=1)).isoformat(), "estado": "pendiente"},
            {"id": "2", "fecha_limite": (hoy + timedelta(days=1)).isoformat(), "estado": "pendiente"},
        ]
        vencidas = Scheduler.tareas_vencidas(tareas)
        self.assertEqual(len(vencidas), 1)
        self.assertEqual(vencidas[0]["id"], "1")

    def test_tareas_proximas(self) -> None:
        """Verifica que identifica tareas próximas a vencer."""
        hoy = date.today()
        tareas = [
            {"id": "1", "fecha_limite": (hoy + timedelta(days=1)).isoformat(), "estado": "pendiente"},
            {"id": "2", "fecha_limite": (hoy + timedelta(days=10)).isoformat(), "estado": "pendiente"},
        ]
        proximas = Scheduler.tareas_proximas(tareas, dias=3)
        self.assertEqual(len(proximas), 1)
        self.assertEqual(proximas[0]["id"], "1")


if __name__ == "__main__":
    unittest.main()
