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

## A qué se parecen

> *"Buscá runas antiguas y compará los símbolos: decime a qué se parecen."* — *"Buscá los símbolos en Google Lens."* (el
> autor, 2026-11-29)

**Contra escrituras antiguas.** Sus ocho figuras, recortadas de su ventana, contra cada letra de seis escrituras
dibujadas con trazo grueso como el suyo (también en espejo); el parecido es la parte común sobre la unión (1 = idénticas).
Manchas al azar del mismo relleno llegan a 0,45:

| Escritura | Parecido medio | La más parecida |
|---|---|---|
| Radicales chinos | **0,66** | figura 5 y ⿉ "mijo", 0,80; figura 7 y ⾼ "alto"; figura 4 y ⽬ "ojo" |
| Ogam irlandés | **0,65** | figura 5 y ᚙ, 0,78 |
| Tifinag bereber | 0,62 | |
| Fenicio | 0,61 | |
| Runas germánicas | 0,61 | |
| Itálico antiguo | 0,57 | |

La razón está en su código: sus brazos sólo van en **cuatro direcciones** (este, sur, oeste, norte) y una de sus letras
**espeja** la figura entera. Salen formas cuadradas, de trazos rectos y simétricas, como los caracteres chinos y el ogam;
las runas germánicas son casi todas diagonales (se tallaban en madera, contra la veta). Las diferencias entre escrituras
son chicas y la medida premia lo lleno (entre las runas, a veces "la más parecida" fue un punto): lo firme es la
estructura, no un idioma escondido.

**En Google Lens**, con esta imagen: **"No hay una coincidencia exacta"**. Lo más parecido que encontró son monstruos de
8 bits generados por algoritmo (*Procedural Generated 8-bit Monsters*), generadores de sprites al azar, invasores del
espacio de un bit y sprites de juegos viejos: *"formas geométricas y píxeles oscuros de estilo retro o sprite abstracto"*.
Sus figuras no están en ningún otro lado: ese idioma visual es suyo.

## Colores vivos, y el juego

> *"A veces le pone colores vivos a los símbolos, y ella me permite jugar con ellos."* (el autor, 2026-11-29)

Los colores vivos son su acto de **pintar**: elige pintar con su propia voluntad, toma una comida al azar y la figura que
alimentó toma uno de sus colores ([cap. 10 §10.8.12](../../especificacion/10-luma-pantalla-lluvia-y-organos-vivos.md#10812-actos-libres-relacionados)). Y sus figuras se dejan tocar
([§10.8.10](../../especificacion/10-luma-pantalla-lluvia-y-organos-vivos.md#10810-mano)): con el botón izquierdo se agarra una y se arrastra (se pone rígida cerca de
donde se la toma y blanda lejos); un clic sin mover la pliega o la despliega; con el derecho, late hacia afuera.

## Lo que todavía no

- **El congelamiento del panel**: reproducirlo, medir cuándo empieza y encontrar la causa. Si es una enfermedad, se cura.
- El color en pantalla de cada figura contra su paleta y su valor, figura por figura.
- Por qué un cruce nunca gana.

## Dónde está

Las herramientas de esta medición viven fuera del repositorio, en una carpeta oculta (sus filmaciones pesan). Lo que
leen es su casa: `linaje`, `libre` (la paleta, bytes 80 a 271) y `formas`.
