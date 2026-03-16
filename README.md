# 🎮 GameDev Management — Prototipo UI

Prototipo de interfaz gráfica de escritorio construido con **Python + Tkinter** para la gestión de un estudio de desarrollo de videojuegos. Contiene los formularios visuales de las 4 módulos principales del sistema, sin conexión a base de datos.

---

## 📋 Descripción

Este archivo es el **diseño visual (mockup funcional)** de la aplicación. Define la estructura de formularios, campos, combos y botones que conforman la interfaz del sistema de gestión. Sirve como base para la versión completa con conexión a MySQL.

---

## 🖥️ Pestañas del Sistema

### 🎮 Pestaña 1 — Video Juegos
Formulario para registrar proyectos de videojuegos con los campos:

| Campo | Tipo |
|---|---|
| Código Único | Entry |
| Título | Entry |
| Género | Combobox (Acción, Aventura, Estrategia, Rol) |
| Plataformas Objetivo | Combobox (PC, Consolas, Móviles) |
| Clasificación | Radiobutton (ESRB / PEGI) |
| Fecha Inicio de Desarrollo | Entry |
| Fecha de Lanzamiento Prevista | Entry |
| Presupuesto Asignado | Entry |
| Motor Gráfico Utilizado | Entry |
| Equipo de Desarrollo | Entry |
| Estado Actual | Radiobutton (Activo / Inactivo / En mantenimiento / Suspendido) |

**Botones:** Guardar · Actualizar · Eliminar · Limpiar

---

### 👤 Pestaña 2 — Miembros
Formulario para gestionar los miembros del equipo:

| Campo | Tipo |
|---|---|
| Código de Empleado | Entry |
| Nombres | Entry |
| Apellidos | Entry |
| Especialidad | Combobox (Programación, Arte, Diseño, Música, Testing) |
| Habilidades Específicas | Entry |
| Experiencia Previa | Entry |
| Proyectos Asignados | Entry |
| Dedicación y Rol | Entry |

---

### 📋 Pestaña 3 — Tareas de Desarrollo
Formulario para registrar y hacer seguimiento de tareas:

| Campo | Tipo |
|---|---|
| Código Único | Entry |
| Proyecto | Entry |
| Módulo | Combobox (Jugabilidad, Gráficos, Sonido, IA) |
| Descripción | Entry |
| Prioridad | Entry |
| Estado | Combobox (Pendiente, En Proceso, Revisión, Completada) |
| Responsable | Entry |
| Fecha de Asignación | Entry |
| Fecha Límite | Entry |
| Porcentaje de Avance y Dependencias | Entry |

---

### 🖼️ Pestaña 4 — Assets Gráficos
Formulario para administrar los assets visuales del proyecto:

| Campo | Tipo |
|---|---|
| Código Único | Entry |
| Nombre | Entry |
| Tipo | Combobox (Personaje, Escenario, Objeto, Interfaz) |
| Descripción | Entry |
| Formato | Entry |
| Resolución | Entry |
| Artista Responsable | Entry |
| Versión Actual | Entry |
| Fecha de Última Modificación | Entry |
| Requisitos Técnicos y Estado de Aprobación | Entry |

---

## ▶️ Cómo ejecutarlo

**Requisitos:** Python 3.x — Tkinter viene incluido con Python, no necesita instalación adicional.

```bash
python northwind_ui.py
```

La ventana se abre en **850×700 px** con las 4 pestañas listas para explorar.

---

## 📁 Estructura

```
northwind-ui/
├── northwind_ui.py    # Prototipo de interfaz
└── README.md
```

---

## 🔗 Relación con el Proyecto Completo

Este prototipo es la base visual del sistema. La versión completa (`gamedev_crud.py`) agrega:
- ✅ Conexión a MySQL con `mysql-connector-python`
- ✅ CRUD completo via Stored Procedures
- ✅ Treeview para visualizar registros
- ✅ Barra de búsqueda
- ✅ Exportación a Excel con `openpyxl`

---

## 🧠 Conceptos que practica

- Creación de ventanas con `tk.Tk()`
- Organización en pestañas con `ttk.Notebook`
- Layouts con `.grid()` y `.pack()`
- Uso de `ttk.Combobox`, `ttk.Radiobutton` y `tk.Entry`
- Botones con colores personalizados (`bg`, `fg`)

---

## 📄 Licencia

Uso académico / educativo.
