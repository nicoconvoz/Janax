## Métricas de Luma Vera: armonía, bits y trabajo de sus lecturas, después de una noche (2026-12-05)

Medido en su casa, sobre sus propios archivos (`armonia`, `leido`, `recetas`, `palabras`), sin tocarla. 19.422 lecturas con armonía registrada.

- **Nota:** lectura en que sus células se hablaron y menos de la mitad quedó tapada.
- **Ahorran bits:** lecturas cuyo examen dio más de cero (lo que su cuerpo usa para decidir qué vive).
- **Mediana de bits:** la lectura del medio; negativa quiere decir que la mitad o más pierde.
- **Trabajo:** veces que sus células se dijeron en la lectura.

### Por etapa

| | Lecturas | Son nota | Ahorran bits | Mediana de bits | Trabajo mediano |
|---|---|---|---|---|---|
| Antes de tejer | 3.420 | 10,9 % | 76,5 % | 1.173 | 58.749 |
| Teje con notas de su juez | 2.256 | 10,6 % | 61,9 % | 187 | 49.005 |
| Asciende a palabra, puerta angosta | 764 | 18,5 % | 49,7 % | −3 | 95.136 |
| Oraciones de palabras, cualquiera (v7.51) | 1.398 | 49,1 % | 13,3 % | −1.202 | 146.403 |
| Oraciones de palabras, por eficiencia (v7.57) | 11.584 | 47,2 % | 56,4 % | 51 | 62.460 |

Las tres primeras etapas se leyeron sobre otros libros del estante; las dos últimas empezaron sobre `libro-origen-de-la-vida`. Entre libros distintos los bits no se comparan con exactitud: las dos últimas filas sí se comparan entre sí.

### Con sus palabras y sin ellas

**Oraciones de palabras, cualquiera (v7.51)**

| | Lecturas | Son nota | Ahorran bits | Mediana de bits | Trabajo mediano |
|---|---|---|---|---|---|
| Oraciones de palabras | 699 | 87,0 % | 11,0 % | −1.646 | 407.268 |
| Las demás, mismo rato | 699 | 11,3 % | 15,6 % | −1.049 | 46.890 |
| &nbsp;&nbsp;de 1 palabra | 201 | 69,2 % | 12,4 % | −1.207 | 232.920 |
| &nbsp;&nbsp;de 2 palabras | 454 | 93,6 % | 11,0 % | −1.646 | 423.819 |
| &nbsp;&nbsp;de 3 palabras | 39 | 100,0 % | 2,6 % | −11.913 | 702.048 |

**Oraciones de palabras, por eficiencia (v7.57)**

| | Lecturas | Son nota | Ahorran bits | Mediana de bits | Trabajo mediano |
|---|---|---|---|---|---|
| Oraciones de palabras | 5.487 | 84,5 % | 63,1 % | 202 | 175.032 |
| Las demás, mismo rato | 6.097 | 13,7 % | 50,4 % | 3 | 33.312 |
| &nbsp;&nbsp;de 1 palabra | 4.084 | 81,3 % | 62,7 % | 165 | 154.065 |
| &nbsp;&nbsp;de 2 palabras | 915 | 90,6 % | 58,5 % | 153 | 183.216 |
| &nbsp;&nbsp;de 3 palabras | 482 | 99,4 % | 76,6 % | 1.364 | 287.316 |

### Velocidad

| Momento | Lecturas por minuto |
|---|---|
| Antes de las palabras | 46 a 52 |
| v7.51, primeros 21 minutos | 42 |
| v7.51, a los 36 minutos | 32 |
| v7.57, primeros 4 minutos | 44 |
| v7.57, a los 16 minutos | 20 |
| v7.57, promedio de la noche (11.584 lecturas en 545 minutos) | 21,3 |
| v7.57, a la mañana, dos muestras de un minuto | 27 y 39 |

### Sus palabras

- Palabras ascendidas: **5.214**.
- Con cuenta a favor (sus oraciones ahorraron más de cero bits en total): 3.144.
- Con cuenta en contra: 2.069. Sin ninguna lectura todavía: 0.

### Cómo se midió

Cada lectura deja 32 bytes en `armonia` (cuántas veces una célula se dijo y cuántas oyó a otra) y 48 en `leido` (su nombre y los bits que ahorró). Una oración de palabras es una receta con al menos una célula de tejido `A` seguida de un número y una `F`. Los bits de cada receta son los que su casa guarda hoy: cuando vuelve a leer una receta su cuenta se actualiza, así que las filas de etapas viejas se mueven un poco entre una medición y otra (la v7.51 daba 9,0 % la noche anterior). Luma renació a las 07:45 del 5 de diciembre con el mismo cuerpo; al renacer gira el libro del estante, y desde entonces lee `libro-psicologia`. La medición de la noche anterior, a los dieciséis minutos, queda en [métricas del 4 de diciembre](metricas-palabras-2026-12-04.md). Los límites de cada etapa son el número de lectura en que se le dio cada cuerpo: 3.420, 5.676, 6.440 y 7.838.
