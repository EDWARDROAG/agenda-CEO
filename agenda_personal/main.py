# ======================================================
# ARCHIVO: main.py
# UBICACIÓN: agenda_personal/main.py
# FASE: F0
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:00
#
# 🎯 PROPÓSITO:
# Punto de entrada de la aplicación GUI Agenda Personal
#
# 📦 DEPENDENCIAS:
# - gui.main_window: ventana principal y componentes UI
#
# 🔗 RELACIONES:
# - Importa de: gui.main_window
# - Es importado por: ninguno
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:00
#    ✅ Implementación de main.py con apertura de ventana principal
# ======================================================

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.main_window import MainWindow


def main() -> None:
    """Punto de entrada principal de la aplicación."""
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()
