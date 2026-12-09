import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource, Normalize
from matplotlib.cm import ScalarMappable
from pathlib import Path

Path("salidas").mkdir(exist_ok=True)

# Lectura de datos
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

X, Y = np.meshgrid(matriz.columns, matriz.index)
Z = matriz.values

# Parámetros de tarjeta 8
elevacion = 50
azimut = 30
exageracion = 20

norma = Normalize(vmin=Z.min(), vmax=Z.max())

# B1 y B2: superficies 3D

def superficie(angulo, archivo):

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection="3d")

    sup = ax.plot_surface(
        X, Y, Z,
        cmap="magma",
        norm=norma,
        rstride=1,
        cstride=1,
        linewidth=0,
        antialiased=True
    )

    ax.view_init(elev=elevacion, azim=angulo)

    ax.set_box_aspect((1.5, 1.2, 0.8))
    ax.set_proj_type("ortho")
    ax.set_zlim(0, 100)

    ax.set_xlabel("Día de septiembre")
    ax.set_ylabel("Hora del día (h)")
    ax.set_zlabel("Humedad relativa (%)")

    ax.set_title(
        f"Humedad relativa interior\n"
        f"Elevación: 50° | Azimut: {angulo}°"
    )

    barra = fig.colorbar(sup, ax=ax, shrink=0.5)
    barra.set_label("Humedad relativa (%)")

    fig.text(
        0.5, 0.02,
        "Exageración vertical: ×20 respecto a las unidades de los ejes.\n"
        "Malla: 288 × 30. Sin interpolación.",
        ha="center",
        fontsize=9
    )

    fig.savefig(archivo, dpi=300)
    plt.close(fig)


superficie(30, "salidas/B_superficie.png")

superficie(210, "salidas/B_vista_opuesta.png")

# Localizar el punto máximo P

fila, columna = np.unravel_index(
    np.argmax(Z), Z.shape
)

px = X[fila, columna]
py = Y[fila, columna]
pz = Z[fila, columna]

print("\nPUNTO MAXIMO P")
print("Día:", px)
print("Hora:", py)
print("Humedad:", pz)
print("Índice:", (fila, columna))

print("\nESQUINAS DE LA REJILLA")
print("Punto inicial:", X[0, 0], Y[0, 0])
print("Punto final:", X[-1, -1], Y[-1, -1])

# B4: iluminación

def iluminacion(angulo, archivo):

    luz = LightSource(
        azdeg=angulo,
        altdeg=30
    )

    colores = luz.shade(
        Z,
        cmap=plt.get_cmap("magma"),
        norm=norma,
        blend_mode="soft",
        dx=1,
        dy=1/12,
        vert_exag=1
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    ax.imshow(
        colores,
        origin="lower",
        extent=[0.5, 30.5, -1/24, 24-1/24],
        aspect="auto"
    )

    ax.set_xlabel("Día de septiembre")
    ax.set_ylabel("Hora del día (h)")

    ax.set_title(
        f"Relieve de humedad relativa\n"
        f"Luz: azimut {angulo}°, altura 30°"
    )

    barra = fig.colorbar(
        ScalarMappable(norm=norma, cmap="magma"),
        ax=ax
    )

    barra.set_label("Humedad relativa (%)")

    fig.text(
        0.5, 0.02,
        "Colores modulados por iluminación.\n"
        "Exageración del sombreado: ×1. Sin brillo especular.",
        ha="center",
        fontsize=9
    )

    fig.tight_layout(rect=[0, 0.08, 1, 1])
    fig.savefig(archivo, dpi=300)
    plt.close(fig)


iluminacion(315, "salidas/B_luz_tarjeta.png")

iluminacion(135, "salidas/B_luz_opuesta.png")

print("\nSuperficies e iluminación generadas.")

# B3. Transformación mediante matrices homogéneas

M1 = np.array([
    [1, 0, -px],
    [0, 1, -py],
    [0, 0, 1]
])

R = np.array([
    [0, -1, 0],
    [1, 0, 0],
    [0, 0, 1]
])

M2 = np.array([
    [1, 0, px],
    [0, 1, py],
    [0, 0, 1]
])

S = np.array([
    [0.5, 0, 0],
    [0, 0.5, 0],
    [0, 0, 1]
])

T = S @ M2 @ R @ M1

print("\nMATRIZ DE TRANSFORMACION")
print(T)

# Comparacion con los resultados a mano

p1 = np.array([1, 0, 1])
p2 = np.array([30, 287/12, 1])

manual1 = np.array([6.625, 0.125, 1])
manual2 = np.array([-5.3333, 14.625, 1])

resultado1 = T @ p1
resultado2 = T @ p2

print("\nPunto inicial")
print("A mano:", manual1)
print("NumPy:", resultado1)
print("Diferencia:", resultado1 - manual1)

print("\nPunto final")
print("A mano:", manual2)
print("NumPy:", resultado2)
print("Diferencia:", resultado2 - manual2)

# Contorno de la rejilla

esquinas = np.array([
    [1, 0, 1],
    [30, 0, 1],
    [30, 287/12, 1],
    [1, 287/12, 1],
    [1, 0, 1]
]).T

transformadas = T @ esquinas

fig, ax = plt.subplots(figsize=(9, 7))

ax.plot(
    esquinas[0], esquinas[1],
    "o-", label="Rejilla original"
)

ax.plot(
    transformadas[0], transformadas[1],
    "s--", label="Rejilla transformada"
)

ax.scatter(px, py, color="red", label="Punto P")

ax.set_title("Transformación de la rejilla - Tarjeta 8")
ax.set_xlabel("Coordenada X")
ax.set_ylabel("Coordenada Y")
ax.set_aspect("equal")
ax.grid(True, alpha=0.3)
ax.legend()

fig.tight_layout()
fig.savefig("salidas/B_transformacion.png", dpi=300)
plt.close(fig)

print("\nTransformacion generada correctamente.")