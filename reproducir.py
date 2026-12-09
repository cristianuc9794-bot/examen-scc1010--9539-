import pandas as pd
from pathlib import Path

archivo = "datos/All_Data(1).csv"
variable = "Hum_In"
fecha_inicio = "2020-09-01"
fecha_fin = "2020-10-01"
unidad = "%"
# Leer el archivo CSV
df = pd.read_csv(archivo)

# Mostrar las primeras cinco filas
print(df.head())

# Mostrar las dimensiones del archivo
print("Dimensiones:", df.shape)


df["Formatted_Date"] = pd.to_datetime(df["Formatted_Date"])
print(df.dtypes)

# Filtrar el periodo seleccionado
recorte = df[
    (df["Formatted_Date"] >= fecha_inicio) &
    (df["Formatted_Date"] < fecha_fin)
]

# Mostrar las dimensiones del recorte
print("Dimensiones del recorte:", recorte.shape)

# Mostrar los primeros registros del recorte
print(recorte.head())

# Tamaño del archivo en bytes
tamano = Path(archivo).stat().st_size

# Dimensiones del recorte
filas, columnas = recorte.shape

# Rango de humedad interior
minimo = recorte[variable].min()
maximo = recorte[variable].max()

# Valores faltantes
faltantes = recorte[variable].isna().sum()
porcentaje = (faltantes / filas) * 100

# Mostrar resultados
print("Tamaño en bytes:", tamano)
print("Filas:", filas)
print("Columnas:", columnas)
print("Valor mínimo:", minimo, unidad)
print("Valor máximo:", maximo, unidad)
print("Valores faltantes:", faltantes)
print("Porcentaje de faltantes:", porcentaje, "%")

# Comprobar la cobertura temporal
fechas_esperadas = pd.date_range(
    start=fecha_inicio,
    end=fecha_fin,
    freq="5min",
    inclusive="left"
)

duplicados = recorte["Formatted_Date"].duplicated().sum()

fechas_faltantes = fechas_esperadas.difference(
    recorte["Formatted_Date"]
)

print("Registros esperados:", len(fechas_esperadas))
print("Fechas duplicadas:", duplicados)
print("Fechas faltantes:", len(fechas_faltantes))


# Generar archivo de inventario
with open("evidencia/inventario.txt", "w", encoding="utf-8") as f:
    f.write("INVENTARIO DE DATOS - HYDRONEXUS\n")
    f.write(f"Archivo: {archivo}\n")
    f.write(f"Tamaño en bytes: {tamano}\n")
    f.write(f"Variable analizada: {variable}\n")
    f.write(f"Unidad de medición: {unidad}\n")
    f.write(f"Fecha inicial: {fecha_inicio}\n")
    f.write(f"Fecha final excluyente: {fecha_fin}\n")
    f.write(f"Dimensiones originales: {df.shape}\n")
    f.write(f"Dimensiones del recorte: {recorte.shape}\n")
    f.write(f"Valor mínimo: {minimo} {unidad}\n")
    f.write(f"Valor máximo: {maximo} {unidad}\n")
    f.write(f"Valores faltantes: {faltantes}\n")
    f.write(f"Porcentaje de faltantes: {porcentaje:.2f} %\n")
    f.write(f"Registros esperados: {len(fechas_esperadas)}\n")
    f.write(f"Fechas duplicadas: {duplicados}\n")
    f.write(f"Fechas faltantes: {len(fechas_faltantes)}\n")
    f.write(f"Dimensión de Hum_In: {recorte[variable].shape}\n")
    
    
# Reproduccion completa del examen

import subprocess
import sys

raiz = Path(__file__).resolve().parent

scripts = [
    "src/parte_a.py",
    "src/parte_b.py",
    "src/medir_flujo.py",
    "src/parte_c.py",
    "src/parte_d.py",
    "src/medir_export.py"
]

for script in scripts:

    print(f"\nEjecutando: {script}", flush=True)

    subprocess.run(
        [sys.executable, script],
        cwd=raiz,
        check=True
    )

    print(f"Completado: {script}", flush=True)

print("\nREPRODUCCION COMPLETA")
print("Todas las figuras y animaciones fueron generadas.")