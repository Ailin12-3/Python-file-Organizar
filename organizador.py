import os
import tkinter as tk
from tkinter import filedialog # Necesario para abrir la ventana de selección de carpeta

# --- 1. CONFIGURACIÓN E INTERACCIÓN CON EL USUARIO ---

# Ocultamos la ventana principal de tkinter (solo necesitamos la ventana de diálogo)
root = tk.Tk()
root.withdraw() 

print("--- 🤖 INICIANDO ORGANIZADOR DE ARCHIVOS 🤖 ---")
print("Por favor, selecciona la carpeta que deseas organizar.")

# Abrir el cuadro de diálogo para que el usuario seleccione la carpeta
RUTA_A_ORGANIZAR = filedialog.askdirectory()

if not RUTA_A_ORGANIZAR:
    print("\n--- OPERACIÓN CANCELADA ---")
    print("No se seleccionó ninguna carpeta. Finalizando programa.")
    exit() 

print(f"\nCarpeta seleccionada: {RUTA_A_ORGANIZAR}")
print(f"Buscando archivos...\n")

# --- 2. PROCESAMIENTO DE ARCHIVOS Y LÓGICA DE ORGANIZACIÓN ---

try:
    # Obtener la lista de todos los elementos en la carpeta a organizar
    elementos_en_carpeta = os.listdir(RUTA_A_ORGANIZAR)
    
    contador_movidos = 0
    
    for archivo in elementos_en_carpeta:
        ruta_archivo_original = os.path.join(RUTA_A_ORGANIZAR, archivo)
        
        # Solo procesamos los archivos (ignoramos las carpetas que ya existan)
        if os.path.isfile(ruta_archivo_original):
            
            # a. Obtener la extensión (ej. '.pdf', '.jpg')
            nombre_base, extension = os.path.splitext(archivo)
            
            # b. Crear el nombre de la carpeta (ej. 'PDF', 'JPG')
            # [1:] quita el punto inicial de la extensión y .upper() lo pone en mayúsculas
            extension_limpia = extension[1:].upper()
            nombre_carpeta = extension_limpia if extension_limpia else 'OTROS'
            
            # c. Definir las rutas de destino
            ruta_carpeta_destino = os.path.join(RUTA_A_ORGANIZAR, nombre_carpeta)
            
            # d. Crear la carpeta si no existe
            # El argumento exist_ok=True evita errores si la carpeta ya está ahí
            os.makedirs(ruta_carpeta_destino, exist_ok=True)
            
            # e. Mover el archivo (¡Manejo de errores mejorado!)
            ruta_destino_final = os.path.join(ruta_carpeta_destino, archivo)
            
            try:
                # Intenta mover el archivo
                os.rename(ruta_archivo_original, ruta_destino_final)
                print(f"  -> Movido '{archivo}' a la carpeta '{nombre_carpeta}'")
                contador_movidos += 1
                
            except FileExistsError:
                # Si el archivo ya existe en el destino, lo informamos y lo ignoramos
                print(f"  -> IGNORADO: '{archivo}' ya existe en '{nombre_carpeta}'.")
                
            except Exception as e:
                # Captura cualquier otro error (permisos denegados, etc.)
                print(f"  -> ERROR CRÍTICO al mover '{archivo}': {e}")


    print(f"\n--- ORGANIZACIÓN COMPLETADA CON ÉXITO ---")
    print(f"Total de archivos movidos: {contador_movidos}")

# Manejo de error si la ruta inicial no es válida (aunque con filedialog es difícil)
except Exception as e:
    print("\n--- ERROR INESPERADO DEL SISTEMA ---")
    print(f"Ocurrió un error al intentar leer la carpeta: {e}")