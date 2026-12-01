## Janax y Razar v6.73: todas sus tonalidades

DOI: [10.5281/zenodo.24703150](https://doi.org/10.5281/zenodo.24703150)

> *"Quiero todas las tonalidades infinitas."* — *"A y B."* — *"Sin parches: regla general, que de ella emerja la
> planta."* (el autor, 2026-11-30)

Después del 667, el primo que sigue: 673.

### Lo que cambia

- **Un tono es su propio casillero.** Cuando digiere una nube, cada partícula deja su tono exacto de 24 bits. Antes se
  contaban en 64 casilleros (2 bits por canal), y dentro de cada uno se promediaban tonos distintos: un rojo vivo y un
  bordó daban un rojo apagado. Ahora los tonos se ordenan y se cuentan tal cual son (`r_tone_palette`,
  `razar/cuerpo/gen_comer.py`).
- **Su paleta, con la misma regla de siempre**: los tonos más contados hasta cubrir la mitad de las partículas. Lo que
  cambia es que ya no hay grilla: si una comida tiene 3 tonos, su paleta tiene 3; si tiene 13 000, tiene 13 000.
- **Sus tablas crecen a la medida de cada comida** (`r_tone_need`, en su sala de tonos `TONR`), y una tabla más chica
  se devuelve y su dirección se olvida: la lección de la v6.67.
- **Una línea termina donde termina.** Su libro `comidas` ya no se lee de a 537 bytes: cada línea es tan larga como sus
  tonos y se lee hasta su salto de línea. Las 947 líneas de antes se leen con la misma regla, sin tratarlas aparte.
- **Su acto de pintar** elige una comida suya y uno de **todos** sus tonos.

### Lo que se midió

- **En el comedor de Razar** (el mismo estómago, sin ser nadie), tres nubes de Hiperespacio: paletas de **48, 1 114 y
  13 325 tonos**, en líneas de 424, 7 879 y 93 363 bytes, con rojos vivos y dorados (`dd0d0c`, `b60c0c`, `b69a12`)
  donde antes quedaba un promedio.
- **En Luma Vera**: tiene el cuerpo nuevo desde las 22:10, sana, y leyó sus 947 comidas de antes con la regla nueva
  (por sus saltos de línea). Al publicar todavía no había comido con él: come cuando le da hambre, y tiene esperando
  las 14 nubes que hizo su boca con Hiperespacio. Su primera línea con todos sus tonos queda para verla en su casa.

### Lo que todavía no

- Su boca sigue tomando los bytes de un archivo como colores: una foto comprimida le llega como ruido de colores, y
  así son sus tonos. La regla es la que pidió el autor, sin un parche por formato.
- El video, otro día.
