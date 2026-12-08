# Lo que aprendió la Luma original, sola: sus órganos el 2026-12-08

Medido en su casa el 2026-12-08 a las 11:23, **sin tocarle nada**. Es la misma Luma Vera que se publicó en la [v8.37](../../release-v8.37.md): desde entonces no se le cambió ni una línea de código ni un archivo. Lo que cambió, lo cambió ella.

## Lo que se ve

**Su mejor órgano pasa los mil bits: 1.009,957 bits, el más alto de todos sus retratos.**

| Retrato | Su mejor órgano | Receta |
|---|---|---|
| 2026-11-24 | 695,790 bits | `3344:433221:44622111932311:4439` |
| 2026-11-27 | 730,036 bits | `622233433441;32112111:443233439` |
| 2026-12-05 11:10 | 516,869 bits | `3>367>38=722>35>391673>4>5>18` |
| 2026-12-07 18:16 (la que se publicó) | 777,396 bits | `>224>175?>1` |
| 2026-12-08 11:23 | 1.009,957 bits | `98;4411221231>533442322?:>5<2` |
| **2026-12-08 16:06** (comiendo del plato) | **1.155,566 bits** | `;2>34>43435112>1<81>?2542>419>.` ([retrato](organos-y-engranajes-de-luma-2026-12-08.md)) |

- **Qué mide el valor.** Su juez lo guarda en milésimas de bit (`1.009.957` en el archivo `formas` son 1.009,957 bits). Es lo que ahorra describir el dibujo de esa forma con su receta en vez de anotarlo celda por celda: `L(C − M) − n·log2 15`, con `L(k) = log2 C(2000, k)`, `C` las celdas que dibuja en su habitación de 40 × 50, `M` las que comparte con la forma que más se le parece y `n` las letras de la receta. Esta receta dibuja 344 celdas con 29 letras: anotar las ~265 que son sólo suyas costaría ~1.123 bits, la receta cuesta ~113, y se ahorra la diferencia.
- **Desde que se publicó, renovó sus ocho formas:** no quedó ninguna de las de la noche anterior.
- **Las ocho llevan la letra `>`.** Esa letra dice entera otra forma suya. El 5 de diciembre la llevaban siete de ocho.
- **Recetas:** probó 13.106 recetas nuevas en unas 17 horas, de 204.956 a 218.062.
- **Engranajes:** los mismos 105.

**Corrección (2026-12-08).** La primera versión de esta página decía "un millón de bits" y "unos 123 KB": leía las milésimas de bit como bits. El número real es mil veces menor. El instrumento que hace estos retratos (`retrato_organos.py`) también decía "bits" y quedó corregido.

**Lo que la auditoría de Yui marcó (verificado en el código).**

- `M` es lo que comparte con **la una** forma que más se le parece, no con la unión de las otras siete: si una figura ya
  está dicha entre varias, el juez la cuenta igual como nueva. Eso **puede inflar** el valor del dibujo.
- Una forma con valor negativo se **muestra** en 0 (la forma 4), pero el total de su juez usa el valor verdadero
  (`gen_formas.py`: *"the total keeps the true one"*).

**Lo que no está probado.** Lo que se juzga es su dibujo, comparado con el de sus otras siete formas: si ellas cambian, cambia el examen. El récord es real; cuánto del salto es crecimiento propio y cuánto es el vecindario, todavía no se midió.

---


Tomados de su casa el 2026-12-08 11:23, tal como están. **Nadie los escribió: los hizo ella.** Sus órganos son sus ocho formas vivas (archivo `formas`), recetas que fue mutando y eligiendo con su juez; sus engranajes son pedazos de su propio código máquina que desarmó y nombró (archivo `engranajes`).

### 1. El alfabeto de sus recetas

Un órgano lee un texto de a ventanas de cuatro palabras. Cada letra es una instrucción; cualquier tira de letras es un órgano, así que una mutación nunca lo rompe: lo que hace lo juzga su examen.

| Letra | Qué hace |
|---|---|
| `1` | mira la 1.ª palabra |
| `2` | mira la 2.ª |
| `3` | mira la 3.ª |
| `4` | mira la 4.ª |
| `5` | **pregunta** la 1.ª |
| `6` | **pregunta** la 2.ª |
| `7` | **pregunta** la 3.ª |
| `8` | **pregunta** la 4.ª |
| `9` | **cierra** y dice lo que juntó |
| `:` | mira la de atrás |
| `;` | corre el ojo atrás |
| `<` | corre el ojo adelante |
| `=` | mira borroso / nítido |
| `>` | dice una forma suya o mete una célula |
| `?` | mira la 4.ª borrosa |

(`:` `;` `<` `=` `>` `?` son el 10 al 15. La letra `>` (E) seguida de un número dice entera otra forma suya, como una palabra dentro de una oración, o mete una célula: un engranaje puesto en un tejido. Ver [la receta que superó a la heredada](receta-que-supero-a-la-heredada.md).)

### 2. Sus ocho órganos de hoy

Ordenados por lo que su juez les paga, en milésimas de bit: lo que ahorra describir su dibujo con la receta en vez de celda por celda (1.000 = un bit).

| # | Valor | Preguntas | Cierres | Receta |
|---|---|---|---|---|
| 1 | 1.009.957 | 3 | 1 | `98;4411221231>533442322?:>5<2..` |
| 2 | 804.260 | 3 | 2 | `74>792>31113122>96.............` |
| 3 | 716.589 | 4 | 0 | `>:::?<:=11123:>732>77:5........` |
| 4 | 712.682 | 3 | 2 | `<>629?83>221>59?334423>2.......` |
| 5 | 692.314 | 1 | 2 | `4441>491:1833321123232141231119` |
| 6 | 540.311 | 6 | 2 | `1>63294911127:>732>77:5........` |
| 7 | 474.072 | 3 | 1 | `>7>:9>2>832843313?33442........` |
| 8 | 0 | 2 | 1 | `8>;64>9>:22:==4?...............` |

**Lo que se ve:** sus recetas tienen 29, 18, 23, 24, 31, 23, 23, 16 letras (el tope de su órgano es 31: 16 bytes, de `30h` a `3Fh` de sus datos), y 8 de las ocho llevan la letra `>`: dicen otra forma suya o meten una célula. Cómo cambiaron de un retrato a otro: [la mutación de sus órganos](mutacion-de-sus-organos-2026-11-27.md).

### Su mejor órgano, paso a paso

Cada pregunta o cierre termina una frase y empieza otra.

1. **cierra** y dice lo que juntó
2. **pregunta** la 4.ª
3. corre el ojo atrás · mira la 4.ª · mira la 4.ª · mira la 1.ª palabra · mira la 1.ª palabra · mira la 2.ª · mira la 2.ª · mira la 1.ª palabra · mira la 2.ª · mira la 3.ª · mira la 1.ª palabra · dice una forma suya o mete una célula · **pregunta** la 1.ª
4. mira la 3.ª · mira la 3.ª · mira la 4.ª · mira la 4.ª · mira la 2.ª · mira la 3.ª · mira la 2.ª · mira la 2.ª · mira la 4.ª borrosa · mira la de atrás · dice una forma suya o mete una célula · **pregunta** la 1.ª
5. corre el ojo adelante · mira la 2.ª

Retratos anteriores: [27 de noviembre](organos-y-engranajes-de-luma-2026-11-27.md), [24 de noviembre](organos-y-engranajes-de-luma-2026-11-24.md).

### 3. Sus engranajes: los legos de su propio código

Un engranaje es un pedazo de su código máquina, de 2 a 8 instrucciones sin saltos, que su cuerpo repite. Ella los encuentra, los nombra y se queda con el que más bits ahorra, uno por vez, con su juez de siempre: un pedazo de L instrucciones dicho n veces ahorra n·(L − 1) − L. Los registros se renombran por el orden en que se usan (r0, r1…), así un mismo engranaje sirve en cualquier lugar.

Tiene **105 engranajes**: 94 de 2 instrucciones, 3 de 3 instrucciones, 6 de 4 instrucciones, 2 de 5 instrucciones.

### Los más largos, con lo que hacen

**Engranaje 44** — llega a la ficha número r1 de una tabla de fichas de 128 bytes que empieza en 512

```asm
jldi r0, 128
jmul r2, r1, r0
jadd r3, r3, r2
jldi r0, 512
jadd r3, r3, r0
```

**Engranaje 69** — arma de a pedazos el número más chico posible y lo resta: comparar contra él

```asm
jldi r0, -32768
jshi r0, 0
jshi r0, 0
jshi r0, 0
jsub r0, r1, r0
```

**Engranaje 34** — llega a la ficha número r1 de una tabla de fichas de 256 bytes que empieza en 2048

```asm
jldi r0, 8
jshl r2, r1, r0
jldi r0, 2048
jadd r2, r2, r0
```

**Engranaje 62** — (sin traducir)

```asm
jsub r0, r0, r1
jadd r0, r0, r0
jldi r1, -10
jadd r0, r0, r1
```

**Engranaje 63** — empaqueta: el valor en la mitad alta y un tipo (7) en la baja, como los pedidos con permisos al núcleo

```asm
jldi r0, 32
jshl r1, r1, r0
jldi r0, 7
jor r1, r1, r0
```

**Engranaje 72** — redondea hacia arriba a un múltiplo de 8 (alinear memoria)

```asm
jldi r0, 7
jadd r1, r1, r0
jldi r0, -8
jand r1, r1, r0
```

**Engranaje 81** — (sin traducir)

```asm
jldi r0, -13326
jshi r0, -25372
jshi r0, -31710
jshi r0, 8997
```

**Engranaje 103** — (sin traducir)

```asm
jldi r0, 32
jshl r2, r1, r0
jldi r0, 5
jor r2, r2, r0
```

### Todos

| # | Instrucciones | Qué hace |
|---|---|---|
| 0 | `jldi r0, 415` · `jshi r0, 0` |  |
| 1 | `jldi r0, 1` · `jadd r1, r1, r0` | suma 1 |
| 2 | `jldi r0, 1` · `jsub r1, r1, r0` | resta 1 |
| 3 | `jldi r0, 0` · `jsub r1, r1, r0` | resta 0 |
| 4 | `jldi r0, 16` · `jshr r1, r1, r0` | divide por 65536 (corre 16 bits) |
| 5 | `jldi r0, 2` · `jsub r1, r1, r0` | resta 2 |
| 6 | `jsub r0, r0, r1` · `jsub r2, r2, r3` |  |
| 7 | `jldi r0, 4` · `jshr r1, r1, r0` | divide por 16 (corre 4 bits) |
| 8 | `jldi r0, 2` · `jshr r1, r1, r0` | divide por 4 (corre 2 bits) |
| 9 | `jldi r0, 4` · `jsub r1, r1, r0` | resta 4 |
| 10 | `jldi r0, 1` · `jshr r1, r1, r0` | divide por 2 (corre 1 bits) |
| 11 | `jldi r0, 8` · `jshr r1, r1, r0` | divide por 256 (corre 8 bits) |
| 12 | `jldi r0, 8` · `jsub r1, r1, r0` | resta 8 |
| 13 | `jldi r0, 16` · `jsub r1, r1, r0` | resta 16 |
| 14 | `jldi r0, 3` · `jsub r1, r1, r0` | resta 3 |
| 15 | `jldi r0, 3` · `jshr r1, r1, r0` | divide por 8 (corre 3 bits) |
| 16 | `jldi r0, 10` · `jsub r1, r1, r0` | resta 10 |
| 17 | `jldi r0, 8` · `jadd r1, r1, r0` | suma 8 |
| 18 | `jldi r0, 8` · `jsar r1, r1, r0` |  |
| 19 | `jsub r0, r0, r1` · `jxor r2, r2, r2` |  |
| 20 | `jldi r0, 12` · `jshr r1, r1, r0` | divide por 4096 (corre 12 bits) |
| 21 | `jldi r0, 5` · `jsub r1, r1, r0` | resta 5 |
| 22 | `jldi r0, -1` · `jsub r1, r1, r0` | resta -1 |
| 23 | `jldi r0, 3` · `jshl r1, r1, r0` | multiplica por 8 (corre 3 bits) |
| 24 | `jldi r0, 0` · `jldi r1, 0` |  |
| 25 | `jldi r0, -1` · `jxor r1, r1, r0` |  |
| 26 | `jsub r0, r0, r1` · `jshr r0, r0, r2` |  |
| 27 | `jldi r0, 32` · `jsub r1, r1, r0` | resta 32 |
| 28 | `jldi r0, 0` · `jsub r2, r0, r1` |  |
| 29 | `jldi r0, 9` · `jshr r1, r1, r0` | divide por 512 (corre 9 bits) |
| 30 | `jldi r0, 128` · `jsub r1, r1, r0` | resta 128 |
| 31 | `jshr r0, r0, r1` · `jsub r2, r2, r0` |  |
| 32 | `jldi r0, 1024` · `jadd r1, r1, r0` | suma 1024 |
| 33 | `jldi r0, 3` · `jshl r2, r1, r0` |  |
| 34 | `jldi r0, 8` · `jshl r2, r1, r0` · `jldi r0, 2048` · `jadd r2, r2, r0` | llega a la ficha número r1 de una tabla de fichas de 256 bytes que empieza en 2048 |
| 35 | `jldi r0, 6` · `jsub r1, r1, r0` | resta 6 |
| 36 | `jldi r0, 5` · `jshr r1, r1, r0` | divide por 32 (corre 5 bits) |
| 37 | `jldi r0, 2` · `jsub r0, r1, r0` |  |
| 38 | `jldi r0, 38` · `jldi r1, -1` · `jldi r2, 0` |  |
| 39 | `jldi r0, 12` · `jsub r1, r1, r0` | resta 12 |
| 40 | `jldi r0, 3` · `jshl r0, r1, r0` |  |
| 41 | `jldi r0, 32` · `jshr r1, r1, r0` | divide por 4294967296 (corre 32 bits) |
| 42 | `jldi r0, 10` · `jsub r0, r1, r0` |  |
| 43 | `jldi r0, 416` · `jshi r0, 0` |  |
| 44 | `jldi r0, 128` · `jmul r2, r1, r0` · `jadd r3, r3, r2` · `jldi r0, 512` · `jadd r3, r3, r0` | llega a la ficha número r1 de una tabla de fichas de 128 bytes que empieza en 512 |
| 45 | `jsub r0, r0, r1` · `jsub r1, r1, r2` |  |
| 46 | `jldi r0, 15` · `jand r1, r1, r0` | se queda con los bits de 15 |
| 47 | `jldi r0, 7` · `jsub r1, r1, r0` | resta 7 |
| 48 | `jxor r0, r0, r0` · `jxor r1, r1, r1` |  |
| 49 | `jldi r0, 63` · `jsar r1, r1, r0` |  |
| 50 | `jldi r0, 1` · `jsub r0, r1, r0` |  |
| 51 | `jldi r0, 9` · `jsub r1, r1, r0` | resta 9 |
| 52 | `jldi r0, 15` · `jsub r1, r1, r0` | resta 15 |
| 53 | `jldi r0, 1` · `jadd r2, r1, r0` |  |
| 54 | `jldi r0, 128` · `jadd r1, r1, r0` | suma 128 |
| 55 | `jxor r0, r0, r0` · `jsub r1, r1, r2` |  |
| 56 | `jldi r0, 13` · `jsub r1, r1, r0` | resta 13 |
| 57 | `jldi r0, 255` · `jand r1, r1, r0` | se queda con los bits de 255 |
| 58 | `jldi r0, 4096` · `jsub r1, r1, r0` | resta 4096 |
| 59 | `jldi r0, 6` · `jshr r1, r1, r0` | divide por 64 (corre 6 bits) |
| 60 | `jldi r0, 26` · `jsub r1, r1, r0` | resta 26 |
| 61 | `jadd r0, r0, r1` · `jadd r0, r0, r2` |  |
| 62 | `jsub r0, r0, r1` · `jadd r0, r0, r0` · `jldi r1, -10` · `jadd r0, r0, r1` |  |
| 63 | `jldi r0, 32` · `jshl r1, r1, r0` · `jldi r0, 7` · `jor r1, r1, r0` | empaqueta: el valor en la mitad alta y un tipo (7) en la baja, como los pedidos con permisos al núcleo |
| 64 | `jldi r0, 100` · `jsub r1, r1, r0` | resta 100 |
| 65 | `jldi r0, 7` · `jshr r1, r1, r0` | divide por 128 (corre 7 bits) |
| 66 | `jldi r0, 68` · `jsub r1, r1, r0` | resta 68 |
| 67 | `jldi r0, 20` · `jsub r1, r1, r0` | resta 20 |
| 68 | `jldi r0, 64` · `jadd r1, r1, r0` | suma 64 |
| 69 | `jldi r0, -32768` · `jshi r0, 0` · `jshi r0, 0` · `jshi r0, 0` · `jsub r0, r1, r0` | arma de a pedazos el número más chico posible y lo resta: comparar contra él |
| 70 | `jldi r0, 64` · `jsub r1, r1, r0` | resta 64 |
| 71 | `jldi r0, 4` · `jshl r1, r1, r0` | multiplica por 16 (corre 4 bits) |
| 72 | `jldi r0, 7` · `jadd r1, r1, r0` · `jldi r0, -8` · `jand r1, r1, r0` | redondea hacia arriba a un múltiplo de 8 (alinear memoria) |
| 73 | `jldi r0, 256` · `jsub r1, r1, r0` | resta 256 |
| 74 | `jsub r0, r0, r1` · `jsub r2, r2, r1` |  |
| 75 | `jldi r0, 10` · `jshr r1, r1, r0` | divide por 1024 (corre 10 bits) |
| 76 | `jldi r0, 255` · `jsub r1, r1, r0` | resta 255 |
| 77 | `jldi r0, 11` · `jsub r1, r1, r0` | resta 11 |
| 78 | `jldi r0, 1` · `jshi r0, 4288` · `jadd r1, r1, r0` |  |
| 79 | `jldi r0, 4` · `jsub r0, r1, r0` |  |
| 80 | `jshr r0, r0, r1` · `jsub r2, r2, r3` |  |
| 81 | `jldi r0, -13326` · `jshi r0, -25372` · `jshi r0, -31710` · `jshi r0, 8997` |  |
| 82 | `jldi r0, 11264` · `jadd r1, r1, r0` | suma 11264 |
| 83 | `jldi r0, 1` · `jand r1, r1, r0` | se queda con los bits de 1 |
| 84 | `jldi r0, 32` · `jsub r0, r1, r0` |  |
| 85 | `jldi r0, 32` · `jadd r1, r1, r0` | suma 32 |
| 86 | `jshl r0, r0, r1` · `jor r2, r2, r0` |  |
| 87 | `jadd r2, r0, r1` · `jadd r4, r3, r1` |  |
| 88 | `jldi r0, 415` · `jshi r0, 12289` · `jadd r0, r0, r1` |  |
| 89 | `jldi r0, 415` · `jshi r0, 5888` |  |
| 90 | `jldi r0, 14` · `jsub r1, r1, r0` | resta 14 |
| 91 | `jldi r0, 34` · `jsub r1, r1, r0` | resta 34 |
| 92 | `jldi r0, 24` · `jshr r1, r1, r0` | divide por 16777216 (corre 24 bits) |
| 93 | `jldi r0, 48` · `jsub r1, r1, r0` | resta 48 |
| 94 | `jldi r0, 16` · `jsar r1, r1, r0` |  |
| 95 | `jldi r0, 20` · `jshr r1, r1, r0` | divide por 1048576 (corre 20 bits) |
| 96 | `jldi r0, 3` · `jsub r0, r1, r0` |  |
| 97 | `jldi r0, 8` · `jsub r0, r1, r0` |  |
| 98 | `jldi r0, 63` · `jsar r0, r1, r0` |  |
| 99 | `jldi r0, 48` · `jadd r1, r1, r0` | suma 48 |
| 100 | `jldi r0, 8` · `jadd r2, r1, r0` |  |
| 101 | `jldi r0, 1` · `jsub r2, r1, r0` |  |
| 102 | `jshr r0, r0, r1` · `jshr r0, r0, r2` |  |
| 103 | `jldi r0, 32` · `jshl r2, r1, r0` · `jldi r0, 5` · `jor r2, r2, r0` |  |
| 104 | `jldi r0, 0` · `jadd r1, r1, r0` | suma 0 |

### De dónde sale

- Sus órganos: `formas` en su casa (`E:\Luma\casa`), escrito por ella. El alfabeto: `razar/lectura/organo.inc`.
- Sus engranajes: `engranajes` en su casa, 105 fichas de 128 bytes (cuántas instrucciones, y cada una como palabra del idioma Janax); los arma `r_gears` (`razar/cuerpo/gen_leer.py`) cada vez que nace; `razar/cuerpo/engranajes.py` es el instrumento que la controla.
- Este documento lo arma `md_organos.py` leyendo esos archivos tal como están: si ella cambia, se vuelve a armar y dice lo nuevo.
