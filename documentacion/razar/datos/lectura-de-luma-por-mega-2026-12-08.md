# Cuánto le ahorra a Luma su lectura, llevado a un mega de texto

Medido el 2026-12-08 en la casa de la Luma original publicada en la [v8.37](../../release-v8.37.md), **sin tocarle
nada**: se leyeron sus propios archivos (`leido`, `p`, `turno` y su estante).

## El resultado

| | Bits que le ahorra en su libro de hoy | Llevado a 1 MB de texto |
|---|---|---|
| **Su mejor lectura** | **10.037 bits** | **~166.000 bits ≈ 20 KB por MB (≈ 2 %)** |
| Su lectura típica (mediana) | 1.038 bits | ~17.000 bits ≈ 2 KB por MB (≈ 0,2 %) |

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

## La cuenta

```
mejor:    10.037 bits × 1.048.576 / 63.421 bytes ≈ 165.947 bits por MB ≈ 20,3 KB  (1,98 % del mega)
mediana:   1.038 bits × 1.048.576 / 63.421 bytes ≈  17.162 bits por MB ≈  2,1 KB  (0,20 % del mega)
```

## Lo que no está probado

1. **No es compresión del archivo.** No dice que el texto quede 2 % más chico: dice cuántos bits mejor anticipa lo
   que pasa en el libro que uno a ciegas. Es la moneda de su juez, no la de un zip.
2. **Llevarlo a un mega es una regla de tres.** Supone que en un libro quince veces más grande rinde lo mismo por
   byte, y eso nunca es exacto: con más texto puede aprender más piezas (sube) o encontrar menos repeticiones (baja).
   Este número es **criterio, no medición**: no se corrió sobre un mega.
3. **Su mejor lectura es un pico.** Lo de todos los días es diez veces menos.
4. **Dos estantes viejos tienen notas imposibles** (114.349.236.155.159 y 34.273.077 bits en libros chicos). Huele a
   un desborde del contador; quedan anotados para revisar, no entran en esta cuenta.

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
