import json
import numpy as np
import imageio.v2 as imageio
import imageio_ffmpeg

from pathlib import Path
from PIL import Image

FPS = 15

with open(
    "evidencia/tiempos_exportacion.json"
) as archivo:
    tiempos = json.load(archivo)


def contar_colores(imagen):

    pixeles = np.asarray(imagen)

    pixeles = pixeles.reshape(-1, 3)

    return len(
        np.unique(pixeles, axis=0)
    )


# Medicion GIF

ruta_gif = Path("salidas/D_final.gif")

with Image.open(ruta_gif) as gif:

    cuadros_gif = gif.n_frames
    duracion_gif = 0

    for i in range(cuadros_gif):

        gif.seek(i)

        duracion_gif += gif.info.get(
            "duration", 0
        ) / 1000

    k = cuadros_gif // 2

    gif.seek(k)

    colores_gif = contar_colores(
        gif.convert("RGB")
    )


# Medicion MP4

ruta_mp4 = Path("salidas/D_final.mp4")

cuadros_mp4, duracion_mp4 = (
    imageio_ffmpeg.count_frames_and_secs(
        str(ruta_mp4)
    )
)

lector = imageio.get_reader(
    str(ruta_mp4)
)

colores_mp4 = contar_colores(
    lector.get_data(k)
)

lector.close()


# Resultados

print("\nMEDICION DE EXPORTACIONES")

print("\nArchivo: D_final.gif")
print("Bytes:", ruta_gif.stat().st_size)
print("Cuadros:", cuadros_gif)
print("Duracion esperada:", cuadros_gif/FPS)
print("Duracion real:", duracion_gif)
print("Cuadro analizado:", k)
print("Colores:", colores_gif)
print("Tiempo exportacion:", tiempos["gif"])

print("\nArchivo: D_final.mp4")
print("Bytes:", ruta_mp4.stat().st_size)
print("Cuadros:", cuadros_mp4)
print("Duracion esperada:", cuadros_mp4/FPS)
print("Duracion real:", duracion_mp4)
print("Cuadro analizado:", k)
print("Colores:", colores_mp4)
print("Tiempo exportacion:", tiempos["mp4"])