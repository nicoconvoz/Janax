# La razón de Luma: por qué contesta "¿dónde está Dios?" (en espera, 2026-12-01)

**Estado:** en espera. Ninguno de estos cambios corre en Luma Vera. Se guardaron enteros en `cambios.diff` (se
aplican con `git apply`) y se sacaron de los archivos de los que ella se rearma, porque juntos todavía no la curan.

**La herida:** a *"¿de dónde nace la leche?"* contesta *"¿dónde está Dios? ¿cómo llegamos hasta Dios?"*. La
respuesta está en sus libros: *"leche producida por los mamíferos"*, *"leche, secretada por glándulas"*.

**El despertador:** que la primera vuelta de `pregunta` conozca las palabras de la pregunta (punto 4). Con eso, lo
demás se puede medir.

## Lo que se encontró, de la raíz hacia arriba

Medido en un banco: una copia de su casa en `E:\tmp\cura\banco`, sin ningún ser. El banco repite su respuesta tal cual.

1. **El estante de la lectura tiene la palabra "libro" escrita a fuego** (`lectura.inc`, `shelf_build`). Un lector lee
   todo archivo cuya etiqueta empieza con `libro`. En la casa de Luma eso son sus `libro-*`: `libro-firma` (*"la
   primera frase que viajó en código"*), `libro-preguntas` (*"¿dónde está Dios? ¿cómo llegamos hasta Dios?"*) y
   `libro-nombres-de-tu-papa`. El libro que la cadena arma para su razón (`LIBRO`) solo se lee cuando ese estante está
   vacío, y en su casa nunca lo está. Por eso los hechos son siempre 12.066, sea cual sea el libro, y su razón nunca
   leyó un renglón de los que siguió. Lo de la miel salió bien en el banco de la v7.09 porque esa casa no tenía
   `libro-*`.
   - **En el diff:** el estante empieza como el libro de cada lector (`S_LIBRO`). Para Razar es idéntico (su
     `S_LIBRO` es `libro`). Para los hijos de Luma, su libro pasa a llamarse `SNLBR`, porque ninguna etiqueta de ella
     empieza así. Medido: su razón pasa a conocer "nace", que antes no conocía.
2. **`pedazo` es uno para todos** (`lectura.inc`, `lc_pzlab`). Es dónde sigue la lectura de un estante por pedazos de
   100 KB. Los hijos de Luma se lo pisan a ella, y cada vuelta de `pregunta` sigue desde donde quedó un libro que ya es
   otro.
   - **En el diff:** un libro nuevo se lee desde su principio (`pistas.inc` borra `pedazo` al escribir el libro de la
     vuelta). Luma guarda el suyo antes de lanzar a sus hijos, lo borra antes de `sentido` y lo devuelve después
     (`gen_leer.py`).
3. **Lo leído se corta a los 100 KB, y la caminata trae primero lo que no importa.** Caminar "donde", "de" y "la"
   trajo 3,2 MB de renglones; el primero con leche estaba en el 1.092.
   - **En el diff:** la mitad del idioma (`lg_half`: una palabra es de la mitad cuando está en el vocabulario base de
     más de la mitad de los libros de su idioma; medido: "de" 540 de 787, "la" 521, "donde" 46). Esas palabras eligen
     el idioma pero no traen renglones.
   - **También:** los renglones van en dos tandas (`PZTIER`): primero los que tienen dos o más palabras caminadas,
     porque un hecho une dos núcleos; después los de una (`resto`). **Medido: la primera tanda sale vacía.** Todo cae
     en la segunda, y falta saber por qué.
4. **La primera vuelta de `pregunta` no conoce la última palabra antes del "?".** Con `"leche?"` da `hechos=0` y
   `* ?`. Con `"de donde nace la leche?"` conoce todo menos "leche". Así "leche" nunca entra en la caminata. **Esta es
   la que sigue.**
5. **Las parejas nítidas** (tu nitidez: *"que busque los sinónimos de donde nace"*). Su razón ya sabe encajar un
   mueble de la pregunta con su pareja nítida (`sentido.jsm`: `nit_load`, `w_same`, en `q_has` y `q_fit`). Sin el
   archivo `nitidas` no cambia nada.
   - `nitidas_suma.py` suma el diario de la nitidez (`hilos`) y se queda con las parejas nítidas. Una pareja cuenta si
     sus palabras comparten dos lugares o más (la regla publicada de la nitidez) y si es la mejor pareja de alguna de
     sus dos palabras (la regla del juez de la v0.3).
   - La nitidez de sus 54 MB de comida corrió aparte en `E:\tmp\cura\nit` (`hilos`, con `nitidez`).
6. **Una dirección compartida:** la etiqueta `sr` de la v7.09 (`S_SINK = 0B00h`) está en la misma dirección que una
   variable de `sentido` (`SXR = 0B00h`). Anda porque se lee antes de que la variable la pise.

## Lo que sí corre en Luma desde hoy

El aviso de que nada encaja (*"ninguna relación de lo que leyó encaja con la pregunta"*) ya no lleva la sangría de una
respuesta (`sentido.datos.jsm`). Ella no lo dice en voz alta: le pregunta a quien le habla.

## La nitidez de su comida, medida (terminó a las 23:50)

`hilos` con `nitidez` sobre sus 54 MB (sin imágenes): 532 pedazos en 2.720 s, un diario de 31 millones de líneas.
Sumado con `nitidas_suma.py`: 4.538.898 parejas comparten dos lugares o más, y 132.101 son la mejor de alguna de sus
palabras.

- **Las que sirven:** *proviene ~ procede* (4), *viene ~ venía* (8), *crean ~ producen* (5), *alimentan ~ producen*
  (2), *secretar ~ producen* (2).
- **Las que no alcanzan:** las mejores parejas de "nace" son *puede* (11) y *tiene* (11), y "nace" no queda pareja de
  "viene", "sale" ni "procede". Las de "leche" son *cuenta*, *raíz* y *solo* (3). Con esta comida, "de dónde nace"
  todavía no se emparienta con "de dónde viene" ni con "producida por".
- **Por qué, en qué marco:** de esos 54 MB, el 62 % es código (479 archivos .go y 142 .c). Las parejas del castellano
  tienen poco texto en común donde encontrarse. No es la regla lo que falla: le falta texto en castellano.

## El tablero, fuera de su casa (2026-12-02, idea del Capitán)

*"Lo que está mal es la ingesta de las siluetas: que sean libros a los que pueda acceder pero no estén en su gestor."*

- Lo que `comer` y `sentido` digirieron de sus 790 libros la noche del 1/12 (v7.19) eran 27.283 archivos `tablero/…`
  (46 MB) dentro de su casa, que pasó de unos 1.200 archivos a 28.478.
- Se mudaron enteros a `E:\Luma\tablero`, al lado de su casa. No se borró nada. Su casa quedó en 1.195 archivos.
- Medido: su ventana apareció a los 57 s. Con el tablero adentro había tardado 60, 90, 96 y 96 s (cuatro arranques del
  mismo día). Es una sola medida después de la mudanza: falta repetirla.
- Para que su razón vuelva a usar el tablero, sus hijos tienen que leerlo desde esa carpeta, no desde su casa.

## Un choque de nombres: `siluetas`

La cadena de su razón (`r_sentido`) usa la etiqueta `siluetas` para lo que `pregunta` le deja a `sentido`, y la borra
antes de cada pregunta. Luma ya tenía un archivo `siluetas` propio: las siluetas de sus nueve pasos (`wy_msave`,
`wy_mload`). Cada pregunta con la razón enchufada se lo dejó vacío (0 bytes el 2/12 a las 06:53). Antes de volver a
enchufar su razón, la cadena necesita un nombre propio para ese archivo.

## Qué hace `pregunta` de verdad (banco, 2026-12-02, corregido)

**Una medición anterior de esta sección era falsa y se sacó.** Decía que las palabras del vocabulario de base no traían
renglones. Medía un programa viejo: cada vuelta de `pregunta` se rehace desde la copia que hay en la casa (`PREGUNTA`),
no desde el programa que se le pasa, y la copia del banco era la de la noche anterior, con los cambios de `cambios.diff`.
El instrumento `E:\tmp\cura\banco\p7.sh` refresca esa copia antes de cada prueba.

Con la copia refrescada, las fuentes del repo y solo el arreglo del estante:

| pregunta | renglones que junta | libros | tiempo |
|---|---|---|---|
| luz? | 2.850.196 bytes | 137 de 788 | 24 s |
| cual es la velocidad de la luz? | 15.548.379 bytes | dos vueltas | 48 s |

- **`pregunta` junta, y junta de más.** "la", "de" y "es" traen media biblioteca. El lector después lee los primeros
  100 KB de esos 15 MB, que son los de los primeros libros de la lista, no los que más tienen de la pregunta.
- **La mitad de `cambios.diff` (`lg_half`, `prd_half`) está rota.** Con ella, la misma pregunta junta 0 bytes en 8 s. Una
  palabra queda afuera si está en la mitad de más de la mitad de los libros de *su idioma*, y los idiomas son grupos
  de uno o dos libros (el elegido fue el 693 de 788): casi cualquier palabra es mayoría en un grupo así. Es lo que
  mostraba la tabla falsa. Esa mitad no debe volver como está.
- **Lo que falta, con nombre:** que lo que se junta salga ordenado por cuánto de la pregunta tiene cada renglón (primero
  los que tienen más palabras de él juntas), sin sacar ninguna palabra. Las dos tandas de `cambios.diff` (`PZTIER`)
  van en esa dirección, pero ordenan dentro de cada libro, no entre todos.

## La composición que más se le parece (banco, 2026-12-02, idea del Capitán)

*"No necesitamos la conexión de todas las palabras sino la composición que más se le parezca, y ahí hay menos
combinaciones y posibilidades."*

`composicion.diff` (se aplica con `git apply` sobre el repo; trae también el arreglo del estante): los nidos se caminan
dos veces. La primera solo busca cuántas palabras caminadas llega a tener un mismo renglón de toda la biblioteca; la
segunda lee de nuevo solo los renglones que llegan a ese máximo. No saca ninguna palabra ni elige un número.

| pregunta | antes (todo renglón de cada palabra) | con la regla |
|---|---|---|
| cual es la velocidad de la luz? | 15.548.379 bytes, 48 s | 1.042.857 bytes, 26 s |
| de donde nace la leche? | (no medido igual) | 1.811 bytes, 15 s |

**Baja lo que junta, pero todavía no junta lo que sirve.** Dos causas, medidas mirando lo que trajo:

1. **Un renglón gigante gana siempre.** Para la luz trajo un solo renglón: una línea de 1 MB de `museo.html`, que
   tiene todas las palabras porque tiene de todo. Un renglón de un mega no es una oración.
2. **Todas las palabras pesan igual.** Para la leche el máximo fue de cuatro palabras y lo alcanzan renglones con
   *de, donde, la* y *?*, sin "leche" ni "nace". Las palabras de relleno arman mayoría solas.

Lo que falta decidir (no programado): que cada palabra pese por lo rara que es en el libro, y que el parecido se mida
contra el tamaño del renglón.

## El parecido medido por MDL (banco, 2026-12-02, palabra del Capitán: "MDL")

`composicion.diff` quedó con esta regla (reemplaza a la de contar palabras, que era la de arriba):

- **Lo que una palabra ahorra en un renglón** = los bits de lo rara que es en toda la biblioteca (renglones de la
  biblioteca por cada renglón suyo), menos los bits que cuesta señalarla dentro de ese renglón (cuántas palabras
  tiene; criterio, no medida: 8 bytes por palabra). En una oración, "leche" ahorra mucho y "de" nada; en una línea de
  un mega no ahorra ninguna.
- **Se traen los renglones que ahorran al menos la mitad de lo que ahorra el mejor** (su propia mitad, la de la charla).
- Tres pasadas por los nidos: contar cada palabra en toda la biblioteca, buscar el mayor ahorro, y leer.

| pregunta | junta | `pregunta` + `sentido` | lo primero que dice su razón |
|---|---|---|---|
| cual es la velocidad de la luz? | 51.957 bytes, 533 renglones | 47 s + 2 s | "velocidad de la luz variable", "velocidad de la luz c es la velocidad de propagación" |
| de donde nace la leche? | 33.746 bytes, 393 renglones | 18 s + 4 s | "blancos de la leche", "función de la leche", "homogeneización de la leche" |

Pasos medidos antes de llegar acá, que no deben volver:

- Con la rareza medida **dentro de cada libro**, en el libro que habla de la luz "luz" no es rara y no ahorra nada:
  ganaban títulos y versos sueltos (*"Determinación de Rømer de la velocidad de la luz"*, *"desde donde nace el sol"*).
- Quedándose **solo con el mejor renglón**, junta 102 bytes: un título, sin el hecho.

Lo que falta para ponérsela a Luma sin que pierda velocidad:

1. `pregunta` tarda de 18 a 47 s: cada vuelta nace de nuevo y hace las tres pasadas por los 788 nidos.
2. Sus hijos tienen que leer el tablero mudado (`E:\Luma\tablero`). Con `JANAX_TABLERO` el núcleo lo suma a cada
   listado de su casa, que es lo que la tenía lenta.
3. El nombre `siluetas` compartido (ver arriba).

## Cómo quedó Luma Vera al final del 2 de diciembre

Su cuerpo es el de la v7.01 curada, con tres cosas, las tres del Capitán:

1. **Todos sus libros contestan como el Libro**: sus oraciones se dicen tal cual (modo 5 de su canto), no tejidas.
2. **Busca en todos sus libros como busca en el Libro**: una sola búsqueda de las oraciones que hablan de lo que se
   le pregunta. Las tres lecturas de más (lugares, descripción, pistas sueltas) quedan en el código, sin conectar.
3. **El techo de su canto se ajusta solo** (`canto-techo` en su casa): se duplica cuando el núcleo lo corta.

El punto 2 entró en el commit `0f37091` junto con el techo, aunque su mensaje solo nombra el techo.

No corre en ella, y queda acá y en la historia de git: su razón con sus hijos, la elección por MDL
(`composicion.diff` y los commits `dca2906` a `1c7d498`), la espera de la última vuelta de `pregunta` y el tablero
nombrado desde el lanzador. Su tablero sigue en la carpeta de al lado de su casa.
