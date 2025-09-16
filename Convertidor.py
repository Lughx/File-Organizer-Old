from tkinter import *
from tkinter import filedialog, messagebox
import os, shutil

ventana = Tk()
ventana.geometry("500x450")
ventana.title("Convertidor")

etiquetaDireccion = Label(ventana, text = "Dirección")
etiquetaDireccion.grid(row = 0, column = 0)

cuadroDireccion = Entry(ventana)
cuadroDireccion.grid(row = 0, column = 1)

etiquetaLetra = Label(ventana, text = "Letra")
etiquetaLetra.grid(row = 1, column = 0)

CuadroLetra = Entry(ventana)
CuadroLetra.grid(row = 1, column = 1)

numerosEstado = IntVar()

seleccionNumeros = Spinbox(ventana, from_ = 0, to = 100, width = 5, textvariable = numerosEstado)
seleccionNumeros.grid(row = 1, column = 2)

agregarEstado = BooleanVar()

agregarCheck = Checkbutton(ventana, text = "Agregar a iguales", var = agregarEstado)
agregarCheck.grid(row = 2, column = 0)

reemplazarEstado = BooleanVar()

reemplazarCheck = Checkbutton(ventana, text = "Reemplazar", var = reemplazarEstado)
reemplazarCheck.grid(row = 2, column = 2)

def Convertir():

    direccion = cuadroDireccion.get()
    letra = CuadroLetra.get()

    try:
    
        for archivo in os.listdir(direccion):

            atajo = archivo.split(" ")[0]

            if atajo == letra:
                print("Ya esta modificado")
            elif len(atajo) == 1 and agregarEstado.get() == False:
                print("Ya esta modificado")
            else:
                os.rename(f"{direccion}\\{archivo}", f"{direccion}\\{letra} {archivo}")

    except FileNotFoundError:
        messagebox.showerror("Error", "No se encuentra la ruta")

    except:
        messagebox.showerror("Error", "Error desconocido")

def Revertir():

    direccion = cuadroDireccion.get()
    letra = CuadroLetra.get()

    try:
    
        for archivo in os.listdir(direccion):

            atajo = archivo.split(" ")[0]

            if len(atajo) == numerosEstado.get():

                Nombre = atajo.replace(atajo, "")
                os.rename(f"{direccion}\\{archivo}", f"{direccion}\\{Nombre}")

            elif reemplazarEstado.get() == True:

                nuevoNombre = archivo.replace(letra, "")
                os.rename(f"{direccion}\\{archivo}", f"{direccion}\\{nuevoNombre}")

            else:
                Nombre = atajo.replace(atajo, "")
                os.rename(f"{direccion}\\{archivo}", f"{direccion}\\{nuevoNombre}")
    
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encuentra la ruta")

    except:
        messagebox.showerror("Error", "Error desconocido")

def BuscarDireccion():
    direccionn = filedialog.askdirectory()

    cuadroDireccion.insert(INSERT, direccionn)

botonDireccion = Button(ventana, text = "Buscar", command = BuscarDireccion)
botonDireccion.grid(row = 0, column = 2)

botonConvertir = Button(ventana, text = "Convertir", command = Convertir)
botonConvertir.grid(row = 3, column = 0)

botonRevertir = Button(ventana, text = "Revertir", command = Revertir)
botonRevertir.grid(row = 3, column = 1)

ventana.mainloop()