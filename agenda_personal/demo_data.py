# ======================================================
# ARCHIVO: demo_data.py
# UBICACIÓN: agenda_personal/demo_data.py
# FASE: F2
# VERSIÓN: 1.0
# ÚLTIMA ACTUALIZACIÓN: 2026-05-05 14:30
#
# 🎯 PROPÓSITO:
# Script para generar datos de demostración para la aplicación.
#
# 📦 DEPENDENCIAS:
# - commands.task_cmds: para crear tareas
# - commands.project_cmds: para crear proyectos
# - commands.habit_cmds: para crear hábitos
# - core.storage: para persistencia
#
# 🔗 RELACIONES:
# - Usa: Storage, commands modules
# - Es usado por: desarrollo, demostración
#
# 📋 HISTORIAL DE CAMBIOS:
# ------------------------------------------------------
# 1.0 - 2026-05-05 14:30
#    ✅ Script de demostración inicial
# ======================================================

from datetime import date, timedelta
from uuid import uuid4

from core.storage import Storage


def create_demo_data() -> None:
    """Crea datos de demostración para la aplicación."""
    storage = Storage()
    data = storage.load()

    # Crear proyectos
    proyecto_trabajo = {
        "id": str(uuid4()),
        "nombre": "Proyecto Trabajo",
        "descripcion": "Tareas relacionadas con el trabajo",
        "area": "Profesional",
        "proyecto_padre": None,
        "progreso": 0.35,
    }

    proyecto_personal = {
        "id": str(uuid4()),
        "nombre": "Desarrollo Personal",
        "descripcion": "Tareas de crecimiento personal",
        "area": "Personal",
        "proyecto_padre": None,
        "progreso": 0.60,
    }

    data["proyectos"] = [proyecto_trabajo, proyecto_personal]

    # Crear tareas
    hoy = date.today()
    tareas = [
        {
            "id": str(uuid4()),
            "titulo": "Revisar propuesta cliente",
            "descripcion": "Revisar y comentar propuesta del cliente X",
            "proyecto_id": proyecto_trabajo["id"],
            "estado": "pendiente",
            "prioridad": 5,
            "energia_requerida": "media",
            "tiempo_estimado": 60,
            "tiempo_real": None,
            "fecha_limite": (hoy + timedelta(days=1)).isoformat(),
            "etiquetas": ["urgente", "cliente"],
            "recurrencia": None,
        },
        {
            "id": str(uuid4()),
            "titulo": "Ejercicio matutino",
            "descripcion": "30 minutos de ejercicio",
            "proyecto_id": proyecto_personal["id"],
            "estado": "completada",
            "prioridad": 3,
            "energia_requerida": "alta",
            "tiempo_estimado": 30,
            "tiempo_real": 35,
            "fecha_limite": hoy.isoformat(),
            "etiquetas": ["salud", "rutina"],
            "recurrencia": "diaria",
        },
        {
            "id": str(uuid4()),
            "titulo": "Planificar sprint",
            "descripcion": "Planificación del próximo sprint",
            "proyecto_id": proyecto_trabajo["id"],
            "estado": "pendiente",
            "prioridad": 4,
            "energia_requerida": "alta",
            "tiempo_estimado": 90,
            "tiempo_real": None,
            "fecha_limite": (hoy + timedelta(days=3)).isoformat(),
            "etiquetas": ["planning", "equipo"],
            "recurrencia": "semanal",
        },
        {
            "id": str(uuid4()),
            "titulo": "Lectura capítulo libro",
            "descripcion": "Leer un capítulo de 'Hábitos atómicos'",
            "proyecto_id": proyecto_personal["id"],
            "estado": "pendiente",
            "prioridad": 2,
            "energia_requerida": "baja",
            "tiempo_estimado": 45,
            "tiempo_real": None,
            "fecha_limite": (hoy + timedelta(days=2)).isoformat(),
            "etiquetas": ["aprendizaje", "rutina"],
            "recurrencia": "diaria",
        },
    ]

    data["tareas"] = tareas

    # Crear hábitos
    habitos = [
        {
            "id": str(uuid4()),
            "nombre": "Meditación",
            "tipo": "bienestar",
            "objetivo": "Meditar 10 minutos diariamente",
            "racha_actual": 12,
            "registros": [],
        },
        {
            "id": str(uuid4()),
            "nombre": "Escritura de diario",
            "tipo": "reflexión",
            "objetivo": "Escribir en diario antes de dormir",
            "racha_actual": 5,
            "registros": [],
        },
        {
            "id": str(uuid4()),
            "nombre": "Revisión semanal",
            "tipo": "planificación",
            "objetivo": "Hacer revisión semanal los domingos",
            "racha_actual": 8,
            "registros": [],
        },
    ]

    data["habitos"] = habitos

    # Crear reviews
    reviews = [
        {
            "id": str(uuid4()),
            "tipo": "diaria",
            "fecha": hoy.isoformat(),
            "logros": ["Completé el ejercicio matutino", "Terminé la propuesta"],
            "dificultades": ["Interrupciones del equipo", "Falta de concentración"],
        },
        {
            "id": str(uuid4()),
            "tipo": "semanal",
            "fecha": (hoy - timedelta(days=2)).isoformat(),
            "logros": [
                "Completé 3 proyectos importantes",
                "Mejoré la productividad 20%",
            ],
            "dificultades": ["Sobrecarga de tareas", "Gestión del tiempo"],
        },
    ]

    data["reviews"] = reviews

    # Guardar datos
    storage.save(data)
    print("✅ Datos de demostración creados exitosamente")
    print(f"   - {len(data['proyectos'])} proyectos")
    print(f"   - {len(data['tareas'])} tareas")
    print(f"   - {len(data['habitos'])} hábitos")
    print(f"   - {len(data['reviews'])} reviews")


if __name__ == "__main__":
    create_demo_data()
