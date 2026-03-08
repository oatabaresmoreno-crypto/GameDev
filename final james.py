"""
DROP TABLE IF EXISTS OrderDetails;
DROP TABLE IF EXISTS Orders;
DROP TABLE IF EXISTS Products;
DROP TABLE IF EXISTS Categories;
DROP TABLE IF EXISTS Customers;
DROP TABLE IF EXISTS Employees;
DROP TABLE IF EXISTS Shippers;
DROP TABLE IF EXISTS Suppliers;
"""

import tkinter as tk
from tkinter import ttk
from tkinter.ttk import Combobox
from tkinter import Tk, Radiobutton, IntVar


# Crear la ventana principal
root = tk.Tk()
root.geometry('850x700')
root.title("Northwind Management")
var = IntVar()

# Crear el widget Notebook (pestañas)
notebook = ttk.Notebook(root)

# Crear los frames que irán dentro de las pestañas
tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)
tab3 = ttk.Frame(notebook)
tab4 = ttk.Frame(notebook)

# Añadir las pestañas al Notebook
notebook.add(tab1, text="Video Juegos")
notebook.add(tab2, text="Miembros")
notebook.add(tab3, text="Tareas de desarrollo")
notebook.add(tab4, text="Assets graficos")

# Empaquetar el Notebook para que se muestre en la ventana
notebook.pack(expand=True, fill="both")

# CONTENIDO DE LA PESTAÑA 1 (PRODUCTS)
# Título
titulo = tk.Label(tab1,
                  text="Formulario de Video Juego",
                  font=("Arial", 16, "bold"),
                  fg="blue")
titulo.pack(pady=20)

# Frame para contener el formulario
form_frame = tk.Frame(tab1)
form_frame.pack(pady=20, anchor="w", padx=50)

# Fila 1: Codigo unico
tk.Label(form_frame, text="Codigo Unico:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
CustomerID = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
CustomerID.grid(row=1, column=1, sticky="w", pady=10)

# Fila 2: Titulo
tk.Label(form_frame, text="Titulo:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
titulo = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
titulo.grid(row=2, column=1, sticky="w", pady=10)

# Fila 3: Genero
tk.Label(form_frame, text="Genero:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
combo = ttk.Combobox(form_frame, values=["Accion", "Aventura", "Estrategia", "Rol"], width=23, font=("Arial", 12))
combo.grid(row=3, column=1, sticky="w", pady=10)

# Fila 4: Plataformas Objetivo
tk.Label(form_frame, text="Plataformas Objetivo:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
combo = ttk.Combobox(form_frame, values=["PC", "Consolas", "Moviles"], width=23, font=("Arial", 12))
combo.grid(row=4, column=1, sticky="w", pady=10)

# Fila 5: Clasificacion
tk.Label(form_frame, text="Clasificacion:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
radio_button1 = ttk.Radiobutton(form_frame, text="ESRB", variable=var, value=1)
radio_button2 = ttk.Radiobutton(form_frame, text="PEGI", variable=var, value=2)
radio_button1.grid(row=5, column=1, sticky="w", pady=10)
radio_button2.grid(row=5, column=2, sticky="w", pady=10)

# Fila 6: Fecha Inicio de Desarrollo
tk.Label(form_frame, text="Fecha Inicio de Desarrollo:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
Price = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Price.grid(row=6, column=1, sticky="w", pady=10)

# Fila 7: Fecha De Lanzamiento Prevista
tk.Label(form_frame, text="Fecha De Lanzamiento Prevista:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
Price = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Price.grid(row=7, column=1, sticky="w", pady=10)

# Fila 8: Presupuesto asignado
tk.Label(form_frame, text="Presupuesto asignado:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
Price = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Price.grid(row=8, column=1, sticky="w", pady=10)

# Fila 9: Motor Grafico Utilizado
tk.Label(form_frame, text="Motor Grafico Utilizado:", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
Price = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Price.grid(row=9, column=1, sticky="w", pady=10)

# Fila 10: Equipo De Desarrollo
tk.Label(form_frame, text="Equipo De Desarrollo:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
Price = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Price.grid(row=10, column=1, sticky="w", pady=10)

# Fila 11: Estado Actual
tk.Label(form_frame, text="Estado Actual:", font=("Arial", 12)).grid(row=11, column=0, sticky="w", padx=(0, 10), pady=10)
ttk.Radiobutton(form_frame, text="Activo", variable=var, value="Activo").grid(row=11, column=1, sticky="w")
ttk.Radiobutton(form_frame, text="Inactivo", variable=var, value="En desarrollo").grid(row=11, column=2, sticky="w")
ttk.Radiobutton(form_frame, text="En mantenimiento", variable=var, value="Mantenimiento").grid(row=11, column=3, sticky="w")
ttk.Radiobutton(form_frame, text="Suspendido", variable=var, value="Suspendido").grid(row=11, column=4, sticky="w")



# Frame para botones
button_frame = tk.Frame(tab1)
button_frame.pack(pady=20)

# Botones de acción
btn_save = tk.Button(button_frame, text="Guardar", font=("Arial", 12), bg="#4CAF50", fg="white", width=10)
btn_save.pack(side=tk.LEFT, padx=5)

btn_update = tk.Button(button_frame, text="Actualizar", font=("Arial", 12), bg="#2196F3", fg="white", width=10)
btn_update.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(button_frame, text="Eliminar", font=("Arial", 12), bg="#f44336", fg="white", width=10)
btn_delete.pack(side=tk.LEFT, padx=5)

btn_clear = tk.Button(button_frame, text="Limpiar", font=("Arial", 12), bg="#FF9800", fg="white", width=10)
btn_clear.pack(side=tk.LEFT, padx=5)

#--------------------------------------
# CONTENIDO DE LA PESTAÑA 2 (MIEMBROS)
titulo2 = tk.Label(tab2, text="MIEMBROS", font=("Arial", 16, "bold"), fg="green")
titulo2.pack(pady=20)

form_frame = tk.Frame(tab2)
form_frame.pack(pady=20, anchor="w", padx=50)

# Fila 1: Codigo De Empleado
tk.Label(form_frame, text="Codigo De Empleado:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
Codigo_De_EmpleadoID = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Codigo_De_EmpleadoID.grid(row=1, column=1, sticky="w", pady=10)

# Fila 2: Nombres
tk.Label(form_frame, text="Nombres:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
Nombres = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Nombres.grid(row=2, column=1, sticky="w", pady=10)

# Fila 3: Apellidos
tk.Label(form_frame, text="Apellidos:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
Apellidos = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Apellidos.grid(row=3, column=1, sticky="w", pady=10)

# Fila 4: Especialidad
tk.Label(form_frame, text="Especialidad:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
combo = ttk.Combobox(form_frame, values=["Programacion", "Arte", "Diseño", "Musica", "Testing"], width=23, font=("Arial", 12))
combo.grid(row=4, column=1, sticky="w", pady=10)

# Fila 5: Habilidades Especificas
tk.Label(form_frame, text="Habilidades Especificas:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
habilidades_especificas = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
habilidades_especificas.grid(row=5, column=1, sticky="w", pady=10)

# Fila 6: Experiencia Previa
tk.Label(form_frame, text="Experiencia Previa:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
experiencia_previa = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
experiencia_previa.grid(row=6, column=1, sticky="w", pady=10)

# Fila 7: Proyectos Asignados
tk.Label(form_frame, text="Proyectos Asignados:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
proyectos_asignados = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
proyectos_asignados.grid(row=7, column=1, sticky="w", pady=10)

# Fila 8: Porcentaje de dedicacion y rol en el proyecto
tk.Label(form_frame, text="Dedicacion y Rol:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
dedicacion_rol = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
dedicacion_rol.grid(row=8, column=1, sticky="w", pady=10)


#--------------------------------------
# PESTAÑA 3 (Tareas De Desarrollo)
titulo3 = tk.Label(tab3, text="Tareas De Desarrollo", font=("Arial", 16, "bold"), fg="red")
titulo3.pack(pady=20)

form_frame = tk.Frame(tab3)
form_frame.pack(pady=20, anchor="w", padx=50)

# Fila 1: Codigo Unico
tk.Label(form_frame, text="Codigo Unico:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
codigo_unicoID = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
codigo_unicoID.grid(row=1, column=1, sticky="w", pady=10)

# Fila 2: Proyecto
tk.Label(form_frame, text="Proyecto:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
proyecto = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
proyecto.grid(row=2, column=1, sticky="w", pady=10)

# Fila 3: Modulo
tk.Label(form_frame, text="Modulo:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
combo = ttk.Combobox(form_frame, values=["Jugabilidad", "Graficos", "Sonido", "IA"], width=23, font=("Arial", 12))
combo.grid(row=3, column=1, sticky="w", pady=10)

# Fila 4: Descripcion
tk.Label(form_frame, text="Descripcion:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
descripcion = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
descripcion.grid(row=4, column=1, sticky="w", pady=10)

# Fila 5: Prioridad
tk.Label(form_frame, text="Prioridad:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
prioridad = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
prioridad.grid(row=5, column=1, sticky="w", pady=10)

# Fila 6: Estado
tk.Label(form_frame, text="Estado:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
combo = ttk.Combobox(form_frame, values=["Pendiente", "En Proceso", "Revision", "Completada"], width=23, font=("Arial", 12))
combo.grid(row=6, column=1, sticky="w", pady=10)

# Fila 7: Responsable
tk.Label(form_frame, text="Responsable:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
responsable = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
responsable.grid(row=7, column=1, sticky="w", pady=10)

# Fila 8: Fecha De Asignacion
tk.Label(form_frame, text="Fecha De Asignacion:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
fecha_de_asignacion = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
fecha_de_asignacion.grid(row=8, column=1, sticky="w", pady=10)

# Fila 9: Fecha Limite
tk.Label(form_frame, text=" Fecha Limite:", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
fecha_limite = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
fecha_limite.grid(row=9, column=1, sticky="w", pady=10)

# Fila 10: Percentaje de avances y dependencias.
tk.Label(form_frame, text=" Percentaje de avances y dependencias:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
Percentaje_de_avances_dependencias = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Percentaje_de_avances_dependencias.grid(row=10, column=1, sticky="w", pady=10)

#--------------------------------------
# Pestaña 4 (Sales)
titulo4 = tk.Label(tab4, text="ASSETS GRAFICOS", font=("Arial", 16, "bold"), fg="red")
titulo4.pack(pady=20)

form_frame = tk.Frame(tab4)
form_frame.pack(pady=20, anchor="w", padx=50)

# Fila 1: Codigo Unico
tk.Label(form_frame, text="Codigo Unico:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
codigounicoID = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
codigounicoID.grid(row=1, column=1, sticky="w", pady=10)

# Fila 2: Nombre
tk.Label(form_frame, text="Nombre:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
nombre = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
nombre.grid(row=2, column=1, sticky="w", pady=10)

# Fila 3: Tipo
tk.Label(form_frame, text="Tipo:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
combo = ttk.Combobox(form_frame, values=["Personaje", "Escenario", "Objeto", "Interfaz"], width=23, font=("Arial", 12))
combo.grid(row=3, column=1, sticky="w", pady=10)

# Fila 4: Descripcion
tk.Label(form_frame, text="Descripcion:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
descripcion = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
descripcion.grid(row=4, column=1, sticky="w", pady=10)

# Fila 5: Formato
tk.Label(form_frame, text="Formato:", font=("Arial", 12)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
descripcion = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
descripcion.grid(row=5, column=1, sticky="w", pady=10)

# Fila 6: Resolucion
tk.Label(form_frame, text="Resolucion:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
resolucion = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
resolucion.grid(row=6, column=1, sticky="w", pady=10)

# Fila 6: Resolucion
tk.Label(form_frame, text="Resolucion:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
resolucion = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
resolucion.grid(row=6, column=1, sticky="w", pady=10)

# Fila 7: Artista Responsable
tk.Label(form_frame, text="Artista Responsable:", font=("Arial", 12)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
artista_responsable = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
artista_responsable.grid(row=7, column=1, sticky="w", pady=10)

# Fila 8: Version Actual
tk.Label(form_frame, text="Version Actual:", font=("Arial", 12)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
version_actual = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
version_actual.grid(row=8, column=1, sticky="w", pady=10)

# Fila 9: Fecha De Ultima Modificacion
tk.Label(form_frame, text="Fecha De Ultima Modificacion:", font=("Arial", 12)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
fecha_ultima_modificacion = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
fecha_ultima_modificacion.grid(row=9, column=1, sticky="w", pady=10)

# Fila 10: Requisitos Tecnicos Y Estado De Aprobacion
tk.Label(form_frame, text="Requisitos Tecnicos Y Estado De Aprobacion:", font=("Arial", 12)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
requisitos_tecnicos_estado_aprobacion = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
requisitos_tecnicos_estado_aprobacion.grid(row=10, column=1, sticky="w", pady=10)



root.mainloop()