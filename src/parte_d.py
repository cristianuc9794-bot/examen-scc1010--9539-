import matplotlib
matplotlib.use("Agg")

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import imageio.v2 as imageio
import time
import json

from pathlib import Path
from PIL import Image, ImageDraw
from matplotlib.colors import Normalize

Path("salidas").mkdir(exist_ok=True)
Path("evidencia").mkdir(exist_ok=True)

# PARAMETROS DE LA TARJETA 8
N = 10
FPS = 15
GIRO = 270
DURACION_MAXIMA = 12

ANCHO = 800
ALTO = 600

# D1. Lectura de datos

df = pd.read_csv("datos/All_Data(1).csv")

df["Formatted_Date"] = pd.to_datetime(
    df["Formatted_Date"]
)

def obtener_estado(fecha):
    datos = df[
        df["Formatted_Date"].dt.strftime(
            "%Y-%m-%d"
        ) == fecha
    ].sort_values("Formatted_Date")

    return datos["Hum_In"].to_numpy()


A = obtener_estado("2020-09-01")
B = obtener_estado("2020-09-30")

assert len(A) == len(B) == 288

horas = np.arange(288) / 12

min_global = min(A.min(), B.min())
max_global = max(A.max(), B.max())

# Interpolacion lineal
estados = [
    (1 - i/N) * A + (i/N) * B
    for i in range(N + 1)
]

print("Estado A:", A.shape)
print("Estado B:", B.shape)
print("Rango global:", min_global, max_global)
print("Cuadros tween:", len(estados))


# Convertir figura a imagen Pillow

def convertir_figura(fig):
    fig.canvas.draw()

    imagen = np.asarray(
        fig.canvas.buffer_rgba()
    ).copy()

    plt.close(fig)

    return Image.fromarray(imagen).convert("RGB")


# Generar cuadro de la animacion

def crear_cuadro(datos, i, escala_libre=False):

    if escala_libre:
        minimo = datos.min()
        maximo = datos.max()
        escala = "Escala libre"
    else:
        minimo = min_global
        maximo = max_global
        escala = "Escala fija"

    if i == 0:
        tipo = "Dato real - 1 de septiembre"
    elif i == N:
        tipo = "Dato real - 30 de septiembre"
    else:
        tipo = "Dato interpolado linealmente"

    fig, ax = plt.subplots(
        figsize=(8, 6),
        dpi=100
    )

    imagen = ax.imshow(
        datos.reshape(1, -1),
        aspect="auto",
        cmap="magma",
        extent=[0, 24, 0, 1],
        vmin=minimo,
        vmax=maximo
    )

    ax.set_yticks([])
    ax.set_xticks(range(0, 25, 4))
    ax.set_xlabel("Hora del día (h)")

    ax.set_title(
        f"Humedad relativa interior\n"
        f"{tipo}\n"
        f"{escala} | Cuadro {i+1}/{N+1}"
    )

    barra = fig.colorbar(imagen, ax=ax)
    barra.set_label("Humedad relativa (%)")

    fig.text(
        0.5, 0.03,
        f"Rango de color: {minimo:.2f} - "
        f"{maximo:.2f} %",
        ha="center"
    )

    fig.tight_layout(rect=[0, 0.07, 1, 1])

    return convertir_figura(fig)


def guardar_gif(cuadros, archivo):

    # GIF utiliza intervalos de 10 milisegundos.
    # Se alternan duraciones para aproximar 15 fps.

    duraciones = [
        10 * (
            round((i+1)*100/FPS)
            - round(i*100/FPS)
        )
        for i in range(len(cuadros))
    ]

    cuadros[0].save(
        archivo,
        save_all=True,
        append_images=cuadros[1:],
        duration=duraciones,
        loop=0,
        optimize=False,
        disposal=2
    )


# D1. Animacion con escala fija

fija = [
    crear_cuadro(datos, i)
    for i, datos in enumerate(estados)
]

guardar_gif(fija, "salidas/D_tween.gif")

print("D_tween.gif generado")


# D2. Animacion con escala libre

libre = [
    crear_cuadro(datos, i, True)
    for i, datos in enumerate(estados)
]

guardar_gif(
    libre,
    "salidas/D_tween_libre.gif"
)

# Extraer el mismo cuadro intermedio

k = N // 2

with Image.open("salidas/D_tween.gif") as gif:
    gif.seek(k)
    imagen_fija = gif.convert("RGB")

with Image.open(
    "salidas/D_tween_libre.gif"
) as gif:
    gif.seek(k)
    imagen_libre = gif.convert("RGB")

comparacion = Image.new(
    "RGB",
    (ANCHO * 2, ALTO),
    "white"
)

comparacion.paste(imagen_fija, (0, 0))
comparacion.paste(imagen_libre, (ANCHO, 0))

comparacion.save(
    "evidencia/D_fija_vs_libre.png"
)

print("\nCUADRO INTERMEDIO")
print("Indice:", k)
print("Rango global:", min_global, max_global)
print(
    "Rango libre:",
    estados[k].min(),
    estados[k].max()
)


# D3. Rotacion 3D del estado B

def easing_suave(t):
    return t*t*(3-2*t)


# Eje auxiliar para extruir el perfil.
# No representa mediciones adicionales.

X, Y = np.meshgrid(
    horas,
    np.linspace(0, 1, 8)
)

Z = np.tile(B, (8, 1))

norma = Normalize(
    vmin=min_global,
    vmax=max_global
)


def cuadro_rotacion(angulo):

    fig = plt.figure(
        figsize=(8, 6),
        dpi=100
    )

    ax = fig.add_subplot(
        111,
        projection="3d"
    )

    superficie = ax.plot_surface(
        X, Y, Z,
        cmap="magma",
        norm=norma,
        rstride=1,
        cstride=1,
        linewidth=0
    )

    ax.view_init(
        elev=50,
        azim=angulo
    )

    ax.set_proj_type("ortho")
    ax.set_box_aspect((1.5, 0.6, 0.8))
    ax.set_zlim(0, 100)

    ax.set_xlabel("Hora (h)")
    ax.set_ylabel("Eje auxiliar")
    ax.set_zlabel("Humedad (%)")

    ax.set_title(
        f"Estado B - 30 de septiembre\n"
        f"Azimut: {angulo:.1f} grados"
    )

    barra = fig.colorbar(
        superficie,
        ax=ax,
        shrink=0.5
    )

    barra.set_label("Humedad (%)")

    fig.text(
        0.5, 0.02,
        "Perfil extruido para visualizarlo en 3D.\n"
        "El eje auxiliar no contiene datos nuevos.",
        ha="center",
        fontsize=9
    )

    return convertir_figura(fig)


rotacion = []

NUM_ROTACION = 90

for i in range(NUM_ROTACION):

    t = i / (NUM_ROTACION - 1)

    angulo = 30 + GIRO * easing_suave(t)

    rotacion.append(
        cuadro_rotacion(angulo)
    )


# Tarjetas de inicio y cierre

def tarjeta(titulo, subtitulo):

    fig = plt.figure(
        figsize=(8, 6),
        dpi=100,
        facecolor="#171225"
    )

    fig.text(
        0.5, 0.58,
        titulo,
        ha="center",
        color="white",
        fontsize=25,
        fontweight="bold"
    )

    fig.text(
        0.5, 0.42,
        subtitulo,
        ha="center",
        color="white",
        fontsize=13
    )

    return convertir_figura(fig)


inicio = tarjeta(
    "HydroNexus",
    "Humedad relativa interior\n"
    "Septiembre de 2020\n"
    "Graficacion - Tarjeta 8"
)

cierre = tarjeta(
    "Fin de la animacion",
    "Fuente: All_Data(1).csv\n"
    "Cristian Alejandro Uc Euan"
)


# Fundido entre animacion y rotacion

fundido = [
    Image.blend(
        fija[-1],
        rotacion[0],
        i / 11
    )
    for i in range(1, 11)
]


# Montaje final

montaje = (
    [inicio.copy() for _ in range(15)]
    + fija
    + fundido
    + rotacion
    + [cierre.copy() for _ in range(15)]
)

# Numerar los cuadros para evitar
# que GIF fusione cuadros identicos.

for i, imagen in enumerate(montaje):
    dibujo = ImageDraw.Draw(imagen)

    dibujo.text(
        (10, ALTO - 22),
        f"Cuadro {i+1}/{len(montaje)}",
        fill="gray",
        stroke_width=1,
        stroke_fill="white"
    )


duracion = len(montaje) / FPS

assert duracion <= DURACION_MAXIMA

print("\nMONTAJE FINAL")
print("Cuadros:", len(montaje))
print("FPS:", FPS)
print("Duracion esperada:", duracion)
print("Duracion maxima:", DURACION_MAXIMA)


# Exportacion GIF y medicion del tiempo

inicio_tiempo = time.perf_counter()

guardar_gif(
    montaje,
    "salidas/D_final.gif"
)

tiempo_gif = (
    time.perf_counter() - inicio_tiempo
)


# Exportacion MP4 y medicion del tiempo

inicio_tiempo = time.perf_counter()

with imageio.get_writer(
    "salidas/D_final.mp4",
    fps=FPS,
    codec="libx264",
    macro_block_size=16
) as escritor:

    for imagen in montaje:
        escritor.append_data(
            np.asarray(imagen)
        )

tiempo_mp4 = (
    time.perf_counter() - inicio_tiempo
)


# Guardar tiempos reales de exportacion

with open(
    "evidencia/tiempos_exportacion.json",
    "w"
) as archivo:

    json.dump(
        {
            "gif": tiempo_gif,
            "mp4": tiempo_mp4
        },
        archivo,
        indent=4
    )

print("Tiempo GIF:", tiempo_gif)
print("Tiempo MP4:", tiempo_mp4)

print("\nParte D generada correctamente.")