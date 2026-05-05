# ======================================================
# ARCHIVO: test_storage.py
# UBICACIÓN: agenda_personal/tests/test_storage.py
# FASE: F7
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 14:00
#
# 🎯 PROPÓSITO:
# Tests unitarios para el módulo de almacenamiento.
#
# 📦 DEPENDENCIAS:
# - unittest: framework de pruebas
# - core.storage: módulo a probar
# - tempfile: crear directorios temporales para tests
# - pathlib: manejo de rutas
#
# 🔗 RELACIONES:
# - Importa de: core.storage
# - Es importado por: ninguno
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 14:00
#    ✅ Implementación de tests para almacenamiento
# ======================================================

import unittest
import tempfile
from pathlib import Path

from core.storage import Storage


class TestStorage(unittest.TestCase):
    """Tests para el módulo Storage."""

    def setUp(self) -> None:
        """Configura un directorio temporal para cada test."""
        self.temp_dir = tempfile.mkdtemp()
        self.storage = Storage(data_dir=self.temp_dir)

    def tearDown(self) -> None:
        """Limpia el directorio temporal después de cada test."""
        import shutil

        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_storage_initialization(self) -> None:
        """Verifica que Storage se inicializa correctamente."""
        self.assertTrue(Path(self.temp_dir).exists())
        self.assertTrue((Path(self.temp_dir) / "backups").exists())
        self.assertTrue((Path(self.temp_dir) / "exports").exists())

    def test_save_and_load(self) -> None:
        """Verifica que save y load funcionan correctamente."""
        data = {
            "tareas": [{"id": "1", "titulo": "Test"}],
            "proyectos": [],
            "habitos": [],
            "reviews": [],
            "bloques": [],
            "inbox_items": [],
            "settings": {},
        }
        self.assertTrue(self.storage.save(data))
        loaded_data = self.storage.load()
        self.assertEqual(len(loaded_data["tareas"]), 1)
        self.assertEqual(loaded_data["tareas"][0]["titulo"], "Test")

    def test_default_structure(self) -> None:
        """Verifica que load devuelve estructura por defecto si archivo no existe."""
        loaded_data = self.storage.load()
        self.assertIn("tareas", loaded_data)
        self.assertIn("proyectos", loaded_data)
        self.assertIn("habitos", loaded_data)
        self.assertIn("reviews", loaded_data)
        self.assertIn("bloques", loaded_data)
        self.assertIn("inbox_items", loaded_data)
        self.assertIn("settings", loaded_data)

    def test_create_backup(self) -> None:
        """Verifica que se crea un backup al guardar."""
        data = {"tareas": [], "proyectos": [], "habitos": [], "reviews": [], "bloques": [], "inbox_items": [], "settings": {}}
        self.storage.save(data)
        self.storage.save(data)
        backup_files = list((Path(self.temp_dir) / "backups").glob("*.json"))
        self.assertGreater(len(backup_files), 0)

    def test_export_json(self) -> None:
        """Verifica que la exportación a JSON funciona."""
        data = {"tareas": [{"id": "1"}], "proyectos": [], "habitos": [], "reviews": [], "bloques": [], "inbox_items": [], "settings": {}}
        self.storage.save(data)
        export_path = self.storage.export_data(format="json")
        self.assertTrue(Path(export_path).exists())

    def test_invalid_export_format(self) -> None:
        """Verifica que exportar con formato no soportado lanza excepción."""
        with self.assertRaises(ValueError):
            self.storage.export_data(format="xml")


if __name__ == "__main__":
    unittest.main()
