# ======================================================
# ARCHIVO: task_view.py
# UBICACIÓN: agenda_personal/gui/task_view.py
# FASE: F1
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:30
#
# 🎯 PROPÓSITO:
# Proveer una interfaz básica para crear, editar y completar tareas.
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
#    ✅ Implementación de la vista de tareas con CRUD básico
# ======================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any, Dict, List, Optional
import uuid


class TaskView(ttk.Frame):
    """Vista para gestionar tareas."""

    def __init__(self, parent: tk.Widget, storage: Any) -> None:
        super().__init__(parent)
        self.storage = storage
        self.tasks: List[Dict[str, Any]] = []
        self.create_widgets()
        self.refresh_task_list()

    def create_widgets(self) -> None:
        """Crea la interfaz de tareas."""
        heading = ttk.Label(self, text="Gestión de tareas", font=("Segoe UI", 14, "bold"))
        heading.pack(anchor="w", padx=16, pady=(16, 8))

        button_frame = ttk.Frame(self)
        button_frame.pack(fill="x", padx=16, pady=(0, 8))

        ttk.Button(button_frame, text="Añadir tarea", command=self.add_task).pack(side="left")
        ttk.Button(button_frame, text="Editar tarea", command=self.edit_task).pack(side="left", padx=8)
        ttk.Button(button_frame, text="Completar tarea", command=self.complete_task).pack(side="left", padx=8)
        ttk.Button(button_frame, text="Refrescar", command=self.refresh_task_list).pack(side="left", padx=8)

        columns = ("id", "titulo", "estado", "prioridad", "fecha_limite")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", selectmode="browse")
        self.tree.heading("id", text="ID")
        self.tree.heading("titulo", text="Título")
        self.tree.heading("estado", text="Estado")
        self.tree.heading("prioridad", text="Prioridad")
        self.tree.heading("fecha_limite", text="Fecha límite")
        self.tree.column("id", width=120)
        self.tree.column("titulo", width=240)
        self.tree.column("estado", width=120)
        self.tree.column("prioridad", width=80, anchor="center")
        self.tree.column("fecha_limite", width=120, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def refresh_task_list(self) -> None:
        """Carga tareas desde almacenamiento y actualiza la vista."""
        data = self.storage.load()
        self.tasks = data.get("tareas", [])
        self.tree.delete(*self.tree.get_children())
        for tarea in self.tasks:
            self.tree.insert(
                "",
                "end",
                iid=str(tarea.get("id", "")),
                values=(
                    tarea.get("id", ""),
                    tarea.get("titulo", ""),
                    tarea.get("estado", "pendiente"),
                    tarea.get("prioridad", 3),
                    tarea.get("fecha_limite", ""),
                ),
            )

    def _save_tasks(self) -> None:
        data = self.storage.load()
        data["tareas"] = self.tasks
        self.storage.save(data)

    def add_task(self) -> None:
        """Abre un diálogo para añadir una tarea nueva."""
        dialog = tk.Toplevel(self)
        dialog.title("Añadir tarea")
        dialog.geometry("420x320")
        dialog.transient(self)
        dialog.grab_set()

        ttk.Label(dialog, text="Título:").pack(anchor="w", padx=12, pady=(12, 2))
        title_var = tk.StringVar()
        ttk.Entry(dialog, textvariable=title_var).pack(fill="x", padx=12)

        ttk.Label(dialog, text="Descripción:").pack(anchor="w", padx=12, pady=(12, 2))
        description_var = tk.StringVar()
        ttk.Entry(dialog, textvariable=description_var).pack(fill="x", padx=12)

        ttk.Label(dialog, text="Prioridad (1-5):").pack(anchor="w", padx=12, pady=(12, 2))
        priority_var = tk.IntVar(value=3)
        ttk.Spinbox(dialog, from_=1, to=5, textvariable=priority_var, width=6).pack(anchor="w", padx=12)

        ttk.Label(dialog, text="Fecha límite (YYYY-MM-DD):").pack(anchor="w", padx=12, pady=(12, 2))
        due_date_var = tk.StringVar()
        ttk.Entry(dialog, textvariable=due_date_var).pack(fill="x", padx=12)

        def save_new_task() -> None:
            titulo = title_var.get().strip()
            if not titulo:
                messagebox.showwarning("Validación", "El título es requerido.")
                return
            nueva_tarea = {
                "id": str(uuid.uuid4()),
                "titulo": titulo,
                "descripcion": description_var.get().strip(),
                "estado": "pendiente",
                "prioridad": int(priority_var.get()),
                "energia_requerida": "media",
                "tiempo_estimado": 0,
                "tiempo_real": 0,
                "fecha_limite": due_date_var.get().strip(),
                "etiquetas": [],
                "recurrencia": None,
            }
            self.tasks.append(nueva_tarea)
            self._save_tasks()
            self.refresh_task_list()
            dialog.destroy()

        ttk.Button(dialog, text="Guardar", command=save_new_task).pack(pady=16)

    def edit_task(self) -> None:
        """Edita la tarea seleccionada en la vista."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Editar tarea", "Selecciona una tarea primero.")
            return

        tarea_id = selected[0]
        tarea = next((t for t in self.tasks if str(t.get("id")) == tarea_id), None)
        if tarea is None:
            return

        dialog = tk.Toplevel(self)
        dialog.title("Editar tarea")
        dialog.geometry("420x360")
        dialog.transient(self)
        dialog.grab_set()

        ttk.Label(dialog, text="Título:").pack(anchor="w", padx=12, pady=(12, 2))
        title_var = tk.StringVar(value=tarea.get("titulo", ""))
        ttk.Entry(dialog, textvariable=title_var).pack(fill="x", padx=12)

        ttk.Label(dialog, text="Descripción:").pack(anchor="w", padx=12, pady=(12, 2))
        description_var = tk.StringVar(value=tarea.get("descripcion", ""))
        ttk.Entry(dialog, textvariable=description_var).pack(fill="x", padx=12)

        ttk.Label(dialog, text="Estado:").pack(anchor="w", padx=12, pady=(12, 2))
        estado_var = tk.StringVar(value=tarea.get("estado", "pendiente"))
        ttk.Combobox(dialog, textvariable=estado_var, values=["pendiente", "en_progreso", "completada", "bloqueada"], state="readonly").pack(fill="x", padx=12)

        ttk.Label(dialog, text="Fecha límite (YYYY-MM-DD):").pack(anchor="w", padx=12, pady=(12, 2))
        due_date_var = tk.StringVar(value=tarea.get("fecha_limite", ""))
        ttk.Entry(dialog, textvariable=due_date_var).pack(fill="x", padx=12)

        def save_changes() -> None:
            tarea["titulo"] = title_var.get().strip()
            tarea["descripcion"] = description_var.get().strip()
            tarea["estado"] = estado_var.get()
            tarea["fecha_limite"] = due_date_var.get().strip()
            self._save_tasks()
            self.refresh_task_list()
            dialog.destroy()

        ttk.Button(dialog, text="Guardar cambios", command=save_changes).pack(pady=16)

    def complete_task(self) -> None:
        """Marca la tarea seleccionada como completada."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Completar tarea", "Selecciona una tarea primero.")
            return

        tarea_id = selected[0]
        for tarea in self.tasks:
            if str(tarea.get("id")) == tarea_id:
                tarea["estado"] = "completada"
                break

        self._save_tasks()
        self.refresh_task_list()

    def filter_tasks(self, filter_type: str) -> None:
        """Filtra tareas por estado."""
        data = self.storage.load()
        tareas = data.get("tareas", [])
        if filter_type and filter_type != "todos":
            tareas = [t for t in tareas if t.get("estado") == filter_type]
        self.tree.delete(*self.tree.get_children())
        for tarea in tareas:
            self.tree.insert(
                "",
                "end",
                iid=str(tarea.get("id", "")),
                values=(
                    tarea.get("id", ""),
                    tarea.get("titulo", ""),
                    tarea.get("estado", "pendiente"),
                    tarea.get("prioridad", 3),
                    tarea.get("fecha_limite", ""),
                ),
            )
