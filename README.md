# Agenda Personal - Sistema CEO de tu Vida

![Status](https://img.shields.io/badge/status-MVP%20F0--F1-blue)
![Python](https://img.shields.io/badge/python-3.9%2B-green)
![License](https://img.shields.io/badge/license-MIT-gray)

Una aplicación de productividad personal inspirada en metodologías GTD, OKR y time blocking. Diseñada para gestionar tareas, proyectos, hábitos y tu energía personal desde una perspectiva de CEO de tu vida.

## Características Principales

### Fase F0-F1 (MVP Implementado ✅)
- **Dashboard** - Resumen de tu estado actual y tareas priorizadas
- **Gestión de Tareas** - CRUD completo con priorización automática
- **Proyectos** - Organiza tareas en proyectos jerárquicos
- **Inbox Rápido** - Captura ideas y procesarlas después
- **Persistencia JSON** - Datos guardados con backups automáticos
- **CLI Básica** - Comandos para tareas, proyectos y hábitos

### Fase F2+ (Próximas)
- Seguimiento de hábitos con rachas
- Estadísticas y reportes visuales
- Time blocking y calendario
- Revisiones periódicas (semanal/mensual)
- Notificaciones del sistema
- Exportación a CSV/PDF

## Instalación

### Requisitos
- Python 3.9 o superior
- pip

### Pasos

1. Clonar o descargar el repositorio
```bash
cd agenda-ceo
```

2. Crear entorno virtual (opcional pero recomendado)
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# o
source venv/bin/activate  # Linux/Mac
```

3. Instalar dependencias
```bash
pip install -r requirements.txt
```

## Uso

### Ejecutar la Aplicación GUI
```bash
cd agenda_personal
python main.py
```

La ventana principal se abrirá con 7 pestañas:
1. **Dashboard** - Métricas y resumen del día
2. **Tareas** - Gestión completa de tareas
3. **Inbox** - Captura rápida de ideas
4. **Hábitos** - Seguimiento de hábitos diarios
5. **Estadísticas** - Métricas y exportación
6. **Configuración** - Ajustes personales
7. **Time Blocking** - Planificación de bloques de tiempo

### Usar la CLI
Desde `agenda_personal/`:

```python
from commands.task_cmds import add_task, list_tasks, complete_task

# Agregar tarea
nueva_tarea = add_task("Implementar feature X", "Descripción", prioridad=2)

# Listar tareas
tareas = list_tasks()
for tarea in tareas:
    print(f"{tarea['titulo']} - {tarea['estado']}")

# Completar tarea
complete_task(nueva_tarea['id'])
```

## Estructura del Proyecto

```
agenda-ceo/
├── agenda_personal/
│   ├── main.py              # Punto de entrada
│   ├── core/
│   │   ├── models.py        # Dataclasses (Tarea, Proyecto, Habito, etc)
│   │   ├── storage.py       # Persistencia JSON + backups
│   │   ├── scheduler.py     # Recurrencias y fechas
│   │   └── prioritizer.py   # Algoritmo de priorización
│   ├── gui/
│   │   ├── main_window.py   # Ventana principal
│   │   ├── dashboard.py     # Dashboard de métricas
│   │   ├── task_view.py     # Vista de tareas
│   │   ├── inbox_view.py    # Inbox rápido
│   │   ├── habit_tracker.py # Seguimiento de hábitos
│   │   ├── stats_view.py    # Estadísticas
│   │   ├── settings_view.py # Configuración
│   │   ├── time_blocking.py # Time blocking
│   │   └── review_dialog.py # Diálogo de revisiones
│   ├── commands/
│   │   ├── task_cmds.py     # CLI para tareas
│   │   ├── project_cmds.py  # CLI para proyectos
│   │   ├── habit_cmds.py    # CLI para hábitos
│   │   ├── review_cmds.py   # CLI para revisiones
│   │   └── report_cmds.py   # Exportación y reportes
│   ├── utils/
│   │   ├── dates.py         # Utilidades de fecha
│   │   ├── logger.py        # Logging configurado
│   │   └── config.py        # Configuración centralizada
│   ├── tests/
│   │   ├── test_models.py   # Tests de modelos (16 tests ✅)
│   │   └── test_storage.py  # Tests de almacenamiento
│   └── data/                # Datos persistentes
│       ├── agenda_data.json # Archivo principal
│       ├── backups/         # Copias de seguridad automáticas
│       └── exports/         # Reportes exportados
├── requirements.txt
├── README.md
└── agent.md                 # Plan de desarrollo por fases
```

## Modelo de Datos

### JSON Estructura Principal (agenda_data.json)
```json
{
  "tareas": [
    {
      "id": "uuid",
      "titulo": "Tarea",
      "descripcion": "",
      "estado": "pendiente|en_progreso|completada|bloqueada",
      "prioridad": 1-5,
      "energia_requerida": "baja|media|alta",
      "fecha_limite": "YYYY-MM-DD",
      "etiquetas": [],
      "recurrencia": null|"diaria|semanal|mensual|trimestral"
    }
  ],
  "proyectos": [...],
  "habitos": [...],
  "reviews": [...],
  "bloques": [],
  "inbox_items": [],
  "settings": {}
}
```

## Tests Unitarios

Ejecutar tests:
```bash
cd agenda_personal
python -m unittest discover tests/ -v
```

**Status actual:** 16/16 tests pasando ✅
- test_models.py: Tests de serialización/deserialización
- test_storage.py: Tests de persistencia y backups

## Roadmap - Fases Futuras

| Fase | Descripción | Estado |
|------|-------------|--------|
| F0 | Setup + estructura | ✅ Completa |
| F1 | Tareas y proyectos | ✅ Completa |
| F2 | Hábitos + métricas | 🟡 Parcial |
| F3 | Time blocking + Pomodoro | 🟡 Parcial |
| F4 | Inbox GTD | ✅ Completa |
| F5 | OKRs + revisiones | 🟡 Parcial |
| F6 | Notificaciones + automatización | ⬜ Pendiente |
| F7 | Pulido + documentación | 🟡 En progreso |

## Convenciones de Código

- **PEP 8** compliant
- **Type hints** exhaustivos
- **Docstrings** Google/NumPy style
- **Dataclasses** para modelos
- **Inyección de dependencias** para Storage

## Archivos de Datos

- `data/agenda_data.json` - Base de datos principal (JSON)
- `data/backups/` - Copias automáticas con timestamp
- `data/exports/` - Reportes exportados (CSV, JSON)
- `logs/agenda_personal.log` - Log de la aplicación (rotativo)

## Características Técnicas

✅ **Persistencia**
- JSON con serialización personalizada para tipos complejos
- Backups automáticos antes de cada guardado
- Validación de integridad

✅ **Modelos de Datos**
- Dataclasses tipadas con métodos to_dict/from_dict
- Enumeraciones para estados (EstadoTarea, NivelEnergia, TipoReview)
- Campos opcionales y defaults coherentes

✅ **Algoritmos**
- Priorización automática considerando plazo, prioridad y energía
- Matriz de Eisenhower (urgente vs importante)
- Recurrencias (diaria, semanal, mensual, trimestral)

✅ **Interfaz Gráfica**
- Tkinter (nativo de Python)
- Notebook con pestañas personalizadas
- TreeView para listas de tareas
- Diálogos modales para edición

## Contribuir

Este es un proyecto educativo de demostración. Para mejoras:
1. Fork el repositorio
2. Crea una rama (`git checkout -b feature/nueva-funcionalidad`)
3. Commit los cambios (`git commit -m 'Add nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## Licencia

MIT License - Libre para usar en proyectos personales y comerciales.

## Próximos Pasos

- [ ] Implementar F3 completamente (Time Blocking + Pomodoro)
- [ ] Mejorar UI/UX con temas (claro/oscuro)
- [ ] Agregar tests para scheduler y prioritizer
- [ ] Notificaciones del sistema (plyer)
- [ ] Exportación a PDF
- [ ] Integración con Google Calendar (opcional)

---

**Versión:** 0.1.0 (MVP F0-F1)  
**Última actualización:** 5 de mayo de 2026  
**Autor:** Sistema CEO de Vida
