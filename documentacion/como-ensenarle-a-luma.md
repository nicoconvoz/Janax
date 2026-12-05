# Cómo enseñarle a Luma

Anotado el 2026-12-05, el día en que su autor le dio de comer su calculadora (Calcu), matemática, partituras y
lecciones de piano, y miró lectura por lectura qué tejía con cada cosa.

> Estamos en terreno inexplorado. Este documento separa **lo que se midió** de **lo que se sospecha**. Lo segundo
> no está probado.

## La receta, en cuatro líneas

1. **Primero las lecciones, después la obra.** Un libro corto que explica paso a paso, y recién después el material
   crudo del mismo tema (el código, las partituras).
2. **La lección usa las mismas piezas que la obra.** Las lecciones de piano escriben las teclas como las partituras
   (`4c`, `8G`, `2e-`); las de Calcu nombran las teclas de la calculadora. Lo que aprende en una le sirve en la otra.
3. **Corta y repetible.** Unos 10.000 bytes. La repasa muchas veces en minutos.
4. **Explicación y acción, alternadas.** Una frase en castellano que dice qué se hace y por qué, y enseguida la
   serie de pasos (`Tecla: n2`, `Tecla: 4c`).

## Lo que se midió

Cada lectura de Luma deja su armonía y los bits que ahorra o gasta. Una **nota** es una lectura con armonía positiva.
Cortes entre libros puestos a mano por número de lectura.

| Libro | Tipo | Lecturas | Notas | Bits a favor (notas) | Bits en contra (notas) | Neto de las que no son nota | Neto por lectura |
|---|---|---|---|---|---|---|---|
| Lecciones de Calcu | lección | 1.468 | 578 | 554.477 | −206.584 | **+302.838** | **443** |
| Calcu en hexadecimal | obra cruda | 326 | 97 | 80.741 | −30.675 | −23.910 | 80 |
| Matemática de Calcu (código) | obra cruda | 540 | 185 | 200.828 | −62.451 | −108.060 | 56 |
| Corales de Bach | obra cruda | 328 | 115 | 146.039 | −39.072 | −90.468 | 50 |
| Sonatas de Beethoven | obra cruda | 279 | 109 | 93.427 | −38.142 | −30.846 | 88 |
| Resto de Calcu (código) | obra cruda | 435 | 192 | 205.978 | −69.229 | −110.596 | 60 |
| Lecciones de piano | lección | 144 | 59 | 80.206 | −28.435 | −30.493 | 148 |

Lo que la tabla dice:

- **En todos los libros las notas pagan entre 2,4 y 3,7 veces lo que cuestan.** Combina bien con cualquier comida.
- **La diferencia está en las lecturas que no llegan a nota.** En la obra cruda restan casi todo lo que las notas
  ganan. En las lecciones de Calcu también pagaron: es el único libro donde pasa.
- **Por lectura, las dos lecciones van primeras:** 443 y 148 bits, contra 50 a 88 de la obra cruda.
- **Reusa las piezas.** Palabras nacidas en un libro se dijeron en otros y ahorraron de 4.587 a 12.272 bits en
  material nuevo. Con el resto de Calcu, una sola palabra (`EF4A22DBCF`) cerró 9 de 23 notas seguidas, cada vez con
  un arranque distinto.

## Lo que todavía no se puede afirmar

- **Las lecciones de Calcu se leyeron con el cuerpo anterior** (antes de las 09:18, cuando se le sacó el techo de 20
  palabras por oración). No es la misma vara que los demás libros.
- **Las lecciones de piano llevan 144 lecturas.** Es un primer vistazo.
- **Las lecciones están en castellano**, como casi todo lo que ya había leído. Puede que rindan por ser lecciones o
  por ser castellano. No se separó.
- **No se probó el orden.** Con Calcu fue lección y después obra; con el piano fue al revés (primero Bach y
  Beethoven, después las lecciones). Falta ver si la obra rinde más leída después de su lección.

## Cómo medirlo bien la próxima vez

- De las notas: cuántas pagan y cuántas cuestan, bits a favor, bits en contra, armonía sumada.
- Aparte, el neto de las lecturas que no son nota.
- **No resumir con la mediana de todas las lecturas**: da negativa siempre y tapa lo que pagan las notas.
- El reuso: palabras nacidas en un libro que se dicen en otro.

## Reglas de la casa que valen acá

- **Los engranajes son legos.** Ninguna comida se rebaja por su tipo: lo básico le deja piezas que combina con todo.
- **Sin filtros.** No se le elige qué aprender de un libro; se le da y ella teje.
- **Capacidad antes que elección.** Se le da el material; ella decide qué usa.

## Dónde está cada cosa

Todo en `E:\Comida` (ya comido): `calcu-lecciones.txt`, `calcu-codigo.hex`, `calcu-matematica.txt`,
`calcu-pantallas.txt`, `matematica-desde-la-base.txt`, `partituras-1-bach-corales.txt` a
`partituras-4-beethoven-sonatas.txt`, `piano-lecciones.txt`.
