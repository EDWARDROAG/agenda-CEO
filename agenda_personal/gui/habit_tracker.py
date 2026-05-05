# ======================================================
# ARCHIVO: habit_tracker.py
# UBICACIÓN: agenda_personal/gui/habit_tracker.py
# FASE: F2
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:45
#
# 🎯 PROPÓSITO:
# Proveer una vista básica para seguimiento de hábitos.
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
#    ✅ Implementación de vista de hábitos con registro y visualización básica
# ======================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any, Dict, List


class HabitTracker(ttk.Frame):
    """Frame para seguimiento de hábitos."""

    def __init__(self, parent: tk.Widget, storage: Any) -> None:
        super().__init__(parent)
        self.storage = storage
        self.habits: List[Dict[str, Any]] = []
        self.create_widgets()
        self.load_habits()

    def create_widgets(self) -> None:
        """Crea la interfaz de hábitos."""
        ttk.Label(self, text="Seguimiento de hábitos", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=16, pady=(16, 8))

        self.listbox = tk.Listbox(self, height=10)
        self.listbox.pack(fill="both", expand=True, padx=16, pady=(0, 8))

        button_frame = ttk.Frame(self)
        button_frame.pack(fill="x", padx=16, pady=(0, 16))
        ttk.Button(button_frame, text="Registrar hábito", command=self.track_habit).pack(side="left")
        ttk.Button(button_frame, text="Ver rachas", command=self.show_streaks).pack(side="left", padx=8)
        ttk.Button(button_frame, text="Mapa de calor", command=self.show_calendar_heatmap).pack(side="left", padx=8)

    def load_habits(self) -> None:
        """Carga hábitos desde el almacenamiento."""
        data = self.storage.load()
        self.habits = data.get("habitos", [])
        self._render_habits()

    def _render_habits(self) -> None:
        self.listbox.delete(0, tk.END)
        if not self.habits:
            self.listbox.insert(tk.END, "No hay hábitos definidos aún.")
            return
        for habit in self.habits:
            nombre = habit.get("nombre", "Sin nombre")
            fila = f"{nombre} — Racha: {habit.get('racha_actual', 0)}"
            self.listbox.insert(tk.END, fila)

    def _save_habits(self) -> None:
        data = self.storage.load()
        data["habitos"] = self.habits
        self.storage.save(data)

    def track_habit(self) -> None:
        """Registra un hábito como completado hoy."""
        seleccion = self.listbox.curselection()
        if not seleccion or not self.habits:
            messagebox.showinfo("Registro de hábito", "Selecciona un hábito primero.")
            return
        indice = seleccion[0]
        habit = self.habits[indice]
        habit["racha_actual"] = int(habit.get("racha_actual", 0)) + 1
        self._save_habits()
        self._render_habits()
        messagebox.showinfo("Registro de hábito", f"Hábito '{habit.get('nombre')}' registrado.")

    def show_streaks(self) -> None:
        """Muestra un resumen de las rachas de hábitos."""
        if not self.habits:
            messagebox.showinfo("Rachas", "No hay hábitos para mostrar.")
            return
        resumen = "\n".join(f"{habit.get('nombre')}: {habit.get('racha_actual', 0)} días" for habit in self.habits)
        messagebox.showinfo("Rachas actuales", resumen)

    def show_calendar_heatmap(self) -> None:
        """Muestra una vista de calor simple de hábitos."""
        messagebox.showinfo("Mapa de calor", "Funcionalidad de mapa de calor pendiente de implementar.")
