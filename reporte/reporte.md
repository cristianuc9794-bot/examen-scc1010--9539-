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

Generé una segunda gráfica con un azimut de 210°, manteniendo la elevación de 50°. Al cambiar la posición de la cámara, pude observar los datos desde diferentes perspectivas.

El punto con mayor humedad fue de 89 %, registrado el día 7 de septiembre a las 06:15 horas, con las coordenadas (7, 6.25). Sin embargo, no logré identificar con exactitud qué punto quedaba oculto entre las dos vistas.

**Evidencias:** `salidas/B_superficie.png` y `salidas/B_vista_opuesta.png`.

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

Para la iluminación utilicé un azimut de 315° y posteriormente lo cambié a 135°, manteniendo una altura de 30° en ambas gráficas.

El cambio de iluminación puede hacer que las partes altas y bajas del relieve se interpreten de manera diferente, aunque los datos sean los mismos. Mantuve la paleta magma y la misma escala de humedad para poder comparar ambas imágenes.

Me faltó identificar las coordenadas exactas donde ocurre este efecto.

**Brillo especular:** decidí no utilizar una componente de brillo especular, ya que los reflejos podrían dificultar la interpretación de los colores y generar confusión al observar los valores de humedad.

**Evidencias:** `salidas/B_luz_tarjeta.png` y `salidas/B_luz_opuesta.png`.