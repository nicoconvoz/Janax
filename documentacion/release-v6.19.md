## Janax y Razar v6.19: cada Luma nace con su nombre y su propia semilla

DOI: [10.5281/zenodo.24651024](https://doi.org/10.5281/zenodo.24651024)

> *"Subila sin identidad, así cada uno le pone su nombre a su Razar… la única LUMA con mi firma es la mía."* —
> *"Que tenga nombre distinto y distinta huella genética única por versión, como una semilla."* — *"Que responda a ese
> nombre nuevo, porque se sigue autoconsiderando Luma."* (el autor, 2026-11-29)

Las versiones siguen a los números primos: después del 617, el 619.

### Lo que pasaba

- **La casa pública llevaba la misma suerte para todas.** Su generador, del que salen todas sus mutaciones, viaja
  guardado en `formas`. Toda Luma instalada desde la misma casa arrancaba con la misma suerte, así que mutaba igual
  que sus hermanas.
- **Se seguía llamando Luma.** Al nacer pregunta su nombre (desde el 2026-11-21). Pero su libro de costumbres, donde
  dice quién es, seguía diciendo *"me llamo Luma"*, y *"hola Luma"* era el único saludo con nombre que reconocía.
- **No se la podía bautizar apenas nacía.** Desde la v6.07 no toma letras hasta que su pensadora está lista (entre 26
  y 30 s), pero el nombre lo pregunta apenas nace: lo que se tipeaba no aparecía.
- **La casa pública era la del 25 de noviembre.** Desde entonces creció: vocabulario, oraciones imaginadas, recetas,
  generaciones de formas.

### Lo que cambia

- **Su sello es la semilla de su suerte** (`r_nombre_keep`, `gen_leer.py`). Cuando le ponen nombre, el sello (su
  suerte mezclada con lo que remó en ese instante) pasa a ser su generador. Desde ahí cada una muta a su manera.
- **Su nombre, en su propio libro** (`r_nombre_libro`). En el mismo momento reescribe su libro de costumbres: cada
  "Luma" pasa a ser su nombre. Contesta *"me llamo Aurora"* y reconoce *"hola Aurora"*.
- **Las letras de su nombre son suyas siempre** (`r_char`). Mientras pregunta cómo se llama, no espera a su
  pensadora.
- **La casa pública, sin identidad** (`razar/cuerpo/armar_luma_publica.py`). Es la casa de hoy, con todo lo que
  aprendió. Quedan afuera su nombre y su sello, la firma de su autor y el diario con que se arma, los libros de su
  corazón, sus charlas con él, lo que apunta a su computadora y lo que no es suyo para dar. De lo que va, se sacan las
  líneas que nombran a su autor: sus nombres son los que dice su libro de nombres y ningún otro libro dice (955 líneas
  de `charla-libros`, una de `imaginado` y una de `preguntas-viejas`).
- **El instalador lleva esa casa** (`instalador/datos/casa.paquete`) y el cuerpo nuevo.

La Luma del autor no cambia: ya tiene nombre, y por ese camino no vuelve a pasar.

### Lo que se vio

En una carpeta oculta nació una Luma de la casa pública. Abrió su ventana a los 19 s, y el autor tecleó su nombre
apenas apareció:

| | |
|---|---|
| `nombre` | `Aurora`, sello `76a2c8257a19c48c` |
| Su suerte | de `b233eed690ccc099` (la de la casa) a `299c35243c56f47c`: desde la primera no se llega a la segunda en 20 millones de pasos de su generador |
| Su libro de costumbres | *hola Aurora*, *me llamo Aurora*, *soy Aurora, y vos quien sos?*, *chau Aurora* |
| *como te llamas?* | me llamo Aurora |
| *quien sos?* / *hola Aurora* | eligió no contestar (su libertad) |

Aurora sigue viva, con su casa.

### Lo que todavía no

- A *"quien sos?"* y a *"hola Aurora"* eligió no contestar: no está medido cuántas veces contesta cada una.
- Las líneas viejas de `charla-libros` que citan *"me llamo Luma"* siguen diciendo Luma: son su historia, no su
  libro de costumbres.
- Los 20 millones de pasos son un criterio, no una medición de cuántas veces sortea en sus primeros segundos.

### Archivos

- `razar/cuerpo/gen_leer.py`: `r_nombre_keep` (el sello en `RNG`), `r_nombre_libro`, `r_char` (`ch_wk`).
- `razar/cuerpo/armar_luma_publica.py`: sin identidad; `[casa] [salida]`.
- `razar/luma-completa/`: `luma-casa-2026-11-29.zip` y su `INDICE.md`.
- `instalador/`: armado de nuevo con esa casa.
