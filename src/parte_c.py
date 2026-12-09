import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm
from pathlib import Path

Path("salidas").mkdir(exist_ok=True)

# Lectura y recorte de datos
df = pd.read_csv("datos/All_Data(1).csv")
df["Formatted_Date"] = pd.to_datetime(df["Formatted_Date"])

recorte = df[
    (df["Formatted_Date"] >= "2020-09-01") &
    (df["Formatted_Date"] < "2020-10-01")
].copy()

recorte["dia"] = recorte["Formatted_Date"].dt.day

recorte["hora"] = (
    recorte["Formatted_Date"].dt.hour +
    recorte["Formatted_Date"].dt.minute / 60
)

matriz = recorte.pivot(
    index="hora",
    columns="dia",
    values="Hum_In"
)

Z = matriz.values

# Agrupar en bloques de 4 x 4
# Los bloques del borde pueden ser menores

regiones = []

for i in range(0, Z.shape[0], 4):
    fila = []

    for j in range(0, Z.shape[1], 4):
        bloque = Z[i:i+4, j:j+4]

        valor = (
            np.nanmean(bloque)
            if np.any(np.isfinite(bloque))
            else np.nan
        )

        fila.append(valor)

    regiones.append(fila)

regiones = np.array(regiones)

validos = regiones[np.isfinite(regiones)]
faltantes = np.isnan(regiones).sum()

# Cinco clases
clases = 5

iguales = np.linspace(
    validos.min(),
    validos.max(),
    clases + 1
)

cuantiles = np.quantile(
    validos,
    np.linspace(0, 1, clases + 1)
)

paleta = plt.get_cmap("magma", clases).copy()
paleta.set_bad("gray")

fig, ax = plt.subplots(2, 2, figsize=(13, 9))

# Coordenadas de los bordes de los bloques
x = np.append(np.arange(0, Z.shape[1], 4),
              Z.shape[1]) + 0.5

y = np.append(np.arange(0, Z.shape[0], 4),
              Z.shape[0]) / 12 - 1/24

# Mapas e histogramas
for columna, cortes, titulo in [
    (0, iguales, "Intervalos iguales"),
    (1, cuantiles, "Cuantiles")
]:

    norma = BoundaryNorm(cortes, clases)

    mapa = ax[0, columna].pcolormesh(
        x, y, regiones,
        cmap=paleta,
        norm=norma,
        shading="flat"
    )

    ax[0, columna].set_title(titulo)
    ax[0, columna].set_xlabel("Día de septiembre")
    ax[0, columna].set_ylabel("Hora del día (h)")

    barra = fig.colorbar(mapa, ax=ax[0, columna])
    barra.set_label("Humedad relativa (%)")

    ax[1, columna].hist(
        validos,
        bins=cortes,
        color="purple",
        edgecolor="black"
    )

    for corte in cortes:
        ax[1, columna].axvline(
            corte,
            color="red",
            linestyle="--"
        )

    ax[1, columna].set_title(
        "Distribución por clases"
    )

    ax[1, columna].set_xlabel("Humedad relativa (%)")
    ax[1, columna].set_ylabel("Número de regiones")

fig.suptitle(
    "HydroNexus - Comparación de métodos de clasificación"
)

fig.text(
    0.5, 0.02,
    f"Fuente: All_Data(1).csv | Septiembre de 2020\n"
    f"Bloques de hasta 4 x 4 | "
    f"Regiones sin dato: {faltantes}",
    ha="center",
    fontsize=10
)

fig.tight_layout(rect=[0, 0.08, 1, 0.95])
fig.savefig("salidas/C_cortes.png", dpi=300)
plt.close(fig)

# Resultados para el reporte
print("\nPARTE C - CLASIFICACION")
print("Matriz original:", Z.shape)
print("Matriz agrupada:", regiones.shape)
print("Total de regiones:", regiones.size)
print("Regiones sin dato:", faltantes)

print("\nCortes por intervalos iguales:")
print(iguales)

print("\nCortes por cuantiles:")
print(cuantiles)

print("\nFrecuencias de intervalos iguales:")
print(np.histogram(validos, bins=iguales)[0])

print("\nFrecuencias de cuantiles:")
print(np.histogram(validos, bins=cuantiles)[0])

print("\nC_cortes.png generado correctamente.")

import plotly.graph_objects as go

# =========================
# C3. Diagrama Sankey
# =========================

from medir_flujo import (
    total,
    validos,
    faltantes,
    cantidad_dentro as dentro,
    cantidad_fuera as fuera,
    cantidad_a as estado_a,
    cantidad_b as estado_b,
    otros
)

labels = [
    "Total de mediciones",
    "Válidos",
    "Faltantes",
    "Dentro del recorte",
    "Fuera del recorte",
    "Estado A\n(1 de septiembre)",
    "Estado B\n(30 de septiembre)",
    "Otros registros\ndel recorte"
]

source = [
    0, 0,   # Total -> válidos, faltantes
    1, 1,   # Válidos -> dentro, fuera
    3, 3, 3 # Dentro -> A, B, otros
]

target = [
    1, 2,
    3, 4,
    5, 6, 7
]

value = [
    validos, faltantes,
    dentro, fuera,
    estado_a, estado_b, otros
]

fig = go.Figure(data=[go.Sankey(
    arrangement="snap",
    node=dict(
        pad=18,
        thickness=22,
        line=dict(color="black", width=0.5),
        label=labels
    ),
    link=dict(
        source=source,
        target=target,
        value=value
    )
)])

fig.update_layout(
    title_text="Síntesis del flujo de datos - HydroNexus",
    font_size=12,
    width=1200,
    height=700
)

fig.write_html("salidas/C_sintesis.html")
fig.write_image("salidas/C_sintesis.png", scale=2)

print("C_sintesis.html generado correctamente.")
print("C_sintesis.png generado correctamente.")