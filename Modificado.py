import os
import shutil

ruta_principal = "F:\\Almacen\\よRandom\\"

ruta_m = "F:\Almacen\ダルケ"
ruta_p = "F:\Almacen\ダルケ\ぼく\P"
ruta_d = "F:\Almacen\descargas"
ruta_pr = "F:\Almacen\Programas"

atajo_m = ["m", "M"]
atajo_p = ["p", "P"]
atajo_pr = ["pr"]
atajo_d = ["d", "D"]
#atajo_m

def ordenar(archivo):

    atajo = archivo.split(" ")[0]

    for i in atajo_m:
        if atajo == i:
            shutil.move(ruta_principal + archivo, ruta_m)

    for i in atajo_p:
        if atajo == i:
            shutil.move(ruta_principal + archivo, ruta_p)

    for i in atajo_d:
        if atajo == i:
            shutil.move(ruta_principal + archivo, ruta_d)

    for i in atajo_pr:
        if atajo == i:
            shutil.move(ruta_principal + archivo, ruta_pr)

def main():

    print("Iniciando\n")
 
    for archivo in os.listdir(ruta_principal):

        try:
            ordenar(archivo)

        except:
            
            print("No se puede mover el archivo {}\n".format(archivo))

    print("Proceso terminado")

main()