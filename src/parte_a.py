import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

archivo = "datos/All_Data(1).csv"
variable = "Hum_In"
fecha_inicio = "2020-09-01"
fecha_fin = "2020-10-01"

df = pd.read_csv(archivo)

df["Formatted_Date"] = pd.to_datetime(df["Formatted_Date"])

recorte = df[
    (df["Formatted_Date"] >= fecha_inicio) &
    (df["Formatted_Date"] < fecha_fin)
].copy()

print("Dimensiones:", recorte.shape)
print(recorte.head())

recorte["dia"] = recorte["Formatted_Date"].dt.day

recorte["hora"] = (
    recorte["Formatted_Date"].dt.hour +
    recorte["Formatted_Date"].dt.minute / 60
)

matriz = recorte.pivot(
    index="hora",
    columns="dia",
    values=variable
)

print("Dimensiones de la matriz:", matriz.shape)
print(matriz.head())

Path("salidas").mkdir(exist_ok=True)

plt.pcolormesh(matriz.columns, matriz.index, matriz.values)

plt.savefig("salidas/A_por_defecto.png")


plt.close("all")

# Figura decidida - Tarjeta 8
ancho_mm = 180
ancho_pulgadas = ancho_mm / 25.4
fuente = 10

plt.rcParams.update({"font.size": fuente})

fig, ax = plt.subplots(
    figsize=(ancho_pulgadas, 5)
)

mapa = ax.pcolormesh(
    matriz.columns,
    matriz.index,
    matriz.values,
    cmap="magma",
    shading="auto",
    vmin=11,
    vmax=89
)

ax.set_title(
    "Humedad relativa interior\nSeptiembre de 2020",
    fontsize=12,
    fontweight="bold"
)

ax.set_xlabel("Día de septiembre")
ax.set_ylabel("Hora del día (h)")

ax.set_xticks([1, 5, 10, 15, 20, 25, 30])
ax.set_yticks(range(0, 25, 4))
ax.set_ylim(0, 24)

barra = fig.colorbar(mapa, ax=ax)
barra.set_label("Humedad relativa (%)")

fig.text(
    0.5, 0.025,
    "Fuente: GreenhouseData - All_Data(1).csv\n"
    "8640 mediciones, intervalo de 5 minutos, sin faltantes.",
    ha="center",
    fontsize=9
)

fig.tight_layout(rect=[0, 0.10, 1, 1])

fig.savefig("salidas/A_decidida.png", dpi=300)
fig.savefig("salidas/A_decidida.pdf")

plt.close(fig)

# Cálculo del tamaño final de letra
f = 9
W = ancho_pulgadas
A = ancho_mm

f_final = f * A / (25.4 * W)

print("Tamaño final de letra:", f_final, "pt")

# Comparación de ambas figuras
antes = plt.imread("salidas/A_por_defecto.png")
despues = plt.imread("salidas/A_decidida.png")

fig, ejes = plt.subplots(1, 2, figsize=(14, 6))

ejes[0].imshow(antes)
ejes[0].set_title("Figura por defecto")
ejes[0].axis("off")

ejes[1].imshow(despues)
ejes[1].set_title("Figura decidida")
ejes[1].axis("off")

fig.tight_layout()

fig.savefig(
    "salidas/A_antes_despues.png",
    dpi=300
)

plt.close(fig)

print("Parte A: figuras generadas correctamente")

promedio_horario = recorte.groupby(
    recorte["Formatted_Date"].dt.hour
)[variable].mean()

print("Promedio máximo:", promedio_horario.max())
print("Hora del promedio máximo:", promedio_horario.idxmax())

print("Promedio mínimo:", promedio_horario.min())
print("Hora del promedio mínimo:", promedio_horario.idxmin())