# ======================================================
# ARCHIVO: settings_view.py
# UBICACIÓN: agenda_personal/gui/settings_view.py
# FASE: F2
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:45
#
# 🎯 PROPÓSITO:
# Permitir guardar preferencias básicas de usuario.
#
# 📦 DEPENDENCIAS:
# - tkinter: componentes GUI
# - ttk: widgets estilizados
#
# 🔗 RELACIONES:
# - Importa de: ninguna
# - Es importado por: gui.main_window
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:45
#    ✅ Implementación de la vista de configuración y guardado de ajustes
# ======================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any


class SettingsView(ttk.Frame):
    """Vista de configuración."""

    def __init__(self, parent: tk.Widget, storage: Any) -> None:
        super().__init__(parent)
        self.storage = storage
        self.settings = {}
        self.create_widgets()
        self.load_settings()

    def create_widgets(self) -> None:
        """Crea interfaz de configuración."""
        ttk.Label(self, text="Configuración", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=16, pady=(16, 8))

        form_frame = ttk.Frame(self)
        form_frame.pack(fill="x", padx=16, pady=16)

        ttk.Label(form_frame, text="Nombre de usuario:").grid(row=0, column=0, sticky="w", pady=4)
        self.user_name_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.user_name_var).grid(row=0, column=1, sticky="ew", pady=4)

        ttk.Label(form_frame, text="Tema:").grid(row=1, column=0, sticky="w", pady=4)
        self.theme_var = tk.StringVar(value="Claro")
        ttk.Combobox(form_frame, textvariable=self.theme_var, values=["Claro", "Oscuro"], state="readonly").grid(row=1, column=1, sticky="ew", pady=4)

        form_frame.columnconfigure(1, weight=1)

        ttk.Button(self, text="Guardar configuración", command=self.save_settings).pack(pady=(0, 16), padx=16, anchor="w")

    def load_settings(self) -> None:
        """Carga los ajustes guardados."""
        data = self.storage.load()
        settings = data.get("settings", {})
        self.user_name_var.set(settings.get("user_name", ""))
        self.theme_var.set(settings.get("theme", "Claro"))

    def save_settings(self) -> None:
        """Guarda los ajustes en el almacenamiento."""
        data = self.storage.load()
        data["settings"] = {
            "user_name": self.user_name_var.get().strip(),
            "theme": self.theme_var.get(),
        }
        self.storage.save(data)
        messagebox.showinfo("Configuración", "Configuración guardada correctamente.")
