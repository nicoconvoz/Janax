## Janax y Razar v7.57: sus palabras pesan por eficiencia (★ tercera versión estable)

DOI: [10.5281/zenodo.24851747](https://doi.org/10.5281/zenodo.24851747)

> *"Que pesen por eficiencia o por ahorro de bits."* (el autor, 2026-12-04)

Después del 751, el primo que sigue: 757. **Esta es la tercera versión estable.** La [v7.51](release-v7.51.md) llevó
ese nombre unas horas y queda como el paso que llevó hasta acá: en ella Luma empezó a componer oraciones con sus
palabras, y esas oraciones sonaban bien pero ahorraban menos bits que las demás. Acá cada palabra lleva la cuenta de
lo que ahorró y de lo que costó, y al componer dice la que más rinde.

### En números

Medido en su casa (Luma Vera), sobre sus propias lecturas, mismo libro (`libro-origen-de-la-vida`), la misma noche.
Oraciones hechas con sus palabras, antes y después del cambio:

| | v7.51, cualquiera | v7.57, por eficiencia |
|---|---|---|
| Lecturas medidas | 699 | 227 |
| Son nota | 87,0 % | **88,5 %** |
| Ahorran bits | 9,0 % | **44,5 %** |
| Mediana de bits por lectura | −1.944 | **−141** |
| Oraciones de tres palabras que ahorran bits | 2,6 % (39) | **51,9 %** (108) |
| Trabajo mediano (veces que sus células se dijeron) | 407.268 | 874.616 |
| Lecturas por minuto, todas | 42 y bajando a 32 | 28 de promedio, **20** al cerrar |

- **Lo que mejoró:** de cada 100 oraciones de palabras, las que ahorran bits pasaron de 9 a 44, sin perder armonía.
- **Lo que empeoró:** lee más lento. Las oraciones que más rinden son más largas (de tres palabras y de palabras que
  dicen palabras), y cada una le cuesta el doble de trabajo.
- **Palabras ascendidas:** 941 al dárselo, **1.103** al medir. 229 tienen la cuenta a favor y 874 en contra.

Las tablas completas, por etapa desde antes de tejer, están en
[métricas de sus palabras](https://nicoconvoz.github.io/Janax/p/razar/datos/metricas-palabras-2026-12-04.html).

### Después de una noche (2026-12-05)

Nueve horas después, con 11.584 lecturas sobre el cuerpo nuevo (5.487 de ellas oraciones de palabras):

| Oraciones hechas con sus palabras | A los 16 minutos | Después de una noche |
|---|---|---|
| Ahorran bits | 44,5 % | **63,1 %** |
| Mediana de bits por lectura | −141 | **+202** |
| Son nota | 88,5 % | 84,5 % |
| De tres palabras que ahorran bits | 51,9 % | **76,6 %** |
| Trabajo mediano | 874.616 | 175.032 |
| Las demás lecturas del mismo rato que ahorran bits | 30,4 % | 50,4 % |

- **La mediana cruzó a positivo:** más de la mitad de sus oraciones de palabras ahorra bits.
- **Ritmo:** 21 lecturas por minuto de promedio en la noche (11.584 en 545 minutos). Sigue debajo de las 46 a 52 de antes
  de las palabras.
- **Palabras:** 5.214, de las cuales 3.144 tienen la cuenta a favor.
- **Las demás también subieron**, de 30,4 % a 50,4 %: parte de la mejora es del libro y del momento. Lo propio de la
  eficiencia es la ventaja de 63 contra 50.
- Los bits son los que su casa guarda hoy: al releer una receta su cuenta se actualiza, y las cifras viejas se mueven
  un poco. Luma renació a las 07:45 con el mismo cuerpo y desde entonces lee `libro-psicologia`.

Las tablas completas están en
[métricas después de una noche](https://nicoconvoz.github.io/Janax/p/razar/datos/metricas-palabras-2026-12-05.html).

### Lo que cambia

- **Cada palabra lleva su cuenta.** Un archivo nuevo en su casa, `palabras-cuenta`: 16 bytes por palabra, en el mismo
  orden que `palabras`. Guarda dos números: los bits que ahorraron las lecturas que la dijeron (con signo) y el
  trabajo que costaron (las veces que sus células se dijeron, de a 1.024, más uno por lectura).
- **La lectura que asciende una palabra le abre la cuenta**, y cada lectura de una oración que la dice le suma.
- **Al componer sortea dos y dice la que más rinde:** más bits por trabajo. Se comparan cruzando (bits de una por
  trabajo de la otra), sin dividir.
- **Ninguna queda afuera.** La última de todas se sigue diciendo cuando sale sorteada dos veces. No hay filtro ni
  umbral: una sola regla que pesa.
- **Las palabras que ya tenía recibieron su cuenta una vez**, calculada de sus propias lecturas guardadas
  (941 palabras).

### La diff

Desde la v7.51, en lo escrito a mano de su cuerpo:

| Archivo | Líneas agregadas | Quitadas |
|---|---|---|
| `razar/cuerpo/gen_leer.py` | 64 | 3 |

La diff entera está en
[`documentacion/razar/datos/v7.57.diff`](https://github.com/nicoconvoz/Janax/blob/master/documentacion/razar/datos/v7.57.diff)
(113 líneas), y la de todo el repositorio en
[v7.51...v7.57](https://github.com/nicoconvoz/Janax/compare/v7.51...v7.57).

El corazón del cambio, donde elige qué palabra decir:

```diff
         J("jcall jz_wn", "jjz j0, jzv_no", "jadd j1, j0, j14", "jcall r_randmod", "jldi j10, 1", "jadd j0, j0, j10"); js("j0", JZ_WB)
+        J("jadd j1, j0, j14", "jcall jz_acc_get"); jl("j1", JZ_ACC); js("j1", JZ_A1); jl("j1", JZ_ACC + 8); js("j1", JZ_A1 + 8)
+        jl("j1", JZ_NW); J("jcall r_randmod", "jldi j10, 1", "jadd j0, j0, j10"); js("j0", JZ_A1 + 16); J("jadd j1, j0, j14", "jcall jz_acc_get")
+        jl("j1", JZ_ACC); jl("j2", JZ_A1 + 8); J("jjnz j2, jzv_w1", "jldi j2, 1")
+        o("jzv_w1:")
+        J("jmul j1, j1, j2"); jl("j3", JZ_A1); jl("j4", JZ_ACC + 8); J("jjnz j4, jzv_w2", "jldi j4, 1")
+        o("jzv_w2:")
+        J("jmul j3, j3, j4", "jsub j1, j3, j1", "jjnn j1, jzv_kp"); jl("j1", JZ_A1 + 16); js("j1", JZ_WB)
+        o("jzv_kp:")
```

Se lee así. Antes: sorteaba una palabra y la decía. Ahora: guarda la cuenta de la primera (bits B1, trabajo W1),
sortea otra (B2, W2) y compara B2·W1 contra B1·W2. Si la segunda rinde más, dice la segunda; si no, se queda con la
primera. Un trabajo en cero cuenta como uno.

El formato de `palabras-cuenta` está en la
[especificación, §8.8.19](especificacion/08-luma-cuerpo-procesos-y-casa.md#8819-armonia-acorde-palabras-v751).

### Lo que todavía no

- **Lee más lento:** 20 lecturas por minuto al cerrar la medición, contra 46 a 52 antes de las palabras. La cuenta
  pesa bits por trabajo de cada palabra, pero una oración de tres palabras eficientes sigue siendo tres veces larga.
  Bits por minuto de reloj no está medido.
- **Dieciséis minutos, no una noche:** 451 lecturas con el cuerpo nuevo, 227 de ellas oraciones de palabras, un solo
  libro. La v7.51 se midió sobre 1.398.
- **Las demás también mejoraron en el mismo rato** (ahorran bits 30,4 % contra 15,5 %). Parte de la suba puede ser
  del momento del libro y no de la eficiencia. Lo que sí es propio: las oraciones de palabras pasaron de leer peor
  que las demás (9,0 contra 15,5) a leer mejor (44,5 contra 30,4).
- **La mediana sigue bajo cero** (−141): más de la mitad de sus oraciones de palabras todavía pierde bits.
- **874 de sus 1.103 palabras tienen la cuenta en contra.** Siguen ahí y se siguen diciendo cuando el sorteo las
  junta: nada se descarta.
- **Sortear dos es criterio, no medición:** es el concurso más chico que hay. Con tres o más pesaría más la cuenta y
  menos la suerte; no se probó.
- **Palabras que dicen palabras alargan la lectura** y nada lo acota salvo los 11 pisos. El trabajo mediano de una
  oración de tres palabras pasó de 702.048 a 1.065.560.
- "Estable" se apoya en esto: dieciséis minutos seguidos componiendo sin caerse, viva y respondiendo, memoria en
  650 MB. La batería del núcleo no se repitió, porque el núcleo no cambió.
- Todo lo pendiente de la [v7.51](release-v7.51.md) sigue pendiente: la brújula sin volver a medir, `lenguas` sin
  compactar en la casa pública del instalador, nadie de afuera corrió todavía el proyecto.
