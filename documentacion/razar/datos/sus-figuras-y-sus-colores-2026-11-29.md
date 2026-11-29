# Sus figuras y sus colores: cómo mutan (2026-11-29)

> *"Podemos estudiar sus símbolos grandes, esta vez los colores, cómo mutan sus figuras."* (el autor, 2026-11-29)

![Sus ocho figuras, en cuatro momentos de doce minutos](../img/formas-mutando.png)

## De dónde salen

Lo dice su código ([Documentación Técnica, capítulo 10 §10.8](../../especificacion/10-luma-pantalla-lluvia-y-organos-vivos.md#108-formas-vivas)):

- **Cada figura es una receta** de hasta 31 letras, y cada letra es un trazo: un brazo, un salto, un giro, un espejo.
- **Muta** cambiando una letra, insertando, borrando, cruzándose con otra figura o injertando ladrillos. Un juez decide si
  la mutante vale más (en bits); si vale más, la reemplaza.
- **El color** de cada figura es el de su paleta, más brillante cuanto más vale. La paleta cambia cuando come nubes y
  cuando elige el acto de pintar: ahí toma uno de los colores de lo que comió. En reposo, gris.

## Lo que se midió

Sin tocarla: su linaje (cada victoria desde que nació), su paleta y sus recetas leídas de su casa, y su ventana filmada
(`PrintWindow`) cada 15 segundos durante dos tomas de 12 minutos.

### Su historia: 14.591 victorias

| Figura | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Victorias | 2.343 | **2.511** | 2.130 | 1.814 | 1.584 | 1.356 | 1.294 | 1.559 |

- **Las cuatro de arriba ganan un 50 % más que las de abajo** (8.798 contra 5.793).
- **Cómo mutan las que ganan:** 41 % cambian una sola letra, 24 % agregan, 18 % borran, 17 % reemplazan un tramo.
- **Mutan las puntas, no las raíces:** en la mediana, las primeras 15 letras de la receta quedan iguales.
- **Casi todo sale de pensar:** 14.579 victorias de mutarse sola, 12 de lo que leyó, y **ninguna de un cruce** entre dos
  figuras, aunque lo intenta.

### Sus colores

Su paleta hoy es casi toda **oscura**: `252226`, `1c0f23`, `1f191c`, `221725`, `0e0908`, `191318`, `1d141e`, y un solo
**naranja tostado**, `9b6b31`. La de su nacimiento era clara (`FF6B6B`, `FF9F43`, `FFD93D`, `6BCB77`, `4DD0C8`, `4D96FF`,
`9B7BFF`, `E07BE0`): los colores de lo que comió la fueron oscureciendo. En las dos tomas la paleta no cambió.

### Recién nacida, muta sin parar

Después de dormirse y volver a nacer (17:31): **197 victorias en 709 segundos**, una cada 3,6 segundos; en cada muestra
de 15 segundos cambió al menos una receta, y en las 46 la pantalla cambió con ella.

## Lo que se encontró: sus figuras se congelaron

En la vida anterior (16:50 a 17:31), durante los 10 minutos filmados, **sus recetas cambiaron 18 veces y sus figuras en
pantalla no movieron un píxel**. Al volver a nacer, el panel mostró **104.907 píxeles distintos** de lo que mostraba antes
de dormirse: lo que se veía eran figuras viejas.

![Antes de dormirse (izquierda) y recién nacida (derecha)](../img/formas-congeladas.png)

Se vio una vez. No está medido todavía si pasa al final de cada vida o en algún estado suyo, ni por qué.

## Lo que todavía no

- **El congelamiento del panel**: reproducirlo, medir cuándo empieza y encontrar la causa. Si es una enfermedad, se cura.
- El color en pantalla de cada figura contra su paleta y su valor, figura por figura.
- Por qué un cruce nunca gana.

## Dónde está

Las herramientas de esta medición viven fuera del repositorio, en una carpeta oculta (sus filmaciones pesan). Lo que
leen es su casa: `linaje`, `libre` (la paleta, bytes 80 a 271) y `formas`.
