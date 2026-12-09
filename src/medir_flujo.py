import pandas as pd

# Lectura del archivo original
df = pd.read_csv("datos/All_Data(1).csv")

df["Formatted_Date"] = pd.to_datetime(
    df["Formatted_Date"]
)

variable = "Hum_In"

# Total de mediciones
total = len(df)
validos = df[variable].notna().sum()
faltantes = df[variable].isna().sum()

# Recorte de septiembre
datos_validos = df[df[variable].notna()]

dentro = datos_validos[
    (datos_validos["Formatted_Date"] >= "2020-09-01") &
    (datos_validos["Formatted_Date"] < "2020-10-01")
]

cantidad_dentro = len(dentro)
cantidad_fuera = validos - cantidad_dentro

# Estados seleccionados para la Parte D
# Estado A: 1 de septiembre
# Estado B: 30 de septiembre

estado_a = dentro[
    dentro["Formatted_Date"].dt.day == 1
]

estado_b = dentro[
    dentro["Formatted_Date"].dt.day == 30
]

cantidad_a = len(estado_a)
cantidad_b = len(estado_b)

otros = cantidad_dentro - cantidad_a - cantidad_b

# Comprobación de conservación
print("\nMEDICION DEL FLUJO DE DATOS")

print("Total:", total)
print("Validos:", validos)
print("Faltantes:", faltantes)

print("Dentro del recorte:", cantidad_dentro)
print("Fuera del recorte:", cantidad_fuera)

print("Estado A:", cantidad_a)
print("Estado B:", cantidad_b)
print("Otros registros:", otros)

print("\nPRUEBA DE CONSERVACION")

print(
    "Total = validos + faltantes:",
    total == validos + faltantes
)

print(
    "Validos = dentro + fuera:",
    validos == cantidad_dentro + cantidad_fuera
)

print(
    "Dentro = A + B + otros:",
    cantidad_dentro == cantidad_a + cantidad_b + otros
)

print(
    "Porcentaje de registros utilizados:",
    round(cantidad_dentro / total * 100, 2),
    "%"
)