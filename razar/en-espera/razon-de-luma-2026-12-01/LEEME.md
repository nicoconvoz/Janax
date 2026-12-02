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

## Por qué `pregunta` no junta oraciones (banco, 2026-12-02)

Instrumento: `E:\tmp\cura\banco\p4.sh` mira la caminata (`camino`) y el libro de la vuelta mientras `pregunta` corre.

- **La primera vuelta anda.** Lee la pregunta y escribe su caminata: *cual, es, la, velocidad, de, luz, ?*.
- **La segunda vuelta vuelve vacía según la palabra**, no según la pregunta:

| palabra caminada | libros que la tienen en su vocabulario de base | renglones que trae |
|---|---|---|
| nace | 0 | 1.232.314 bytes (111.086 hechos) |
| mamiferos | 0 | sí (57.670 hechos) |
| glandulas | 0 | sí (42.890 hechos) |
| donde | 46 | 0 |
| luz | 32 | 0 |
| cual | 14 | 0 |
| leche | 8 | 0 |
| velocidad | 6 | 0 |
| la, de, es | 540, 521, 363 | 0 |

- **Regla que sale de la tabla:** una palabra que está en el vocabulario de base de algún libro no trae ningún renglón;
  una que no está en ninguno trae los suyos. Por eso *"¿de dónde nace la leche?"* lee 1,2 MB (los de "nace") y nunca
  conoce "leche", y *"¿cuál es la velocidad de la luz?"* no lee nada: todas sus palabras están en algún vocabulario.
- **Descartado, medido:** los 788 libros de los nidos existen donde los nidos dicen; y sin elegir idioma (`LGQ = -1`
  forzado) da lo mismo, así que no es el filtro por idioma (`lg_ok`).
- **Falta encontrar:** en qué punto de `pz_read` (o de lo que `comer` deja en el índice) una palabra del vocabulario de
  base se queda sin renglones. Ahí está el agujero.
