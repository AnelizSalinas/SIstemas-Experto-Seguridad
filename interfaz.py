
import tkinter as tk
from tkinter import messagebox
import subprocess
import shutil
import os

# =========================================
# SISTEMA EXPERTO DE SEGURIDAD INFORMATICA
# INTERFAZ GRAFICA - PYTHON
# MOTOR FUNCIONAL - HASKELL
# =========================================

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_HASKELL = os.path.join(CARPETA, "Main.hs")
EJECUTABLE = os.path.join(CARPETA, "sistema_experto.exe")

PREGUNTAS = [
    "¿Tu sistema operativo está actualizado?",
    "¿Tienes un antivirus instalado y activo?",
    "¿El firewall está habilitado?",
    "¿Realizas copias de seguridad?",
    "¿Utilizas autenticación de dos factores?"
]

COLOR_FONDO = "#EAF2F8"
COLOR_AZUL = "#154360"
COLOR_BOTON = "#2874A6"


# =========================================
# EJECUTAR HASKELL
# =========================================

def ejecutar_haskell(respuestas):

    ghc = shutil.which("ghc")

    if ghc is None:
        raise RuntimeError(
            "No se encontró GHC. Comprueba que Haskell esté instalado "
            "y disponible en el PATH."
        )

    if not os.path.isfile(ARCHIVO_HASKELL):
        raise FileNotFoundError(
            "No se encontró el archivo Main.hs en la carpeta del proyecto."
        )

    # Compilar el programa Haskell
    compilacion = subprocess.run(
        [ghc, "-o", EJECUTABLE, ARCHIVO_HASKELL],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        cwd=CARPETA,
        timeout=60
    )

    if compilacion.returncode != 0:
        raise RuntimeError(
            "Error al compilar Haskell:\n" + compilacion.stderr
        )

    # Enviar las respuestas al programa Haskell
    proceso = subprocess.run(
        [EJECUTABLE],
        input="\n".join(respuestas) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        cwd=CARPETA,
        timeout=30
    )

    if proceso.returncode != 0:
        raise RuntimeError(
            proceso.stderr or "Error al ejecutar Haskell."
        )

    return proceso.stdout


# =========================================
# EVALUAR SEGURIDAD
# =========================================

def evaluar():

    respuestas = [variable.get() for variable in variables]

    # Comprobar que todas las preguntas tengan respuesta
    if any(respuesta == "" for respuesta in respuestas):
        messagebox.showwarning(
            "Respuestas incompletas",
            "Debes responder todas las preguntas."
        )
        return

    try:
        salida = ejecutar_haskell(respuestas)

        cuadro_resultado.config(state="normal")
        cuadro_resultado.delete("1.0", tk.END)
        cuadro_resultado.insert(tk.END, salida)
        cuadro_resultado.config(state="disabled")

    except Exception as error:
        messagebox.showerror(
            "Error del sistema",
            str(error)
        )


# =========================================
# LIMPIAR FORMULARIO
# =========================================

def limpiar():

    for variable in variables:
        variable.set("")

    cuadro_resultado.config(state="normal")
    cuadro_resultado.delete("1.0", tk.END)
    cuadro_resultado.config(state="disabled")


# =========================================
# VENTANA PRINCIPAL
# =========================================

ventana = tk.Tk()
ventana.title("Sistema Experto de Seguridad Informática")
ventana.geometry("760x760")
ventana.configure(bg=COLOR_FONDO)
ventana.resizable(False, False)

# Encabezado
tk.Label(
    ventana,
    text="SISTEMA EXPERTO",
    font=("Arial", 25, "bold"),
    bg=COLOR_FONDO,
    fg=COLOR_AZUL
).pack(pady=(25, 3))

tk.Label(
    ventana,
    text="DE SEGURIDAD INFORMÁTICA",
    font=("Arial", 18, "bold"),
    bg=COLOR_FONDO,
    fg=COLOR_BOTON
).pack(pady=3)

tk.Label(
    ventana,
    text="Evaluación de medidas básicas de seguridad",
    font=("Arial", 11),
    bg=COLOR_FONDO
).pack(pady=8)

tk.Label(
    ventana,
    text="Responde las siguientes preguntas:",
    font=("Arial", 12, "bold"),
    bg=COLOR_FONDO,
    fg=COLOR_AZUL
).pack(pady=10)

# Crear las preguntas
variables = []

for pregunta in PREGUNTAS:

    marco = tk.Frame(ventana, bg=COLOR_FONDO)
    marco.pack(fill="x", padx=40, pady=7)

    tk.Label(
        marco,
        text=pregunta,
        font=("Arial", 10, "bold"),
        bg=COLOR_FONDO,
        anchor="w"
    ).pack(anchor="w")

    variable = tk.StringVar(value="")
    variables.append(variable)

    tk.Radiobutton(
        marco,
        text="Sí",
        variable=variable,
        value="si",
        bg=COLOR_FONDO,
        font=("Arial", 10)
    ).pack(side="left", padx=12)

    tk.Radiobutton(
        marco,
        text="No",
        variable=variable,
        value="no",
        bg=COLOR_FONDO,
        font=("Arial", 10)
    ).pack(side="left", padx=12)


# Botones
marco_botones = tk.Frame(ventana, bg=COLOR_FONDO)
marco_botones.pack(pady=15)

tk.Button(
    marco_botones,
    text="EVALUAR SEGURIDAD",
    command=evaluar,
    bg=COLOR_BOTON,
    fg="white",
    font=("Arial", 10, "bold"),
    width=20,
    height=2
).pack(side="left", padx=10)

tk.Button(
    marco_botones,
    text="LIMPIAR",
    command=limpiar,
    bg="#7F8C8D",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    height=2
).pack(side="left", padx=10)


# Área de resultados
tk.Label(
    ventana,
    text="RESULTADO DEL DIAGNÓSTICO",
    font=("Arial", 12, "bold"),
    bg=COLOR_FONDO,
    fg=COLOR_AZUL
).pack(pady=8)

cuadro_resultado = tk.Text(
    ventana,
    width=82,
    height=12,
    font=("Arial", 10),
    wrap="word",
    state="disabled"
)
cuadro_resultado.pack(padx=20, pady=5)

# Pie de página
tk.Label(
    ventana,
    text="Desarrollado con Python y Haskell",
    font=("Arial", 9, "italic"),
    bg=COLOR_FONDO,
    fg=COLOR_AZUL
).pack(pady=10)

# Iniciar aplicación
ventana.mainloop()
