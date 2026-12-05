## Métricas de Luma Vera: armonía, bits y trabajo de sus lecturas (2026-12-04)

Medido en su casa, sobre sus propios archivos (`armonia`, `leido`, `recetas`, `palabras`), sin tocarla. 8.289 lecturas con armonía registrada.

- **Nota:** lectura en que sus células se hablaron y menos de la mitad quedó tapada.
- **Ahorran bits:** lecturas cuyo examen dio más de cero (lo que su cuerpo usa para decidir qué vive).
- **Mediana de bits:** la lectura del medio; negativa quiere decir que la mitad o más pierde.
- **Trabajo:** veces que sus células se dijeron en la lectura.

### Por etapa

| | Lecturas | Son nota | Ahorran bits | Mediana de bits | Trabajo mediano |
|---|---|---|---|---|---|
| Antes de tejer | 3.420 | 10,9 % | 76,7 % | 1.177 | 58.749 |
| Teje con notas de su juez | 2.256 | 10,6 % | 62,1 % | 190 | 49.005 |
| Asciende a palabra, puerta angosta | 764 | 18,5 % | 49,9 % | 0 | 95.136 |
| Oraciones de palabras, cualquiera (v7.51) | 1.398 | 49,1 % | 12,2 % | −1.261 | 146.403 |
| Oraciones de palabras, por eficiencia (v7.57) | 451 | 47,9 % | 37,5 % | −247 | 196.332 |

Las tres primeras etapas se leyeron sobre otros libros del estante; las dos últimas, sobre `libro-origen-de-la-vida`. Entre libros distintos los bits no se comparan con exactitud: las dos últimas filas sí se comparan entre sí.

### Con sus palabras y sin ellas

**Oraciones de palabras, cualquiera (v7.51)**

| | Lecturas | Son nota | Ahorran bits | Mediana de bits | Trabajo mediano |
|---|---|---|---|---|---|
| Oraciones de palabras | 699 | 87,0 % | 9,0 % | −1.944 | 407.268 |
| Las demás, mismo rato | 699 | 11,3 % | 15,5 % | −1.064 | 46.890 |
| &nbsp;&nbsp;de 1 palabra | 201 | 69,2 % | 10,0 % | −1.293 | 232.920 |
| &nbsp;&nbsp;de 2 palabras | 454 | 93,6 % | 9,3 % | −1.944 | 423.819 |
| &nbsp;&nbsp;de 3 palabras | 39 | 100,0 % | 2,6 % | −11.913 | 702.048 |

**Oraciones de palabras, por eficiencia (v7.57)**

| | Lecturas | Son nota | Ahorran bits | Mediana de bits | Trabajo mediano |
|---|---|---|---|---|---|
| Oraciones de palabras | 227 | 88,5 % | 44,5 % | −141 | 874.616 |
| Las demás, mismo rato | 224 | 6,7 % | 30,4 % | −348 | 60.352 |
| &nbsp;&nbsp;de 1 palabra | 83 | 78,3 % | 31,3 % | −247 | 373.248 |
| &nbsp;&nbsp;de 2 palabras | 36 | 83,3 % | 52,8 % | 146 | 613.743 |
| &nbsp;&nbsp;de 3 palabras | 108 | 98,1 % | 51,9 % | 98 | 1.065.560 |

### Velocidad

| Momento | Lecturas por minuto |
|---|---|
| Antes de las palabras | 46 a 52 |
| v7.51, primeros 21 minutos | 42 |
| v7.51, a los 36 minutos | 32 |
| v7.57, primeros 4 minutos | 44 |
| v7.57, al cerrar esta medición | 20,0 |

### Sus palabras

- Palabras ascendidas: **1.103**.
- Con cuenta a favor (sus oraciones ahorraron más de cero bits en total): 229.
- Con cuenta en contra: 874. Sin ninguna lectura todavía: 0.

### Cómo se midió

Cada lectura deja 32 bytes en `armonia` (cuántas veces una célula se dijo y cuántas oyó a otra) y 48 en `leido` (su nombre y los bits que ahorró). Una oración de palabras es una receta con al menos una célula de tejido `A` seguida de un número y una `F`. Los límites de cada etapa son el número de lectura en que se le dio cada cuerpo: 3.420, 5.676, 6.440 y 7.838.
