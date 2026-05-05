# ======================================================
# ARCHIVO: dates.py
# UBICACIÓN: agenda_personal/utils/dates.py
# FASE: F0
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:00
#
# 🎯 PROPÓSITO:
# Helpers para manejo de fechas y rangos de tiempo.
#
# 📦 DEPENDENCIAS:
# - datetime: manipulación de fechas y horas
#
# 🔗 RELACIONES:
# - Importa de: ninguna
# - Es importado por: core.models, gui.main_window, utils.logger
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:00
#    ✅ Implementación de utilidades de fecha básica
# ======================================================

from datetime import date, datetime, timedelta
from typing import Optional, Tuple


def today_date() -> date:
    """Devuelve la fecha actual local."""
    return date.today()


def parse_date(value: Optional[str]) -> Optional[date]:
    """Parsea una cadena ISO a date, o devuelve None."""
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def format_date(value: Optional[date], fmt: str = "%Y-%m-%d") -> str:
    """Formatea una fecha en cadena usando el formato dado."""
    if value is None:
        return ""
    return value.strftime(fmt)


def add_days(value: date, days: int) -> date:
    """Suma días a una fecha y devuelve la nueva fecha."""
    return value + timedelta(days=days)


def week_range(reference_date: Optional[date] = None) -> Tuple[date, date]:
    """Devuelve el inicio y fin de la semana para la fecha proporcionada."""
    current = reference_date or today_date()
    start = current - timedelta(days=current.weekday())
    end = start + timedelta(days=6)
    return start, end


def now_iso() -> str:
    """Devuelve la fecha y hora actual en formato ISO."""
    return datetime.now().isoformat(timespec="seconds")
