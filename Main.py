import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime

# -----------------------------
# Base de datos
# -----------------------------
def inicializar_bd():
    conn = sqlite3.connect("interacciones.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            saludo TEXT,
            fecha TEXT
        )
    """)
    conn.commit()
    conn.close()

# -----------------------------
# Saludar
# -----------------------------
def saludar():
    nombre = entrada_nombre.get().strip()

    if nombre == "":
        messagebox.showwarning("Advertencia", "Por favor ingresa tu nombre.")
        return

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    saludo = f"Hola {nombre}, hoy es {fecha}"

    etiqueta_resultado.config(text=saludo)

    conn = sqlite3.connect("interacciones.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO registros (nombre, saludo, fecha) VALUES (?, ?, ?)",
        (nombre, saludo, fecha)
    )
    conn.commit()
    conn.close()

# -----------------------------
# Limpiar pantalla
# -----------------------------
def limpiar():
    entrada_nombre.delete(0, tk.END)
    etiqueta_resultado.config(text="")

# -----------------------------
# Ver registros
# -----------------------------
def ver_registros():
    ventana_registros = tk.Toplevel(ventana)
    ventana_registros.title("Registros de interacción")
    ventana_registros.geometry("600x300")

    lista = tk.Listbox(ventana_registros, width=90)
    lista.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

    scrollbar = tk.Scrollbar(ventana_registros, command=lista.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    lista.config(yscrollcommand=scrollbar.set)

    conn = sqlite3.connect("interacciones.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, fecha FROM registros")
    registros = cursor.fetchall()
    conn.close()

    if not registros:
        lista.insert(tk.END, "No hay registros.")
        return

    for r in registros:
        lista.insert(tk.END, f"{r[0]} | {r[1]} | {r[2]}")

    # Evento click en registro
    def mostrar_detalle(event):
        seleccion = lista.curselection()
        if not seleccion:
            return

        item = lista.get(seleccion[0])
        partes = item.split("|")

        nombre = partes[1].strip()
        fecha = partes[2].strip()

        messagebox.showinfo(
            "Detalle del registro",
            f"El usuario {nombre} fue saludado el {fecha}"
        )

    lista.bind("<<ListboxSelect>>", mostrar_detalle)

# -----------------------------
# Interfaz gráfica
# -----------------------------
inicializar_bd()

ventana = tk.Tk()
ventana.title("Saludo con Registro")
ventana.geometry("420x300")

tk.Label(ventana, text="Ingresa tu nombre:", font=("Arial", 12)).pack(pady=10)

entrada_nombre = tk.Entry(ventana, font=("Arial", 12))
entrada_nombre.pack()

# Contenedor de botones
frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=15)

tk.Button(
    frame_botones,
    text="Saludar",
    width=12,
    command=saludar
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_botones,
    text="Limpiar",
    width=12,
    command=limpiar
).grid(row=0, column=1, padx=5)

tk.Button(
    frame_botones,
    text="Ver registros",
    width=12,
    command=ver_registros
).grid(row=0, column=2, padx=5)

etiqueta_resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 12),
    fg="blue",
    wraplength=380
)
etiqueta_resultado.pack(pady=10)

ventana.mainloop()
