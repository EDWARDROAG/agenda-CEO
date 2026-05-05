# ======================================================
# ARCHIVO: stats_view.py
# UBICACIÓN: agenda_personal/gui/stats_view.py
# FASE: F2
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:45
#
# 🎯 PROPÓSITO:
# Mostrar estadísticas y permitir exportar reportes básicos.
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
#    ✅ Implementación de estadísticas con exportación simple
# ======================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any


class StatsView(ttk.Frame):
    """Vista de estadísticas y gráficos."""

    def __init__(self, parent: tk.Widget, storage: Any) -> None:
        super().__init__(parent)
        self.storage = storage
        self.create_widgets()

    def create_widgets(self) -> None:
        """Crea la interfaz de estadísticas."""
        ttk.Label(self, text="Estadísticas", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=16, pady=(16, 8))

        self.summary_text = tk.Text(self, height=14, wrap="word", state="disabled")
        self.summary_text.pack(fill="both", expand=True, padx=16, pady=(0, 8))

        button_frame = ttk.Frame(self)
        button_frame.pack(fill="x", padx=16, pady=(0, 16))
        ttk.Button(button_frame, text="Mostrar productividad", command=self.show_productivity_chart).pack(side="left")
        ttk.Button(button_frame, text="Mostrar rachas", command=self.show_habit_streaks).pack(side="left", padx=8)
        ttk.Button(button_frame, text="Exportar JSON", command=lambda: self.export_report("json")).pack(side="left", padx=8)

        self._load_summary()

    def _load_summary(self) -> None:
        data = self.storage.load()
        tareas = data.get("tareas", [])
        habitos = data.get("habitos", [])
        completadas = len([t for t in tareas if t.get("estado") == "completada"])
        texto = (
            f"Tareas totales: {len(tareas)}\n"
            f"Tareas completadas: {completadas}\n"
            f"Habitos registrados: {len(habitos)}\n"
            f"Items en inbox: {len(data.get('inbox_items', []))}\n"
        )
        self.summary_text.configure(state="normal")
        self.summary_text.delete("1.0", tk.END)
        self.summary_text.insert(tk.END, texto)
        self.summary_text.configure(state="disabled")

    def show_productivity_chart(self) -> None:
        """Muestra un resumen sencillo de productividad."""
        messagebox.showinfo("Productividad", "Aquí aparecerá un gráfico de productividad en futuras versiones.")

    def show_habit_streaks(self) -> None:
        """Muestra las rachas de hábitos."""
        habitos = self.storage.load().get("habitos", [])
        if not habitos:
            messagebox.showinfo("Rachas", "No se han registrado hábitos todavía.")
            return
        resumen = "\n".join(f"{habit.get('nombre')}: {habit.get('racha_actual', 0)} días" for habit in habitos)
        messagebox.showinfo("Rachas de hábitos", resumen)

    def export_report(self, format: str = "pdf") -> None:
        """Exporta los datos de la aplicación a un archivo."""
        try:
            ruta = self.storage.export_data(format=format)
            messagebox.showinfo("Exportar reporte", f"Exportación completada: {ruta}")
        except Exception as exc:
            messagebox.showerror("Exportar reporte", f"Error al exportar: {exc}")
