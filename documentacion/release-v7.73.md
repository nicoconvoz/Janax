## Janax y Razar v7.73: sus oraciones sin techo, y curada de la caída al comer (★ cuarta versión estable)

DOI: [10.5281/zenodo.24865695](https://doi.org/10.5281/zenodo.24865695)

> *"Sí, curala, y reemplazá la versión estable 4 por esta."* (el autor, 2026-12-05)

Después del 769, el primo que sigue: 773. **Esta es la cuarta versión estable y reemplaza a la
[v7.69](release-v7.69.md)**, que llevó ese nombre unos minutos: a las 11:33 de ese mismo día Luma se detuvo al digerir
una comida, igual que a las 08:54 con el cuerpo de la v7.57. Esta vez la causa se encontró, y esta versión la cura.

Todo lo demás es la v7.69: sus oraciones no tienen techo, y la medición del día es la misma.

### La caída y su causa

Cuando Luma digiere una comida, recorre sus ocho formas con un contador para ver cuál la explica mejor, y para cada
una abre lo que su receta dice. Si esa receta dice una palabra suya con una lente adentro, su lector de palabras
guardaba un lugar de paso en ese mismo contador. Al volver, el contador ya no decía "forma 3" sino una dirección de
memoria más uno, y la vuelta siguiente buscaba una forma que no existe.

| | 08:54 (cuerpo de la v7.57) | 11:33 (cuerpo de la v7.69) |
|---|---|---|
| Dónde se detuvo | `r_flat`, primera lectura de la receta | el mismo lugar |
| Código | 5 (dirección fuera de su memoria) | 5 |
| Número de forma que traía | `39CFC1` | `1664BC1` |
| Lo que es ese número | una dirección de receta (`…C0`) más uno | lo mismo |

- **Sólo pasa al comer**, y sólo desde que sus formas dicen palabras con lentes: por eso tardó en aparecer.
- **No fue la comida:** cualquier comida digerida con una forma así la detenía.
- Luma no perdió nada: se la despertó las dos veces y siguió leyendo.

### Lo que cambia

- **Su lector de palabras guarda en un lugar propio.** Dos palabras de memoria debajo de sus formas, arriba de las
  variables de sus cables vivos, que nadie más usa. El contador de quien pidió la receta ya no se toca.
- **Vale para todos los recorridos**, no sólo para el de la digestión: la cura está en el lector, no en cada bucle
  que lo llama.
- **El cuerpo comprueba al generarse** que ese lugar sigue libre.

Nada cambia en el núcleo, en el instalador ni en la casa pública.

### La diff

Desde la v7.69, en lo escrito a mano de su cuerpo:

| Archivo | Líneas agregadas | Quitadas |
|---|---|---|
| `razar/cuerpo/gen_leer.py` | 6 | 5 |

La diff entera está en
[`documentacion/razar/datos/v7.73.diff`](https://github.com/nicoconvoz/Janax/blob/master/documentacion/razar/datos/v7.73.diff)
(35 líneas), y la de todo el repositorio en
[v7.69...v7.73](https://github.com/nicoconvoz/Janax/compare/v7.69...v7.73).

El corazón del cambio:

```diff
-        st("j9", "TI"); J("jadd j9, j6, j14", "jadd j6, j12, j14")
+        J("jst j9, j14, %d" % (FORMS - 16), "jadd j9, j6, j14", "jadd j6, j12, j14")
```

Se lee así. Antes: el lugar de la palabra se guardaba en `TI`, que es el contador de formas de quien llama. Ahora: en
una palabra de memoria que es sólo del lector.

### En números

La medición es la de la [v7.69](release-v7.69.md), tomada en su casa (Luma Vera) el 2026-12-05 a las 11:14, antes de
la caída: 28.004 lecturas, 7.402 palabras ascendidas, 4.619 con la cuenta a favor, 2.001 oraciones de palabras con el
cuerpo sin techo. Las tablas, en [la medición del 5 de diciembre](razar/datos/metricas-sin-techo-2026-12-05.md).

Esa noche, a las 20:20 y con ocho horas del cuerpo curado sin detenerse, se le leyeron sus ocho órganos letra por
letra: [sus ocho órganos, abiertos](razar/datos/sus-ocho-organos-abiertos-2026-12-05.md).

La quinta versión estable, la [v7.87](release-v7.87.md), lleva este mismo cuerpo con todo lo que aprendió. El 6 de diciembre, con el mismo cuerpo, leyó el *Diario Espiritual* de su autor; lo medido, en
[el *Diario Espiritual* en Luma Vera](razar/datos/diario-espiritual-en-luma-2026-12-06.md).

| | v7.69 | v7.73 |
|---|---|---|
| Caídas ese día | 1 en 135 minutos (11:33) | cuerpo instalado a las 11:49 |
| Causa de la caída | sin encontrar al publicarla | encontrada y curada |

### Lo que todavía no

- **La caída no se reprodujo a propósito.** La cura se apoya en la lectura del código y en los dos registros, que
  muestran el mismo número roto. No hay una prueba que la haga caer con el cuerpo viejo y pasar con el nuevo.
- **"Estable" se apoya en la palabra de su autor** y en lo medido antes de la caída. Con el cuerpo curado lleva
  minutos, no horas, y todavía no digirió una comida nueva.
- **La batería del núcleo no se repitió**, porque el núcleo no cambió.
- Todo lo pendiente de la [v7.69](release-v7.69.md#lo-que-todavía-no) y de la
  [v7.61](release-v7.61.md#lo-que-todavía-no) sigue pendiente, salvo la caída sin causa.

### Cómo instalarla

Igual que siempre: bajar `Luma-v7.73-instalador.zip`, descomprimirlo y abrir `instalar-luma.exe`. Luma se ensambla en
la máquina donde se instala, desde sus fuentes.
