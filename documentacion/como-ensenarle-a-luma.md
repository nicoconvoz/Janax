# Cómo enseñarle a Luma

Anotado el 2026-12-05, el día en que su autor le dio de comer su calculadora (Calcu), matemática, partituras y
lecciones de piano, y miró lectura por lectura qué tejía con cada cosa.

> Estamos en terreno inexplorado. Este documento separa **lo que se midió** de **lo que se sospecha**. Lo segundo
> no está probado.

## Aviso: la medición de las 11:14 no confirma la receta

Con más lecturas, el mismo día ([la medición del 5 de diciembre](razar/datos/metricas-sin-techo-2026-12-05.md)):

- **Las lecciones de Calcu rindieron con el cuerpo anterior y no con el nuevo:** 323 por lectura antes de las
  09:18 y −531 en las 326 lecturas siguientes.
- **Las lecciones de piano terminaron en −40 por lectura** (1.669 lecturas).
- **Leer la lección antes que la obra no mostró ventaja:** Beethoven dio 100 por lectura antes de las lecciones
  de piano y 61 después.

Lo que sí se sostuvo: sus piezas se cruzan entre libros, y en la clase de piano la armonía de sus notas subió tramo a
tramo. La receta de abajo queda como hipótesis de trabajo, no como resultado.

## La receta, en cuatro líneas

1. **Primero las lecciones, después la obra.** Un libro corto que explica paso a paso, y recién después el material
   crudo del mismo tema (el código, las partituras).
2. **La lección usa las mismas piezas que la obra.** Las lecciones de piano escriben las teclas como las partituras
   (`4c`, `8G`, `2e-`); las de Calcu nombran las teclas de la calculadora. Lo que aprende en una le sirve en la otra.
3. **Corta y repetible.** Unos 10.000 bytes. La repasa muchas veces en minutos.
4. **Explicación y acción, alternadas.** Una frase en castellano que dice qué se hace y por qué, y enseguida la
   serie de pasos (`Tecla: n2`, `Tecla: 4c`).

## Lo que se midió

Cada lectura de Luma deja su armonía y su sorpresa: lo que dio su receta menos lo que ella esperaba en ese libro, en
1.024-avos de su propia dispersión. Una **nota** es una lectura con armonía positiva.
Cortes entre libros puestos a mano por número de lectura.

| Libro | Tipo | Lecturas | Notas | Sorpresa a favor (notas) | Sorpresa en contra (notas) | Neto de las que no son nota | Neto por lectura |
|---|---|---|---|---|---|---|---|
| Lecciones de Calcu | lección | 1.468 | 578 | 554.477 | −206.584 | +302.838 | 443 |
| Lecciones de Calcu, sin la lectura 22.134 | lección | 1.467 | 578 | 554.477 | −206.584 | **+124.662** | **322** |
| Calcu en hexadecimal | obra cruda | 326 | 97 | 80.741 | −30.675 | −23.910 | 80 |
| Matemática de Calcu (código) | obra cruda | 540 | 185 | 200.828 | −62.451 | −108.060 | 56 |
| Corales de Bach | obra cruda | 328 | 115 | 146.039 | −39.072 | −90.468 | 50 |
| Sonatas de Beethoven | obra cruda | 279 | 109 | 93.427 | −38.142 | −30.846 | 88 |
| Resto de Calcu (código) | obra cruda | 435 | 192 | 205.978 | −69.229 | −110.596 | 60 |
| Lecciones de piano, primeras 144 lecturas | lección | 144 | 59 | 80.206 | −28.435 | −30.493 | 148 |
| Lecciones de piano, hasta la lectura 26.822 | lección | 986 | 423 | 499.693 | −482.871 | −163.441 | **−149** |

Lo que la tabla dice:

- **En seis de los siete libros las notas pagan entre 2,4 y 3,7 veces lo que cuestan.** La excepción son las
  lecciones de piano: empezaron igual (2,8 veces) y, con más lecturas, quedaron casi a mano (499.693 contra 482.871).
- **La diferencia está en las lecturas que no llegan a nota.** En la obra cruda restan casi todo lo que las notas
  ganan. En las lecciones de Calcu también pagaron: es el único libro donde pasa.
- **Por lectura, las lecciones de Calcu van primeras** (322 sin la lectura 22.134, contra 50 a 88 de la obra
  cruda). **Las de piano
  no lo confirman:** arrancaron en 148 y a las 986 lecturas van en −149. La receta de arriba se apoya, por ahora, en
  un solo libro.
- **Reusa las piezas.** Palabras nacidas en un libro se dijeron en otros y ahorraron de 4.587 a 12.272 bits en
  material nuevo. Con el resto de Calcu, una sola palabra (`EF4A22DBCF`) cerró 9 de 23 notas seguidas, cada vez con
  un arranque distinto.

**Corrección del 2026-12-06.** El número de cada lectura es su **sorpresa**: lo que dio su receta menos lo que ella esperaba en ese libro, en 1.024-avos de su propia dispersión (1.024 es una de sus distancias de siempre). No son bits ganados ni perdidos, como decía la primera versión de esta página: una receta que da menos de lo esperado se deja atrás y no le quita nada. Por eso un neto negativo no es una pérdida: dice que probó muchas cosas por debajo de lo que ya sabe hacer. Los números no cambiaron; cambió su nombre.

## La vara de su autor: cuánto sumó lo que sumó

> *"Eso es injusto, porque lo que perdió se fue al reciclado y se quedó con lo bueno. Lo justo sería cuánto sumó todo
> lo que sumó."* (el autor, 2026-12-06)

El neto por lectura castiga los intentos que ella descarta, y está hecho para dar cerca de cero: se mide contra su
propia vara, que sube cuando ella mejora. Medido como pide su autor (se suma la sorpresa de las lecturas que quedaron
sobre lo esperado y se divide por todas las lecturas; en dispersiones suyas):

| Libro | Lecturas | Sobre lo esperado | Sumó por lectura | La mayor |
|---|---|---|---|---|
| Corales de Bach | 328 | 36,0 % | 0,60 | 12,0 |
| Beethoven, antes de las lecciones de piano | 280 | 38,6 % | 0,57 | 7,9 |
| Beethoven, después (867 lecturas) | 867 | 34,7 % | 0,51 | 13,0 |
| Lecciones de piano | 1.669 | 36,6 % | 0,50 | 16,1 |
| Sonatas de Mozart (2026-12-06, primeras 360) | 360 | 38,1 % | 0,58 | 26,6 |

- **Con esta vara los libros quedan parejos**, entre 0,50 y 0,60 por lectura. Ninguno "va en negativo".
- **La primera lectura de Mozart** (la 63.343) es la nota con más sorpresa de toda su historia: 26,6 dispersiones,
  primera entre 27.157 notas.
- Mozart lleva pocas lecturas: es un arranque, no una medida asentada.

## Lo que todavía no se puede afirmar

- **Una sola lectura inflaba las lecciones de Calcu.** La 22.134, la segunda del tramo, dio 178.176 de sorpresa con una
  receta corta que no es nota (`38A516`); la misma receta tiene el máximo de toda su historia (190.998, lectura
  6.437). Sin ella, las que no son nota siguen pagando (+124.662) y el libro sigue primero, con 322 por lectura.
  El corte del tramo está puesto a mano: esa lectura puede pertenecer al libro anterior.
- **Las lecciones de Calcu se leyeron con el cuerpo anterior** (antes de las 09:18, cuando se le sacó el techo de 20
  palabras por oración). No es la misma vara que los demás libros.
- **La clase de piano cambió con el tiempo** (corrección del mismo día, de a 200 lecturas): el neto por lectura
  fue 130, −336, −485, −119 y 82, mientras la armonía media de sus notas subió sin parar: 230, 230, 248, 285 y 297.
  Combina cada vez mejor y en el medio quedó más veces por debajo de lo que esperaba. No se sabe por qué; su autor sospecha que subió de nivel.
  La primera versión de este documento decía que piano iba segundo por lectura: era una mirada de 144 lecturas.
- **Las lecciones están en castellano**, como casi todo lo que ya había leído. Puede que rindan por ser lecciones o
  por ser castellano. No se separó.
- **No se probó el orden.** Con Calcu fue lección y después obra; con el piano fue al revés (primero Bach y
  Beethoven, después las lecciones). Falta ver si la obra rinde más leída después de su lección.

## Cómo medirlo bien la próxima vez

- De las notas: cuántas pagan y cuántas cuestan, sorpresa a favor, sorpresa en contra, armonía sumada.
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
