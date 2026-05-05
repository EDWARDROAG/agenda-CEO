# ======================================================
# ARCHIVO: test_models.py
# UBICACIÓN: agenda_personal/tests/test_models.py
# FASE: F7
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 14:00
#
# 🎯 PROPÓSITO:
# Tests unitarios para los modelos de datos y serialización.
#
# 📦 DEPENDENCIAS:
# - unittest: framework de pruebas
# - core.models: modelos a probar
#
# 🔗 RELACIONES:
# - Importa de: core.models
# - Es importado por: ninguno
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 14:00
#    ✅ Implementación de tests para modelos
# ======================================================

import unittest
from datetime import date

from core.models import (
    Tarea,
    Proyecto,
    Habito,
    Review,
    BloqueTiempo,
    EstadoTarea,
    NivelEnergia,
    TipoReview,
)


class TestTarea(unittest.TestCase):
    """Tests para el modelo Tarea."""

    def test_tarea_creation(self) -> None:
        """Verifica que se pueda crear una tarea."""
        tarea = Tarea(id="1", titulo="Test Task")
        self.assertEqual(tarea.id, "1")
        self.assertEqual(tarea.titulo, "Test Task")
        self.assertEqual(tarea.estado, EstadoTarea.PENDIENTE)

    def test_tarea_to_dict(self) -> None:
        """Verifica la serialización a diccionario."""
        tarea = Tarea(id="1", titulo="Test", prioridad=2)
        data = tarea.to_dict()
        self.assertIsInstance(data, dict)
        self.assertEqual(data["id"], "1")
        self.assertEqual(data["titulo"], "Test")
        self.assertEqual(data["prioridad"], 2)

    def test_tarea_from_dict(self) -> None:
        """Verifica la deserialización desde diccionario."""
        data = {
            "id": "1",
            "titulo": "Test",
            "estado": "pendiente",
            "prioridad": 3,
        }
        tarea = Tarea.from_dict(data)
        self.assertEqual(tarea.id, "1")
        self.assertEqual(tarea.titulo, "Test")
        self.assertEqual(tarea.estado, EstadoTarea.PENDIENTE)


class TestProyecto(unittest.TestCase):
    """Tests para el modelo Proyecto."""

    def test_proyecto_creation(self) -> None:
        """Verifica que se pueda crear un proyecto."""
        proyecto = Proyecto(id="p1", nombre="Mi Proyecto")
        self.assertEqual(proyecto.id, "p1")
        self.assertEqual(proyecto.nombre, "Mi Proyecto")
        self.assertEqual(proyecto.progreso, 0.0)

    def test_proyecto_to_dict(self) -> None:
        """Verifica la serialización de proyecto."""
        proyecto = Proyecto(id="p1", nombre="Test", area="Trabajo")
        data = proyecto.to_dict()
        self.assertEqual(data["nombre"], "Test")
        self.assertEqual(data["area"], "Trabajo")

    def test_proyecto_from_dict(self) -> None:
        """Verifica la deserialización de proyecto."""
        data = {"id": "p1", "nombre": "Test", "progreso": 50.0}
        proyecto = Proyecto.from_dict(data)
        self.assertEqual(proyecto.progreso, 50.0)


class TestHabito(unittest.TestCase):
    """Tests para el modelo Habito."""

    def test_habito_creation(self) -> None:
        """Verifica que se pueda crear un hábito."""
        habito = Habito(id="h1", nombre="Ejercicio", tipo="diaria")
        self.assertEqual(habito.id, "h1")
        self.assertEqual(habito.racha_actual, 0)

    def test_habito_to_dict(self) -> None:
        """Verifica la serialización de hábito."""
        habito = Habito(id="h1", nombre="Meditar", tipo="diaria", racha_actual=5)
        data = habito.to_dict()
        self.assertEqual(data["racha_actual"], 5)


class TestReview(unittest.TestCase):
    """Tests para el modelo Review."""

    def test_review_creation(self) -> None:
        """Verifica que se pueda crear una revisión."""
        hoy = date.today()
        review = Review(
            id="r1",
            tipo=TipoReview.SEMANAL,
            fecha=hoy,
            logros=["Completé el proyecto"],
        )
        self.assertEqual(review.id, "r1")
        self.assertEqual(review.tipo, TipoReview.SEMANAL)


class TestBloqueTiempo(unittest.TestCase):
    """Tests para el modelo BloqueTiempo."""

    def test_bloque_creation(self) -> None:
        """Verifica que se pueda crear un bloque de tiempo."""
        from datetime import datetime

        ahora = datetime.now()
        bloque = BloqueTiempo(id="b1", tarea_id="t1", inicio=ahora, fin=ahora)
        self.assertEqual(bloque.id, "b1")
        self.assertFalse(bloque.completado)


if __name__ == "__main__":
    unittest.main()
