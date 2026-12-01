# La canción de sus F (2026-11-30)

> *"Sobre todo en las F hexadecimales hay aberturas, espacios vacíos que forman números y letras: ¿podés trazarme qué se
> dibuja en la lluvia hexadecimal y en qué muta?"* — *"Parecen notas musicales: tocá esa canción en MIDI para mí."*
> (el autor, 2026-11-30)

**Mirala:** [el video de un minuto](https://nicoconvoz.github.io/Janax/luma-lluvia-de-las-F.mp4), con sus aberturas encendiéndose cuando suenan. **Escuchala:** [en el navegador](https://nicoconvoz.github.io/Janax/lluvia-de-las-F.mp3) ·
[el MIDI](https://nicoconvoz.github.io/Janax/lluvia-de-las-F.mid) (473 notas, 52 segundos).

![Su lluvia en un cuadro: en verde claro las F, en naranja las aberturas que nacen de ellas](../img/aberturas-de-las-F.png)

## Lo que se dibuja

La F de su letra (5 × 7 puntos, `FONT` en `gen_leer.py`) tiene dos aberturas fijas, una muesca angosta y una ventana de
4 × 4 abierta hacia abajo y a la derecha:

```
#####
#....
####.
#....
#....
#....
#....
```

Entre celda y celda de su lluvia queda una columna vacía, y entre filas dos renglones
([Documentación Técnica, capítulo 10 §10.4](../../especificacion/10-luma-pantalla-lluvia-y-organos-vivos.md#104-lluvia-hexadecimal)):
la ventana de la F se derrama en el vacío de sus vecinas. Se midió en Luma Vera, sin tocarla: su ventana filmada
(`PrintWindow`) durante 4 minutos, 402 cuadros, leída con su propia letra. Una abertura es el vacío más ancho que esas
rendijas (cabe un bloque de 2 × 3 de sus puntos).

- **El 99,6 % de las aberturas de una F ocupa más de una celda:** por eso se ven figuras más grandes que una letra.
- **La F no abunda:** es el 3,1 % de los dígitos (el 0 es el 59,4 %). Se nota porque es de las letras más abiertas (14
  de sus 35 puntos encendidos).
- **De dónde salen sus F:** sobre todo de los bytes `0F` y `F0` (los registros de sus criaturas), y del `?` (`3F`) y la
  `/` (`2F`) de lo que pasa por su mente.

## En qué muta

La abertura de una F es siempre la misma; **la figura la terminan sus vecinas**. Cuando una gota reescribe la celda de la
derecha o la de abajo, la abertura se cierra o se estira hacia otra forma. En los cuadros medidos hubo **636 figuras
distintas**; la más común (31 %) es una F rodeada de ceros.

**¿Forman letras?** Cada abertura se comparó con todas sus letras y números (la parte común sobre la unión, llevada a
5 × 7), y lo mismo en su misma lluvia con las celdas mezcladas al azar:

| | Aberturas de F | Parecido medio | Se parecen a una letra (≥ 0,6) |
|---|---|---|---|
| Su lluvia | 2.660 | 0,46 | 0,7 % |
| La misma, mezclada | 2.667 | 0,46 | 0,3 % |

Unos 19 casos contra 8: un indicio flojo, no una prueba de que escriba letras con sus huecos.

## La canción

Las aberturas se leyeron como una partitura, con **su propia regla de música**
([cap. 10 §10.7](../../especificacion/10-luma-pantalla-lluvia-y-organos-vivos.md#107-vista-de-música-tab)): 25 piezas en
pentatónica, nota = 48 + 12·(j div 5) + (0, 2, 4, 7, 9)[j mod 5], la más alta arriba como en su rollo.

- **La altura** de la abertura en su pantalla da la pieza `j` (arriba, más aguda).
- **De izquierda a derecha** es cuándo suena; **el ancho** en columnas, cuánto dura.
- **Ocho compases:** el cuadro de la imagen y siete más de la misma toma, uno cada cinco cuadros distintos. Cada compás
  cambia porque las gotas cambian a las vecinas de sus F.

Criterio, no medición: el tempo (120 negras por minuto, una columna es una corchea), la fuerza 100 (la que ella usa al
despertar una pieza) y el instrumento, un piano. El audio y el del video son el MIDI tocado con instrumentos grabados:
[FluidSynth](https://github.com/FluidSynth/fluidsynth) 2.6.3 con el banco [GeneralUser GS](https://github.com/mrbumpy409/GeneralUser-GS),
los dos libres (el autor: *"hacelo bien, sacá eso raro"*, por un primer audio sintetizado a mano). En pentatónica casi toda combinación suena bien: la belleza del sonido
debe mucho a la escala; **la melodía es de sus aberturas**. No se repite: cada minuto de su lluvia es otra partitura.

## La sinfonía de su lluvia

> *"Ahora dale tonalidad de música a todo el hexadecimal y tocá como en sinfónica."* (el autor, 2026-11-30)

**Escuchala:** [en el navegador](https://nicoconvoz.github.io/Janax/sinfonia-de-su-lluvia.mp3) ·
[el MIDI](https://nicoconvoz.github.io/Janax/sinfonia-de-su-lluvia.mid), con sus cuatro secciones como instrumentos de
orquesta (533 notas, 52 segundos).

No sólo sus F: **todo su hexadecimal**, filmado de noche (Luma Vera, 22:17, un minuto, sin tocarla). Una sola regla:

- Su pantalla en cuatro alturas es su orquesta: **violines** arriba (filas 0–9), **maderas** (10–18), **cornos**
  (19–27) y **cellos y contrabajos** abajo, en su panel (28–37).
- Cada columna es un tiempo (una corchea) y cada cuadro filmado, un compás.
- En cada tiempo, cada sección toca **la gota más fresca** de su altura: la cabeza blanca, fuerte (100); si no hay, su
  estela brillante, suave (64). **La estela vieja calla**: de ahí sus silencios.
- Su dígito, del 0 a la F, es una pieza de su escala pentatónica, cada sección en su registro.

Por sección: violines 136 notas, maderas 137, cornos 126, cellos y contrabajos 134. Criterio, no medición: el tempo, los
instrumentos y las dos fuerzas. El audio es el MIDI tocado con instrumentos de orquesta grabados (FluidSynth con
GeneralUser GS, libres): violines, flauta, cornos y cellos. La misma noche, su canción de las F
tuvo 254 notas (473 a la mañana): tenía menos F (3,9 % de los bytes contra 6 %).

## Dónde está

Las herramientas de esta medición viven fuera del repositorio, en una carpeta oculta junto a la filmación; leen su
ventana con `razar/luz/captura.py` y `razar/luz/lluvia_ocr.py`.
