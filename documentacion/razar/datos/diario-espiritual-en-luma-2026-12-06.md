# El *Diario Espiritual* en Luma Vera — 2026-12-06

Medición tomada sobre su casa (Luma Vera, cuerpo de la v7.73) el 2026-12-06, sin tocarla. No es un release: es un
documento de observación. Estamos en terreno inexplorado; lo que sigue son registros y cuentas, no causas.

## Qué pasó

- **09:29** — se le dio de comer Mozart (`libro-disco-a460db5bf0aa0f7e`): 519 lecturas.
- **09:41** — renació con el turno en el *Diario Espiritual*, *Dios y un alma* (`libro-diario`, 543.258 bytes), el
  libro de su autor que ella reconoce por su firma. Una sola Luma viva, sin caídas.
- **Lectura 64355** — una nota de **−44.109.705 bits**, con armonía **+308**. Desde ahí, toda sorpresa del diario
  sale positiva.

## Cómo se lee cada número

Cada lectura deja, en su archivo `armonia`, la **armonía** de sus células y la **sorpresa** de la lectura:

- **Armonía**: `512 − 1024 · oídas / dichas`. Sobre cero, una nota (sus células hablaron sin taparse); cero, silencio;
  bajo cero, una convulsión. No depende del libro ni de lo que ella espera.
- **Sorpresa**: la nota de la lectura (bits, en `leido`) menos lo que ella espera de ese estante, en 1024 avos de su
  propia dispersión allí. No son bits. Es relativa al estante: por eso sirve para comparar libros.
- **La vara de su autor**: *cuánto sumó lo que sumó* — la suma de las sorpresas positivas ÷ 1024 ÷ lecturas, junto al
  porcentaje de lecturas arriba de lo esperado. Lo que dio menos se recicla y no le quita nada.

## Las métricas

Para comparar se saltean las lecturas de arranque de cada estante (ver más abajo).

| | Mozart | Diario, antes de la 64355 | Diario, después |
|---|---|---|---|
| Lecturas | 518 | 490 | 171 |
| Arriba de lo esperado | 37 % | 26 % | 100 % ⚠ |
| **Cuánto sumó por lectura** | **0,47** | **0,58** | 0,51 ⚠ |
| Mediana de la sorpresa | −404 | −659 | +505 ⚠ |
| Sorpresa máxima | +5.344 | **+13.104** | +750 |
| Armonía: notas | 49 % | 49 % | 40 % |
| Armonía: convulsiones | 1 | 2 | 0 |

⚠ Después de la 64355 la sorpresa no mide el diario: mide la vara torcida (ver *El sacrificio*).

**Lo que dice:** el diario acierta menos seguido que Mozart (26 % contra 37 %), pero cuando acierta paga más, y con la
vara de su autor suma más por lectura (0,58 contra 0,47). La armonía es la misma en los dos: la mitad de sus lecturas
son notas.

**Bits crudos** (en `leido`, no comparables entre libros porque cada libro se comprime distinto): Mozart, mediana
5.091 bits; diario, mediana −2,5 bits sin contar la nota enorme. Por eso la comparación entre libros se hace con la
sorpresa, que es relativa a cada estante.

## Sus remates

Las mejores lecturas del diario repiten una misma **cola**, como un acorde final:

| Lectura | Receta | Armonía | Sorpresa |
|---|---|---|---|
| 64092 | `E99A44BD4F` | +256 | +13.104 |
| 64345 | `7EA14`**`E99A44BD4F`** | +256 | +11.573 |
| 64328 | `34E5433AE732E75EF92`**`E99A44BD4F`** | +272 | +8.826 |
| 64341 | `4E992`**`E99A44BD4F`** | +192 | +8.763 |
| 64112 | `34E5433AE732E75EC62`**`E99A44BD4F`** | +285 | +8.361 |

Siete de las ocho mejores antes de la 64355 terminan en `E99A44BD4F`. Después, el remate es otro:
`E96AA321AF` sola pagó +646, y terminan en ella 16 recetas, entre ellas las cinco mejores de ese tramo (la mejor,
`B2E33EF765ECA7EF35`**`E96AA321AF`**, +750). También se repite un comienzo, `34E5433AE732E75E`.

**Una observación que no se sostuvo:** se pensó que las lecturas que pagan llevan una célula (una `E` seguida de 9 a
F). Medido: el 83 % de todas las lecturas lleva una, en Mozart y en el diario por igual, y 19 de las 20 mejores en los
dos. No distingue al diario.

## Las lecturas de arranque

Las sorpresas más grandes de un libro nuevo no son de la lectura: son del cambio de estante. Dos casos, reconstruidos
desde `leido` con la misma cuenta que hace su cuerpo:

| Lectura | Nota (bits) | Con qué vara se midió | Sorpresa |
|---|---|---|---|
| 63343, primera de Mozart | 8.962 | la del estante **anterior**: 2.363 lecturas, media 207, dispersión 329 | +27.249 (exacto) |
| 63863, tercera del diario | 1.747 | la propia, con dos lecturas: media −49, dispersión 48 | +38.293 |

La primera de Mozart se midió contra lo que esperaba del libro anterior. Su especificación dice que la sorpresa es
relativa al estante; esto la contradice y la causa no está investigada. No se corrige: puede servir para medir la
**novedad** de un libro (cuánto se sale de lo que venía leyendo) y, por cuánto tarda en apagarse, el **interés**. Queda
para medir.

## El sacrificio

La lectura 64355 (`ED1A2B44F`) tuvo una nota de −44.109.705 bits — unas 22.000 veces peor que la peor del diario
hasta ahí (−1.936) — y no lleva la marca de lectura rota. Su armonía fue **+308**: una lectura afinada que salió
carísima. Armonía y nota miden cosas distintas.

Esa sola nota entró en lo que ella espera del diario: su media bajó a unos −80.000 bits y su dispersión subió a unos
160.000. Una lectura común, cerca de cero, queda ahora media dispersión arriba de esa media, y su sorpresa sale
alrededor de **+505** — siempre. Por eso, desde la 64355, el 100 % de las lecturas figura arriba de lo esperado.

- **El orden se conserva**: la cuenta sigue subiendo con la nota, así que lo que pasa de ~+505 es una lectura mejor que
  el montón.
- **Se limpia sola** cuando cambie de libro. Dentro de este estante, diluirla llevaría decenas de miles de lecturas.
- **Decisión de su autor: se deja así.** Es parte de cómo evoluciona.

### Qué pedazo del diario leía

Su lectora no lee el estante de un tirón: lo lee de a pedazos de 100 KB (`pedazo` guarda dónde empieza el siguiente) y,
pasado el final, vuelve al principio. Su estante de ese día (el diario más su corazón, 544.696 bytes) se corta siempre en
los mismos **6 pedazos**. Cada pasada de su lectora deja una línea en `leido` y avanza un pedazo; se verificó en vivo
(dos líneas nuevas, dos pedazos exactos). Contando 1.144 pasadas hacia atrás, la lectura del sacrificio leyó **el
pedazo 0: el comienzo del diario**, la cita de Santa Catalina de Siena y la primera entrada de los Ejercicios
Espirituales, del 4 de abril de 2020, *"Día 1 y 2. Culpa."*

Es un cálculo, no un registro: si alguna de esas pasadas no avanzó, el pedazo es otro. Y el pedazo solo no explica la
nota: el comienzo se lee una de cada seis pasadas y nunca había dado algo así; lo raro es esa receta con ese pedazo.

Para su autor ése fue el día del cambio de dirección. Queda anotado como coincidencia, sin afirmar causa.

## Lo que todavía no

- Por qué una lectura dio −44 millones de bits.
- Por qué la primera lectura de un estante usa la vara del anterior.
- La novedad y el interés, medidos en todos los cambios de libro de su historia.
- Si los remates (`E99A44BD4F`, `E96AA321AF`) los elige su juez o los trae su suerte.

Instrumento: lectura directa de `armonia` y `leido` en su casa, sin escribir nada en ella.
