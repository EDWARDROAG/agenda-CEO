# ======================================================
# ARCHIVO: dashboard.py
# UBICACIÓN: agenda_personal/gui/dashboard.py
# FASE: F1
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:30
#
# 🎯 PROPÓSITO:
# Mostrar un resumen del estado de tareas, proyectos y hábitos.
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
# 1.0 - 2026-05-05 12:30
#    ✅ Implementación de panel dashboard con métricas básicas
# ======================================================

import tkinter as tk
from tkinter import ttk
from typing import Any


class DashboardFrame(ttk.Frame):
    """Frame del dashboard principal."""

    def __init__(self, parent: tk.Widget, storage: Any) -> None:
        super().__init__(parent)
        self.storage = storage
        self.summary_vars = {
            "tareas": tk.StringVar(value="0"),
            "completadas": tk.StringVar(value="0"),
            "habitos": tk.StringVar(value="0"),
            "inbox": tk.StringVar(value="0"),
        }
        self.create_widgets()
        self.load_data()

    def create_widgets(self) -> None:
        """Crea los widgets del dashboard."""
        title = ttk.Label(self, text="Dashboard", font=("Segoe UI", 16, "bold"))
        title.pack(anchor="w", padx=16, pady=(16, 8))

        grid = ttk.Frame(self)
        grid.pack(fill="both", expand=True, padx=16, pady=16)

        self._create_metric_card(grid, "Tareas totales", self.summary_vars["tareas"], 0, 0)
        self._create_metric_card(grid, "Tareas completadas", self.summary_vars["completadas"], 0, 1)
        self._create_metric_card(grid, "Hábitos registrados", self.summary_vars["habitos"], 1, 0)
        self._create_metric_card(grid, "Items en inbox", self.summary_vars["inbox"], 1, 1)

        self.details_label = ttk.Label(self, text="Resumen rápido:")
        self.details_label.pack(anchor="w", padx=16, pady=(8, 0))
        self.details_text = tk.Text(self, height=8, wrap="word", state="disabled")
        self.details_text.pack(fill="both", expand=True, padx=16, pady=(0, 16))

    def _create_metric_card(self, parent: ttk.Frame, label: str, variable: tk.StringVar, row: int, column: int) -> None:
        card = ttk.Labelframe(parent, text=label)
        card.grid(row=row, column=column, padx=8, pady=8, sticky="nsew")
        card.columnconfigure(0, weight=1)
        ttk.Label(card, textvariable=variable, font=("Segoe UI", 24, "bold")).grid(row=0, column=0, padx=16, pady=16)

    def load_data(self) -> None:
        """Carga los datos y actualiza el dashboard."""
        data = self.storage.load()
        tareas = data.get("tareas", [])
        habitos = data.get("habitos", [])
        inbox = data.get("inbox_items", [])

        completadas = len([t for t in tareas if t.get("estado") == "completada"] )

        self.summary_vars["tareas"].set(str(len(tareas)))
        self.summary_vars["completadas"].set(str(completadas))
        self.summary_vars["habitos"].set(str(len(habitos)))
        self.summary_vars["inbox"].set(str(len(inbox)))

        proximas = [t for t in tareas if t.get("fecha_limite")]
        self.details_text.configure(state="normal")
        self.details_text.delete("1.0", tk.END)
        if proximas:
            self.details_text.insert(tk.END, f"Próximas tareas con fecha límite: {len(proximas)}\n")
        else:
            self.details_text.insert(tk.END, "No hay tareas con fecha límite registradas.\n")
        self.details_text.configure(state="disabled")

    def update_metrics(self) -> None:
        """Actualiza las métricas periódicamente."""
        self.load_data()
        self.after(30000, self.update_metrics)
