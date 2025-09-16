import os
import shutil

ruta_principal = "Y:\\"

ext_video = ['.mov', '.mp4', '.avi', '.mkv', '.mkv', '.flv', '.wmv']
ext_img = ['.jpg', '.png', '.jpeg', '.gif', '.tiff', '.psd', '.bmp', '.ico', '.svg']
ext_texto = ['.txt', '.doc', '.docx', 'pptx', '.odf', '.docm', '.pdf']
ext_audio = ['.mp3', '.wma', '.wav', '.flac']
ext_comprimido = ['.zip', '.rar', '.rar5', '.7z', '.ace', '.gz']
ext_ejecutables = ['.exe']

def ordenar(archivo, ext):

    for i in ext_video:
        if ext == i:
            shutil.move(ruta_principal + archivo, ruta_principal + "Videos")

    for i in ext_img:
        if ext == i:
            shutil.move(ruta_principal + archivo, ruta_principal + "Imágenes")

    for i in ext_texto:
        if ext == i:
            shutil.move(ruta_principal + archivo, ruta_principal + "Documentos")

    for i in ext_audio:
        if ext == i:
            shutil.move(ruta_principal + archivo, ruta_principal + "Música")

    for i in ext_comprimido:
        if ext == i:
            shutil.move(ruta_principal + archivo, ruta_principal + "Descargas")

    if ext != '':
        return

def main():
 
    for archivo in os.listdir(ruta_principal):

        try:

            etx = os.path.splitext(archivo)[1]

            ordenar(archivo, etx)

        except:
            
            print("No se puede mover el archivo {}\n".format(archivo))

main()