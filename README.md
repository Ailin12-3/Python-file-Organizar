# 📂 Automatizador Inteligente de Archivos (Python File Organizer)

## ✨ Descripción del Proyecto

Este proyecto es un script de automatización desarrollado en Python. Su propósito es organizar rápidamente cualquier carpeta desordenada en el sistema, clasificando y moviendo los archivos a subcarpetas específicas basadas en su extensión (ej. `.jpg` a 'JPG', `.pdf` a 'PDF', etc.).

Este script demuestra habilidades sólidas en la interacción con el sistema operativo y el manejo de flujos de trabajo.

## 🛠️ Tecnologías y Módulos Utilizados

* **Lenguaje:** Python 3.x
* **Módulos Estándar:**
    * `os`: Para interactuar con el sistema de archivos (crear carpetas, listar archivos y moverlos).
    * `tkinter`: Utilizado para implementar una **Interfaz Gráfica Sencilla (GUI)** que permite al usuario seleccionar la carpeta a organizar de manera intuitiva.

## 🔑 Funcionalidades Clave y Habilidades Demostradas

| Habilidad Demostrada | Descripción |
| :--- | :--- |
| **Interacción con GUI** | Uso del módulo `tkinter` (`filedialog`) para permitir la selección de la ruta de la carpeta mediante una ventana, mejorando la experiencia del usuario. |
| **Manejo del Sistema** | Uso eficiente del módulo `os` para crear directorios de destino automáticamente (`os.makedirs`) y renombrar/mover archivos (`os.rename`). |
| **Robustez y Control de Errores** | Implementación de bloques `try/except` para manejar excepciones comunes como `FileExistsError` (si un archivo duplicado ya está en el destino) y otros errores del sistema, evitando que el programa colapse. |
| **Clasificación Automática** | Lógica para extraer la extensión de cada archivo y usarla como criterio de clasificación. |

## 🚀 Cómo Ejecutar el Script

1.  Asegúrate de tener Python 3.x instalado en el sistema.
2.  Abre la terminal o Símbolo del Sistema en la ubicación donde se encuentra el archivo `organizador.py`.
3.  Ejecuta el script con el siguiente comando:
    ```bash
    python organizador.py
    ```
4.  Se abrirá una ventana de selección de carpeta. Navega y elige la carpeta que deseas organizar. El programa mostrará el progreso en la consola.