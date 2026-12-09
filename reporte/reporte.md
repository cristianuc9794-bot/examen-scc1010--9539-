# Parte A. De la figura por defecto a la figura decidida

# Tabla de las 12 verificaciones

| Verificación | Figura por defecto | Figura decidida | Qué hay que mirar para comprobarlo |
|---|---|---|---|
| 1. Ancho final y resolución | No cumple | Cumple | La figura por defecto se guardó con configuración predeterminada. La figura decidida se exportó con ancho final de 180 mm y 300 dpi. |
| 2. Letra mínima de 8 pt | Cumple | Cumple | En la figura decidida se calculó el tamaño final de la letra y dio 9.0 pt, que es mayor al mínimo requerido. |
| 3. Ejes con variable y unidades | No cumple | Cumple | La figura por defecto solo muestra números en los ejes. La figura decidida incluye “Día de septiembre” y “Hora del día (h)”. |
| 4. Barra de color con etiqueta y unidades | No cumple | Cumple | La figura por defecto no tiene barra de color. La figura decidida incluye barra con la etiqueta “Humedad relativa (%)”. |
| 5. Leyenda si existe más de una serie | No aplica | No aplica | Solo se representa una variable, por lo que no fue necesario incluir leyenda. |
| 6. Paleta adecuada | Cumple | Cumple | La figura por defecto usa la paleta predeterminada. La figura decidida usa la paleta `magma`, como lo exige la tarjeta 8. |
| 7. El color no es la única pista para distinguir series | No aplica | No aplica | No hay múltiples series, por lo tanto esta verificación no aplica. |
| 8. Tipo de figura adecuado a la pregunta y al dato | Cumple | Cumple | El mapa de calor permite ver la variación de la humedad por hora del día y por día del mes. |
| 9. Barras desde cero e incertidumbre declarada | No aplica | No aplica | No se usó gráfica de barras ni se trabajó con incertidumbre. |
| 10. Datos simulados declarados | No aplica | No aplica | Se trabajó con un archivo de datos externo, no con datos simulados. |
| 11. Pie de figura con fuente de datos | No cumple | Cumple | La figura por defecto no tiene pie de figura. La figura decidida incluye fuente y descripción breve. |
| 12. Script que reproduce la figura desde el dato crudo | Cumple | Cumple | El script `src/parte_a.py` genera ambas figuras a partir del archivo `datos/All_Data(1).csv`. |

# Cambios realizados

Cambio 1.  
Decidí conservar el mapa de calor como tipo de gráfica porque permite responder la pregunta al mostrar cómo cambia la humedad relativa interior a lo largo del día y entre diferentes días de septiembre.  
Alternativa descartada: un gráfico de líneas, porque mezclaría demasiadas mediciones y sería más difícil identificar patrones diarios.  
Clase donde se vio: en la clase donde se revisó la elección del tipo de gráfica según la naturaleza del dato y la pregunta.

Cambio 2.  
Decidí cambiar la paleta predeterminada por la paleta `magma`, porque mi tarjeta 8 lo solicita y además funciona bien para una variable cuantitativa continua.  
Alternativa descartada: dejar la paleta predeterminada.  
Clase donde se vio: en la clase sobre color, paletas y percepción visual.

Cambio 3.  
Decidí agregar un título descriptivo para indicar claramente qué variable se muestra y el periodo analizado.  
Alternativa descartada: dejar la figura sin título.  
Clase donde se vio: en la clase sobre elementos básicos de una figura y claridad de presentación.

Cambio 4.  
Decidí agregar etiquetas a los ejes para indicar que el eje horizontal representa el día de septiembre y el eje vertical la hora del día.  
Alternativa descartada: dejar solo los números de los ejes.  
Clase donde se vio: en la clase sobre ejes, unidades y legibilidad.

Cambio 5. 
Decidí agregar una barra de color con la etiqueta “Humedad relativa (%)” para que el lector pueda interpretar los valores asociados a cada color.  
Alternativa descartada: no usar barra de color.  
Clase donde se vio: en la clase sobre mapas de color y variables cuantitativas.

Cambio 6.  
Decidí incluir un pie de figura con la fuente de los datos y una breve descripción del número de mediciones y el intervalo temporal.  
Alternativa descartada: no indicar la procedencia de los datos.  
Clase donde se vio: en la clase sobre documentación de figuras y trazabilidad de los datos.

Cambio 7. 
Decidí exportar la figura decidida en PNG a 300 dpi y también en PDF para cumplir con el requisito de calidad de salida.  
Alternativa descartada: conservar solo la exportación predeterminada.  
Clase donde se vio: en la clase sobre exportación de figuras y salida para impresión.

# Cálculo del tamaño de letra

Se utilizó la fórmula:

`f_final = f × A ÷ (25.4 × W)`

Donde:

- `f = 9 pt`
- `A = 180 mm`
- `W = 180 / 25.4 = 7.0866 pulgadas`

Sustituyendo:

`f_final = 9 × 180 ÷ (25.4 × 7.0866)`

Resultado:

`f_final = 9.0 pt`

Por lo tanto, la letra más pequeña en la figura decidida cumple con el requisito mínimo de 8 pt.

# Respuesta de la figura decidida a la pregunta

La figura decidida muestra que durante septiembre de 2020 la humedad relativa interior del invernadero fue mayor en la mañana, alcanzando un promedio máximo de **80.06 % a las 07:00 h**, y menor en la tarde, con un promedio mínimo de **20.62 % a las 15:00 h**.


# B. 3D, transformación y luz

# B1. Superficie y cámara

Representé la humedad relativa interior mediante una superficie tridimensional, utilizando una elevación de 50° y un azimut de 30°, de acuerdo con los parámetros de mi tarjeta 8.

Inicialmente apliqué una exageración vertical de 20 veces, pero la superficie resultó demasiado estrecha y difícil de interpretar. Por esta razón, decidí utilizar una proporción visual de 1.5:1.2:0.8 y una proyección ortográfica, conservando los valores originales de humedad.

La rejilla contiene 288 filas y 30 columnas, con un total de 8,640 mediciones, por lo que no fue necesario realizar una interpolación.

**Evidencia:** `salidas/B_superficie.png`.

# B2. Lo que oculta cada vista
Al comparar la superficie con azimut de 30° y la vista opuesta con azimut de 210°, observé que el pico de humedad máxima ubicado en las coordenadas (7, 6.25), con un valor de 89 %, se aprecia con mayor claridad en la vista de 30°, ya que queda más expuesto en primer plano. En cambio, en la vista opuesta ese mismo pico queda parcialmente oculto por el relieve que lo rodea, por lo que resulta menos evidente identificarlo a simple vista.

Evidencias: salidas/B_superficie.png y salidas/B_vista_opuesta.png.

# B3. Transformación

Obtuve el punto P a partir del valor máximo de humedad relativa:

- Día: 7 de septiembre de 2020.
- Hora: 06:15 h.
- Humedad máxima: 89 %.
- Coordenadas: P = (7, 6.25).
- Índice: [75, 6].

Realicé una rotación de 90° alrededor de P, seguida de un escalamiento de 0.5 respecto al origen en ambos ejes.

La matriz de transformación obtenida fue:

```
    | 0    -0.5    6.625 |
T = | 0.5   0     -0.375 |
    | 0     0      1     |
```

| Punto | Original | Cálculo manual | NumPy |
|---|---|---|---|
| Inicial | (1, 0) | (6.625, 0.125) | (6.625, 0.125) |
| Final | (30, 23.9167) | (-5.3333, 14.625) | (-5.33333333, 14.625) |

Al comparar los resultados que obtuve a mano con los de NumPy, encontré una diferencia máxima de 0.00003333, ocasionada por el redondeo de los decimales. Los resultados fueron prácticamente iguales.

Evidencias: `evidencia/hoja2.jpg` y `salidas/B_transformacion.png`.

# B4. Luz que confunde
Al comparar las dos imágenes con iluminación distinta, noté que en la zona aproximada de las coordenadas (24, 17) se produce un cambio en la percepción del relieve. Esa región corresponde a una zona de humedad baja, cercana a 15–20 %, y con la luz de 315° se percibe más como un hundimiento. Sin embargo, al cambiar la iluminación a 135°, esa misma zona cambia visualmente y algunas partes parecen más elevadas debido al sombreado. Esto muestra que la iluminación puede modificar la interpretación visual del relieve aunque los datos originales no cambien.

Brillo especular: decidí no usar brillo especular para evitar reflejos artificiales que dificultaran la lectura de los valores de humedad.

Evidencias: salidas/B_luz_tarjeta.png y salidas/B_luz_opuesta.png.

# C. Relleno y síntesis

# C1. Dos mapas, un dato

Para esta parte agrupé las mediciones de humedad relativa interior en bloques de hasta 4 × 4 puntos, calculando el promedio de cada región.

La matriz original de 288 × 30 pasó a tener dimensiones de 72 × 8, obteniendo un total de 576 regiones. En el último bloque horizontal utilicé dos columnas para conservar todas las mediciones.

Realicé dos mapas utilizando intervalos iguales y cuantiles, ambos con cinco clases, como lo solicita mi tarjeta 8.

No encontré regiones sin datos. Incluso utilizando regiones de un solo punto tendría cero regiones faltantes, debido a que las 8,640 mediciones del recorte están completas.

# C2. La frase falsa

Mapa por intervalos iguales

Frase falsa: la mayoría de las regiones presentan una humedad superior al 71.85 %.

Esta afirmación es incorrecta porque solamente 164 de las 576 regiones pertenecen a la clase superior, lo que representa aproximadamente el 28.47 % del total.

Mapa por cuantiles

Frase falsa: las cinco clases tienen intervalos de humedad de la misma amplitud porque contienen prácticamente la misma cantidad de regiones.

Esta afirmación es incorrecta porque la primera clase abarca de 15.75 % a 28.25 %, con una amplitud de 12.5 puntos porcentuales, mientras que la segunda abarca de 28.25 % a 50.8125 %, con una amplitud de 22.5625 puntos porcentuales.

Lo que más me llamó la atención fue que los mismos datos pueden verse diferentes dependiendo del método de clasificación utilizado, sin cambiar las mediciones originales.

Evidencia: `salidas/C_cortes.png`.


## D. Animación y exportación

# D1. Dos estados y lo de en medio

Para realizar la animación seleccioné dos fechas del periodo analizado:

- Estado A: 1 de septiembre de 2020.
- Estado B: 30 de septiembre de 2020.

Cada estado contiene 288 mediciones de humedad relativa interior, tomadas en intervalos de cinco minutos.

Utilicé una interpolación lineal de 10 pasos, obteniendo 11 cuadros en total, de los cuales nueve son interpolados y dos corresponden a los datos originales.

Mantuve una escala de color fija de 13 % a 82 %, calculada a partir de los dos estados, para que los colores conservaran el mismo significado durante toda la animación.

**Evidencia:** `salidas/D_tween.gif`.

# D2. El error a propósito

Realicé una segunda animación utilizando una escala de color que cambia en cada cuadro. Después comparé el mismo cuadro intermedio, correspondiente al índice 5.

Los rangos obtenidos fueron:

- Escala fija global: 13 % a 82 %.
- Escala libre del cuadro intermedio: 15 % a 77.5 %.

Una conclusión falsa que podría obtenerse de la animación con escala libre es que en el cuadro intermedio se alcanzan los valores extremos de humedad de toda la animación.

Esto es incorrecto porque el valor máximo de ese cuadro es de 77.5 %, mientras que el máximo global es de 82 %. La escala libre modifica la representación de los colores y puede generar una interpretación equivocada de los datos.

**Evidencias:** `salidas/D_tween_libre.gif` y `evidencia/D_fija_vs_libre.png`.

# D3. Producto final

Para realizar la animación final utilicé una rotación de cámara de 270° con un movimiento suave, como lo solicita mi tarjeta 8.

Representé el estado B mediante una superficie extruida a partir de su perfil temporal. El eje auxiliar solamente se utilizó para visualizar el perfil en tres dimensiones y no representa nuevas mediciones.

Organicé la animación de la siguiente manera:

| Elemento | Número de cuadros |
|---|---:|
| Tarjeta de inicio | 15 |
| Interpolación lineal | 11 |
| Fundido | 10 |
| Rotación 3D | 90 |
| Tarjeta de cierre | 15 |
| Total | 141 |

Cálculo de duración:

Duración = número de cuadros / fps

Duración = 141 / 15

Duración = 9.4 segundos.

La animación cumple con la duración máxima de 12 segundos establecida en mi tarjeta.

**Evidencias:** `salidas/D_final.gif` y `salidas/D_final.mp4`.

### D4. Medir y decidir

Utilicé el script `src/medir_export.py` para conocer las características reales de ambos formatos.

| Archivo | Bytes | Cuadros | Duración esperada (s) | Duración real (s) | Colores en el cuadro 70 | Exportación (s) |
|---|---:|---:|---:|---:|---:|---:|
| D_final.gif | 8151125 | 141 | 9.4 | 9.4 | 256 | 9.89 |
| D_final.mp4 | 967656 | 141 | 9.4 | 9.4 | 20322 | 1.98 |

Las duraciones esperadas y reales coincidieron. En el GIF apareció una diferencia decimal insignificante debido a la precisión numérica de Python.

Durante la exportación del MP4 apareció una advertencia relacionada con las dimensiones de la imagen. El programa ajustó automáticamente la resolución de 800 × 600 a 800 × 608 píxeles para mejorar la compatibilidad del video.

# Decisión de formato

Decidí utilizar el archivo MP4 como material suplementario porque ocupa 967,656 bytes, aproximadamente un 88.13 % menos que el GIF. También presentó una mayor cantidad de colores en el cuadro analizado y un menor tiempo de exportación.

Para el README del repositorio elegí el GIF, porque permite visualizar directamente la animación sin


# E. Reflexión

# R1. Mi pregunta y su respuesta

Mi pregunta inicial fue: ¿Cómo varía la humedad relativa interior del invernadero a lo largo de las horas del día durante septiembre de 2020?

La figura decidida de la Parte A fue la que mejor respondió mi pregunta, porque me permitió identificar los cambios de humedad durante las diferentes horas del día y compararlos durante todo el mes.

Encontré que la humedad promedio más alta fue de 80.06 % a las 7:00 horas, mientras que la más baja fue de 20.62 % a las 15:00 horas. Esto representa una diferencia aproximada de 59.44 puntos porcentuales.

Sin embargo, mi análisis no permitió determinar las causas exactas de estas variaciones, porque solamente analicé la humedad relativa interior y no su relación con otras variables ambientales.

Evidencia: `src/parte_a.py` y commit `751cbd4`.

# R2. La decisión que cambia la conclusión

La comparación que considero más importante fue la animación con escala de color fija contra la animación con escala libre.

En la versión libre, un lector podría pensar que los colores más claros representan los valores máximos de humedad de todo el periodo animado. Sin embargo, en el cuadro intermedio el rango solamente fue de 15 % a 77.5 %, mientras que el rango global fue de 13 % a 82 %.

Elegí la escala fija porque permite que un mismo color represente el mismo valor de humedad durante toda la animación. Esto hace que la comparación entre los estados sea más confiable y evita interpretar cambios de color como cambios de humedad que no corresponden a los valores reales.

Evidencia: `evidencia/D_fija_vs_libre.png` y commit `387a0aa`.

# R3. Lo que mi dato no me dejó hacer

Una limitación de mi recorte fue su cobertura temporal. Aunque el archivo original contiene 85,989 mediciones, solamente seleccioné 8,640 correspondientes a septiembre de 2020, lo que representa el 10.05 % del total.

Por esta razón, no puedo afirmar que el comportamiento observado durante septiembre sea representativo de todos los meses del año.

También identifiqué que las mediciones se encuentran separadas por intervalos de cinco minutos, por lo que no puedo conocer los cambios ocurridos entre dos mediciones consecutivas.

Esta limitación influyó en mi decisión de identificar los cuadros interpolados de la animación, evitando presentarlos como mediciones reales.

Evidencias: `evidencia/inventario.txt`, `src/medir_flujo.py` y commit `82afa54`.

# R4. La opción por defecto que habría fallado

Una decisión importante fue no conservar el tamaño predeterminado de la figura generado por Matplotlib.

La herramienta utiliza normalmente un ancho de 6.4 pulgadas, equivalente a 162.56 mm. Sin embargo, mi tarjeta 8 establece un ancho de 180 mm.

Decidí configurar manualmente las dimensiones de la figura y exportarla con una resolución de 300 dpi, además de utilizar la paleta magma indicada en mi tarjeta.

La configuración predeterminada habría generado una figura que no cumplía con las dimensiones solicitadas. Mi configuración también permitió incorporar los nombres de los ejes, las unidades y la fuente de las 8,640 mediciones analizadas.

Evidencia: `salidas/A_por_defecto.png` y commit `751cbd4`.

# Bitácora de decisiones

| Fecha y hora | Parte | Decisión | Alternativa descartada | Por qué | Commit |
|---|---|---|---|---|---|
| 08/12/2026 22:26:37 | Arranque | Seleccionar la variable Hum_In durante septiembre de 2020. | Analizar todas las variables del archivo. | Delimitar el análisis al comportamiento de la humedad relativa interior. | `190d8ee` |
| 08/12/2026 22:41:11 | A | Representar los datos mediante un mapa de calor. | Utilizar una gráfica de líneas convencional. | Facilitar la comparación entre los días del mes y las horas del día. | `654ee6c` |
| 08/12/2026 23:43:30 | A | Utilizar la paleta magma. | Conservar la paleta predeterminada de Matplotlib. | Cumplir con la tarjeta 8 y representar una variable cuantitativa continua. | `751cbd4` |
| 08/12/2026 23:43:30 | A | Configurar un ancho de 180 mm y una resolución de 300 dpi. | Mantener las dimensiones predeterminadas. | Cumplir las especificaciones de presentación del examen. | `751cbd4` |
| 09/12/2026 00:15:11 | B | Evitar la exageración vertical de ×20 sin declararla. | Aplicar la exageración sin informar al lector. | Evitar distorsiones visuales y cumplir la verificación 14. | `ab8a9c6` |
| 09/12/2026 00:15:11 | B | Comparar la iluminación desde 315° y 135°. | Utilizar una sola dirección de iluminación. | Identificar cómo la dirección de la luz modifica la percepción del relieve. | `ab8a9c6` |
| 09/12/2026 00:49:13 | C | Clasificar las 576 regiones mediante intervalos iguales y cuantiles de cinco clases. | Utilizar un solo método de clasificación. | Comparar cómo los cortes modifican la distribución de los valores. | `82afa54` |
| 09/12/2026 00:49:13 | C | Calcular las cantidades del Sankey mediante código. | Introducir manualmente las cantidades. | Garantizar la conservación de las 85,989 mediciones originales. | `82afa54` |
| 09/12/2026 01:31:12 | D | Mantener una escala fija de 13 % a 82 %. | Ajustar la escala de color en cada cuadro. | Evitar interpretaciones incorrectas de los valores de humedad. | `387a0aa` |
| 09/12/2026 01:31:12 | D | Aplicar easing suave únicamente a la cámara. | Aplicar easing a los valores interpolados. | Mantener la interpolación lineal de los datos. | `387a0aa` |
| 09/12/2026 01:31:12 | D | Utilizar MP4 como material suplementario y GIF para el README. | Utilizar exclusivamente GIF. | El MP4 ocupa un 88.13 % menos y el GIF permite visualizar la animación directamente en el README. | `387a0aa` |

Las horas registradas corresponden a las fechas y horas de los commits del repositorio Git.

## Reproducibilidad

Realicé una prueba de reproducibilidad desde una copia del repositorio descargada de GitHub, correspondiente al commit `bfc89ee`.

Verifiqué las dependencias establecidas en `requirements.txt` y ejecuté el comando `python reproducir.py`.

El programa generó correctamente el inventario, las figuras, las superficies tridimensionales, el diagrama Sankey y las animaciones de las partes A a D.

Las últimas diez líneas de la ejecución fueron:

```
Bytes: 967656
Cuadros: 141
Duracion esperada: 9.4
Duracion real: 9.4
Cuadro analizado: 70
Colores: 20322
Tiempo exportacion: 0.4845453999878373
Completado: src/medir_export.py

REPRODUCCION COMPLETA
Todas las figuras y animaciones fueron generadas.
```

Comprobé que los valores de humedad, las cantidades de registros, el número de cuadros y el tamaño de las animaciones coincidieron con los resultados originales.

Los tiempos de exportación variaron entre las ejecuciones. También observé una diferencia en el tamaño del CSV, posiblemente relacionada con la conversión de saltos de línea de Git en Windows, sin cambios en los conteos ni en los resultados analizados.


## Declaración de autoría 
Declaro que hice este examen durante su ventana de tiempo, sin asistentes de IA ni ayuda de otras 
personas, sin reutilizar mis tareas ni el artículo de mi equipo, y que puedo explicar cada línea de 
mi código y cada decisión de este reporte. 
Recursos consultados: [Documento del examen práctico SCC-1010,Materiales de la asignatura de Graficación, Archivo de datos All_Data(1).csv, Librerías NumPy, Pandas, Matplotlib, Plotly, Pillow e ImageIO.] 
Nombre y matrícula: [Cristian Alejandro Uc Euan] · [9539] 