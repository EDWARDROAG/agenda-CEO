# ======================================================
# ARCHIVO: inbox_view.py
# UBICACIÓN: agenda_personal/gui/inbox_view.py
# FASE: F1
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:30
#
# 🎯 PROPÓSITO:
# Permitir capturar ideas rápidas y procesarlas después.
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
#    ✅ Implementación de la vista de inbox con captura rápida
# ======================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any


class InboxView(ttk.Frame):
    """Vista para captura rápida."""

    def __init__(self, parent: tk.Widget, storage: Any) -> None:
        super().__init__(parent)
        self.storage = storage
        self.inbox_items = []
        self.create_widgets()
        self.load_items()

    def create_widgets(self) -> None:
        """Crea la interfaz de captura rápida."""
        ttk.Label(self, text="Inbox rápido", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=16, pady=(16, 8))

        entry_frame = ttk.Frame(self)
        entry_frame.pack(fill="x", padx=16)
        self.capture_var = tk.StringVar()
        ttk.Entry(entry_frame, textvariable=self.capture_var).pack(side="left", fill="x", expand=True)
        ttk.Button(entry_frame, text="Capturar", command=self.quick_capture).pack(side="left", padx=8)

        self.listbox = tk.Listbox(self, height=12)
        self.listbox.pack(fill="both", expand=True, padx=16, pady=(12, 8))

        button_frame = ttk.Frame(self)
        button_frame.pack(fill="x", padx=16, pady=(0, 16))
        ttk.Button(button_frame, text="Procesar seleccionado", command=self.process_inbox).pack(side="left")
        ttk.Button(button_frame, text="Entrada por voz", command=self.voice_input).pack(side="left", padx=8)

    def load_items(self) -> None:
        """Carga los items del inbox desde el almacenamiento."""
        data = self.storage.load()
        self.inbox_items = data.get("inbox_items", [])
        self._render_items()

    def _render_items(self) -> None:
        self.listbox.delete(0, tk.END)
        for item in self.inbox_items:
            self.listbox.insert(tk.END, item.get("texto", ""))

    def _save_items(self) -> None:
        data = self.storage.load()
        data["inbox_items"] = self.inbox_items
        self.storage.save(data)

    def quick_capture(self) -> None:
        """Captura una idea rápida en el inbox."""
        texto = self.capture_var.get().strip()
        if not texto:
            messagebox.showwarning("Inbox rápido", "Introduce un texto para capturar.")
            return
        self.inbox_items.append({"texto": texto})
        self._save_items()
        self.capture_var.set("")
        self._render_items()

    def process_inbox(self) -> None:
        """Procesa el elemento seleccionado moviéndolo a tareas pendientes."""
        seleccion = self.listbox.curselection()
        if not seleccion:
            messagebox.showinfo("Procesar inbox", "Selecciona un elemento para procesar.")
            return
        indice = seleccion[0]
        item = self.inbox_items.pop(indice)
        data = self.storage.load()
        tareas = data.get("tareas", [])
        tareas.append({
            "id": f"inbox_{len(tareas) + 1}",
            "titulo": item.get("texto", "Sin título"),
            "descripcion": "Capturado desde inbox",
            "estado": "pendiente",
            "prioridad": 3,
            "energia_requerida": "media",
            "tiempo_estimado": 0,
            "tiempo_real": 0,
            "fecha_limite": "",
            "etiquetas": [],
            "recurrencia": None,
        })
        data["tareas"] = tareas
        data["inbox_items"] = self.inbox_items
        self.storage.save(data)
        self._render_items()
        messagebox.showinfo("Procesar inbox", "El elemento ha sido convertido en tarea.")

    def voice_input(self) -> None:
        """Acción alternativa para entrada por voz."""
        messagebox.showinfo("Entrada por voz", "Esta funcionalidad no está disponible en esta versión.")
