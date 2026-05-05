# ======================================================
# ARCHIVO: storage.py
# UBICACIÓN: agenda_personal/core/storage.py
# FASE: F0
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:30
#
# 🎯 PROPÓSITO:
# Almacenar y restaurar datos de la aplicación con respaldo automático.
#
# 📦 DEPENDENCIAS:
# - json: serialización de datos
# - shutil: copia de seguridad de archivos
# - pathlib: gestión de rutas de archivos
# - datetime: marca de tiempo para backups
#
# 🔗 RELACIONES:
# - Importa de: ninguna
# - Es importado por: main.py, gui.main_window, commands modules
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:30
#    ✅ Implementación de persistencia JSON y backups
# ======================================================

import json
import shutil
from pathlib import Path
from datetime import datetime
from typing import Any, Dict


def _default_data_structure() -> Dict[str, Any]:
    return {
        "tareas": [],
        "proyectos": [],
        "habitos": [],
        "reviews": [],
        "bloques": [],
        "inbox_items": [],
        "settings": {},
    }


class Storage:
    """Maneja la lectura/escritura de datos."""

    def __init__(self, data_dir: str = "data") -> None:
        self.data_dir = Path(data_dir)
        self.data_file = self.data_dir / "agenda_data.json"
        self.backup_dir = self.data_dir / "backups"
        self.export_dir = self.data_dir / "exports"
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        self.export_dir.mkdir(parents=True, exist_ok=True)

    def load(self) -> Dict[str, Any]:
        """Carga los datos desde JSON. Devuelve estructura inicial si no existe."""
        if not self.data_file.exists():
            default_data = _default_data_structure()
            self.save(default_data)
            return default_data

        try:
            with self.data_file.open("r", encoding="utf-8") as handle:
                return json.load(handle)
        except (json.JSONDecodeError, OSError):
            self.create_backup()
            default_data = _default_data_structure()
            self.save(default_data)
            return default_data

    def save(self, data: Dict[str, Any]) -> bool:
        """Guarda los datos en JSON y realiza un backup previo si existe el archivo."""
        try:
            if self.data_file.exists():
                self.create_backup()
            self.data_dir.mkdir(parents=True, exist_ok=True)
            with self.data_file.open("w", encoding="utf-8") as handle:
                json.dump(data, handle, ensure_ascii=False, indent=2)
            return True
        except OSError:
            return False

    def create_backup(self) -> bool:
        """Crea un backup automático con sello de tiempo."""
        try:
            if not self.data_file.exists():
                return False
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = self.backup_dir / f"agenda_data_backup_{timestamp}.json"
            shutil.copy2(self.data_file, backup_file)
            return True
        except OSError:
            return False

    def restore_backup(self, backup_file: str) -> bool:
        """Restaura un backup existente desde el directorio de backups."""
        source = Path(backup_file)
        if not source.exists():
            source = self.backup_dir / backup_file
        try:
            if source.exists():
                shutil.copy2(source, self.data_file)
                return True
            return False
        except OSError:
            return False

    def export_data(self, format: str = "json") -> str:
        """Exporta datos a JSON o CSV. Devuelve la ruta del archivo generado."""
        data = self.load()
        if format.lower() == "json":
            export_file = self.export_dir / f"agenda_export_{datetime.now():%Y%m%d_%H%M%S}.json"
            with export_file.open("w", encoding="utf-8") as handle:
                json.dump(data, handle, ensure_ascii=False, indent=2)
            return str(export_file)

        if format.lower() == "csv":
            import csv

            export_folder = self.export_dir / f"agenda_export_csv_{datetime.now():%Y%m%d_%H%M%S}"
            export_folder.mkdir(parents=True, exist_ok=True)
            for key, records in data.items():
                if not isinstance(records, list) or len(records) == 0:
                    continue
                output_file = export_folder / f"{key}.csv"
                keys = set()
                for record in records:
                    if isinstance(record, dict):
                        keys.update(record.keys())
                fieldnames = sorted(keys)
                with output_file.open("w", encoding="utf-8", newline="") as handle:
                    writer = csv.DictWriter(handle, fieldnames=fieldnames)
                    writer.writeheader()
                    for record in records:
                        if isinstance(record, dict):
                            writer.writerow({k: record.get(k, "") for k in fieldnames})
            return str(export_folder)

        raise ValueError(f"Formato de exportación no soportado: {format}")
