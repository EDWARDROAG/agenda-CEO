# ======================================================
# ARCHIVO: main_window.py
# UBICACIÓN: agenda_personal/gui/main_window.py
# FASE: F1
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:55
#
# 🎯 PROPÓSITO:
# Ventana principal de la aplicación con pestañas para los módulos del MVP.
#
# 📦 DEPENDENCIAS:
# - tkinter: interfaz gráfica
# - ttk: widgets estilizados
# - core.storage: persistencia de datos
# - gui.dashboard: panel de control
# - gui.task_view: gestión de tareas
# - gui.inbox_view: inbox rápido
# - gui.habit_tracker: seguimiento de hábitos
# - gui.stats_view: estadísticas
# - gui.settings_view: configuración
# - gui.time_blocking: bloques de tiempo
# - gui.review_dialog: diálogo de revisiones
#
# 🔗 RELACIONES:
# - Importa de: core.storage, gui.*
# - Es importado por: main.py
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:55
#    ✅ Integración de las vistas principales en la ventana principal
# ======================================================

import tkinter as tk
from tkinter import ttk, messagebox

from core.storage import Storage
from gui.dashboard import DashboardFrame
from gui.task_view import TaskView
from gui.inbox_view import InboxView
from gui.habit_tracker import HabitTracker
from gui.stats_view import StatsView
from gui.settings_view import SettingsView
from gui.time_blocking import TimeBlockingView
from gui.review_dialog import ReviewDialog


class MainWindow:
    """Ventana principal de la agenda personal."""

    def __init__(self) -> None:
        self.root = tk.Tk()
        self.storage = Storage(data_dir="data")
        self.setup_window()
        self.create_widgets()

    def setup_window(self) -> None:
        """Configura la ventana principal."""
        self.root.title("Agenda Personal - CEO de tu Vida")
        self.root.geometry("1200x700")
        self.root.minsize(800, 500)

    def create_widgets(self) -> None:
        """Crea los widgets principales de la interfaz."""
        self.create_menu()
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.dashboard_frame = DashboardFrame(self.notebook, self.storage)
        self.tareas_frame = TaskView(self.notebook, self.storage)
        self.inbox_frame = InboxView(self.notebook, self.storage)
        self.habitos_frame = HabitTracker(self.notebook, self.storage)
        self.stats_frame = StatsView(self.notebook, self.storage)
        self.settings_frame = SettingsView(self.notebook, self.storage)
        self.time_blocking_frame = TimeBlockingView(self.notebook, self.storage)

        self.notebook.add(self.dashboard_frame, text="Dashboard")
        self.notebook.add(self.tareas_frame, text="Tareas")
        self.notebook.add(self.inbox_frame, text="Inbox")
        self.notebook.add(self.habitos_frame, text="Hábitos")
        self.notebook.add(self.stats_frame, text="Estadísticas")
        self.notebook.add(self.settings_frame, text="Configuración")
        self.notebook.add(self.time_blocking_frame, text="Time Blocking")

        self.status_bar = ttk.Label(self.root, text="Bienvenido a Agenda Personal", relief="sunken", anchor="w")
        self.status_bar.pack(fill="x", side="bottom")

    def create_menu(self) -> None:
        """Crea la barra de menú principal."""
        menu_bar = tk.Menu(self.root)
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Nueva revisión", command=self.open_review_dialog)
        file_menu.add_separator()
        file_menu.add_command(label="Salir", command=self.on_exit)
        menu_bar.add_cascade(label="Archivo", menu=file_menu)

        ayuda_menu = tk.Menu(menu_bar, tearoff=0)
        ayuda_menu.add_command(label="Acerca de", command=self.show_about)
        menu_bar.add_cascade(label="Ayuda", menu=ayuda_menu)

        self.root.config(menu=menu_bar)

    def open_review_dialog(self) -> None:
        """Abre el diálogo de revisión semanal."""
        ReviewDialog(self.root, self.storage, "Semanal")

    def show_about(self) -> None:
        """Muestra información de la aplicación."""
        messagebox.showinfo(
            "Acerca de",
            "Agenda Personal - Sistema CEO de tu Vida\nVersión inicial F1",
        )

    def on_exit(self) -> None:
        """Cierra la aplicación con confirmación."""
        if messagebox.askokcancel("Salir", "¿Deseas cerrar la aplicación?"):
            self.root.quit()

    def run(self) -> None:
        """Ejecuta el bucle principal de tkinter."""
        self.root.mainloop()
