import tkinter as tk
from tkinter import messagebox

# Aplicación GUI Básica probando Tkinter
# vamos a permitir que el usuario ingrese datos en una lista

# vamos agregar un elemento a la lista que crearemos
def agregar_elemento():
    texto = entrada.get()  # Obtenemos el texto escrito
    if texto.strip() != "":  # Vamos a validar que no esté vacío
        lista.insert(tk.END, texto)  # Insertamos al final de la lista
        entrada.delete(0, tk.END)    # Limpiamos el campo de texto
    else:
        messagebox.showwarning("Advertencia", "No puedes agregar un texto vacío.")

# Función para limpiar la lista completa
def limpiar_lista():
    lista.delete(0, tk.END)

# Ventana principal sobre la lista de elementos
ventana = tk.Tk()
ventana.title("Aplicación GUI - Lista de Elementos")
ventana.geometry("400x400")

# ---------------------- Componentes GUI ----------------------

# Etiqueta de título
etiqueta = tk.Label(ventana, text="Ingrese un elemento:", font=("Times New Roman", 12))
etiqueta.pack(pady=5)

# Campo de texto
entrada = tk.Entry(ventana, width=40)
entrada.pack(pady=5)

# Botón Agregar
boton_agregar = tk.Button(ventana, text="Agregar", command=agregar_elemento)
boton_agregar.pack(pady=5)

# Lista para indicar y mostrar los datos ingresados
lista = tk.Listbox(ventana, width=40, height=10)
lista.pack(pady=5)

# Botón Limpiar
boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar_lista)
boton_limpiar.pack(pady=5)

# Bucle principal
ventana.mainloop()