# ======================================================
# ARCHIVO: review_dialog.py
# UBICACIÓN: agenda_personal/gui/review_dialog.py
# FASE: F5
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:45
#
# 🎯 PROPÓSITO:
# Diálogo para capturar revisiones periódicas de producto y hábitos.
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
#    ✅ Implementación de diálogo de revisión con formulario básico
# ======================================================

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from typing import Any


class ReviewDialog(tk.Toplevel):
    """Diálogo para revisiones periódicas."""

    def __init__(self, parent: tk.Widget, storage: Any, review_type: str) -> None:
        super().__init__(parent)
        self.storage = storage
        self.review_type = review_type
        self.setup_window()
        self.create_widgets()

    def setup_window(self) -> None:
        """Configura la ventana."""
        self.title(f"Revisión {self.review_type}")
        self.geometry("600x520")
        self.resizable(False, False)

    def create_widgets(self) -> None:
        """Crea los campos del review."""
        ttk.Label(self, text=f"Revisión {self.review_type}", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=16, pady=(16, 8))

        self.logros_var = tk.StringVar()
        self.dificultades_var = tk.StringVar()

        ttk.Label(self, text="Logros:").pack(anchor="w", padx=16, pady=(8, 2))
        ttk.Entry(self, textvariable=self.logros_var).pack(fill="x", padx=16)

        ttk.Label(self, text="Dificultades:").pack(anchor="w", padx=16, pady=(8, 2))
        ttk.Entry(self, textvariable=self.dificultades_var).pack(fill="x", padx=16)

        ttk.Button(self, text="Guardar revisión", command=self.save_review).pack(pady=16)

    def save_review(self) -> None:
        """Guarda la retrospectiva en el almacenamiento."""
        logros = [item.strip() for item in self.logros_var.get().split(",") if item.strip()]
        dificultades = [item.strip() for item in self.dificultades_var.get().split(",") if item.strip()]

        data = self.storage.load()
        reviews = data.get("reviews", [])
        reviews.append({
            "id": f"review_{len(reviews) + 1}",
            "tipo": self.review_type,
            "fecha": date.today().isoformat(),
            "logros": logros,
            "dificultades": dificultades,
        })
        data["reviews"] = reviews
        self.storage.save(data)
        messagebox.showinfo("Revisión", "Revisión guardada correctamente.")
        self.destroy()
