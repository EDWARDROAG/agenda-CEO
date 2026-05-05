# ======================================================
# ARCHIVO: time_blocking.py
# UBICACIÓN: agenda_personal/gui/time_blocking.py
# FASE: F3
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:45
#
# 🎯 PROPÓSITO:
# Proveer una vista inicial para bloquear tiempo en la agenda.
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
#    ✅ Implementación básica de vista de time blocking
# ======================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any, Dict, List


class TimeBlockingView(ttk.Frame):
    """Vista de planificación temporal."""

    def __init__(self, parent: tk.Widget, storage: Any) -> None:
        super().__init__(parent)
        self.storage = storage
        self.blocks: List[Dict[str, Any]] = []
        self.create_widgets()
        self.load_blocks()

    def create_widgets(self) -> None:
        """Crea la interfaz de calendario."""
        ttk.Label(self, text="Time Blocking", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=16, pady=(16, 8))

        form_frame = ttk.Frame(self)
        form_frame.pack(fill="x", padx=16, pady=(0, 8))

        ttk.Label(form_frame, text="Inicio (HH:MM):").grid(row=0, column=0, sticky="w", pady=4)
        self.start_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.start_var, width=10).grid(row=0, column=1, sticky="w", pady=4)

        ttk.Label(form_frame, text="Fin (HH:MM):").grid(row=0, column=2, sticky="w", padx=(12, 0), pady=4)
        self.end_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.end_var, width=10).grid(row=0, column=3, sticky="w", pady=4)

        ttk.Label(form_frame, text="Tarea ID:").grid(row=1, column=0, sticky="w", pady=4)
        self.task_id_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.task_id_var, width=30).grid(row=1, column=1, columnspan=3, sticky="w", pady=4)

        ttk.Button(self, text="Añadir bloque", command=self._on_add_block).pack(anchor="w", padx=16, pady=(0, 8))

        self.listbox = tk.Listbox(self, height=10)
        self.listbox.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        view_frame = ttk.Frame(self)
        view_frame.pack(fill="x", padx=16, pady=(0, 16))
        ttk.Button(view_frame, text="Vista semanal", command=self.show_week_view).pack(side="left")
        ttk.Button(view_frame, text="Vista diaria", command=self.show_day_view).pack(side="left", padx=8)

    def load_blocks(self) -> None:
        """Carga bloques de tiempo desde el almacenamiento."""
        data = self.storage.load()
        self.blocks = data.get("bloques", [])
        self._render_blocks()

    def _render_blocks(self) -> None:
        self.listbox.delete(0, tk.END)
        if not self.blocks:
            self.listbox.insert(tk.END, "No hay bloques de tiempo definidos.")
            return
        for bloque in self.blocks:
            texto = f"{bloque.get('inicio', '')} - {bloque.get('fin', '')} | Tarea: {bloque.get('tarea_id', '')}"
            self.listbox.insert(tk.END, texto)

    def _save_blocks(self) -> None:
        data = self.storage.load()
        data["bloques"] = self.blocks
        self.storage.save(data)

    def _on_add_block(self) -> None:
        self.add_time_block(self.start_var.get().strip(), self.end_var.get().strip(), self.task_id_var.get().strip())

    def add_time_block(self, start: str, end: str, task_id: str) -> None:
        """Añade un bloque de tiempo simple."""
        if not start or not end:
            messagebox.showwarning("Time Blocking", "Introduce hora de inicio y fin.")
            return
        bloque = {
            "id": f"bloque_{len(self.blocks) + 1}",
            "tarea_id": task_id,
            "inicio": start,
            "fin": end,
            "completado": False,
        }
        self.blocks.append(bloque)
        self._save_blocks()
        self._render_blocks()
        messagebox.showinfo("Time Blocking", "Bloque de tiempo añadido.")

    def show_week_view(self) -> None:
        """Muestra un resumen de la semana."""
        messagebox.showinfo("Vista semanal", "Versión inicial: la vista semanal mostrará tus bloques próximos.")

    def show_day_view(self) -> None:
        """Muestra un resumen del día."""
        messagebox.showinfo("Vista diaria", "Versión inicial: la vista diaria mostrará los bloques del día.")
