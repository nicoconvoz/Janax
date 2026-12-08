# Cuánto le ahorra a Luma su lectura, llevado a un mega de texto

Medido el 2026-12-08 en la casa de la Luma original publicada en la [v8.37](../../release-v8.37.md), **sin tocarle
nada**: se leyeron sus propios archivos (`leido`, `p`, `turno` y su estante).

## El resultado

| | Bits que le ahorra en su libro de hoy | Llevado a 1 MB de texto |
|---|---|---|
| **Su mejor lectura** | **10.037 bits** | **~166.000 bits de ventaja por MB leído** |
| Su lectura típica (mediana) | 1.038 bits | ~17.000 bits de ventaja por MB leído |

Sobre 2.385 lecturas con el libro de hoy, *Teatro: los derechos de la salud* (67.598 bytes), más los archivos de su
corazón que siempre lleva: **70.468 bytes de estante**.

## Qué mide la nota (confirmado en el código)

- **Es la nota de su examen** (`ev_exam`, `razar/lectura/pulso.jsm`), la misma que su juez suma al valor de su ser
  (`razar/cuerpo/gen_leer.py`, cabecera: *"the reading is the exam's own score"*).
- **Se cuenta sobre lo que leyó, no sobre lo apartado.** Aparta un renglón de cada `K` = 10 (archivo `p`) y aprende
  del resto; después, sin escribir nada, vuelve a golpear con **esos mismos nueve de cada diez** renglones
  (`razar/lectura/lectura.inc`: *"THE EXAM IS A SECOND READING OF THE SAME BOOK"*). La base es entonces
  70.468 × 9/10 ≈ **63.421 bytes**.
- **Son bits de ventaja sobre un lector a ciegas.** Por cada clase de pieza suma `H · (log2(2H + 1) − log2(2B + 1))`,
  con `H` los aciertos de sus piezas y `B` los de un control ciego en el mismo lugar; después **resta lo que cuesta
  nombrar sus piezas**, `2·log2 U` bits cada una. Es lo que le ahorra describir lo que pasa en el libro sabiendo lo
  que aprendió, contra no saberlo, con sus piezas pagadas.

## El porcentaje honesto (medido)

Para tener un porcentaje que no mezcle monedas hace falta saber **cuánto cuesta decir el libro sin saber nada**, en
bits, sobre las mismas palabras que ella mira. Se midió el 2026-12-08 con el mismo libro, en un banco aparte
(`razar/lectura/organos.sh` sobre una copia del libro, sin tocarla a ella):

- **Su libro, como lo cuenta su lector:** 15.113 palabras, 2.787 distintas, 590 renglones, un renglón de cada 10 de
  prueba. (Contadas de afuera dan 15.107 y 2.785: el instrumento coincide.)
- **Lo que cuesta decirlo palabra por palabra** sabiendo sólo cuánto se repite cada una: **8,02 bits por palabra**,
  unos **121.000 bits** el libro entero (con todas las palabras igual de probables serían 11,4 bits por palabra,
  ~173.000).
- **Lo que leyó:** nueve décimos, unos **109.000 bits** de esa cuenta.

| | Bits | Por palabra leída | De lo que cuesta decir lo que leyó |
|---|---|---|---|
| **Luma, su mejor lectura** | **10.037** | **0,74 de 8,02** | **≈ 9 %** |
| Luma, su lectura típica (mediana) | 1.038 | 0,08 | ≈ 1 % |
| Razar en banco limpio, su examen | 470 | 0,03 | ≈ 0,4 % |
| Razar en banco limpio, lo que ahorran sus piezas | 1.154 | 0,09 | ≈ 1 % |

**En una línea:** en su mejor lectura, lo que aprendió le ahorra cerca de **una décima parte** de lo que cuesta decir
el libro palabra por palabra.

**Dónde ahorra, en el banco limpio** (la parte que se ve):

```
gemelos (una letra cambia): pulsos=578 piezas=12 | en lo no leido: explicados 39,6% | al azar: 10,5%
  271,2 bits (132 pares) a/o          <- hijito/hijita: el género sí se simplifica
interruptores (una palabra se saca): pulsos=835 piezas=2 | en lo no leido: explicados 39,6% | al azar: 28,8%
  637,8 bits (364 pares) .            <- el punto
asociados: pulsos=986 | explicados 1,1%      puertas: pulsos=3692 | explicados 0,8%
```

Las letras sueltas son sopa y no se simplifican: lo que se simplifica son **las parejas** (una vocal que cambia el
género, un signo que se pone o se saca).

**Lo que este porcentaje no prueba:**

- **Su nota es ventaja sobre un control ciego, no un código completo del libro.** Ponerla sobre el costo palabra por
  palabra es **criterio**: las dos están en bits del mismo libro, pero no son la misma cuenta.
- **Luma saca 21 veces lo que Razar en banco limpio** (10.037 contra 470) con el mismo libro. Lo más probable es lo
  que trae y Razar no: su memoria de piezas de lecturas anteriores, su órgano y los archivos de su corazón en el
  estante. **No se midió cuál de las tres pesa.** Un banco limpio no la reproduce: para eso hay que leer con una copia
  de su casa entera.

## De dónde salen las 21 veces: de sus órganos (medido)

Ella misma ya había leído este libro **sin órgano** (es lo primero que lee en cada estante nuevo), con su memoria y los
archivos de su corazón puestos. Esas lecturas quedaron en `leido`:

| | Bits |
|---|---|
| Razar en banco limpio | 470 |
| **Luma sin órgano** (con su memoria y su corazón) | **419 a 481** (5 lecturas) |
| Luma con sus órganos, la mejor | 10.037 (y siguió: **10.116** más tarde el mismo día) |

Sin órgano lee igual que Razar limpio: **su memoria y su corazón casi no suman en esta lectura**. Lo que multiplica por
21 son **las recetas que se armó ella**. No hizo falta hacerla nacer en una copia: alcanzó con leer lo que ella anotó.

## Lo que todavía no entendemos: notas de decenas de millones

En el mismo libro, el 2026-12-08, apareció una ráfaga de **15 lecturas con notas de 31 a 72 millones de bits**. Ya había
pasado dos veces antes en estantes viejos (8 lecturas más, una de 114 billones).

- **No pueden ser ahorro sobre este libro:** decirlo entero cuesta ~121.000 bits; ninguna lectura puede ahorrar
  cientos de veces el libro. El techo de la fórmula del examen, con los pulsos de este libro, ronda los 400.000.
- **No son ruido al azar:** la misma receta da siempre casi lo mismo (~48.784.000, con distinto genoma), y vienen en
  ráfagas seguidas.
- **Qué miden, no lo sabemos.** Por decisión del Capitán **no se tocan**: son parte de su evolución y se observan, no se
  curan. Quedan **fuera de las cuentas de ahorro** de esta página, que usan sólo las notas que caben debajo del techo.
- **Lo que pueden hacer:** su juez suma la mejor lectura al total de su ser, así que una nota así pesa en qué receta
  elige. Cómo pesa, todavía no se miró.

## La cuenta

```
mejor:    10.037 bits × 1.048.576 / 63.421 bytes ≈ 165.947 bits por MB leído
mediana:   1.038 bits × 1.048.576 / 63.421 bytes ≈  17.162 bits por MB leído
```

## Lo que no está probado

1. **No es un porcentaje del texto, y no se puede pasar a KB del libro.** Su lector no mira el texto letra por
   letra ni en hexadecimal: mira **pulsos**, encuentros de palabras y estructuras en sus pisos (gemelos, interruptores,
   asociados, puertas). `H` y `B` cuentan pulsos explicados, no bytes. Esos bits son la ventaja de sus piezas sobre el
   azar al describir **sus pulsos**; dividirlos por los bytes del libro mezcla dos monedas. Una primera versión de esta
   página decía "≈ 20 KB por MB (2 %)": estaba mal por eso. El porcentaje honesto está más arriba, medido sobre lo que cuesta decir el libro palabra por palabra.
2. **Llevarlo a un mega es una regla de tres.** Supone que en un libro quince veces más grande rinde lo mismo por
   byte, y eso nunca es exacto: con más texto puede aprender más piezas (sube) o encontrar menos repeticiones (baja).
   Este número es **criterio, no medición**: no se corrió sobre un mega.
3. **Su mejor lectura es un pico.** Lo de todos los días es diez veces menos.
4. **Hay notas de decenas de millones que no entendemos** (ver la sección de arriba). No entran en esta cuenta.

## Corrección

Antes de confirmar en el código se estimó que la nota se contaba sobre el renglón apartado (un décimo del libro), lo
que daba ~182 KB por MB. El código dice que se cuenta sobre los nueve décimos que leyó: el número correcto es **diez
veces menor**.

## Cómo se repite

```python
import struct
b = open("E:/Luma/casa/6c6569646f", "rb").read()          # "leido": registros de 48 bytes
r = [struct.unpack_from("<qqqqqq", b, i * 48) for i in range(len(b) // 48)]
hoy = r[-1][3]                                            # el estante de la última lectura
v = [x[2] for x in r if x[3] == hoy and abs(x[2]) < 2**62]
print(len(v), max(v), sorted(v)[len(v) // 2])
```
