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

plt.show()