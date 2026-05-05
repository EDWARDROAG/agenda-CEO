# ======================================================
# ARCHIVO: models.py
# UBICACIÓN: agenda_personal/core/models.py
# FASE: F0
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 12:00
#
# 🎯 PROPÓSITO:
# Modelos de datos y serialización para la aplicación Agenda Personal
#
# 📦 DEPENDENCIAS:
# - dataclasses: definición de modelos
# - datetime: manejo de fechas y horas
# - enum: representación de estados enumerados
#
# 🔗 RELACIONES:
# - Importa de: ninguna
# - Es importado por: core.storage, gui.main_window, tests
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 12:00
#    ✅ Implementación de modelos con to_dict/from_dict
# ======================================================

from dataclasses import dataclass, field
from datetime import datetime, date
from enum import Enum
from typing import Any, Dict, List, Optional


class EstadoTarea(Enum):
    PENDIENTE = "pendiente"
    EN_PROGRESO = "en_progreso"
    COMPLETADA = "completada"
    BLOQUEADA = "bloqueada"


class NivelEnergia(Enum):
    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"


class TipoReview(Enum):
    DIARIA = "diaria"
    SEMANAL = "semanal"
    MENSUAL = "mensual"
    TRIMESTRAL = "trimestral"


def _serialize_value(value: Any) -> Any:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, list):
        return [_serialize_value(item) for item in value]
    if isinstance(value, dict):
        return {key: _serialize_value(item) for key, item in value.items()}
    return value


def _parse_date(value: Optional[str]) -> Optional[date]:
    if value is None or value == "":
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def _parse_datetime(value: Optional[str]) -> Optional[datetime]:
    if value is None or value == "":
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


@dataclass
class Tarea:
    """Modelo para tareas individuales"""
    id: str
    titulo: str
    descripcion: str = ""
    proyecto_id: Optional[str] = None
    estado: EstadoTarea = EstadoTarea.PENDIENTE
    prioridad: int = 3
    energia_requerida: NivelEnergia = NivelEnergia.MEDIA
    tiempo_estimado: int = 0
    tiempo_real: int = 0
    fecha_limite: Optional[date] = None
    etiquetas: List[str] = field(default_factory=list)
    recurrencia: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convierte la tarea a un diccionario serializable a JSON."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "proyecto_id": self.proyecto_id,
            "estado": _serialize_value(self.estado),
            "prioridad": self.prioridad,
            "energia_requerida": _serialize_value(self.energia_requerida),
            "tiempo_estimado": self.tiempo_estimado,
            "tiempo_real": self.tiempo_real,
            "fecha_limite": _serialize_value(self.fecha_limite),
            "etiquetas": self.etiquetas,
            "recurrencia": self.recurrencia,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Tarea":
        """Crea una tarea desde un diccionario deserializado."""
        return cls(
            id=str(data.get("id", "")),
            titulo=str(data.get("titulo", "")),
            descripcion=str(data.get("descripcion", "")),
            proyecto_id=data.get("proyecto_id"),
            estado=EstadoTarea(data.get("estado", EstadoTarea.PENDIENTE.value)),
            prioridad=int(data.get("prioridad", 3)),
            energia_requerida=NivelEnergia(data.get("energia_requerida", NivelEnergia.MEDIA.value)),
            tiempo_estimado=int(data.get("tiempo_estimado", 0)),
            tiempo_real=int(data.get("tiempo_real", 0)),
            fecha_limite=_parse_date(data.get("fecha_limite")),
            etiquetas=list(data.get("etiquetas", [])),
            recurrencia=data.get("recurrencia"),
        )


@dataclass
class Proyecto:
    """Modelo para proyectos"""
    id: str
    nombre: str
    descripcion: str = ""
    area: str = ""
    proyecto_padre: Optional[str] = None
    progreso: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "area": self.area,
            "proyecto_padre": self.proyecto_padre,
            "progreso": self.progreso,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Proyecto":
        return cls(
            id=str(data.get("id", "")),
            nombre=str(data.get("nombre", "")),
            descripcion=str(data.get("descripcion", "")),
            area=str(data.get("area", "")),
            proyecto_padre=data.get("proyecto_padre"),
            progreso=float(data.get("progreso", 0.0)),
        )


@dataclass
class Habito:
    """Modelo para hábitos."""
    id: str
    nombre: str
    tipo: str
    objetivo: float = 1.0
    racha_actual: int = 0
    registros: List[Dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "tipo": self.tipo,
            "objetivo": self.objetivo,
            "racha_actual": self.racha_actual,
            "registros": self.registros,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Habito":
        return cls(
            id=str(data.get("id", "")),
            nombre=str(data.get("nombre", "")),
            tipo=str(data.get("tipo", "")),
            objetivo=float(data.get("objetivo", 1.0)),
            racha_actual=int(data.get("racha_actual", 0)),
            registros=list(data.get("registros", [])),
        )


@dataclass
class Review:
    """Modelo para retrospectivas."""
    id: str
    tipo: TipoReview
    fecha: date
    logros: List[str] = field(default_factory=list)
    dificultades: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "tipo": _serialize_value(self.tipo),
            "fecha": _serialize_value(self.fecha),
            "logros": self.logros,
            "dificultades": self.dificultades,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Review":
        return cls(
            id=str(data.get("id", "")),
            tipo=TipoReview(data.get("tipo", TipoReview.SEMANAL.value)),
            fecha=_parse_date(data.get("fecha")) or date.today(),
            logros=list(data.get("logros", [])),
            dificultades=list(data.get("dificultades", [])),
        )


@dataclass
class BloqueTiempo:
    """Modelo para time blocking."""
    id: str
    tarea_id: Optional[str]
    inicio: datetime
    fin: datetime
    completado: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "tarea_id": self.tarea_id,
            "inicio": _serialize_value(self.inicio),
            "fin": _serialize_value(self.fin),
            "completado": self.completado,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BloqueTiempo":
        return cls(
            id=str(data.get("id", "")),
            tarea_id=data.get("tarea_id"),
            inicio=_parse_datetime(data.get("inicio")) or datetime.now(),
            fin=_parse_datetime(data.get("fin")) or datetime.now(),
            completado=bool(data.get("completado", False)),
        )
