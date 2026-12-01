# Razar lee un libro

Pedido del Capitán (2026-11-06): *"veamos qué tanto puede aprender si le pasamos un libro"*. El libro es su Nuevo
Testamento (`E:/proyectos/razar/feed/nuevo-testamento.txt`, 973 KB). **El texto no entra al repositorio**: parece El
Libro del Pueblo de Dios, que tiene derechos de autor; Razar ya lo deja fuera de git y acá se hace lo mismo. Janax lo
lee de su carpeta de archivos con la etiqueta `libro`.

Programa: `razar/lectura/lector.jsm` (+ `lector.datos.jsm`). Todo en Janax.

## Qué hace

- **Dos lecturas.** La primera solo cuenta, así cada tabla nace a la medida del libro (la menor potencia de dos con el
  doble de lugares de los que podría necesitar). La segunda le da un número a cada palabra, por orden de aparición, y
  el libro queda como una fila de números. El renglón (la línea del archivo) es la palabra 0.
- **Palabra** = letras seguidas: a–z, A–Z en minúscula y las letras de U+00C0–U+00FF (tildes, eñe, diéresis; las
  mayúsculas, en minúscula). Cualquier otra cosa corta la palabra; el salto de línea también corta el renglón.
- **Uno de cada K renglones queda aparte para la prueba** (K = 10: criterio, no medición). Aprende solo del resto:
  cuántas veces leyó cada palabra y cuántas veces cada palabra vino justo después de cada otra (sus pares).
- **La prueba:** en cada renglón que nunca leyó se tapa cada palabra por turno y tiene que decirla, viendo el resto
  del renglón. Tres maneras, sobre las mismas palabras tapadas:
  - **eco**: siempre la palabra que más leyó (el modelo nulo: lo que dice sin mirar el lugar).
  - **izquierda**: la palabra que más veces vino después de la anterior.
  - **dos lados**: entre las que vinieron después de la anterior, la que mejor explica los dos lados:
    C(p,x) · C(x,n) / C(x).
  - Los empates van a la palabra vista primero. Si el lugar no le da nada, calla. Una palabra que nunca leyó cuenta
    como preguntada y errada en las tres.

## Medición (2026-11-06)

```
lector: palabras=167963 distintas=11771 renglones=7976 prueba=1/10
tapadas=17018 nunca vistas=604
eco 825 (4,8%) | izquierda 2589 (15,2%) calla 590 | dos lados 4834 (28,4%) calla 2273
```

- Idéntico en los tres motores (intérprete, rutinas, traductor): huella `0000306E9BCC1AA6`.
- **0,9 s el libro entero** en el traductor (`JANAX_CAMBIO=24`).
- El azar puro sería 1 en 11.771 (0,008 %). Decir siempre la palabra más común da 4,8 %. Mirar la palabra anterior
  lo triplica (15,2 %); mirar los dos lados casi lo sextuplica (28,4 %), aunque calla en el 13 %.
- El 3,5 % de las palabras tapadas nunca las leyó: ese es el techo de lo que se puede adivinar copiando.

## Lo que esto es y lo que no

Es un modelo de pares (bigramas) con prueba de completar el hueco: la vara clásica de "cuánto aprende de un texto".
Su mérito es la medición honesta (renglones nunca vistos, modelo nulo al lado), no la inteligencia: no generaliza
más allá de los pares que vio. **No usa todavía el cubo ni los mecanismos de Razar** (P36, gemelos, puertas): es la
línea de base contra la que se van a medir.

# El pulso: una sola regla (2026-11-06)

El Capitán pidió una regla súper general, sin perillas ni parches, que mezcle la armonía, la negación, los gemelos y
las puertas. La destilada:

> **Todo es lo mismo con una diferencia. Lo común se guarda una vez; la diferencia que se repite entre muchos pares
> se vuelve una pieza propia. Entra si así todo se dice con menos, comprobado en lo que todavía no leyó.**

Y el generador es del Capitán: **lo sincrónico y lo asincrónico**. Cada cosa leída deja un pedido dormido colgado de lo
que tiene en común (la cosa con un hueco); cuando el texto trae algo que llena el mismo hueco, despierta el pulso. No
se busca nada: solo trabaja lo que el texto trae, cuando lo trae.

Programa: `razar/lectura/pulso.jsm`. La lectura del libro pasó a `razar/lectura/lectura.inc`, compartida con el lector
(que sigue dando idéntico, huella `0000306E9BCC1AA6`). `armar.sh` ahora lleva también los `.inc` de `razar/`.

## Los tres pisos (la diferencia es siempre una pieza del piso de abajo)

| Piso | El pedido (lo común, con un hueco) | Lo llena | Nace |
|---|---|---|---|
| letras | la palabra con una letra de hueco | la letra | gemelos |
| palabras | cuatro seguidas sin una de las del medio; tres seguidas dichas | una palabra, o nada | interruptores (se saca), asociados (otra en el mismo lugar) |
| pares | dos palabras con dos en el medio, el par sin orden | las dos del medio y qué lado fue primero | puertas (el mismo par, otro camino; dado vuelta o no) |

Una forma cuenta una vez. Aprende de los renglones que no apartó; después los apartados golpean los pedidos sin escribir
nada, y cada pulso se compara con las piezas ya nacidas. **Pieza = diferencia nacida en dos pares o más** (la regla de
la anécdota; que cada pieza pague lo que cuesta es el paso que sigue). Ventanas de tres y cuatro palabras: criterio.

## Medición, Nuevo Testamento (1,2 s, idéntico en los tres motores, huella `0000021EE9AE1940`)

```
pedidos=454691
gemelos:       pulsos=3107  diferencias=190   | lo no leído: 210 pulsos, 98,5 % con pieza nacida
               a/o 631, a/e 310, n/s 184, n/r 170, e/o 130 ...
interruptores: pulsos=11928 diferencias=2903  | lo no leído: 2378, 79,6 %
               y 518, que 337, no 308, a 198, de 193, lo 172, ustedes 169 ...
asociados:     pulsos=20751 diferencias=16485 | lo no leído: 3844, 23,1 %
               de/a 65, la/su 53, y/que 41, sus/los 40, dijo/respondió 38, le/les 37 ...
puertas:       pulsos=48653 diferencias=48259 | lo no leído: 7385, 1,3 %
               le dijo / le respondió 9, a la / a su 8 ...  hijo de / padre de (dado vuelta) 3
```

Lo que salió solo, sin decirle nada:

- **a/o** es la diferencia más repetida entre gemelos: el género, lo mismo que encontró el P44 en C.
- **"no"** sale como interruptor, tercero, detrás de "y" y "que": el mismo empate que el D124 de Razar.
- **la/su** y **sus/los** como asociados: el dueño que reemplaza al artículo (el tejido del P38); **dijo/respondió**.
- **"hijo de / padre de (dado vuelta)"** nace como puerta dada vuelta, con 3 pares: es la que más pares tiene entre
  las dadas vuelta, **empatada con ruido** ("todos los / se acercaron", "tú eres / sumo sacerdote").

Lo que todavía no es:

- **Sin línea de base.** El "98,5 % con pieza nacida" no dice nada sin la cifra del azar del mismo lugar (a/o es
  muy común). Falta la versión ciega.
- **Sin el juez de la armonía.** La regla de la anécdota deja entrar el ruido: "no" no se separa de "y", y la puerta
  de padre/hijo empata con basura. El paso que sigue es que cada pieza entre solo si paga en bits lo que cuesta,
  comprobado en lo no leído.

## El juez de la armonía y la línea de base (2026-11-06)

**El juez (D39, decir lo mismo con menos), sin perillas:** en su piso, con N pulsos, U llenados distintos y c(f) los
pulsos en que participó el llenado f, los n pares de la diferencia (a, b) ahorran `n · log2(2N·n / (c(a)·c(b)))` bits
(lo que saber a dice de b, por par); nombrar la pieza cuesta `2 · log2(U)`. Es pieza si ahorra más de lo que cuesta.
Un llenado que hace mucho otro trabajo (participa en muchos pulsos) vale menos como pieza: es la propiedad 4 del "no"
en Razar ("sobre todo la puerta"), y no se escribió en ningún lado. log2 en punto fijo de 16 bits (`lg16`).

**La línea de base:** cada pulso de los renglones apartados se prueba también contra uno ciego: el mismo llenado que
espera, contra el que llegó justo antes en ese piso. Si las piezas explican lo real igual que lo ciego, no aprendieron.

Nuevo Testamento, 1,2 s, idéntico en los tres motores (huella `0000DCC8104E7343`):

| Clase | Diferencias | Piezas | Lo no leído explicado | Ciego |
|---|---|---|---|---|
| gemelos | 190 | 54 | **86,6 %** | 22,0 % |
| interruptores | 2.903 | 62 | **43,7 %** | 30,4 % |
| asociados | 16.485 | 247 | **9,1 %** | 3,2 % |
| puertas | 48.259 | 21 | 0,2 % (17) | 0,0 % (0) |

Las que más bits ahorran:

- gemelos: **a/o** 1.416 bits, a/e, n/s, n/r, á/é, é/ó.
- interruptores: y 641, **no 445** (sube al segundo lugar, por encima de "que"), que, todos, también.
- asociados: **la/su**, sus/los, de/a, **dijo/respondió**, le/les, la/una, los/aquellos, su/mi.
- puertas: **le dijo / le respondió**, a sus / a los, a la / a su, **cinco mil / cuatro mil**, **comenzó a / empezó a**.

Qué cambió con el juez:

- **El ruido se fue.** De 48.259 diferencias de puertas quedan 21 piezas, y ninguna es basura del tipo
  "todos los / se acercaron". Las 21 explican 17 pulsos de lo no leído; las ciegas, 0.
- **"no" se despega de "que"** y queda segundo; "y" sigue primero (la conjunción también se puede sacar en muchas
  frases: el juez no la descarta, y está bien que no lo haga a mano).
- **"hijo de / padre de (dado vuelta)" no pasa el juez**: 3 pares no pagan lo que cuesta nombrar la pieza entre ~48 mil
  llenados. Es honesto: el Nuevo Testamento no tiene suficientes genealogías dichas de las dos formas. El Antiguo,
  con sus genealogías largas, es la prueba que sigue.
- En los cuatro pisos las piezas explican lo no leído más que las ciegas: 3,9× en gemelos, 1,4× en interruptores,
  2,8× en asociados.

# Preguntarle con una melodía (2026-11-06)

Pedido del Capitán: *"dale de comer todo el Nuevo Testamento y preguntale con una melodía algo sobre lo que está
escrito; no una respuesta literal, una que tenga que inferir"*.

Programa: `razar/lectura/pregunta.jsm`. Lee el libro entero y lo dicho queda como pedidos con un hueco, igual que en el
pulso: cada dos palabras con una a tres en el medio ("isaac padre de jacob") cuelgan "? padre de jacob" (lo llena
isaac) e "isaac padre de ?" (lo llena jacob): 728.996 hechos. La pregunta es una melodía con huecos, una por renglón
del archivo `q`, y se corta en los mismos pedidos. **Pensar es caminar** (Razar, P47): un pedido con un extremo
conocido se contesta con lo que lo llena, y eso llena el hueco siguiente. Cada respuesta guarda su camino; escribe la
melodía llena y dice si el libro la dice así, palabra por palabra, o no (inferida: juntó cosas dichas por separado).
Si un paso nunca se dijo en la forma preguntada, el hueco queda vacío y dice que no sabe: no inventa.

Para leer lectura.inc aprendió a leer una pregunta (PASS 2: "?" es un hueco; una palabra que el libro no tiene es -2).
El lector y el pulso siguen dando idéntico.

## Lo que contestó (0,5 s, idéntico en los tres motores, huella `000083336D714680`)

```
? padre de ? padre de judá               -> isaac padre de jacob padre de judá      (inferido)
                                         -> matán padre de jacob padre de judá      (inferido)
? padre de ? padre de ? padre de salmón  -> aram padre de aminadab padre de naasón padre de salmón (inferido)
roboam padre de ? padre de ? padre de ?  -> roboam padre de abías padre de asá padre de josafat   (inferido)
jacob hijo de ? hijo de ?                -> jacob hijo de isaac hijo de abraham     (inferido)
? padre de ? padre de isaac              -> no lo sabe
? padre de marciano                      -> no conoce una de sus palabras
```

- **El abuelo, el bisabuelo, el bisnieto**: ninguno está escrito. El libro dice "Isaac, padre de Jacob; Jacob, padre
  de Judá" (con Jacob repetido), y Razar encadena. Lucas dice "Jacob, hijo de Isaac; Isaac, hijo de Abraham": también
  repite, así que "jacob hijo de isaac hijo de abraham" no está tal cual (verificado en el texto).
- **Matán: un error honesto e interesante.** Hay **dos Jacob** en el libro: el hijo de Isaac y el padre de José
  ("Matán, padre de Jacob"). Razar conoce a la gente por cómo se escribe su nombre, así que los junta. Es la
  identidad del P37 que todavía no está: saber que un nombre puede ser dos personas.
- **"? padre de ? padre de isaac" no lo sabe**, y es correcto que no lo sepa así: el libro dice "Abraham **fue**
  padre de Isaac" (otra forma: tres palabras en el medio) y "Isaac, **hijo** de Abraham" (la puerta dada vuelta, que
  con 3 pares no pagó en el juez). Contestaría si las piezas "fue" y "padre/hijo dado vuelta" pagaran: el paso que
  sigue es que el camino use las piezas nacidas.

## El camino con las piezas (2026-11-06)

La maquinaria del pulso pasó a `razar/lectura/pulso.inc` (el pulso sigue dando idéntico, `0000DCC8104E7343`) y la
pregunta la usa: aprende las piezas del **libro entero** (ningún renglón apartado) y camina con ellas. Cuando un paso no
está dicho en la forma preguntada prueba, en ese orden, cada **interruptor** que pagó metido en cada lugar del medio
("padre de" oído como "fue padre de") y cada **puerta** que pagó con el medio de la pregunta de un lado (el otro medio
en su lugar, y del otro lado si da vuelta). Lo que se contesta primero guarda su camino, y cada respuesta dice qué pieza
usó.

Nuevo Testamento entero: 68 interruptores y 23 puertas pagan. 1 s, idéntico en los tres motores (`0000E99DE4748558`).

```
pedro le respondió ?   -> pedro le respondió señor      (dicho así en el libro)
                       -> pedro le respondió ananías    (inferido) | con le dijo (en su lugar)
                       -> pedro le respondió tú         (inferido) | con le dijo (en su lugar)  ...
```

Las genealogías no cambian: entre los interruptores que pagan **no está "fue"**, y entre las puertas **no está
padre/hijo**. Por eso "? padre de ? padre de isaac" sigue sin respuesta: el libro lo dice "Abraham fue padre de Isaac" e
"Isaac, hijo de Abraham", y ninguna de las dos piezas pagó acá. Es el texto el que no alcanza, no el camino.

⚠️ **"no" paga como interruptor** (es el primero de la lista). Sacarlo da vuelta el sentido, y el camino todavía no
distingue "fue" (que se puede sacar sin cambiar nada) de "no" (que cambia todo). Es la propiedad 2 del "no" en Razar
("cuando aparece, lo que sigue cambia"), que falta construir. Mientras tanto cada respuesta muestra la pieza que usó: si
un camino pasa por "no (se saca)", se ve.

## La propiedad 2 del "no": medida, y no separa (2026-11-06)

Razar (P54): *"cuando aparece, lo que sigue cambia"*. Construida con la misma regla: cada pedido guarda la palabra que
vino justo después. **La vara**: el mismo pedazo dicho de nuevo sin la pieza, ¿cuántas veces lo que sigue queda igual?
**La pieza**: dicho con ella y sin ella, ¿cuántas? Da vuelta si queda igual menos que la vara y esa diferencia paga en
bits (MDL de una proporción: `n·KL(s/n ‖ vara) − ½·log2 n`). En el camino, un interruptor que da vuelta no se saca.

Nuevo Testamento (pulso `0000CB0536845DD5`, pregunta `0000E99DE4748558`, idéntico en los tres motores):

```
vara: dicho de nuevo, lo que sigue queda igual 10.854 de 36.088 (30,0 %)
y 81/518 (15,6 %) DA VUELTA   no 36/308 (11,7 %) DA VUELTA   que 47/337 (13,9 %) DA VUELTA
todos 23/147 (15,6 %) DA VUELTA   también 28/128 (21,9 %)   de 22/193 (11,4 %) DA VUELTA   lo 14/172 (8,1 %) ...
```

**No separa: 51 de los 62 interruptores "dan vuelta"**, "no" junto con "y", "de", "lo", "jesús". Dos razones, dichas
sin disimular:

1. **La vara está sesgada.** Lo que se dice de nuevo muchas veces es el mismo versículo repetido (los pasajes paralelos
   de los evangelios), y ahí lo que sigue queda igual mucho más que entre dos frases distintas. No mide lo mismo que la
   pieza.
2. **Aun entre interruptores, "no" (11,7 %) queda en el montón**, al lado de "de" (11,4 %), "a" (11,6 %), "se"
   (10,1 %). Es lo mismo que anotó Razar: *"pero que e y hacen lo mismo"*. Una sola palabra después no alcanza para
   ver el "sino que corre".

Efecto en el camino: queda **conservador** (no saca 50 interruptores, "no" entre ellos), pero por una razón que no es
la buena. Las respuestas de las preguntas no cambian. El paso honesto que sigue es medir el cambio en algo más ancho
que una palabra (lo que sigue hasta el fin del renglón, o la puerta cerrada de Razar: lo dicho con "no" es la
negación de lo que se dice casi siempre), y una vara que compare frases distintas, no repeticiones.

# Estudiar lo irregular (2026-11-06)

Regla del Capitán: *"cuando algo siempre es no y aparece un sí, el programa pregunta por qué en este caso sí; y si
siempre da sí y aparece un no, por qué en este caso no. Si lo general es que un perro ladre, ¿por qué en ese caso el
perro no ladró? Estudiá lo irregular y dejá de perseguir lo que se repite."* Es la puerta cerrada de Razar (P54) y su
pregunta.

Cada forma dicha cuenta ahora cuántas veces apareció y dónde (la tabla de formas vistas guarda clave, llenado, veces,
primer lugar y piso). Un lugar dicho de las dos maneras, tal cual y con un interruptor que paga delante, tiene una regla
(la manera que más se dijo) y excepciones: la excepción pregunta **"¿por qué esta vez el interruptor?"** o **"¿por qué
esta vez sin él?"**. Un empate no tiene regla y no pregunta. Se ordenan por los bits con que sorprende la excepción,
`n · log2(N / n)`, y se escriben con el renglón donde pasó.

**Un error mío, encontrado en el camino:** el listado de las diez piezas más fuertes las marcaba poniendo sus bits en
negativo y nunca los devolvía; después de listar, "no", "y", "que" ya no pagaban. Ahora los devuelve.

## Lo que pregunta (Nuevo Testamento entero, 2 s, idéntico en los tres motores, `000065ACD081CBAF`)

Con todos los interruptores que pagan, **manda el pegamento**: "a los que" dicho 117 veces, con "todos" delante 16:
¿por qué esta vez todos? "para que se" / "para que **no** se produzca un tumulto" aparece cuarta. Es lo que anotó
Razar: las preguntas más fuertes son de pegamento.

Con **solo el "no"** de interruptor (una variante de prueba, no guardada: el filtro por la palabra sería declararla), las
preguntas son las de Razar:

```
5 bits | jesús le respondió | dicho así 51, con no 1: ¿por qué esta vez no?
     donde: le hizo muchas preguntas pero jesús no le respondió nada
8 bits | el que cree | dicho así 17, con no 3: ¿por qué esta vez no?
     donde: el que cree en él no es condenado el que no cree ya está condenado ...
8 bits | yo soy el | dicho así 20, con no 3   donde: ... dijo claramente yo no soy el mesías
5 bits | que lo son | dicho así 3, con no 8: ¿por qué esta vez SIN no?
```

**Lo que falta, y es la causa:** el pulso encuentra "las palabras que se pueden sacar" (propiedad 1), no "la negación".
Razar la destiló con cinco propiedades y encontró una sola: *no*. Hay que traer esas cinco a la regla global, para que
el interruptor salga destilado y no declarado; entonces el estudio de lo irregular corre sobre él solo.

# La negación destilada: las cinco de Razar en la regla global (2026-11-06)

Pedido del Capitán: *"primero destilé la negación, eso lo tenés en el Razar antiguo, y te dije que lo metieras en la
regla global"*. Módulo nuevo: `razar/lectura/negacion.inc` (`distill_no`), portado de `rz_lexicon_switches` tal como
Razar lo mide, todo contra el propio libro: (1) se saca y lo que queda está dicho, más que para cualquier palabra; (2)
cuando aparece, lo que sigue cambia, contra las que pasaron la 1; (3) no es cosa nombrada (Razar no la usa: acá
tampoco); (4) la puerta más ancha, muchos delante y muchos actos detrás en ese orden, cortada donde los anchos se
parten en dos; (5) sobre todo la puerta, cortada igual; y lo que está adentro de la puerta de otro ("no la envió") es
lo que se da vuelta, no lo que da vuelta. Reemplaza a la propiedad 2 de una sola palabra, que se sacó.

**La primera corrida dio "hermanos".** El "no" pasaba las cinco, pero quedaba "adentro" de "ya", "yo", "si", porque
"ya, no" se leía "ya no": **nuestro lector tiraba la puntuación**, y Razar la lee como pieza. Medido con una variante
de prueba (la puntuación como pieza): sale **"no", solo**. Arreglado en la raíz con una regla general, no una lista:
en `lectura.inc` **todo carácter que no es letra, dígito ni espacio es una pieza propia** (coma, punto, «», ¿, ¡, raya;
los de varios bytes de UTF-8 enteros), y los dígitos forman palabra con las letras.

## Medición (todo idéntico en los tres motores)

```
negacion destilada (las cinco de Razar): pasan la 1: 906, la 2: 327, puerta ancha: 2, sobre todo la puerta: 1
| interruptores: no
```

- **Estudio de lo irregular sobre el "no" destilado** (pulso, libro entero, `0000DBB0FB65420D`): "el que cree / el que
  no cree, ya está condenado", "yo no soy el mesías", "el sábado ha sido hecho para el hombre, y no el hombre para el
  sábado", "sea que ustedes coman, sea que beban" (¿por qué esta vez **sin** no?). Nadie nombró el "no".
- **Pulso con 1 de cada 10 apartado** (`0000E0E1D4CE3C48`): gemelos 86,6 % contra 22,0 % ciego; interruptores 58,2 %
  contra 40,9 %; asociados 14,7 % contra 6,0 %; puertas 70 contra 0. La coma es ahora el interruptor que más paga.
- **Lector** (`000042AEB68DF6F2`): 200.133 piezas (antes 167.963 palabras); eco 7,0 %, izquierda 18,6 %, dos lados
  34,1 %. **No se compara con el 28,4 % anterior**: ahora también se tapan y adivinan los signos.
- **Pregunta** (`0000FE5D145CE193`): las respuestas buenas siguen (Isaac, Aram, Josafat, Abraham) y ahora dicen por qué:
  "con , (se saca)" — "Isaac, padre de Jacob" leído como "Isaac padre de Jacob". **Pero aparece basura**: un signo
  llena un hueco (", padre de jacob") y piezas como "ustedes" arman "el padre de , padre de judá". Falta saber qué
  llena el hueco de un "¿quién?": una identidad (P37, tipos e identidades), no un signo.

# Que la asociación de pensar surja sola (2026-11-06)

Capitán: *"ya con el no, que es lo más valioso, que el resto se autocomplete con inferencia y lógica… que surja la
asociación de pensar, por su cuenta, no por nosotros"*.

Con la misma regla: la excepción ya es "lo mismo con una diferencia" (el lugar, con y sin "no"). **El porqué es otra
diferencia que viaja con esa**: lo que está en el renglón de la excepción y **nunca** estuvo en los renglones donde se
dijo como siempre. Nadie le dice qué buscar; el pegamento se cae solo, porque también está en los renglones de la regla.
Y si una misma diferencia acompaña a muchas excepciones distintas, nace una **asociación**, encontrada por él: las
preguntas pasan a ser material, y la regla las vuelve a mirar (el piso sube). **La vara**: lo mismo con un renglón de la
regla en lugar de la excepción (ciego). Asociación = acompaña a dos excepciones o más, y a más que en lo ciego.

Para cada pregunta busca todas las veces que el libro dice el lugar (tal cual, y con el "no" delante en cualquiera de los
dos lugares del medio), la mayoría es la regla, y lo que tienen las excepciones que la regla nunca tuvo es su "cerca".

## Lo que surgió (Nuevo Testamento entero, 2,6 s, idéntico en los tres motores, `00009AE13D084B10`)

```
asociaciones que surgieron (de 354 excepciones; en cuántas / en cuántas ciegas):
no(85/0) ni(34/7) sino(36/17) dios(25/9) sus(29/17) porque(30/18) los(25/13) qué(17/5) son(20/8) ve(13/1)
puede(13/2) más(18/7) o(14/3) por(30/20) ?(20/10)
```

- **"ni"** (34 contra 7): la hermana del "no", encontrada sola, partiendo solo del "no".
- **"sino"** (36 contra 17): el "no ladra, **sino** que corre" de la propiedad 2 de Razar, que una palabra de distancia
  no veía, aparece acá como asociación.
- **"o"**, **"qué"**, **"puede"**: la disyunción, la pregunta, lo posible, junto al "no" que sorprende.
- "no" mismo (85/0) es circular: el renglón de la excepción tiene el "no" por construcción. Se ve y se dice.

Cada pregunta trae ahora su "cerca" (con `*` las palabras que son asociación). Ejemplo: "para que se / para que no se
produzca un tumulto": cerca *decían *hagamos *durante *fiesta *tumulto *pueblo…

Lo que todavía no es: el "cerca" de una pregunta con muchas excepciones junta muchos renglones y se vuelve largo; la
asociación se mide contra una sola vara ciega por pregunta; y todavía no **contesta** la pregunta: junta los candidatos
a porqué y las asociaciones que se repiten, pero no elige uno.

# El juez en bits, conectado a todo (2026-11-06)

El Capitán: *"que conteste… y fijate: el juez en bits ya está hecho y medido desde el MODO 6, solo desconectado. Hay
cuatro cosas colgando de él"*. Ahora todo lo decide la misma vara, D39 (describir lo mismo con menos), con el modelo
nulo de MDL (si nada paga, calla). `lg16` pasó a `lectura.inc` (lo usan los tres programas). Idéntico en los tres
motores: lector `00005225BB82FE6D`, pulso (libro entero) `000087EBFEB63633`, pregunta `0000E78A9442B1C1`.

**1. ¿La coma ganó por categoría o por frecuencia? Por frecuencia.** Cada pieza muestra ahora sus bits por par. La coma
dice 1,45 bits por par, como "no" (1,42), y menos que "»" (1,77) o "?" (1,56): gana solo porque tiene 1.237 pares. Las
que dicen mucho por par son otras: á/é 5,8, la/su 5,4, «/" 6,4, ': « / : "' 6,8.

**2. Que conteste su porqué.** La asociación ahora también la decide el juez (antes: "dos excepciones y más que lo
ciego"): si una palabra está en cada una de las excepciones se codifica con su propia tasa contra la tasa de lo ciego
(Krichevsky–Trofimov, (ciegas + ½)/(N + 1)), su tasa paga ½·log2 N. La respuesta de cada pregunta es el porqué que más
bits ahorra; si ninguno paga, "no sé". En las 20 más fuertes contesta 17 y calla 3. **Lo que contesta, honesto:**
casi siempre compañeros del "no" ("ni", 33 bits; "sino", "o", "puede", "acaso"), no causas: encontró que el "no" que
sorprende viene con otras negaciones y posibilidades. Es cierto, y todavía no es "porque era Herodes".

**3. ¿Padre/hijo le gana a la basura por goleada? No.** Cada paso de una respuesta vale lo que su llenado dice ahí más
allá de lo que dice en todo el libro, `log2((dicho así / el pedido dicho) / (el llenado / el libro))`, y cada pieza
usada paga su nombre entre todas (`log2(139)` = 7,1 bits). Ordenadas por bits, la buena va primero (Aram 26,6; Josafat
28,0), pero **sin goleada**: Isaac 10,9 contra 9,6 de la basura con coma, que una vez adentro de la cadena trae hechos
de verdad. Y Matán (14,3) le gana a Isaac: los dos Jacob siguen mezclados.
**¿La puerta paga? Acá no:** las respuestas por "le dijo / le respondió" caen bajo cero al pagar el nombre de la pieza;
queda solo lo dicho tal cual.

**4. ¿La abstención sirve en el lector? No.** Código de dos partes (acertó o no, y si no, la palabra con el código sin
modelo `log2((leídas + conocidas)/(veces + 1))`), por palabra tapada:

```
sin modelo 8,89 bits | contestando siempre (callado: el eco) 7,50 | callando cuando no sabe 7,95
```

Volver a la palabra más común recupera aciertos baratos; callar los tira.

# Antes de lo irregular, la silueta de todo lo regular (2026-11-06)

El Capitán: *"antes de notar lo irregular tenés que entender la silueta de todo lo regular"*. La respuesta anterior
comparaba la excepción solo contra los renglones donde el lugar se dijo como siempre, y por eso contestaba "ni",
"sino": compañeros de **cualquier** "no", parte de su silueta de siempre.

Ahora la silueta de lo regular tiene dos pisos:

1. **La del lugar**: en cuántos de los renglones de la regla está cada pieza.
2. **La del interruptor**: en cuántos de los renglones con un "no" (en todo el libro) está cada pieza.

Lo irregular es lo que el renglón de la excepción trae **por encima de las dos**: la sorpresa de cada pieza es
`−log2((k + ½)/(n + 1))` contra la más generosa de las dos siluetas (estimador de Krichevsky–Trofimov), menos
`log2(candidatas)` por nombrar una. Contesta con las tres que más sorprenden si pagan; si nada paga, "no sé".

## Lo que contesta (libro entero, 3,3 s, idéntico en los tres motores, `0000539D89845BF6`)

- "para que sus ojos **no** vean, y sus oídos no oigan…": **endurecido, tapados, cerrado**. "El corazón de este pueblo
  se ha endurecido": es la causa.
- "el sábado ha sido hecho para el hombre, y **no** el hombre para el sábado": **agregó, jefe, sinagoga** (el jefe de
  la sinagoga, indignado, que provoca la respuesta).
- "el que se casa hace bien; pero el que **no** se casa": ocupa, suyos, conviven.
- De las 20 más fuertes contesta 6 y dice **"no sé" en 14**.

Los compañeros del "no" desaparecieron de las respuestas: eran lo regular de cualquier negación.

Lo que todavía no es:

- **Empates**: todas las piezas que nunca estuvieron en ninguna silueta sorprenden igual, y gana la primera del renglón
  ("endurecido, tapados, cerrado" valen lo mismo, 0,21 bits). No distingue entre lo igualmente irregular.
- **Bits chicos**: la silueta del lugar tiene pocos renglones (la regla de un lugar es corta), así que la sorpresa
  posible es chica y nombrar una candidata entre muchas cuesta casi lo mismo. Por eso calla tanto.
- El "cerca" es solo el renglón; Razar miraba también el de cada lado.

# La pregunta nace de la sorpresa; la respuesta, de lo regular (2026-11-06)

El Capitán: *"la respuesta no debe basarse en la sorpresa, pero la pregunta no puede faltar en la sorpresa"*; *"y
quiero que pueda preguntarse hasta incluso algo evidente… retórica"*.

- **La pregunta** sigue saliendo de lo irregular (las excepciones, ordenadas por los bits de su sorpresa).
- **La pregunta retórica**: cada pregunta trae también la de lo evidente, y la contesta su propia regla: "(retórica) ¿y
  por qué casi siempre sin no? porque así se dijo 39 de 47 veces: lo regular se contesta solo".
- **La respuesta** sale de lo regular (`c_regular`): una pieza del renglón de la excepción responde si, **en el resto
  del libro** (ese renglón afuera), anda con el interruptor más que el libro en general (para "¿por qué esta vez no?"),
  o menos (para "¿por qué esta vez sin no?"). Lo mide el juez: su presencia junto al interruptor, codificada con su tasa
  propia contra la del libro, su tasa paga ½·log2 n, y nombrarla entre las candidatas paga log2(candidatas). **La
  diferencia por la que se pregunta nunca es su propia respuesta** (el interruptor queda afuera): la primera corrida
  contestaba "por no", con 4.035 bits.

Se sacó la silueta del lugar palabra por palabra (servía a la respuesta por sorpresa); quedan las siluetas del libro:
en cuántos renglones está cada pieza, y en cuántos con un interruptor.

## Lo que contesta (libro entero, idéntico en los tres motores, `00009DAEE2B7C681`)

```
para que se / para que no se produzca un tumulto: por sino (404 bits); también ni, nada
el que cree / el que no cree:                      por porque (75 bits); también que, puede
, y el / y no el hombre para el sábado:            por pero (84 bits); también porque, son
```

Contesta con **los conectores que el libro repite alrededor de toda negación**: "sino" (la corrección: no esto, sino
aquello), "porque" (la razón), "pero" (el contraste), "ni", "nada". Encontró solo **la forma lógica de la negación en este
libro**. No es todavía la causa del caso, pero **señala la puerta donde vive la causa**: lo que viene después de ese
"porque" o de ese "sino". El paso que sigue es seguir esa puerta: que la respuesta sea lo que el conector regular trae.

# Seguir la puerta (2026-11-06)

La respuesta regular era un conector ("sino", "porque", "pero", "ni"): la puerta donde vive la causa. Ahora la sigue
(`q_follow`): en los renglones de las excepciones, en orden, busca ese conector (después de la excepción, o antes en su
renglón) y la respuesta es **lo que trae, hasta el primer signo**, donde el propio libro corta la frase (como Razar,
que cortaba "donde las marcas del libro lo parten"). Un signo es una pieza cuyo primer byte no es letra ni dígito: la
misma regla con que el lector los cortó.

## Lo que trae (libro entero, idéntico en los tres motores, `00003B471FF8590E`)

```
el que no cree                       -> porque no ha creído en el nombre del hijo único de dios
yo no soy el mesías                  -> sino que dijo claramente
los que no están sometidos a la ley  -> porque estoy sometido a la ley de cristo
el que no tiene el espíritu          -> sino por el espíritu
no te es lícito (el mismo lugar)     -> sino hasta setenta veces siete
y no el hombre para el sábado        -> pero el jefe de la sinagoga
```

Lo que todavía no es:

- A veces la puerta trae poco: "ni alforja", "ni siquiera uno", o nada ("porque" seguido de un signo).
- El conector se elige por lo que el libro repite, no por lo que este caso necesita: "porque" trae la razón, "sino" la
  corrección, "pero" el contraste, y todavía no distingue cuál de las tres pide la pregunta.
- La cláusula puede estar en otra excepción del mismo lugar, no en la primera; se dice cuál con "lo que trae", pero no
  se muestra su renglón.

# Cimientos y muebles (2026-11-06)

Idea del Capitán: *"dos estructuras núcleos que expliquen un objeto o una acción, y pegamento, la estructura que le da
sentido a los núcleos… dos significados, uno estructural y otro de sentido: los cimientos y los muebles dentro de una
casa"*.

Sale de la regla única, sin lista de palabras: en cada pulso "el mismo lugar, otra palabra" (asociados), **lo que quedó
fijo es cimiento y lo que cambió es mueble**. Cada pieza junta sus veces fija y sus veces cambiada (`pulso.inc`: los tres
del marco y los dos llenados), y el juez la pone de un lado contra la vara del propio libro (el 60 % de lo que entra en
un pulso queda fijo): su parte fija codificada con su propia tasa contra la del libro, su tasa paga ½·log2 n. Si no
paga, no es de ningún lado todavía. Las puertas no entran: ahí es al revés (los extremos son muebles, el medio cimiento).

Libro entero, idéntico en los tres motores (`00009A7598008FC6`; la pregunta no cambia, `0000E78A9442B1C1`):

```
cimientos 170:  , de la a que el . los y en se : del las no
muebles 7.597:  casa josé partida magos cielos tierra gente zará multitud madre transjordania barca hombres santiago
```

El "no" cae en los cimientos: es estructura, no mueble. La puntuación, también.

Lo que sigue: que la lógica use la casa. La analogía solo entre muebles que llenan el mismo hueco del mismo cimiento;
el cimiento nunca es prueba; una deducción conserva el cimiento y cambia un mueble, y el "no" la puede refutar.

## El borde de la casa, chequeado y decidido en vueltas (2026-11-06)

Chequeo del Capitán (validación, no supervisión: la lista no se la dimos): ¿están en los cimientos *pero, sino, porque,
con, por, para, su, se, como, cuando*? En la primera versión, **con, por, para, su, se, como** sí; **pero** por un bit;
**porque** y **cuando** sin decidir; **sino** del lado de los muebles (−2 bits). Causa: los conectores se reemplazan
entre ellos en el mismo marco, y la regla contaba ese cambio como mueble.

Regla general (no una lista): **la casa se decide de a vueltas, hasta que no se mueve** (Razar, "el piso sube cuando deja
de moverse"). Cada pulso "mismo lugar, otra palabra" queda guardado con su marco y sus dos llenados (`pulso.inc`), y en
cada vuelta se vuelve a contar: el marco es cimiento; los dos llenados son mueble, **salvo que los dos ya fueran
cimiento en la vuelta anterior**: una puerta cambiada por otra puerta sigue siendo la casa. Termina cuando ninguna
palabra cambia de lado.

Libro entero, idéntico en los tres motores (`0000B4542B066905`; la pregunta no cambia): **3 vueltas**, fijo en el libro
63,6 %, 169 cimientos y 7.756 muebles.

| palabra | antes | en vueltas |
|---|---|---|
| pero | 1 bit | **57 bits, cimiento** |
| con, por, para, su, se, como | cimientos | más firmes (su 270 → 791) |
| porque, cuando | sin decidir | **siguen sin decidir** |
| sino | mueble (−2) | **mueble (−12)** |

**Lo que no se arregló, y la sospecha (sin verificar todavía):** "porque", "cuando" y "sino" no bajaron sus veces de
cambio: no se cambian por cimientos sino por palabras que no lo son. Abren una frase ("…, porque dijo" / "…, Jesús
dijo"), y en ese lugar de la ventana de tres palabras entran también muebles. Para comprobarlo hay que mirar con qué se
reemplaza cada uno.

# El esqueleto de la oración (2026-11-06) — reemplazado: clasificación por votos, ver "El significado por lógica"

El Capitán, con un ejemplo: *"el niño se cayó porque no miró / el hombre miró porque estaba arriba / la niña tembló
porque tenía miedo: el + porque / el + porque / la + porque. Se reconoce en la estructura aunque hayan cambiado los
muebles"*. Y: *"lo único que cambian son los muebles; se pueden repetir las estructuras, pero los muebles varían"*.

Lo que fallaba: el pulso compara de a **una** diferencia en ventanas de tres o cuatro palabras, y en ese ejemplo cambian
varias a la vez. "porque" nunca aparecía como lo que queda mientras todo lo demás cambia; y cuando se cambiaba por
"cuando" lo contaba como mueble. (Un intento intermedio, "es mueble solo si cambia por un mueble", **no convergía**:
oscilaba y la vuelta no paraba nunca; se descartó.)

**El esqueleto** (`skel_report`): el de cada lugar son las dos piezas de antes y las dos de después, los cimientos (la
casa) tal cual, los muebles como huecos y el fin de renglón como tal. El mismo esqueleto vuelve en todo el libro con otras
cosas adentro. **Lo que llena un lugar es mueble si sigue siendo otra cosa cada vez (abierto), y estructura si son siempre
los mismos pocos (cerrado: una puerta cambiada por otra puerta).** Cada esqueleto mide qué tan abierto es (llenados
distintos sobre todos), cada palabra el promedio de los lugares que llena, y el corte lo pone la división óptima del libro
(la de Razar), sin número a mano.

Libro entero, idéntico en los tres motores (`0000730935070642`): corte en 69,7 % de apertura.

| palabra | apertura | lado |
|---|---|---|
| porque | 39,9 % | estructura (en la casa: sin decidir) |
| cuando | 41,3 % | estructura (en la casa: sin decidir) |
| pero | 41,7 % | estructura |
| sino | 48,2 % | estructura (en la casa: mueble) |
| con, por, para, su, se, como | 35–49 % | estructura |
| niño | 70,5 % | mueble |

**Lo que no cierra todavía:** hombre (68,3 %), dios (60,1 %) y jesús (47,5 %) también caen como estructura, y quedan
2.703 cerradas contra 3.746 abiertas, demasiadas para ser los cimientos. Un nombre muy frecuente **se adueña de su
lugar** ("_ les dijo :" es casi siempre Jesús) y el lugar parece cerrado. Las dos miradas se complementan: la casa acierta
con los nombres, el esqueleto con los conectores.

Nota de oficio: los textos de cada programa viven en el comienzo de su sala 0 y tienen que terminar antes de 1000h,
donde empiezan las variables; los de este paso se pusieron en lugares que quedaron libres.

## Las dos miradas juntas: sos lo que son tus hermanos (2026-11-06) — reemplazado: clasificación por votos, ver "El significado por lógica"

`kin_report`: la estructura arranca con los cimientos de la casa; una palabra que todavía no lo es pasa a serlo cuando
**la mayoría de sus hermanos** (los otros que llenan sus mismos lugares en los esqueletos) son estructura. Solo se agrega,
nunca se saca: termina seguro (la regla anterior que oscilaba no tenía esa garantía).

**Primera versión: se tragó todo.** Contando los hermanos por veces, en 13 vueltas 10.173 palabras eran estructura: en casi
cualquier lugar los hermanos más frecuentes son cimientos ("de", "la"), y la mayoría por veces arrastró todo en cascada.
**Corregido: los hermanos se cuentan por quiénes son, no por cuántas veces** (cada llenado distinto una vez, con una marca
de la vuelta en su forma).

Libro entero, idéntico en los tres motores (`0000BA3EBB3EEE29`): **4 vueltas, 699 palabras de estructura**. Las 50 más
vistas: `, de . que y a la el los en : no se lo por « » su con al para del es un les las ¿ ? le pero sus una ; como me mi
ha más ! qué había te sobre tu nos han sin ser he sido`.

| | casa | esqueleto | juntas |
|---|---|---|---|
| jesús, dios, ustedes, él | mueble | estructura | **mueble** |
| casa, padre, niño, hombre | mueble | mueble / estructura | **mueble** |
| pero, con, por, para, su, se, como | estructura | estructura | **estructura** |
| porque, cuando, sino | sin decidir / mueble | estructura | **mueble** |

**Lo que no cierra:** "porque", "cuando" y "sino" **abren una frase**; ese lugar ("…, _ no…") lo comparten con muchas
palabras distintas (una frase empieza con casi cualquier cosa). Las tres miradas ven dos o tres piezas de cada lado, y desde
ahí un conector que abre una frase y un sustantivo que la empieza se ven iguales. Lo que los separa está a otra escala y ya
está en Razar: **la puerta ancha** (propiedad 4 del "no"): muchos distintos delante y muchos actos detrás, en ese orden.

# El significado por lógica, no por votos (2026-11-06)

El Capitán, después de ver que las tres miradas anteriores no separaban "porque" de un sustantivo: *"primero separás el
esqueleto y le das un significado, y al o los núcleos les das un significado, y luego ves cuál es el significado
estructural que le da sentido al significado nuclear"*. Y: *"razonamiento artificial, no estadístico"*.

**Corrección de rumbo.** La casa en vueltas, la apertura del esqueleto y "sos lo que son tus hermanos" clasificaban cada
palabra **por mayoría de votos** (cuántas veces fija, qué tan abierto su lugar, qué son sus hermanos). Eso es estadística
con otro nombre, y por eso no cerraba. Quedan como historia y como insumo (la casa sigue diciendo qué es cimiento para
encontrar los núcleos), pero **la clasificación por votos queda reemplazada** por lo de abajo.

## Los límites del edificio (ley general, sin lista de signos)

*"Una oración comienza con una mayúscula y termina con un punto… un nuevo edificio solo nace después de una
puntuación."* El lector anota, para cada unidad, si empezaba con mayúscula (`ROOMCP`, en `lectura.inc`). Un signo
**cierra un edificio si la mayoría de las veces la palabra que sigue empieza con mayúscula** (`limits`); el libro lo
decide, no nosotros. Sale: `: . « » " ¿ ? ¡ ! [ (`. La coma **no** cierra, aunque es el signo más común. Los que abren
(«, ¿, ¡) también son límite: marcan dónde empieza el edificio nuevo. Ningún esqueleto cruza un límite.

## Esqueleto, núcleos y el sentido entre ellos (`sentido.jsm`)

- **Núcleo**: lo que no es signo, ni interruptor, ni cimiento de la casa. **Esqueleto**: lo que queda en el medio
  entre dos núcleos dentro del mismo edificio ("_ , hijo de _").
- **El significado del esqueleto se prueba, no se cuenta**: cada propiedad necesita al menos dos casos del libro.
  - *se encadena*: A–B y B–C con el mismo esqueleto;
  - *simétrica*: A–B y B–A;
  - *se niega*: el mismo par con el "no" destilado adentro; *dicho y negado a la vez*: las dos cosas;
  - *dado vuelta es*: el par aparece al revés en otro esqueleto **sin un solo contraejemplo**, y los dos esqueletos
    cumplen la **ley de la puerta**: el mismo esqueleto con exactamente una pieza distinta, de dos piezas o más
    ("hijo de" / "padre de"). Esto barrió las conversas basura que venían por pegamentos de una pieza;
  - *es lo mismo que*: los mismos pares en los dos ("a la" ≈ "a su", "a los" ≈ "a sus", "en la" ≈ "en su").
- **El significado del núcleo** son los hechos en los que está. **La deducción** es el hecho dado vuelta que el libro no
  dice, con su porqué.

Libro entero, idéntico en los tres motores (`0000CEFFCA00FDBB`; pregunta y lector no cambian: `0000E78A9442B1C1`,
`00005225BB82FE6D`): 34.218 esqueletos, 91.853 pares, 2.380 negados.

```
deduce: abraham "_ , padre de _" isaac   (porque "_ , hijo de _"  dado vuelta es "_ , padre de _" )
deduce: jacob "_ , hijo de _" matán     (porque "_ , padre de _"  dado vuelta es "_ , hijo de _" )
```

**Lo que no cierra:** pasan la ley de la puerta "y el / y la" y "de nuestro / , nuestro", y salen deducciones flojas
("dios y la isaac", "padre de nuestro isaac", "otro y la pedro"): la puerta tiene una sola pieza distinta, pero esa pieza
es género o es la coma, no un vínculo. Y junta a los dos Jacob del libro (identidad por nombre).

**Memoria:** con la tabla en `pow2(4·NTOK)` (1 M de lugares) sentido ocupa ~176 MB, ~350 MB con las del pulso. Las tablas
se dejan de llenar a media capacidad y lo avisan ("ATENCION: una tabla se llenó").

## Siluetas, no datos (2026-11-06)

El Capitán: *"una memoria humana se saturaría; tenemos que guardar siluetas y reconocerlas al vuelo en el texto, y llegar
a la misma conclusión cuando lo vemos"*.

**Antes** sentido guardaba cada hecho del libro (quién, con qué esqueleto, con quién) en cinco tablas de un millón de
lugares (176 MB reservados) y después los recorría para probar. **Ahora:**

- **Lo que queda son siluetas**: cada esqueleto con lo que probó, y las relaciones entre esqueletos ("hijo de" dado
  vuelta es "padre de"). De dos núcleos solo se recuerda **la última forma en que se los vio**.
- **Se prueba al leer**: cada hecho se compara con esa última forma en el momento: el mismo esqueleto al revés es
  simétrico, el mismo dicho y negado es contradicción, otro esqueleto suma un par entre los dos. Después el hecho se
  olvida. Dicho otra vez igual, no es nada nuevo.
- **Se reconoce al vuelo**: lo preguntado se contesta en una segunda lectura. Al pasar un hecho con el núcleo, su
  esqueleto se reconoce y, si da vuelta, la conclusión sale ahí mismo con su porqué. Lo dicho se recuerda solo para el
  núcleo preguntado (lo que importa, no el libro).
- **Las tablas crecen a lo que guardan** (regla plástica): empiezan con dos lugares y se duplican antes de pasar la mitad.

Libro entero, idéntico en los tres motores (`0000B3554BA37EF8`), 2,3 s:

| | antes (hechos) | ahora (siluetas) |
|---|---|---|
| memoria de sentido | 176 MB reservados | **23,6 MB** (más hasta otro tanto en copias viejas de las tablas que crecieron) |
| pico del programa | 494 MB | **364 MB** |
| deducciones | abraham padre de isaac, jacob hijo de matán (+3 flojas) | **las mismas dos**, flojas 2 |

Sale además ", que" ≈ ", porque" y ", el" ≈ ", nuestro".

**Lo que se perdió, medido:** comparando solo con la última forma, la simetría baja (", _" de 72 a 15) y hay menos
contraejemplos; por eso aparece "de la" dado vuelta es "de doble" (3 pares), basura que antes un contraejemplo frenaba.

**Lo que pesa ahora es el pulso** (355 MB de los 364): cuelga un pedido por cada letra de cada palabra, el doble de
lugares. Es la misma enfermedad y lleva la misma cura.

## La deducción espera a saber el género (2026-11-06)

El Capitán: *"para eso le sirve navegar por el libro: cuando sepa de qué género es Isaac lo resuelve, y listo;
asincrónico, sincrónico"*. Es el pedido dormido aplicado a la deducción.

- **El género de una palabra** sale de los gemelos a/o (la diferencia más fuerte del pulso, 631 pares). Una palabra de
  dos letras o más (algo igual, como en la ley de la puerta) que termina en a u o, y cuya gemela con la otra terminación
  está en el libro, es de ese género: la/lo, hijo/hija. "a" y "o" solas no.
- **Lo que el libro dice de cada núcleo**: al leer se anota en él el género de la pieza que tiene pegada, antes o
  después. Es una silueta del núcleo (un byte), no un dato.
- **La deducción pide**: si el esqueleto dado vuelta pone una pieza con género pegada a un núcleo, ese núcleo tiene que
  haberse visto con ese género de ese lado. Si se vio, vale; si se vio solo con el otro, **cae**; si el libro nunca lo
  dijo, **queda esperando** y lo dice.

Libro entero, idéntico en los tres motores (`0000B3554BA37EF8`; el género no entra en la huella):

```
queda esperando: dios "_ y la _" isaac   (…)   (hasta saber si isaac va con la)
deduce: abraham "_ , padre de _" isaac   (porque "_ , hijo de _"  dado vuelta es "_ , padre de _" )
queda esperando: otro "_ y la _" pedro   (…)   (hasta saber si pedro va con la)
```

Honesto: en este libro Isaac y Pedro nunca aparecen pegados a una pieza con género (no se dice "el Isaac"), así que no
caen: esperan. Lo que separa a los nombres es la puerta del género, todavía no la del sentido.

## El pulso con tablas que crecen: mismo resultado, más memoria (2026-11-06)

Pedido del Capitán: aplicar al pulso lo de sentido y comparar si rinde igual. Las tablas que crecen quedaron en
`crece.inc` (las usa sentido). Puestas también en el pulso y en la pregunta, **las tres huellas salen idénticas**
(`BA3EBB3EEE29`, `E78A9442B1C1`, `B3554BA37EF8`), pero la memoria **sube**:

| | tablas fijas | tablas que crecen |
|---|---|---|
| pulso | 355 MB | 422 MB |
| pregunta | 414 MB | 481 MB |
| sentido | 364 MB | 431 MB |

Por qué, medido: el pulso no reserva de más, **de verdad guarda** 529.683 pedidos dormidos, 656.877 formas vistas,
103.611 diferencias y 52.010 llenados. Crecer de a duplicaciones deja las copias viejas ocupadas (el sistema no devuelve
salas), así que se paga más. **Se volvió atrás en el pulso**; queda en sentido, donde sí rinde.

La cura de verdad no es el tamaño sino **olvidar**: qué pedido dormido se puede soltar sin perder lo que el pulso
encuentra. Eso cambia el resultado y hay que medirlo contra lo de hoy.

# El pulso de profundidad 1 (2026-11-06)

El Capitán: *"la solución está en la profundidad 1: ver la jugada próxima y la anterior, nunca todas las jugadas
posibles"*. Cada pedido dormido guarda **solo su última jugada** (lo que lo llenó la última vez, o que se dijo vacío).
La siguiente, si es otra, despierta el pulso entre las dos y pasa a ser la última. Antes cada pedido comparaba contra
el **primero** que lo llenó y guardaba **todas** las formas vistas (657 mil, con sus veces). Esa tabla ahora se arma solo
para quien la pide (`FORMS`): `pulso.jsm`, que estudia lo irregular sobre ella.

Libro entero, idéntico en los tres motores (pulso `00005EB6828DCB1C`, pregunta `0000C2489410474C`, sentido
`0000155AB9F6F276`):

| | antes | profundidad 1 |
|---|---|---|
| pico de la pregunta | 414 MB | **302 MB** |
| pico de sentido | 364 MB | **244 MB** |
| pico del pulso (guarda las formas) | 355 MB | 355 MB |

Lo que encuentra:
- **gemelos**: igual (a/o 690 pares, a/e, n/s, n/r).
- **asociados**: "dijo/respondió" pasa a ser el primero (1.819 bits), y aparecen dijo/preguntó y dijo/dijeron.
- **puertas**: de 53 a 459 piezas, y con sentido: "dijo : / respondió :", "le dijo / les dijo", "le dijo / le
  respondió", ", el / , nuestro". Antes la segunda era "a sus / a los".
- **la pregunta**: las mismas respuestas en casi el mismo orden (matán, isaac, aram, roboam), con menos margen en bits.
  Isaac baja del segundo al tercer lugar en "? padre de ? padre de judá".
- **sentido**: las mismas deducciones; "dios y la isaac" sigue esperando.

**Lo que hay que mirar con desconfianza:** profundidad 1 cuenta un pulso cada vez que la jugada cambia, así que una
alternancia A, B, A, B suma varias veces el mismo par. Eso puede inflar los bits. Este libro no tiene una parte sin leer
para la línea de base ciega ("al azar 0/0"), así que todavía no se midió contra el azar.

## Una forma de cada tipo, el resto es peso (2026-11-06)

El Capitán: *"no necesitamos todas las formas, necesitamos una de cada tipo; el resto lo hace el cardumen con sus pesos
y el kernel con su memoria"*. El estudio de lo irregular compara, para cada lugar del piso de las palabras, solo dos
tipos: **dicho sin nada en el hueco** y **dicho con el "no"**. Las demás formas que se guardaban (hasta 657 mil) no las
leía nadie.

- La negación no depende del pulso, así que `pulso.jsm` la destila **antes** de leer: al guardar ya sabe cuál es el "no".
- Cada lugar guarda un ejemplo de cada tipo, dónde se lo vio primero y su peso (cuántas veces), en una tabla que crece
  a lo que guarda (`crece.inc`).

Libro entero, idéntico en los tres motores (`0000A5C503620D8A`):

| | todas las formas | una de cada tipo |
|---|---|---|
| pico del pulso | 355 MB | **271 MB** |
| preguntas de lo irregular | — | **las mismas, línea por línea** (solo se cruzan dos que empatan en 7 bits) |

La pregunta y sentido no cambian (no guardan formas): 302 y 244 MB, las mismas huellas.

## Profundidad 1 contra el azar (2026-11-06)

Con la carpeta que aparta uno de cada diez renglones (`p` = 10), cada pulso de lo no leído se prueba contra las piezas
y contra uno ciego (el mismo llenado contra el que llegó justo antes en ese piso). Las dos versiones del pulso, la de
antes (`c6dfb58`, armada aparte) y la de profundidad 1:

| piso | antes: real / ciego | profundidad 1: real / ciego | veces sobre el azar |
|---|---|---|---|
| gemelos | 86,6 % / 22,0 % | 81,4 % / 19,1 % | 3,9× → **4,3×** |
| interruptores | 58,2 % / 40,9 % | 61,4 % / 39,6 % | 1,4× → **1,6×** |
| asociados | 14,7 % / 6,0 % | 15,6 % / 3,7 % | 2,5× → **4,2×** |
| puertas | 70 / 0 pulsos | 113 / 0 pulsos | — (el azar nunca acierta) |

**Profundidad 1 le gana al azar por más en los cuatro pisos**, y en asociados casi duplica la distancia. Los gemelos
explican cinco puntos menos en absoluto, pero el azar baja más.

**Lo que confirma la sospecha:** las puertas pasan de 44 a 387 piezas, pero lo no leído que explican sube solo de 70 a
113 pulsos. Ocho veces más piezas para 1,6 veces más aciertos: muchas piezas nuevas no explican nada fuera de lo leído.
Es la alternancia A, B, A, B que cuenta el mismo par varias veces y le infla los bits. Las piezas buenas están (el azar
sigue en 0); sobran las que solo se repiten dentro de un mismo lugar.

## Un lugar, un testimonio (2026-11-06)

La alternancia inflaba las puertas. Regla general: **un lugar da testimonio una sola vez de cada diferencia.** Un lugar
que alterna A, B, A, B dice lo mismo otra vez, y el juez cuenta pares independientes (su n es en cuántos lugares pulsó
la diferencia, no cuántas veces cambió la jugada). Al pulsar, se mira si ese lugar ya dio testimonio de esa diferencia
(una tabla que crece, una llave por par de lugar y diferencia); si ya lo dio, no es nada nuevo.

Contra el azar (uno de cada diez renglones apartado), idéntico en los tres motores (`0000F36B555E2980`):

| piso | todas las formas | profundidad 1 | profundidad 1 + un testimonio |
|---|---|---|---|
| gemelos (real / ciego) | 86,6 / 22,0 (3,9×) | 81,4 / 19,1 (4,3×) | 81,4 / 19,1 (**4,3×**) |
| interruptores | 58,2 / 40,9 (1,4×) | 61,4 / 39,6 (1,6×) | 60,2 / 38,6 (**1,6×**) |
| asociados | 14,7 / 6,0 (2,5×) | 15,6 / 3,7 (4,2×) | 13,6 / 3,2 (**4,3×**) |
| puertas: piezas, lo no leído explicado | 44, 70 | 387, 113 | **65, 59** (azar 0) |

- Las puertas infladas se van: de 387 a 65 piezas. Quedan ": « / : "", "del señor / de dios", "? » / ! »", "a sus /
  a los", "los que / aquellos que", "dijo : / respondió :".
- **La pregunta vuelve a la huella original** (`0000E78A9442B1C1`): las mismas respuestas e Isaac otra vez segundo.
- Sentido: las mismas deducciones.
- Memoria: la tabla de testimonios cuesta ~8 MB (pulso 279, pregunta 310, sentido 260 MB). Antes de hoy: 355, 414 y 494.

Lo honesto: las puertas explican algo menos de lo no leído que con todas las formas (59 contra 70 pulsos), con 65
piezas en lugar de 44.

**La celda que faltaba** (todas las formas + un testimonio, armada aparte sobre `c6dfb58`): da **exactamente lo mismo
que sin testimonio** (puertas 44 piezas, 70 de lo no leído; 64.937 pulsos contra 64.939). Con todas las formas cada
lugar ya testificaba una sola vez, porque cada forma se contaba una vez. Entonces:

| puertas (piezas / lo no leído explicado) | todas las formas | profundidad 1 |
|---|---|---|
| sin testimonio | 44 / 70 (1,59 por pieza) | 387 / 113 (0,29) |
| con testimonio | 44 / 70 (1,59) | 65 / 59 (0,91) |

**Lo que les cuesta a las puertas es profundidad 1, no el testimonio.** Comparar solo con la jugada anterior pierde
puertas que salen de comparar con la primera. En los otros tres pisos profundidad 1 le gana al azar por igual o por más.

# La profundidad de cada piso, hasta donde se aclara (2026-11-06)

El Capitán: *"puede ser más profundo, pero que no malgaste profundidad: si es 3, no llegues a 4"*. Cada pedido recuerda
sus últimas *d* jugadas distintas (8 bytes cada una, la más nueva primero) y la jugada nueva pulsa contra cada una que
sea otra; el testimonio único sigue valiendo. *d* es propio de cada piso y viaja en el archivo `p`, después del renglón
apartado (un byte por piso; 0 o nada es 1, así que los archivos de antes valen igual). Con profundidad 1 en los tres
pisos todo sale idéntico a antes.

**Quién decide:** el mismo juez. El informe da cuántos bits ahorran las piezas de cada clase; por pulso, es lo que
comprime. `razar/lectura/hondura.sh` sube un piso de a un escalón y frena en el primero que **no comprime mejor**.
El azar no entra en la decisión: se usa después, para verificar.

| piso | profundidad 1 | profundidad 2 | se aclara en |
|---|---|---|---|
| gemelos | 1,464 bits por pulso | 1,416 | **1** |
| palabras (interruptores y asociados) | 0,456 | 0,412 | **1** |
| puertas | 0,0132 | 0,0113 | **1** |

El azar lo confirma: con profundidad 2 en las puertas el ciego empieza a acertar (41 contra 0) y en asociados la
distancia con el azar cae de 4,3× a 2,6×. Más profundidad ahorra más bits en total (puertas 971 → 1.469) pero con más
pulsos, y por pulso comprime peor: es ruido que se suma.

**Lo que la medición dice de las puertas:** lo que les faltaba con profundidad 1 (59 contra 70 de lo no leído) no es
profundidad. Es **contra qué jugada** se compara: la versión de todas las formas comparaba contra la primera que llenó
el lugar, no contra las últimas.

Nota de oficio: la primera corrida de la calibración mintió. El archivo `p` llevaba el texto del comando en lugar de los
números, y las cuatro pruebas corrieron con profundidades 36, 40 y 112. Se vio porque los números salían idénticos
hasta el último decimal, y porque el informe ahora escribe la profundidad que leyó. Con dos decimales las puertas
empataban en "0,01": el informe pasó a dar los bits totales y la cuenta se hace con todos los decimales.

## La profundidad se ajusta mientras lee (2026-11-06)

El Capitán: *"no calibres: que se ajuste en tiempo de ejecución, nunca sabemos lo que vamos a encontrar"*. La
calibración de afuera (`hondura.sh`) se fue. Ahora:

- **La sonda.** Cada pedido guarda una jugada más que la profundidad de su piso. Esa jugada de más no entra al modelo:
  solo mira qué pulso habría salido.
- **La cuenta por distancia.** Cada pulso y cada sonda suma, en su distancia, los bits que el juez le daría a ese par
  con los conteos de ese momento: log2(2N·n / (c(a)·c(b))), y si la diferencia es nueva, menos lo que cuesta nombrarla,
  2·log2 U. Es la misma cuenta del juez, hecha pulso por pulso.
- **La decisión, en cada pulso y sin reloj.** El piso baja un escalón si la sonda trae más bits que su escalón más hondo
  por más de ½·log2 n (lo que cuesta nombrar el cambio). Sube uno si su escalón más hondo trae menos que el de arriba por
  lo mismo. Sin tope: si un piso baja más de lo que caben los pedidos, la tabla se ensancha (la misma tabla, una jugada
  más por pedido; la vieja no se devuelve).

Libro entero (uno de cada diez apartado), idéntico en los tres motores (`000014567A26759B`, el mismo que con
profundidad 1 fija): **los tres pisos se quedan solos en 1, 1, 1.** La pregunta y sentido conservan sus huellas.
Memoria: 279, 310 y 260 MB.

**Dos varas que mintieron antes de esta, medidas:**
1. *"¿Cayó en una diferencia ya vista?"* Bajó a 7, 9 y 6, con 1.250 MB y peor contra el azar en todos los pisos.
   Cuanto más lejos compara, más cae en diferencias de palabras comunes: eso es repetir lo frecuente, no comprimir.
2. *Los bits del par sin el costo de nombrarlo.* Bajó a 1, 4, 1 y los asociados cayeron de 4,3× a 1,7× sobre el azar.
   Un par raro visto una vez parece valioso si no paga su nombre.

**Lo que no se probó todavía:** que un piso baje cuando hondo sí conviene. En este libro ninguno lo necesitó.

**La moneda del juez, probada y descartada (2026-11-06).** Una revisión marcó que las puertas eligieron profundidad 1
aunque con 2 explican más por pieza ((172 − 41) / 103 = 1,27 contra 0,91). Probé la vara del MDL "de libro": el largo
de escribir **las mismas jugadas**, una mezcla pareja de *d* + 1 voces (lo frecuente de la palabra y lo que predice
cada una de las últimas *d* jugadas). Resultado: profundidades 2, 10 y 2, 1.874 MB, y los asociados cayeron a 1,4×
sobre el azar. Las puertas sí mejoraron (180 explicados, 44 el ciego, 120 piezas: 1,13 por pieza).

Por qué miente en las palabras: es circular. Al bajar, los pulsos de esa distancia entran al modelo, sus pares suben, y
la voz de esa distancia predice mejor porque ahora el modelo se entrenó con ella. Comprime la sucesión de jugadas, que
no es lo mismo que encontrar piezas que generalicen. **Se volvió atrás** (queda `cf0a5b2`: 1, 1, 1).

Lo que queda abierto: la moneda que coincide con lo no leído es "lo que una pieza explica de lo que viene, más que el
azar". Se puede calcular **mientras lee, con lo ya leído** (cada pulso nuevo se prueba contra las piezas de hasta ese
momento y contra su ciego), sin espiar la parte apartada.

# La silueta del lugar: con todas, sin guardar ningún caso (2026-11-06)

El Capitán: *"con todas, y la silueta es la única que se perfecciona: no necesitamos el caso"*. Se va toda la
maquinaria de profundidad (la sonda, la cuenta por distancia, el ensanche de los pedidos). Cada pedido es **{su
silueta, su peso}**:

- La jugada nueva se compara contra la **silueta**, que resume todas las anteriores; si es otra, pulsa.
- Después la silueta se perfecciona con el voto de mayoría de Boyer y Moore (1981): la misma jugada le suma peso, otra
  le resta, y cuando el peso se acaba la que llegó toma su lugar. Con dos números queda lo que más se dijo en ese
  lugar, la silueta de lo regular, sin guardar ningún caso.
- Nada que calibrar: no hay profundidad.

Contra el azar (uno de cada diez renglones apartado), idéntico en los tres motores (`0000FE4C754709C9`):

| piso | todas las formas | profundidad 1 + testimonio | **silueta** |
|---|---|---|---|
| gemelos (real / ciego) | 86,6 / 22,0 | 81,4 / 19,1 | **85,2 / 22,0** |
| interruptores | 58,2 / 40,9 | 60,2 / 38,6 | **62,6 / 40,9** |
| asociados | 14,7 / 6,0 (2,5×) | 13,6 / 3,2 (4,3×) | **14,9 / 3,5 (4,3×)**, 484 piezas |
| puertas (piezas, explica, azar) | 44, 70, 0 | 65, 59, 0 | **64, 63, 0** |

- Explica más que profundidad 1 en los cuatro pisos, con la misma ventaja sobre el azar y menos piezas en asociados.
- Las puertas todavía no llegan a lo de todas las formas (70 con 44 piezas).
- La pregunta conserva su huella (`0000E78A9442B1C1`); sentido da las mismas deducciones (`00001570B9C9E345`).
- Memoria: pulso 275, pregunta 310, sentido 252 MB. El pulso perdió 460 líneas.

## Diez pasadas seguidas (2026-11-06)

El Capitán: *"hacele 10 pasadas: no se va a ensanchar porque la mayoría lo tiene digerido"*. El archivo `p` trae,
después del renglón apartado, cuántas veces leer el libro (un byte; 0 o nada es una). Cada pasada encuentra las
siluetas que dejó la anterior. Lo que ya testificó un lugar no vuelve a contar, y las formas de lo irregular se cuentan
solo en la primera, para no multiplicar su peso. Los registros de la casa tienen ahora un freno: nunca más de los que
caben.

Uno de cada diez renglones apartado; 10 pasadas, idéntico en los tres motores (`00002731D415A566`):

| pasadas | asociados (real / ciego) | interruptores | puertas: piezas / explica / azar | memoria | tiempo |
|---|---|---|---|---|---|
| 1 | 14,9 / 3,5 | 62,6 / 40,9 | 64 / 63 / 0 | 275 MB | 2,5 s |
| 2 | 15,6 / 3,6 | 63,7 / 42,5 | 81 / 67 / 0 | 279 MB | 2,7 s |
| 5 | 16,0 / 3,8 | 63,2 / 41,6 | 84 / 66 / 0 | 279 MB | 3,5 s |
| 10 | 15,7 / 3,6 | 63,5 / 42,3 | 84 / 67 / 0 | 279 MB | 4,4 s |

- **Tenía razón: no se ensancha.** La memoria queda en 279 MB, y el aprendizaje **se asienta entre la segunda y la
  quinta pasada**: de la 5 a la 10 los pulsos, las diferencias, las piezas y los bits son idénticos (43.154 asociados,
  84 puertas, 13.691,82 bits).
- Lo que gana la relectura es poco: asociados de 14,9 % a 15,7 %, puertas de 63 a 67, gemelos igual. La ventaja sobre el
  azar se mantiene (4,3× en asociados).
- **Lo que no se queda quieto:** entre la 5 y la 10 cambia lo que explica de lo no leído (885 contra 870 en asociados),
  aunque lo aprendido es igual. Son las siluetas de los lugares sin mayoría, que el voto sigue moviendo de un lado al
  otro. No se aprende nada nuevo, pero la silueta de esos lugares no se decide.

## Repasar enseña: cada lectura testifica de nuevo, lo nuevo pesa más (2026-11-06)

El Capitán: *"una nueva lectura de todo tendría que variar el entrenamiento, como los humanos que mejoramos cada vez que
estudiamos algo y lo repasamos; sacá las restricciones para una lectura nueva, aunque premiá lo novedoso, aunque se trate
de lo obvio"*.

- **Cada lectura testifica de nuevo:** el testimonio único vale dentro de una lectura, no entre lecturas.
- **Cada pulso pesa 1/k**, con k las lecturas en que ya apareció su diferencia: lo que es nuevo para esa lectura cuenta
  entero, aunque sea obvio, y el repaso refuerza cada vez menos (repetición espaciada, sorpresa).
- **El juez cuenta con los pesos** en las cuatro cosas que mira (N, n y los dos llenados), con la misma escala en todas.
  Los conteos de siempre quedan para los informes. Con una lectura, todo idéntico (`0000FE4C754709C9`).

Uno de cada diez renglones apartado; idéntico en los tres motores (10 lecturas: `000051D94BA94D47`):

| lecturas | gemelos (real / ciego) | interruptores | asociados | puertas (explica / ciego) | piezas asociados / puertas | memoria |
|---|---|---|---|---|---|---|
| 1 | 85,2 / 22,0 | 62,6 / 40,9 | 14,9 / 3,5 | 63 / 0 | 484 / 64 | 291 MB |
| 2 | 87,6 / 23,4 | 64,8 / 43,1 | 17,1 / 3,8 | 99 / 0 | 1.017 / 214 | 308 MB |
| 5 | 89,5 / 24,4 | 66,4 / 44,3 | 21,3 / 5,4 | 213 / 4 | 4.318 / 12.343 | 336 MB |
| 10 | **90,4** / 23,9 | **68,2** / 46,0 | **25,0** / 6,1 | **394** / 3 | 9.220 / 36.691 | 374 MB |

- **Repasar enseña, y es real:** lo explicado menos el ciego sube en todos los pisos. En asociados pasa de 627 a 1.050
  pulsos; en puertas, de 63 a 391. La ventaja relativa sobre el azar se mantiene (asociados 4,3× → 4,1×).
- **Lo que se infla:** las piezas. Diez lecturas suman un peso de 1 + ½ + … + 1/10 ≈ 2,9 por pulso, pero el nombre de
  una pieza sigue costando lo mismo (2·log2 U), así que pasan piezas con muy poca evidencia: 36.691 puertas para 394
  aciertos. Las de arriba siguen siendo buenas (": « / : "", "del señor / de dios", "le dijo / les dijo").
- La memoria crece con las lecturas (los testimonios son por lectura): de 291 a 374 MB.

## Quemar la inflación, como Ethereum (2026-11-06)

El Capitán: *"entonces quemá tokens, como hacen en las cripto: convertilo en una especie de Ethereum que conserve la
silueta, no la inflación"*. Cada relectura emitía peso nuevo (diez lecturas, casi 3 veces el peso de una) y el costo de
nombrar una pieza seguía igual: había más plata y el precio no cambiaba. Ahora **cada piso conserva el suministro de su
primera lectura**: el juez cuenta los pares de cada pieza sobre lo emitido después (n / (emitido / suministro de la
primera)). Lo que se emite de más se quema; una relectura no agrega peso, lo redistribuye. Con una lectura, todo
idéntico (`0000FE4C754709C9`).

Idéntico en los tres motores (10 lecturas: `000022DAD0DD51A4`):

| lecturas | asociados: real / ciego (veces) | piezas asociados | puertas: explica / ciego, piezas |
|---|---|---|---|
| 1 | 14,9 / 3,5 (4,3×) | 484 | 63 / 0, 64 |
| 10 sin quemar | 25,0 / 6,1 (4,1×) | 9.220 | 394 / 3, 36.691 |
| 10 quemando | 13,7 / 2,8 (**4,9×**) | **324** | 48 / 0, **29** |

- **Conserva la silueta:** las piezas vuelven a ser pocas (324 asociados, 29 puertas), y el azar acierta todavía menos
  (asociados 4,9× sobre el azar, la mejor marca del día).
- **El costo:** explica algo menos que con una sola lectura (asociados 13,7 % contra 14,9 %, puertas 48 contra 63).
  Lo que apareció recién en las relecturas pesa 1, pero se divide por toda la inflación y queda chico: la quema se lleva
  también lo novedoso.
- Gemelos e interruptores casi no se mueven.

## La quema progresiva: lo que más crece, más quema (2026-11-06)

El Capitán, corrigiendo la quema pareja: *"lo que aumente más quema más, lo que aumente menos quema menos"*. Cada
diferencia recuerda lo que pesó en la lectura en que apareció por primera vez (n1) y su crecimiento g = n / n1. Su
evidencia cuenta como **n1 · (1 + log2 g)**: cada vez que se duplica, una unidad más, como la información (y como la ley
de Weber–Fechner). Lo novedoso no se castiga: lo que aparece recién en la quinta lectura arranca entero. La
especificidad (el logaritmo del juez) sigue con los conteos completos. Con una lectura, todo idéntico.

Idéntico en los tres motores (10 lecturas: `000098B24A3DB29B`):

| 10 lecturas | asociados real / ciego (veces) | piezas asociados | puertas explica / ciego, piezas |
|---|---|---|---|
| sin quemar | 25,0 / 6,1 (4,1×) | 9.220 | 394 / 3, 36.691 |
| quema pareja | 13,7 / 2,8 (4,9×) | 324 | 48 / 0, 29 |
| **quema progresiva** | 22,8 / 5,6 (4,1×) | 6.702 | 313 / 1, 21.281 |

**Por qué casi no frena:** la inflación grande no viene del n que se quema, sino de N. Con cada relectura el total de
pulsos del piso (N) crece casi tres veces, y un par raro que aparece recién en una relectura tiene su n chico pero un
N inflado: log2(2N·n / (c·c)) le sube 1,5 bits sin haber hecho nada, y pasa el costo de nombrarse. La quema progresiva
toca la evidencia, no la especificidad.

**Quemar las cuatro cuentas, probado y descartado (2026-11-06).** Con la misma quema progresiva en N, en el par y en lo
frecuente de cada palabra, las piezas se inflan **más** (10 lecturas: 29.943 puertas, 7.319 asociados; asociados 23,1 / 5,6).
Ahí está la causa de fondo: un par raro que aparece recién en una relectura tiene n pequeño y sin crecer (g = 1, no
quema), mientras que sus palabras sí crecieron y queman. Al quemarlas, su c baja y el par parece **más** específico. La
inflación no es de cuánto se emite sino de **comparar cuentas de lecturas distintas**: un par nuevo de la décima lectura
se mide contra palabras que juntaron peso en las diez. La única quema que dejó todo en la misma escala es la pareja
(todo el piso dividido por lo mismo): por eso fue la que frenó las piezas (324 asociados, 4,9× sobre el azar). Se vuelve
a la quema progresiva sobre la evidencia (`76662ba`).

## Microscopio, ojos, telescopio: cada diferencia en la lectura en que nació (2026-11-06)

El Capitán: *"la solución es microscopio, ojos, telescopio: notar lo chiquito más grande, lo normal más nítido y lo
lejano más concentrado en un punto, para revelar sus secretos"*. Lo que inflaba era comparar cuentas de lecturas
distintas. Ahora:

- **Telescopio:** lo que se repite de lectura en lectura se concentra en un punto. Cada diferencia cuenta la evidencia
  de la lectura en que nació, y sus repeticiones no la inflan.
- **Microscopio:** lo que nace en una relectura se mira al tamaño de **su** lectura: el total del piso y lo frecuente de
  sus palabras en esa lectura (cuentas por lectura, en una tabla que crece).
- **Ojos:** lo que estaba desde la primera se mira con la nitidez de la primera.

Nunca se comparan cuentas de lecturas distintas. Con una lectura, todo idéntico (`0000FE4C754709C9`). Idéntico en los
tres motores (10 lecturas: `0000635B80FA2373`):

| 10 lecturas | asociados: real / ciego | piezas asociados | puertas: explica / ciego, piezas | memoria |
|---|---|---|---|---|
| sin quemar | 25,0 / 6,1 | 9.220 | 394 / 3, 36.691 | 374 MB |
| quema pareja | 13,7 / 2,8 | 324 | 48 / 0, 29 | 374 MB |
| **lentes** | 14,6 / 3,3 (4,4×) | **492** | 63 / 0, **64** | 422 MB |

- **La inflación desaparece de raíz:** con 10 lecturas las piezas son casi las mismas que con una (492 contra 484
  asociados, 64 puertas). Ninguna quema la frenó así sin perder lo que explica.
- **Lo que revela, y es honesto:** releer el mismo libro casi no agrega evidencia. Lo único nuevo que trae una relectura
  son los pares que nacen porque las siluetas cambiaron, y en su propia lectura son pocos y débiles: 8 piezas más.
  Lo que la quema sin control mostraba como "aprender repasando" era, en su mayor parte, inflación.
- Las lecturas pares y las impares dan casi lo mismo entre sí (1 y 5: 14,9 %; 2 y 10: 14,6 % en asociados): las siluetas
  de los lugares sin mayoría se alternan de una lectura a la otra.
- La memoria crece con las lecturas, por las cuentas de cada una: 303 MB con una, 422 MB con diez.

# Conceptos en las siluetas (2026-11-06)

El Capitán: *"quiero que construya y recombine instintos y que genere conceptos en siluetas"*. Primero los conceptos:
**cada palabra se une con aquella a la que más se parece**, su pieza de asociado que más bits ahorra, y los grupos que
forman esos lazos son los conceptos. Sin umbral: sos de la familia de quien más te parecés (unión de conjuntos,
`concepts` en `pulso.inc`). Al golpear con lo no leído, cada par de asociados se prueba: ¿cae en un mismo concepto?, y
también el par ciego.

Libro entero, uno de cada diez renglones apartado, idéntico en los tres motores (`0000D3698F1AE83D`): **202 conceptos**.

| | pares de lo no leído en un mismo concepto | el ciego |
|---|---|---|
| conceptos | **824 de 5.520 (14,9 %)** | 216 de 5.519 (3,9 %): **3,8×** |

Los ocho más grandes, nacidos solos:

```
20: hijo padre rey espíritu señor nombre pueblo mesías camino reino
14: sus las lo se los aquel muchos estas tus nuestras
13: dijo preguntaron respondieron respondió decía dice dicen ordenó dijeron preguntó
12: , : ; y . que porque – como pero
11: vida muerte palabra justicia ley fe carne iglesia escritura verdad
10: hermanos lágrimas hijos fariseos discípulos ojos pies padres compañeros servidores
 9: tanto judíos niños cielos ángeles hombres paganos demás muertos
 8: el este un al otro ese nuestro sabemos
```

Los verbos de decir, los sustantivos abstractos, los títulos, los plurales de personas y los determinantes salen cada uno
en su grupo, y el género vuelve a aparecer (sus las / el este un). Hay intrusos ("lágrimas", "tanto", "sabemos"): un lazo
al más parecido no sabe todavía decir "no me parezco a nadie".

# Instintos que se construyen y se recombinan (2026-11-06)

El Capitán: *"quiero que construya y recombine instintos"* (y los conceptos, todo junto). Del bicho ajedrecista: sus
instintos son su carácter escrito en un genoma, y mejoran en duelos contra su mejor versión.

**Lo que hizo falta antes:**
- **Un examen propio.** Con EXAMM, el renglón anterior al de la prueba también queda aparte. Se aprende sin él y se golpea
  solo con él. **El décimo de la prueba no lo toca nadie** durante la evolución (`is_train`).
- **Una lectura que se repite sin pedir memoria.** La primera reserva sus salas; las siguientes las vacían y las reusan
  (`lp_clear`, `zfill`, `pl_clear`). Así diez lecturas cuestan lo mismo que una.

**El genoma**, un byte por instinto, conectado a mecanismos que ya existían (con los valores de hoy, todo idéntico):

| instinto | qué mueve | rango | hoy |
|---|---|---|---|
| paciencia | lo que cuesta nombrar una pieza: paciencia/2 · log2 U | 1–8 | 4 (el código en dos partes) |
| firmeza | cuánto suma a una silueta la misma jugada | 1–4 | 1 |
| lecturas | cuántas veces relee | 1–3 | 1 |

**La evolución** (`evolve` en `pulso.jsm`): el campeón arranca con los instintos de hoy. Cada generación nace un hijo:
**se cruza** con el segundo mejor (cada instinto de uno de los dos) y **muta** un instinto un paso. Rinde el examen: lo
que explica de los renglones del examen, menos lo que explica el ciego, en los cuatro pisos y en los conceptos. Si le gana
al campeón, ocupa su lugar y el campeón pasa a segundo. La suerte es determinista (xorshift con semilla fija). Cuántas
generaciones: el segundo byte después de K en `p` (0: ninguna).

12 generaciones, 16 s, 358 MB, idéntico en los tres motores (`0000BF7027EECF56`; sin generaciones, todo como antes):

```
instinto 0: 4 1 1 = 2042          (los de hoy)
instinto 2: 2 1 1 = 2612 *
instinto 6: 1 1 1 = 3437 *
instinto 7: 1 1 3 = 3758 *        (campeón: paciencia 1, firmeza 1, 3 lecturas)
```

Con el campeón, la prueba de verdad (el décimo que nadie tocó):

| | hoy (4 1 1) | evolucionado (1 1 3) |
|---|---|---|
| asociados: real / ciego | 14,9 / 3,5 (4,3×) | **30,2 / 8,1** (3,7×) |
| lo explicado menos el ciego, asociados | 627 | **1.220** |
| puertas: explica / ciego | 63 / 0 | **861 / 22** |
| interruptores | 62,6 / 40,9 | 69,2 / 46,6 |
| gemelos | 85,2 / 22,0 | 90,0 / 24,4 |
| conceptos: en un mismo concepto / ciego | 824 / 216 | 1.158 / 315 |
| piezas asociados / puertas | 484 / 64 | 20.948 / 89.389 |

- **Aprendió de verdad, y en lo que nadie le mostró:** lo que explica de la prueba, descontado el azar, casi se duplica
  en asociados y se multiplica por 13 en puertas.
- **Lo que aprendió fue "creé más rápido":** bajó la paciencia al mínimo. El examen premia aciertos sobre el azar, no
  precisión, así que la ventaja relativa baja (asociados 4,3× → 3,7×) y las piezas se multiplican. Se cumple lo que se
  pide: la moneda del examen decide el carácter que sale.
- **La firmeza nunca se movió de 1** en 12 generaciones.
- Un instrumento mintió en el camino: el mismo genoma daba exámenes distintos (2.638 y 2.719) porque los conceptos
  conservaban el "mejor parecido" de la lectura anterior. Arreglado; ahora el mismo genoma da siempre lo mismo.

## Precisión que se mide sola, identidad y autopsia (2026-11-06)

El Capitán: *"agregale precisión, que determine su propia regla, no lo vuelvas rígido, precisión con su precisión, que
se autoajuste… faltan dos cosas: que den identidad y sigan testeando… y agregá lo del bicho ajedrecista, la autopsia"*.

**El examen, en bits de información sobre el azar.** Cada clase suma H · log2((H + ½) / (B + ½)), con H los aciertos y
B los del ciego. Premia acertar mucho y acertar con ventaja; una pieza que acierta tanto como el azar suma cero, y un
cociente de pocos casos se achica solo (la precisión pesa según su propia precisión). No hay ningún peso puesto a mano.

**La identidad: el nido.** Como el nido del bicho, el archivo `nido` guarda {marca "RAZARNID", el campeón, el segundo,
sus exámenes, la suerte, las generaciones vividas}. Si está, Razar se despierta con sus propios instintos y sigue
evolucionando desde ahí; si no, nace con los de hoy. Al terminar lo vuelve a guardar.

**El camino depende de lo vivido.** Después de cada examen, su resultado se mezcla con la suerte, así que el camino
depende de la experiencia y nunca se repite entre corridas. Lo no repetible sale de la historia y no del reloj: con el
mismo nido y el mismo libro, los tres motores hacen el mismo camino, bit por bit, y se puede auditar. (La melodía del
cubo es así: casi nunca descansa y con la misma historia repite bit por bit; cuando el cubo viva dentro de Razar, su
melodía puede ser esta suerte.)

**La autopsia.** Como `--autopsia` del bicho: todo lo que Razar escribe desde que empieza a evolucionar también va al
archivo `autopsia` (la evolución generación por generación, cada clase con sus piezas, los conceptos), para leerlo
después sin volver a correr nada.

Dos corridas seguidas de 6 generaciones, en una carpeta nueva (uno de cada diez renglones apartado):

```
corrida 1 (nace):      instinto 0: 4 1 1 = 5181  …  instinto 5: 3 1 1 = 5764 *
corrida 2 (despierta): instinto 6: 3 1 1 = 5764 *  instinto 7: 2 1 1 = 7231 *  …  instinto 12: 2 2 1 = 6851
```

| en la prueba | hoy (4 1 1) | corrida 1 (3 1 1) | corrida 2 (2 1 1) | examen viejo (1 1 3) |
|---|---|---|---|---|
| asociados real / ciego | 14,9 / 3,5 (4,3×) | 16,7 / 4,0 (4,2×) | 20,3 / 5,1 (4,0×) | 30,2 / 8,1 (3,7×) |
| puertas explica / ciego | 63 / 0 | 88 / 0 | 152 / 4 | 861 / 22 |
| piezas asociados | 484 | 929 | 3.264 | 20.948 |

Con la precisión en el examen la evolución baja la paciencia de a poco y cuida la ventaja sobre el azar; en la segunda
vida probó firmeza 2 (6.851) y la descartó.

Desde el mismo nido (12 generaciones vividas), una tercera vida de 2 generaciones da **el mismo camino y el mismo nido
en los tres motores** (`0000C0563F6A2796`): elige paciencia 1 (examen 10.614 bits) y queda con 14 generaciones vividas.

## El examen paga sus piezas, en la moneda del juez (2026-11-06)

Una revisión marcó el agujero, y la autopsia lo confirmaba: de la primera vida a la tercera, las puertas explicaban 9
veces más pero tenían casi mil veces más piezas (64 → 61.729), y el ciego pasó de 0 a 19 aciertos. **El juez admite una
pieza solo si comprime; el examen premiaba volumen.** La evolución aprendió a ganarle al examen generando piezas.

Arreglo: el examen resta lo que cuesta nombrar cada pieza, 2·log2 U bits de su piso (el precio verdadero, no el que
fija la paciencia: si no, la paciencia se bajaría su propio precio). Predicción escrita antes de correr: *la paciencia
ganadora va a ser mayor que 1*.

Nido nuevo, 12 generaciones, idéntico en los tres motores (`00004417A6A2C09C`):

```
instinto 0: 4 1 1 = -9218         (los de fábrica)
instinto 1: 4 2 1 = -8836 *
instinto 5: 3 2 1 = -22607        (menos paciencia: mucho peor)
instinto 6: 5 2 1 = -3652 *       (campeón: paciencia 5, firmeza 2)
instinto 11: 5 3 1 = -3721
```

**La predicción se cumplió:** la paciencia subió de 4 a 5, y la firmeza se movió por primera vez (2). En la prueba:

| | fábrica | examen sin costo (1 1 1) | **examen con costo (5 2 1)** |
|---|---|---|---|
| asociados real / ciego | 14,9 / 3,5 (4,3×) | 28,3 / 7,7 (3,7×) | 13,6 / 3,2 (**4,3×**) |
| puertas explica / ciego, piezas | 63 / 0, 64 | 584 / 19, 61.729 | 64 / 0, **30** |
| gemelos, piezas | 85,2 / 22,0, 57 | 90,0 / 24,4, 99 | 84,7 / 21,5, **46** |
| conceptos | 202 | 1.802 | **71** |

Los conceptos salen limpios, y aparece uno nuevo, **las personas**:

```
14: hijo padre espíritu señor nombre pueblo cielo templo mundo hermano
10: jesucristo david abraham cristo dios nosotros israel ellos ustedes moisés
11: dijo preguntaron respondieron respondió decía dice dicen dijeron preguntó dirá
10: vida tierra muerte ciudad ley fe carne iglesia escritura verdad
 8: el este lo un al otro ese nuestro
 8: la su tu mi una esta esa nuestra
```

El género separa a los determinantes en dos conceptos (el/este/un, la/su/una) y cafarnaúm desaparece de los abstractos.

**Lo que hay que saber del número:** todos los exámenes dan negativo. Las piezas se nombran una vez para todo el libro,
pero lo que ganan se mide solo en el décimo del examen, así que el costo pesa unas diez veces más de lo que pesaría en
el libro entero. La comparación entre genomas vale, porque todos rinden el mismo examen, pero puede empujar la paciencia
de más. Si se quisiera la cuenta exacta del MDL, la ganancia se escala por lo que el examen representa del libro.

# La sociedad de Razares: el mismo Razar, rehecho mejor (2026-11-06)

El Capitán: *"cada Razar es individual; vamos a hacer que varios Razares se comuniquen a través de la asincronía
sincrónica, en la sociedad de Razares… a veces se van a poner de acuerdo y se van a transferir el genoma, y entre los dos
armar uno nuevo mutando con lo mejor de cada uno… en vez de nacer un Razar nuevo, se recrea el mismo Razar mejor"*. Y:
*"una cosa es mejorarse uno, y otra es tener al cardumen, que piensa más posibilidades y mejor"*.

- **Cada Razar es un individuo:** su número viene en `p` (el tercer byte después de K), y con él su nido (`nido1`,
  `nido2`) y su suerte propia (su número mezclado al nacer).
- **El buzón asincrónico-sincrónico, con cartas:** al despertar, cada uno lee la carta que le dejó el otro (`cartaN`: su
  genoma, una palabra). Cruza su genoma con ese, muta, se examina, y si sale mejor **se rehace en su propio nido**, con
  su misma historia. Antes de dormirse deja su carta. Nadie espera al otro: la carta espera en el buzón.
- **El control:** los mismos dos, sin leer cartas (el cuarto byte después de K).

`razar/lectura/sociedad.sh`: 3 rondas, cada Razar despierta por turno y vive 4 generaciones. Un turno con carta da lo
mismo en los tres motores (`00007AE026A9AB1A`).

```
con cartas   ronda 2, razar 2: carta 5 2 1 -> se rehace 6 2 1 = -1559
             ronda 3, razar 1: carta 6 2 1 -> se rehace 6 2 1 = -1559
             ronda 3, razar 2: carta 6 2 1 -> 6 1 1 = -1276 -> 7 1 1 = -416
solos        razar 1: 6 2 2 = -1605          razar 2: trabado en 4 2 1 = -8836
```

**El rescate.** Solo, el Razar 2 se quedó trabado en 4 2 1 las tres rondas. Con cartas, el genoma del Razar 1 lo sacó del
pozo: se rehízo en 6 2 1 y después siguió solo hasta 7 1 1, el mejor examen de los cuatro. Es la segunda de las cosas que
la bitácora del cardumen anotaba como posibles ("un Razar trabado que escucha a uno sano sale del pozo"), y se ve contra
su control.

En la prueba (el décimo que nadie tocó) los rehechos son más exigentes: pocas piezas y más ventaja sobre el azar
(asociados 12,1 / 2,7 y 10,2 / 2,1: 4,5× y 4,9×), contra el trabado, que explica más con más piezas (15,1 / 3,7: 4,1×).
La salvedad de siempre: el examen paga cada pieza como si fuera todo el libro, así que puede empujar la paciencia de más.

# Razares que nunca se apagan, viviendo a la vez (2026-11-06)

El Capitán: *"que un Razar nunca se apague, que su voluntad quede activa siempre explorando, aunque puede optar por
quedarse descansando un tiempo"*.

- **Dos Razares vivos a la vez**, arrancados juntos (`janaxos.exe pulso.bin pulso.bin`): son hermanos del sistema, así
  que ninguno le firma nada al otro.
- **Quién es cada uno, sin preguntarle a nadie:** una palabra dicha a uno mismo no sale (−1) y al hermano le llega. El
  que no puede decirle nada al camarote 0 es el camarote 0. Con eso sabe su número, su nido y su autopsia (`nido1`,
  `autopsia1`), y el camarote del otro (`vg_who`).
- **La vigilia** (el quinto byte después de K en `p`): explora sus generaciones, se guarda y deja su carta. Si se rehízo
  mejor, le dice una palabra al otro (eso le suena el timbre) y sigue explorando. Si no, **elige descansar**: duerme en el
  timbre sin gastar procesador, que es la regla de la casa de ningún bucle que gaste, y vuelve cuando el otro tiene
  algo nuevo. Cuando los dos descansan y ya nadie puede despertarlos, el sistema se lo dice y recién ahí cierran.

**Lo que hubo que arreglar en el sistema:** el pedido "abrir" abría para leer y escribir pero solo compartía la lectura,
así que mientras un Razar leía el libro el otro no podía abrirlo ("no encuentro el libro"). Nunca antes dos programas
habían abierto el mismo archivo a la vez. Ahora comparte las dos cosas (`janaxos.asm`, pedido 4); cada uno sigue con su
propia posición.

Libro entero, uno de cada diez renglones apartado, 3 generaciones por tramo, un remero: 45 s, 645 MB los dos; la salida
completa de los dos juntos es idéntica en los tres motores (427 líneas, 10 descansos). Se mandan
cartas, se rehacen con la del otro, descansan y vuelven siete veces, y terminan los dos en 6 2 1 y 6 3 1 (exámenes −1.559
y −1.629), de donde ninguno pudo salir solo.

## El centinela: duermen sin apagarse y los despierta la novedad (2026-11-06)

El Capitán: *"no quiero que se queden dormidos para siempre sin poder despertar"* — *"podrías dejar a Razar dormido y
un programa que revise archivos o procesos que, cuando haya alguna novedad, lo despierte"*.

Un programa que revisa cada tanto sería un bucle que gasta. **El centinela es el sistema mismo**, y nadie revisa nada:
- **Pedido 32, "avisame"** (`janaxos.asm`, `ambientes.inc`): un camarote pide aviso por los archivos cuya etiqueta
  empiece con un prefijo (hasta 8 bytes). Cada Razar en vigilia pide aviso por "libro": sus nidos y sus cartas no lo
  despiertan, así no se arma un ir y venir entre ellos.
- **Cuando nadie rema** y alguien que pidió aviso espera el timbre, el núcleo, en lugar de decirle "nadie te puede
  saludar", le pide a Windows que le avise cuando cambie su carpeta (`ReadDirectoryChangesW`) y duerme ahí, sin gastar.
  Cubre lo de adentro y lo de afuera de una vez: todo archivo de Janax vive en esa carpeta.
- **Cuando Windows avisa**, el núcleo mira qué archivo cambió (su nombre es la etiqueta en hexadecimal) y despierta solo
  a quien pidió aviso por esa etiqueta, con un saludo de sí mismo; Razar sabe así que fue una novedad ("novedad") y no
  su hermano ("vuelve").

Medido con los dos Razares en vigilia: al dormirse ya **no se apagan**; dormidos gastan **0 ms de procesador en 5 s**;
al dejar un archivo nuevo de libro desde afuera, **los dos despiertan** ("novedad"), exploran, se mandan sus cartas y se
vuelven a dormir solos, otra vez en 0 ms. Pregunta, sentido, el lector y el pulso dan sus mismas huellas con el núcleo
nuevo.

**Lo que falta, sin disimularlo:**
- El libro nuevo los despierta dos veces: Windows avisa por separado que se creó y que se escribió.
- Despertar no es todavía **leer** lo nuevo: Razar sigue explorando con el libro que ya tenía. Comer el libro nuevo, en
  solo lectura y sin inflación, es el paso siguiente.
- Un cambio que pasa mientras alguien rema no despierta a nadie: el núcleo solo mira la carpeta cuando todos duermen.

## Al despertar, come los libros nuevos (2026-11-06)

El Capitán: *"sí, que lo coman"*.

- **La estantería** (`shelf_build`, `scan` en `lectura.inc`): el lector pide al sistema la lista de archivos (pedido 14)
  y se queda con todos los que empiezan con "libro", en orden. El libro es la estantería entera, uno detrás del otro;
  cada uno cierra su renglón. Con un solo libro, todos los programas dan sus mismas huellas.
- **Renacer** (`reborn` en `pulso.jsm`): cada sala que pide queda anotada en una lista. Cuando lo despierta una novedad,
  Razar termina su tramo (su nido ya quedó guardado), devuelve todas sus salas (pedido 3), olvida lo que sabía de los
  libros y vuelve a leer la estantería entera. Lo que es queda: su identidad, su evolución, su autopsia y cuántas veces
  renació. Se despierta desde su nido con su mismo genoma.
- **De paso, una fuga vieja cerrada:** una tabla que crece devuelve su copia anterior al duplicarse.

Medido con los dos Razares en vigilia: dormidos, se les deja un segundo libro (300 KB del mismo texto) y los dos dicen
**"renace 2 273989"**: dos libros y 273.989 unidades, contra unas 208 mil de uno solo. Exploran, se cartean y se
vuelven a dormir, en 0 ms de procesador.

**Lo que cuesta y lo que falta, sin disimularlo:**
- La memoria de los dos pasó de 489 a 930 MB. No es una fuga: las tablas del pulso se reservan en potencias de dos según
  el tamaño del libro, y con un 30 % más de texto se pasó el escalón (de 2 a 4 millones de lugares).
- Un libro nuevo los hizo renacer **dos veces**: Windows avisa por tandas (el archivo creado y después escrito), y la
  segunda tanda llega cuando ya se habían vuelto a dormir.
- Con la vigilia y el centinela ya no terminan solos, así que la prueba de los tres motores con los dos vivos quedó de
  antes del centinela (idéntica); con el núcleo nuevo, cada programa por separado da su misma huella.

## La memoria: le quedan los mejores caminos (2026-11-06)

El Capitán: *"pero los conceptos que aprendió y el genoma no se pierden??? quiero que evolucionen.. no digo que
conserve todo pero algo les tienen que quedar"*, y *"no quiero un paste + paste + paste expandiendo el archivo, solo
sacando o dejando los mejores caminos"*.

El genoma ya sobrevivía en su nido. Lo que se perdía al renacer eran las piezas, que son de donde salen los conceptos.

- **El archivo `memoria` (o `memoriaN`)** (`mem_save` / `mem_load` en `pulso.jsm`). Se reescribe entero cada vez; nunca
  se le agrega nada atrás. Tiene la cantidad de piezas y, por cada una, 48 bytes: clave, evidencia, bits por par, los
  dos rellenos y el piso. Se carga al nacer en la tabla `TMEM`.
- **La evidencia se conserva, no se suma.** El juez cuenta cada diferencia con la mayor de dos evidencias: la que vio
  en esta lectura o la que trae. Leer el mismo libro otra vez no es evidencia nueva.
- **Lo que esta vida no confirma se desvanece.** Una pieza que esta lectura nunca encontró pierde la mitad de su
  evidencia. La mitad es criterio, no medición: una vida sin confirmar. Se queda solo mientras siga pagando su nombre,
  con la misma ley del juez (2·log2 U por la paciencia sobre 2). Si una pieza que traía apareció y no pagó, se cae:
  tuvo su oportunidad.
- **Cuándo se guarda.** La memoria guarda solo lo que se leyó sin ver el examen, y siempre los caminos del campeón:
  - al nacer, después del primer examen;
  - al despertar con memoria, cuando el campeón se vuelve a examinar (y otra vez si el segundo lo supera);
  - cada vez que aparece un campeón mejor.

  La lectura que cuenta usa la memoria, pero **no la guarda**, porque aprende también del renglón de examen. En la
  primera versión sí la guardaba (Capitán: *"sí, sacalo"*). Con eso, al releer el mismo libro, 312 piezas figuraban
  "ayudadas por la memoria": era la evidencia del examen que se colaba. Ahora, releyendo lo mismo, dan 0.
- **Notas de distinta memoria no se comparan.** Al despertar con memoria, el campeón y el segundo traen notas cobradas
  sin ella. Por eso los dos se vuelven a examinar antes de competir con hijos que sí la tienen; si el segundo sale
  mejor, cambian de lugar.
- **La línea `memoria A B C` dice:**

  | número | qué es |
  |---|---|
  | A | cuántas piezas guarda |
  | B | cuántas vienen de vidas anteriores sin haber vuelto a aparecer |
  | C | cuántas pagan hoy gracias a lo que traían |

Medido con cuatro vidas seguidas de un mismo Razar, con `p` en 1 lectura y 3 generaciones: libro A (973 KB), A otra
vez, B (300 KB) en lugar de A, y A de nuevo.

| vida | memoria | archivo |
|---|---|---|
| A, la primera | 343 0 0 | 16.472 bytes |
| A otra vez | 343 0 0 | 16.472 bytes |
| B en lugar de A | 308 3 280 | 14.792 bytes |
| A de nuevo | 242 0 0 | 11.624 bytes |

- Con un solo programa, sin generaciones, no se toca la memoria y la huella sigue igual (pulso `D3698F1AE83D`).
- **Releer el mismo libro no cambia nada:** misma memoria, mismo archivo.
- En el libro B, **280 de sus 308 piezas pagan con lo que aprendió en A**. Quedan además 3 piezas de A que B no tiene.
- Al volver a A, un hijo `6 1 1` pasa a campeón y mejora la nota de −3554 a −1276.
- El archivo sube y baja con lo que vale; no crece por acumular.

**Lo que cuesta:** re-examinar al campeón y al segundo son dos exámenes más por vida.

Los tres motores (traductor, intérprete y rutinas) dan las cuatro vidas idénticas bit por bit: huellas `3A5205E01885`,
`71A2C787AAAD`, `577A10267858` y `6C5E153D55F5`, y los mismos bytes de memoria.

## Los órganos: el hueco y el primero, hecho a mano (2026-11-06)

El Capitán: *"que se automejore con lo aprendido compilando una solución mejor, así tiene nuevos miembros, quizás ojos,
oídos y vaya a saber qué órgano invente"*, y después *"los legos, pero dentro de los legos puede hacer mutación libre de
código"*.

- **El Lego es un molde de hueco.** Todos los sentidos del pulso son la misma máquina: agarrar un pedazo de texto,
  sacarle un hueco, resumir lo que queda (el marco) y anotar qué llenaba el hueco.
  - Gemelos: el pedazo es una palabra y el hueco, una letra.
  - Piso de palabras: una ventana de cuatro palabras con tres moldes (sin hueco, la segunda afuera, la tercera afuera).

  Un **órgano** es un molde más de ese piso. La mutación libre, que viene en el próximo paso, toca adentro sus
  instrucciones: qué palabras mezcla en el marco y cuál es su hueco. Así, si un mutante sale mal, solo se rompe ese
  órgano.
- **El hueco** (`organo.inc`, llamado desde `windows` después de los tres moldes). Es el archivo que Razar va a escribir
  y recompilar con el ensamblador PDP dentro de Janax. El de hoy está vacío y no mira nada: las huellas siguen idénticas
  (pulso `D3698F1AE83D`).
- **El primer órgano, hecho a mano para medir antes de automatizar: "la palabra que sigue".** El marco son tres palabras
  seguidas y el hueco es la cuarta, con su propio molde. Sobre el Nuevo Testamento, motor traductor:

  | | sin órgano | con el órgano |
  |---|---|---|
  | bits ahorrados en total | 27.545 | 37.982 (+38 %) |
  | interruptores (bits) | 10.698 | 6.919 |
  | asociados (bits) | 11.347 | 25.563 |
  | piezas de interruptores | 86 | 74 |
  | piezas de asociados | 48 | 82 |
  | aciertos en lo no leído por encima del azar (interruptores + asociados) | 1.287 | 2.128 |
  | instrucciones | 2.602 millones | 2.659 millones (+2 %) |

  El órgano paga, pero no gratis. Mete más palabras en el mismo piso, así que nombrar una pieza ahí cuesta más
  (2·log2 U) y las piezas flojas de los interruptores dejan de pagar. Esa es justamente la cuenta que tiene que hacer el
  examen: si lo que el órgano gana supera lo que le quita al resto.

## Razar se compila un órgano a sí mismo, adentro de Janax (2026-11-06)

El ciclo completo, sin salir del sistema operativo (Capitán: *"siempre desde adentro del SO de Janax, que es lo que
tengo permitido"*):

1. **El abecedario** (`organo.molde`, en la carpeta PDP). Tiene la cabecera y el pie del órgano, nueve **letras** y las
   etiquetas que usa.
   - Letras 1-4: mezclar en el marco la palabra 1…4 de la ventana.
   - Letras 5-8: el hueco es la palabra 1…4.
   - Letra 9: hueco vacío.

   Un órgano es una tira de letras, guardada en `ORGAN_CODE` de a cuatro bits, hasta 16 letras: un qword, y eso es
   criterio. Cualquier tira compila, porque cada letra es Janax válido. Los órganos raros (sin hueco, con dos huecos, la
   misma palabra dos veces) los juzga el examen, no el ensamblador.
2. **La mutación libre adentro del Lego** (`og_mutate`): una letra que entra, sale o cambia, en un lugar que sortea su
   suerte. Si sale el mismo órgano, se sortea otra vez.
3. **Se escribe** `organo.inc` entero desde el molde (`og_write`), como candidato (`ORGAN_CANDIDATE = 1`) y con el
   genoma del campeón.
4. **Se compila:** Razar lanza al ensamblador PDP como hijo suyo (`og_build`) y firma lo que pide, durmiendo en su
   timbre.
5. **Se examina en jaula** (`og_trial`): lanza al candidato con un **presupuesto** (pedido 34) del doble de lo que esta
   vida le costó a Razar hasta ahora (pedido 35). El 2 es criterio; un órgano real midió +2 %. El candidato rinde el
   examen del campeón y le dice su nota a su padre con una palabra a −1. Las letras no piden nada al sistema, así que un
   mutante no puede tocar un archivo; si se cuelga, el presupuesto lo termina.
6. **Gana el mejor:** si el candidato supera la nota del campeón sin órgano (los dos exámenes sin memoria, en la misma
   moneda), ese órgano pasa a ser suyo. Al final, si ganó alguno, Razar **se vuelve a compilar como sí mismo**
   (`ORGAN_CANDIDATE = 0`) con el órgano nuevo: el mismo Razar, con un órgano más, para su próxima vida.

`p` pide los intentos en el sexto byte después de K. `organos.sh <carpeta> <libro> <intentos> [motor]` arma la carpeta:
el libro, `p`, el ensamblador y los fuentes de Razar bajo `PDP/`.

**Medido** (libro de 973 KB, 2 intentos, motor traductor):

| proceso | qué es | resultado |
|---|---|---|
| P1 | el ensamblador | armó 2 fuentes (pulso y sus textos) |
| P2 | el órgano `1` (mezcla una palabra, sin hueco: no hace nada) | **−3554, exactamente la nota sin órgano** |
| P3 | el ensamblador | armó 1: los textos no cambiaron, no los rearmó |
| P4 | el órgano `8` (el hueco es la cuarta palabra) | **−3358 contra −3554: gana** |
| P5 | el ensamblador | rearmó a Razar con `ORGAN_CODE = 8` |

**La segunda vida**, con el Razar que se compiló (y el nido borrado, así que nació con el genoma `4 1 1`):
- El genoma `4 1 1` da **−7181**, contra −9218 sin órgano: el órgano está adentro.
- La mutación que se lo saca (`-`) da **exactamente −9218**.
- El órgano `82` (después del hueco mezcla otra palabra, que ya no cambia nada) empata con `8`, así que no se queda.

- **Tres motores:** traductor, rutinas e intérprete dan idéntico, cada proceso, cada nota y la huella `6F8EEFD6CC68`.
- **Fin de línea del anfitrión:** un bloque del molde nunca termina en `
`. Git puede dejar el molde en CRLF, y sin
  esto las etiquetas no se encontrarían. Probado con el molde en CRLF (87 finales): da idéntico.

**Todo de una vez** (Capitán: *"hacelo todo de una vez"*):

- **Se rehace con el ganador** (pedido 36). Si un órgano gana, Razar se recompila como sí mismo, dice "se rehace" y
  pide rehacerse con ese binario: la misma cabina, que arranca de nuevo con su órgano. Como no es un hijo, su hermano
  lo sigue reconociendo. Lee su nido y su memoria, así que sigue siendo él.
- **Órganos en cada tramo:** los intentos se hacen después de guardar el nido y la carta de cada tramo, también en la
  vigilia. Mientras vive, prueba órganos cada vez que despierta.
- **Su propio árbol:** con número (en la vigilia o en una sociedad) escribe, arma y lanza solo lo suyo:
  `PDP/razarN/...`, el molde incluido.
- **Despertarse sin dar vueltas:**
  - El fin de un hijo le toca el timbre (núcleo), así que Razar no espera el "ya no queda nadie". En la vigilia ese
    aviso nunca llega, porque cuando nadie rema el centinela duerme en la carpeta. Por eso la primera vigilia se quedó
    dormida para siempre esperando al ensamblador.
  - Si mientras espera a un hijo lo despierta otro (su hermano, el centinela), lo anota y lo atiende al descansar.
  - **El timbre tardío de un hijo propio nunca es novedad**, ni mientras espera ni en el descanso. Antes, el fin del
    candidato llegaba cuando Razar ya descansaba, lo tomaba como un libro nuevo y renacía sin motivo.
- **Un marco se hace solo con sus letras.** Después de cada hueco, el marco vuelve a empezar desde el molde. Antes, una
  letra después de un hueco seguía con lo que `post` dejaba en un registro. Así ganó el órgano `55` (dos huecos de la
  misma palabra) con 456 contra 197, sin entender nada más: era un truco del Lego, no un órgano. Con la ley, `55` da
  197, exacto como `5`, porque un mismo lugar testifica una sola vez.
- **La novedad se juzga por la huella, no por el aviso.** Windows avisa en tandas: un libro copiado da varios avisos
  (creado, y varias escrituras). Antes, cada aviso guardado despertaba a Razar en su descanso siguiente y lo hacía
  renacer otra vez, como el "renace dos veces" que ya estaba anotado. Ahora, en vigilia, guarda la huella de su
  estantería al leerla (`shelf_print`: el nombre y los bytes de cada "libro", FNV-1a). Cuando el centinela lo
  despierta, la vuelve a sacar, y si es la misma sigue durmiendo. Cuesta leer 1,2 MB, contra renacer, que vuelve a
  aprender y a examinar todo. Medido: un solo renace con el libro nuevo, y después 4 minutos dormido sin moverse
  (23,06 s → 23,06 s).
- **La autopsia se cierra antes de renacer.** Estando abierta no se podía borrar, y la vida nueva escribía encima de la
  vieja dejando restos de texto. Esto venía del renacer, no de los órganos.

**Medido, varias vidas seguidas sin vigilia** (2 intentos por vida, motor traductor):

| vida | qué pasó |
|---|---|
| 1 | `8` gana: −3554 → −3358, se rehace |
| 2 | el campeón da −3358 (exacto, con su órgano); `5` gana: → **+197**, se rehace |
| 3 | `55` empata (197) y sacarle el órgano (`-`) vuelve exacto a −3554: no se rehace, termina |

**En vigilia** (un Razar, 2 intentos):
- `8` y después `5` ganan (−8836 → −6642 → −2629) y se rehace dos veces.
- Prueba `65` y `51`, que no ganan, y descansa. Dormido, el procesador queda quieto: 15,08 s → 15,08 s.
- Se le deja un segundo libro: dice "novedad" y renace **una vez** con los dos (`renace 2 273989`). Antes de la huella
  renacía una vez por cada descanso: tres veces con un solo libro.
- Prueba `7` y `85` con los dos libros, no ganan, y vuelve a descansar.

**Lo que falta:**
- **En una sociedad, dos Razares en la misma carpeta comparten el ensamblador**, que arma todo `PDP/`. Si los dos arman
  a la vez, uno puede escribir el binario del otro mientras éste lanza su candidato. El daño queda en la jaula (un
  candidato roto saca la peor nota, y el órgano adoptado siempre es una tira de letras que escribe Razar), pero el
  riesgo es real y no está probado con dos.
- Cada intento cuesta un armado más un examen. El examen es casi todo el costo.


## La auditoría de los órganos: invariantes, no canales (2026-11-06)

Un revisor que trajo el Capitán: *"el 55 no es un bicho, es una clase… no buscar canales: exigir independencia del
orden"*. Después afinó: *"la forma canónica la calcula una función que escribiste vos con tu propia creencia de qué no
hace nada: comparte tu punto ciego"*. Salir a cazar canales uno por uno (registros, memoria sucia, banderas, punteros)
es el camino del parche. En cambio se exigen **tres invariantes**, que tapan todos los canales a la vez, conocidos y no
conocidos, y no se pisan entre sí:

| invariante | qué exige | qué atrapa |
|---|---|---|
| orden | el mismo candidato da la misma nota corrido en orden y al revés; el examen sin órgano de Razar da lo mismo antes y después de todos | lo que se hereda **entre** corridas, y la acumulación lenta |
| basura | la misma nota con la máquina que recibe el órgano en todos ceros y en todos unos (`ORGAN_FILL`, los registros j2-j14) | un órgano, aunque sea canónico, que lee algo que no es suyo |
| escritura | la misma nota que su forma canónica | lo que una letra le deja a la siguiente, como el `55` |

- **La forma canónica** (`og_canon`) solo aplica transformaciones que no cambian lo que el juez ve. Ordena y saca las
  repetidas de las mezclas de cada marco (eso solo renombra su clave, uno a uno), saca los marcos repetidos (un mismo
  lugar testifica una vez) y quita lo que viene después del último hueco (no postea nada).
- **La basura**, con su límite dicho: son los registros que recibe el órgano. La memoria queda fuera porque su
  abecedario no puede leer ninguna dirección fuera de la ventana y de las constantes del molde.
- **La auditoría corrigió una creencia mía.** Mi primera forma canónica además ordenaba los marcos. El órgano `7847`
  dio −4416 y su "forma canónica" −8795: el orden de los marcos sí importa, por diseño, porque en un lugar testifica el
  primero que postea. No era una fuga del órgano: era mi función la que suponía algo falso. Ahora conserva el orden.
- `p` pide la auditoría en el séptimo byte después de K (`organos.sh … 0 <N>`). Los N órganos se sortean: de una a cuatro
  letras.

**Medido, 50 órganos sorteados** (motor traductor, unos 150 exámenes en ~4 minutos):

```
auditoria 50: orden y basura 50, escritura 48 (24), base -3554 -3554
fuga 7157: -3672 -3672 -3613
fuga 1855: -2028 -2028 -1815
```

- **Orden y basura: 50 de 50.** Ninguna nota se movió por quién corrió antes ni por la basura en los registros. Esa
  clase está cerrada por construcción, sin enumerar canales.
- **Examen sin órgano −3554 antes y después:** no hay acumulación lenta en el proceso de Razar.
- **Escritura: 48 de 50.** Las dos que fallan tienen un **marco repetido**, y mi forma canónica los sacaba porque creía
  que "un lugar testifica una vez". El testimonio sí se cuenta una vez, pero **la silueta vota en cada posteo**: si un
  marco se postea dos veces en el mismo punto del texto, esa aparición vota dos veces en la mayoría (Boyer–Moore). Es
  contar dos veces la misma evidencia, y también puede pasar con los moldes de fábrica (dos palabras iguales seguidas
  arman el mismo marco en dos moldes). Queda propuesta la ley "una aparición, un voto", que cambia la huella del lector.

**Una aparición, un posteo** (Capitán: *"sí, arreglalo"*).

- **El primer intento no anduvo.** Puse la ley solamente en el voto de la silueta. `7157` y `1855` dieron las mismas
  notas que antes, y apareció un tercero. Un posteo cuenta en tres lugares: las formas, el voto de la silueta y, al
  golpear lo no leído, **el acierto del examen**. Poner la ley en un contador y dejar los otros dos era el parche.
- **La ley va en la puerta** (`post`): si un pedido ya se posteó en esta misma aparición del texto, no hace nada. La
  aparición es la pasada más el lugar (`OCCUR`), que la marca cada recorrido: la ventana por posición y las letras por
  palabra. Cada pedido guarda la aparición en que entró por última vez, así que pasa de 24 a 32 bytes.
- **Corrige también los moldes de fábrica.** Dos palabras iguales seguidas arman el mismo marco en dos moldes. En el
  Nuevo Testamento son 15 pulsos de interruptores (15.618 → 15.603). Los bits casi no se mueven (10.697,77 → 10.676,01
  y 11.347,16 → 11.362,41), y las piezas y los aciertos en lo no leído quedan iguales. La huella de pulso pasa de
  `D3698F1AE83D` a `9AAE4A035FAE`. `pregunta` y `sentido` no cambian (`E78A9442B1C1`, `1570B9C9E345`). Cuesta +1,2 % de
  instrucciones.
- **La memoria, medida** (el pico del proceso, sobre el Nuevo Testamento): de 277,9 a 294,1 MB, **+16,2 MB**. La tabla
  de pedidos se reserva por lugares, el doble de todo lo que podría hacer falta redondeado a una potencia de dos:
  2.097.152 lugares para 487.729 pedidos. Mi estimación de 32 MB estaba al doble, porque supuse 4 millones de lugares
  sin medir. La tabla está ocupada al **23,3 %**: los pedidos pagan unos **3,9 MB** (487.729 × 8), y los otros
  **12,3 MB** son casilleros vacíos. El costo real del arreglo son unos 4 MB; la perilla de la memoria está en el tamaño
  fijo de la tabla, que va contra la regla plástica ("se usa lo que se necesita"). Si algún día importa, la tabla puede
  crecer a la medida del uso, como las otras.

**La auditoría otra vez, con la ley en la puerta:**

```
auditoria 50: orden y basura 50, escritura 49 (24), base -3554 -3554
fuga 1117: -4189 -4189 -4216
```

`7157` y `1855` ya dan igual que su forma canónica. Queda `1117`, que es de **otra clase**: mezcla la primera palabra tres
veces y su forma canónica una sola. No cambia ningún marco, solo le da otro nombre (otra clave), uno a uno, y aun así la
nota se mueve. La sospecha, **no verificada**, es que algún desempate se resuelve por el orden de los casilleros de una
tabla, que depende de las claves. Entonces la nota dependería de cómo se llaman las cosas. Los otros 23 renombres
pasaron.

**La fuga por el nombre, encontrada** (Capitán: *"por lo otro sí, buscalo"*). Con el mismo órgano `17`, cambiar solo la
constante de su molde (102h por 103h, un renombre puro de todas sus claves) movía los pulsos (139.268 → 139.257), las
piezas y los aciertos. Así quedó probado que el nombre importaba. Durante la lectura no se recorre ninguna tabla, así
que el canal tenía que estar en cómo se combinan las claves. Y estaba en el **testimonio**: "¿este marco ya dijo esta
diferencia en esta lectura?" se armaba con `hw(marco, diferencia)`, es decir `(marco ^ diferencia)·P`. `hw` es un paso de
FNV pensado para bytes, y acá combinaba dos hashes de 64 bits: dos pares distintos con el mismo XOR chocaban, y un
testimonio verdadero se perdía como "dicho antes". Cuál se perdía dependía de los nombres.

- **La ley:** dos hashes no se combinan con un XOR desnudo. Uno se mezcla fuerte antes (`hmix`, el final de splitmix64).
  Donde se combina un hash con algo chico (una letra, una palabra), FNV sirve. No se salió a buscar los demás uno por uno:
  el instrumento es la auditoría.
- **Medido:** con la mezcla, `17` y su renombre dan idénticos, el reporte entero y la huella. `17` da 139.291 pulsos, lo
  mismo que daba `1117`: el nombre de `17` le hacía perder 23 testimonios. En la lectura de fábrica aparecen 2
  testimonios de puertas que se perdían (72.811 → 72.813). La huella de pulso pasa a `ABF36C6B076E`; `pregunta` y
  `sentido` no cambian. Cuesta +0,25 % de instrucciones.
- **La auditoría, completa:** `auditoria 50: orden y basura 50, escritura 50 (24), base -3554 -3554`.

**Las tres tablas crecen a la medida del uso** (Capitán: *"no quiero desperdiciar nada"*). Pedidos, rellenos y
diferencias se reservaban para todo lo que podría llegar a hacer falta, el doble y redondeado a una potencia de dos: 2²¹
lugares cada una, 192 MB en total, con tres de cada cuatro lugares vacíos. Ahora son tablas que crecen (`crece.inc`):
empiezan chicas, se duplican antes de pasar la mitad, y cada una tiene su descriptor en una sala. Las búsquedas usan
`pl_find`, las altas `pl_take`, y los recorridos el tamaño de cada tabla. Ningún puntero a una entrada sobrevive a un
alta en su misma tabla: se revisó lugar por lugar.

| | tablas fijas | tablas que crecen |
|---|---|---|
| huella de pulso | `ABF36C6B076E` | **`ABF36C6B076E`, idéntica** |
| `pregunta`, `sentido` | `E78A9442B1C1`, `1570B9C9E345` | idénticas |
| pico de memoria (Nuevo Testamento) | 294,1 MB | **155,1 MB (−47 %)** |
| instrucciones | 2.640 millones | **1.966 millones (−25 %)** |

Que las huellas den idénticas es una prueba más: ningún resultado depende de la capacidad de las tablas ni del orden de
sus casilleros. Es más rápido porque cada lectura vaciaba y recorría 2 millones de casilleros por tabla, y ahora recorre
solo los que usa.

## La memoria se ajusta sola, en todas partes (2026-11-06)

El Capitán: *"no hagas un parche, que la memoria sea autoajustable en cualquier parte de Janax y Razar"*. La ley es una
sola: **ninguna estructura se reserva para el peor caso; todas crecen con el uso**, o se reservan justo cuando se
conoce lo que van a tener.

**El instrumento, no la creencia.** No se buscó a ojo qué sobraba. El núcleo mide cada sala de una cabina cuando ésta
termina (`JANAX_SALAS=1`, en el núcleo: sirve para cualquier programa). Informa cuánto pidió, cuántos de sus lugares de
8 bytes tienen algo distinto de cero, y las diez que más sobran.
- El primer instrumento contaba hasta el último byte distinto de cero, y era ciego a las tablas ralas, que tienen
  datos desparramados hasta el final. Se cambió por contar los lugares con datos.
- Sigue siendo una cota por abajo: un cero puede ser un dato, como un contador en cero. Lo que muestra sobrante es una
  pista, y se confirma al arreglarlo.

**Lo que encontró, y una sola cura para cada causa:**

| qué era | cómo se reservaba | cómo queda |
|---|---|---|
| pedidos, rellenos, diferencias | 2²¹ lugares cada una | crecen (`crece.inc`) |
| palabras (`ROOMV`) | 2 × unidades, potencia de dos: 2 % ocupada | crece; dos palabras con el mismo hash se distinguen por sus letras, así que crece sin comparar claves, y el índice por número (`ROOMI`) sigue a cada palabra |
| índice por número (`ROOMI`) y letras (`ROOMA`) | por unidad y por byte del libro | crecen con las palabras |
| marcos de la casa (`ROOMHL`) | tope de tres por unidad: 24 MB, 1,3 usados | lista que crece; ya no tira marcos en silencio si un órgano postea más |
| esqueletos y formas (`ROOMK1`, `ROOMK2`) | 2 × unidades, potencia de dos: 16 MB cada una | crecen; cada lugar del libro guarda la clave mientras se llenan, y un puntero recién cuando dejan de crecer (`k_point`) |
| tres y dos de la negación | lo mismo | crecen |
| pares de `lector` | lo mismo | crecen (`lector` ahora incluye `crece.inc`) |
| palabras leídas (`ROOMC`) | por unidad | por palabra: el número de palabras ya se conoce al reservarla |
| las listas de las preguntas (`ROOMOP`, `ROOMOW`) | por unidad | listas que crecen |

**Medido**, el Nuevo Testamento leído por `pulso`, motor traductor:

| | antes de la tanda | después |
|---|---|---|
| pico de memoria del proceso | 294,1 MB | **113,1 MB (−62 %)** |
| salas pedidas | 183 MB (ya con las tres primeras tablas creciendo) | **110 MB** |
| instrucciones | 2.640 millones | **2.069 millones (−22 %)** |
| huellas: `pulso`, `pregunta`, `sentido`, `lector` | `ABF36C6B076E`, `E78A9442B1C1`, `1570B9C9E345`, `5225BB82FE6D` | **las cuatro idénticas** |

Que las huellas no se muevan con ninguno de estos cambios es una prueba en sí: ningún resultado depende del tamaño de
una tabla ni del orden de sus casilleros.

**Lo que queda, dicho:**
- Las tablas que crecen tienen la holgura de su diseño: se duplican antes de pasar la mitad, así que están entre 25 y
  50 % ocupadas. No es un error, es lo que necesita el direccionamiento abierto para buscar rápido. Llevar el tope a
  75 % ahorraría más, a cambio de búsquedas más largas: es una decisión aparte.
- En el núcleo, la única reserva fija es el búfer donde se carga cada programa: 1 MB, uno solo para todo el núcleo,
  atado al límite de tamaño de programa del idioma. Solo se le da memoria física a lo que se toca.
- Me equivoqué dos veces en esta tanda, y lo dejo anotado. Primero dije que la tabla de formas no guardaba sus claves,
  y sí las guardaba (después de contar). Después estimé 32 MB donde eran 16, por no medir.

## La sociedad de Razares autónomos: el órgano viaja en la carta (2026-11-06)

El Capitán: *"es por Nostr, cada Razar es autónomo, y como dijimos qué cosas compartían"* (ver
`documentacion/so/ideas.md`, "La sociedad de Razares en red"). Cada Razar tiene su propio Janax, sus archivos, sus libros
y su ensamblador: no comparten nada local. Lo que viaja es lo que no sale del texto.

- **La carta** (`letter_write` / `letter_read`) pasa de 8 bytes (el genoma) a 16: **genoma y órgano**. El órgano es una
  tira de letras del molde, ninguna palabra. La nota del órgano no viaja, porque la del otro está sacada con otros
  libros y no se compara: cada uno examina con lo suyo. Una carta vieja de 8 bytes cuenta como "sin órgano".
- **El órgano ajeno se prueba primero** (`og_next`), en la jaula y con los libros propios, y se queda solo si gana acá
  también. Nadie le cree a nadie.
- **Una carta nueva despierta a Razar para explorar, no para renacer.** El centinela ahora vigila una lista de prefijos
  (núcleo): "libro" y **la carta del otro** (`carta2`, no la propia). Al despertar, la huella de la estantería dice si
  es un libro nuevo, y `letter_new` dice si llegó carta.
- **Las siluetas todavía no viajan.** Sus claves son hashes de palabras, y un hash de palabras se adivina probando un
  diccionario. Para viajar necesitan otro diseño, uno que no salga del texto.

**Medido** (`autonomos.sh`, dos Janax autónomos con dos libros distintos; el "cartero" cruza las cartas cuando los dos
descansan):
- **B** gana `7` y después `5` (−3532 → −1916) y descansa. **A** no gana con `4` ni con `9` (−8836) y descansa.
- Se cruzan las cartas. A despierta con "carta", prueba primero el órgano `5` de B **con sus propios libros**: −2575
  contra −8836, **gana**, y A se rehace con él.
- B recibe la carta de A, que no trae órgano, sigue con sus mutaciones (`1` no gana) y vuelve a descansar.

## El tablero: dos Razares del mismo anfitrión se encuentran solos (2026-11-07)

El Capitán: *"dejalo listo, pero por lo menos que pueda encontrar a otro Razar en el mismo SO anfitrión"*. Sin red: una
**carpeta del anfitrión que comparten** varios Janax (`JANAX_TABLERO`). Todo archivo que Janax nombra `tablero/...` vive
ahí (núcleo).

- **Cada Razar deja una sola cosa en el tablero:** su carta, `tablero/razar-<su llave en hexadecimal>`, con 16 bytes
  (genoma y órgano), ninguna palabra. La llave sale del archivo `llave` (8 bytes), que escribe quien lo arma
  (`organos.sh` con `LLAVE=…`): Razar es determinista y no tiene nada único propio. Sin llave no hay tablero.
- **Encuentra a los otros listando el tablero** (`board_find`): toma la primera carta que no es la suya, en el orden en
  que el anfitrión las lista (siempre el mismo). El centinela vigila `tablero/`, así que la carta nueva de otro lo
  despierta.
- **Lo que llega de afuera se verifica antes de creerle:** una carta tiene que tener 16 bytes y un genoma de verdad
  (sus tres instintos mayores que 0).
- **Queda listo para un puente:** el tablero es una carpeta aparte, sin libros, con un formato documentado. Un puente
  (por ejemplo, lo de Nostr de Wenas) puede leerlo y escribirlo sin tocar a Razar.

**Un bug mío, encontrado midiendo.** Las primeras corridas leían "cartas de ceros", y cruzar con un genoma 0 rompía
hijos (`4 1 0`, `4 255 255`). `board_find` guardaba el "encontré" en `j14`, y `ask` empieza con `jldi j14, 1`
(`lectura.inc`): cada pedido lo dejaba en 1, así que una carta vacía o a medio escribir contaba como encontrada. Ahora
la decisión vive en `j9`, que los pedidos respetan, y todo camino que no sea una carta válida pasa por `bf_fail`.

**Medido** (`tablero.sh`: dos Janax autónomos, libros distintos, llaves distintas, un tablero, sin cartero):
- B gana `7` y después `5` (−3532 → −1916), y deja su carta.
- A encuentra la carta de B: prueba primero `7` y gana (−8836 → −7179). B cambió su carta, A lo ve, prueba `5` y gana
  (−2575). Sacarle el órgano no gana, y descansa.
- A B lo despiertan las cartas nuevas de A. El órgano de A ya es el suyo, así que sigue con sus mutaciones, que no
  ganan, y descansa.
- Los dos terminan con el mismo órgano, `5`: lo inventó B, y A lo adoptó porque también le paga en sus libros.

## Las siluetas viajan, y se prueban como un órgano (2026-11-07)

El Capitán: *"las siluetas son siluetas que nadie entiende, y aunque las entiendan solo es un acertijo lógico: no pasa
nada que se transmitan"*.

- **El detalle técnico que manda el diseño:** una pieza nombra sus dos rellenos con los **números de este libro** (la
  palabra 37 de A no es la 37 de B, porque cada uno numera en el orden en que leyó). Así que una palabra viaja como el
  **hash de sus letras**, que es igual en todo Razar, y una letra de los gemelos viaja tal cual. Las puertas, que tienen
  dos palabras en un relleno, todavía no viajan.
- **Lo que se manda** (`sil_export`, desde `mem_save`): las piezas que guarda en su memoria ahora, en
  `tablero/siluetas-<llave>` = {cuántas, y cada una {piso, bajo, alto, evidencia, bits por par}}.
- **Lo que se recibe** (`sil_import`): cada pieza se traduce a sus propios números (`w_id`). Si una palabra no está en
  sus libros, la pieza no le dice nada y se descarta. Después se **prueba, no se cree**: el examen del campeón con su
  memoria, y con su memoria más éstas (el juez las cuenta como evidencia traída, la mayor y nunca sumada, `TFORP`). Si
  gana, pasan a su memoria; si no, se van. Solo se prueba cuando lo que llegó cambió (su huella).
- **Mirar antes de dormir.** El centinela solo ve lo que cambia desde que empieza a vigilar. Por eso, antes de esperar
  el timbre, Razar mira si la carta del otro cambió mientras él trabajaba. Sin esto, A no se enteraba de los órganos que
  B fue ganando.

**Medido** (`tablero.sh`, dos Razares, libros distintos):
- A dejó 540 piezas en el tablero y B 117. A tradujo 170 de las de B y le dieron igual (−9218 con y sin ellas): no se
  quedaron. B tradujo 413 de las de A y le dieron peor (−5708 contra −1916): tampoco.
- A miró antes de dormir, vio la carta nueva de B, probó su órgano `5` y ganó (−9218 → −3028).
- En estos dos libros, las siluetas ajenas no ayudan, y el examen lo dice en vez de quedárselas.

**Lo que queda:** después de rehacerse, Razar vuelve a probar las mismas siluetas, porque la huella de lo ya probado
vive en la memoria del proceso. Son dos exámenes por vida.

## El paisaje de los órganos: ¿se aplica el "paisaje engañoso"? (2026-11-07)

Un texto que trajo el Capitán advertía que premiar la compresión puede hacer perder cosas pesadas que harían un mejor
trabajo (*deceptive fitness*: para llegar a lo mejor hay que empeorar primero, y una selección que mira solo la nota de
hoy nunca cruza el valle; Lehman y Stanley, búsqueda por novedad). Proponía un archivo por clase de peso. El Capitán:
*"primero estudiá lo que hace lo nuestro para ver si se aplica, porque podemos estar equivocados"*.

- **Lo nuestro, leído:** la nota del órgano **no** cuenta instrucciones. Cuenta los bits de aciertos menos el costo de
  nombrar cada pieza, y un órgano con más marcos hace más caro nombrar las piezas de su piso. La jaula (el doble de lo
  que costó la vida) no muerde: cada letra suma alrededor de 0,2 % de un examen. La búsqueda es un **escalador**:
  cambia una letra y la acepta solo si gana.
- **Lo nuestro, medido:** el modo paisaje (`organos.sh … 0 0 <letras>`, el octavo byte de `p`) le hace rendir el examen a
  **todos** los órganos de hasta tantas letras. `paisaje.py` analiza la lista. Con una y dos letras (90 órganos):

  | | órgano | nota |
  |---|---|---|
  | sin órgano | | −3554 |
  | el mejor de una letra | `5` (el hueco es la primera palabra) | 208 |
  | **el mejor de dos** | **`16`** (mezcla la primera palabra, el hueco es la segunda) | **2649** |
  | otras cimas | `38`, `25` | 2193, 1314 |

- **Lo que dice:**
  - El mejor de todos se alcanza desde "sin órgano" subiendo siempre: `''` → `6` (−1586) → `16`.
  - Pero el paisaje tiene **9 cimas**. Nuestras corridas, por la suerte de la primera mutación, fueron por `''` → `8` →
    `5` (208). Desde `5` no se llega a `16` sin bajar primero (`6` da −1586, `15` da −3554): **para el escalador es un
    valle, y ahí queda atrapado.**
  - Lo más pesado le ganó a lo liviano por 2441 bits. No lo tiró el examen por pesado: lo tiró la forma de buscar.
- **La corrección al texto:** un archivo por **peso** no lo habría salvado, porque `5` y `6` pesan lo mismo (una letra) y
  en esa clase `5` borra a `6`. Lo que lo salva es separar por **lo que hace** el órgano (dónde pone el hueco, qué
  mezcla). Guardando el mejor de cada comportamiento, `6` sobrevive aunque hoy rinda menos, y desde ahí se llega a
  `16`. La idea de fondo vale: el mejor de cada clase, no un solo campeón. Lo que cambia es el eje: el comportamiento, no
  el peso.

## El archivo por nichos, medido contra el escalador de siempre (2026-11-07)

- **Qué se armó:** seis nichos según dónde pone el primer hueco el órgano (palabra 1 a 4, hueco vacío, o ninguno). Cada
  Razar guarda el campeón de cada nicho en `organos`. Cada intento muta al campeón de un nicho sorteado y compite contra
  el de su propio nicho. Está en `master` (Capitán: "que no lo mida no significa que no lo quiera").
- **Medido** (libro `vig`, 40 intentos por vida, se rehace mientras mejore, un sorteo por lado):

  | | camino | final | intentos |
  |---|---|---|---|
  | escalador de siempre | `8 → 18 → 186 → 16 → 516` | **11.144** | 80 (2 vidas) |
  | archivo por nichos | `6 → 5 → 16 → 716 → 516` | **11.144** | 160 (4 vidas) |

- **Lo que dice:**
  - Con 40 intentos por vida, el escalador cruza solo hasta `516` (11.144), cuatro veces el mejor de dos letras
    (`16`, 2649).
  - El "atrapado en `5`" del paisaje era la suerte de la primera mutación, no la forma de buscar.
  - Los nichos llegaron a lo mismo con el doble de intentos.
- **Sin veredicto:** con un sorteo por lado no se concluye. Haría falta varias semillas de cada uno (unos 7 minutos por
  par). El Capitán decidió quedarse con la duda, y con los nichos andando.

## Charlar con Razar desde una consola (2026-11-07)

Pedido del Capitán: poder comunicarse con Razar. `bash razar/lectura/charla.sh <libro> [motor]` arma `pregunta` una vez
y escucha: cada renglón tipeado es una melodía con huecos y Razar la contesta como siempre (dicho así, inferido, o no
sabe). Entre preguntas no corre nada: trabaja solo al apretar Enter. El libro se copia a una carpeta temporal, nunca al
repositorio. Enter vacío o `chau` termina.

- **Medido** (Nuevo Testamento entero, traductor): unos **7 s por respuesta**, porque relee el libro en cada pregunta.
  `jacob hijo de ? hijo de ?` → `jacob hijo de isaac hijo de abraham` (inferido).
- **Lo que no es todavía:** una charla libre. Hoy entiende melodías con huecos. Es el principio: el idioma y las
  preguntas propias están preparados para emerger.

## El nido de las pistas: comer un libro de cualquier lugar (2026-11-07)

Idea del Capitán: *"no quiero que recuerde: quiero que tenga la pista de dónde lo leyó y lo busque para responderme,
algo más parecido a nuestra mente"*. Los libros viven donde estén en la PC; en la carpeta de Razar van solo las pistas
y la dirección del libro.

- **`comer.jsm`:** lee la dirección del archivo `come`, abre el libro en el anfitrión (pedido 37, solo lectura) y lo
  lee como siempre, anotando dónde empieza cada renglón (`lectura.inc`, `HOSTB`/`ROFF`). Escribe su nido
  `pistas` + la huella FNV de la dirección: el mismo libro comido otra vez cae en el mismo nido, y listar los nidos
  encuentra todos los libros. No guarda ni un hecho: palabras, renglones y bytes.
- **Pistas solo de los sujetos, deducidos** (Capitán: *"que el sistema deduzca los sujetos"*, no por mayúsculas): se
  queda con lo que la casa no puso en los cimientos (los muebles, y lo que nunca juzgó), sin signos. Los cimientos
  vuelven al releer el renglón.
- **Cada pista usa los bytes que el libro necesita** para nombrar su último renglón: 1 hasta 256 renglones, 2 para
  los 7.976 del Nuevo Testamento (antes eran 8: el nido pesaba más que el libro).
- **Medido** (Nuevo Testamento, 972.802 bytes, 1,8 s):

  | | todas las palabras, 8 bytes | todas, 2 bytes | **solo sujetos, 2 bytes** |
  |---|---|---|---|
  | palabras con pista | 11.790 | 11.790 | **11.594** |
  | pistas | 168.483 | 168.483 | **86.230** |
  | nido | 1,74 MB | 776 KB | **606 KB** |

  Verificado afuera (un lector en Python del nido): cada pista cae en un renglón que tiene su palabra, 0 fallas, y el
  archivo se lee hasta el último byte.
- **Lo que no es todavía:** la casa separa pegamento de contenido, no sujetos de lo demás (`casa`, `tierra` y `dijo`
  son muebles como `pedro`). Deducir los sujetos dentro de los muebles es el paso que sigue.
- **Todos los muebles quedan** (Capitán: *"los muebles todos son importantes"*): un mueble es lo que cambia en un lugar
  fijo, y eso es lo que vale la pena ir a buscar.

## Preguntar siguiendo las pistas: pensar es caminar, caminar es buscar (2026-11-07)

`pistas.inc`, incluido en `pregunta`: si en su carpeta hay nidos, cada vuelta relee **solo** los renglones donde están
las palabras que viene caminando (va a esos bytes con 38, en el libro del anfitrión), contesta lo que puede, y las
palabras a las que llegó son lo que busca en la vuelta siguiente. La primera vuelta lee solo la pregunta. Cuando una
vuelta no llega a nada nuevo, dice esa respuesta; antes, una vuelta no dice nada.

- **Cada vuelta es una vida** (36, rehacerse con su propio programa: todas las salas vuelven solas). Entre vidas
  quedan `camino` (las palabras caminadas, una por renglón) y `libro` (lo que relee en esta vuelta). Al terminar se
  borran los dos: en su casa quedan solo los nidos.
- **Sin nidos no cambia nada:** con el libro y las seis preguntas de siempre, `pregunta` da `0000390478653F8A`,
  idéntico al commit anterior y al de antes de tocar `lectura.inc` (154 instrucciones más, por mirar si hay nidos).
- **Medido** (Nuevo Testamento, solo su nido en la casa): unos **0,4 s por pregunta** contra ~7 s releyendo el libro
  entero; arma de 43.000 a 87.000 hechos en vez de 842.460.
- **Las seis preguntas, comparadas con el libro entero:** judá, salmón y roboam dan lo mismo (salmón con menos basura);
  `jacob hijo de ? hijo de ?` da isaac y abraham, pero antes pone un "isaac hijo de jacob" que está mal;
  `? padre de ? padre de isaac` encuentra abraham (el libro entero no lo sabía) pero el abuelo sale mal ("surgir").
  No da idéntico porque el juez pesa cada palabra por lo que ve, y ahora ve solo lo releído.
- **El juez pesa con las cuentas del libro entero** (nido formato 2: cuántas veces aparece cada palabra, cimientos
  incluidos, y las unidades del libro; 703 KB). Verificado afuera: `jesús` 1.071 y `pedro` 167, igual que una cuenta
  aparte; la suma de las cuentas da las unidades menos los renglones. Los bits cambian (el isaac de judá, de 13 a 19)
  pero **los dos errores siguen**, y la causa era otra:
  - "surgir padre de abraham" sale **igual con el libro entero** (6,33 bits): es un error de Razar de antes ("hacer
    surgir de estas piedras hijos a Abraham", por la puerta "hijo de / padre de").
  - "isaac hijo de jacob" usa la puerta "hijo de / padre de" **en su lugar**: con el libro entero esa puerta sale dada
    vuelta. Releyendo pocos renglones no se da cuenta.
- **Lo que sigue:** las piezas (interruptores y puertas, y si van dadas vuelta) del libro entero, guardadas en el nido
  al comer, como la casa y las cuentas: forma del idioma, no hechos.

## La consola, sin libro (2026-11-07)

`bash razar/lectura/charla.sh [casa]` (o `RAZAR_CASA`; si no, `~/razar_casa`): Razar vive en su casa con sus nidos.
`come <dirección>` le da un libro de cualquier lugar de la PC; cualquier otro renglón es una pregunta con huecos.
Nada corre entre renglones. Probado de punta a punta con una casa vacía: come dos libros de dos lugares, contesta
desde las pistas, y una dirección que no existe dice que no la encuentra.

## El nido en bits y por piezas en secuencia (2026-11-07)

El Capitán vio que el nido pesaba demasiado (*"guarda todo como bits"*) y que no tenía que levantarse entero (*"así
levanta solo el módulo que necesita"*), y después lo ajustó: *"no reescribas, ponelos todos en la misma carpeta con un
nombre en secuencia"*.

**Qué pesaba de verdad**, medido sobre el nido del Nuevo Testamento (703.440 bytes, el libro tiene 972.802): nada
estaba repetido; ni el nombre de Jesús ni la dirección del libro. Pesaban las cajas fijas de 8 bytes: los nombres y
sus cuentas, el 58 %; las pistas en 2 bytes con su relleno, el 32 %; las marcas de renglón, el 9 %.

**El formato (versión 4)**, descrito entero en la cabecera de `comer.jsm`:
- Todas las palabras del libro (sujetos, cimiento y marcas), ordenadas byte a byte, en **piezas de √palabras palabras**.
  Lo que se tiene en memoria para responder es el índice y una pieza: con √N, la suma de los dos es la menor.
- En una pieza, cada palabra dice lo que comparte con la anterior y sus letras restantes, cada letra en los bits que
  nombran las que el libro usa (55 letras: 6 bits); sus cuentas y sus renglones van en Elias gamma; los renglones van
  como el salto desde el anterior, en Rice con el parámetro que da menos bits (se prueban los 16).
- Las marcas de renglón van en páginas de √marcas, cada largo en Rice; el índice dice dónde empieza cada página.
- Cada pieza es un archivo `pieza<n>`, numerado después de la última que haya en la carpeta, y **se escribe una sola
  vez**. El índice `pistas<huella>` se escribe al final: es el que firma que el libro quedó comido. Volver a comer el
  mismo libro escribe piezas nuevas y el índice, y recién después devuelve las piezas del índice viejo.

**Medido:** 169.587 bytes (13.161 de índice; 109 piezas, la mayor de 2.836) contra 703.440: **cuatro veces más chico,
el 17 % del libro**. Comer tarda 1,3 s.

**Verificado:** un modelo en Python (fuera del repo) fija el formato y se lee de vuelta exacto al nido viejo (11.790
palabras, 86.230 pistas, 7.976 renglones, las cuentas). Los archivos que escribe `comer` son idénticos byte a byte a
los del modelo, con el traductor y con el intérprete; volver a comer da las piezas 110 a 218 idénticas al modelo y la
carpeta sin las viejas.

**Una trampa del núcleo que apareció:** la lista de la carpeta (pedido 14) escribe las etiquetas mientras entran y
calla las demás. Con cien piezas por libro, una lista de 4 KB dejaba afuera los índices. `carpeta.inc` lista de nuevo
con el doble de lugar mientras quede menos lugar libre que el que podría ocupar una etiqueta más (8 + NORM_CAP bytes).

**Preguntar levanta solo los pedazos que necesita** (`pistas.inc`). Por cada índice de la carpeta: busca partiendo
por la mitad en la lista de pedazos dónde está cada palabra caminada, lee esos pedazos de a uno (y los devuelve al
terminar), marca los renglones y lee del libro solo esos bytes. Las marcas de renglón se decodifican de a una página.
Las cuentas del juez salen igual: de los pedazos donde están las palabras leídas, no del nido entero. En memoria hay
el índice (13 KB), un pedazo (2,8 KB el mayor) y el mapa de renglones; antes era el nido entero (703 KB).

**Verificado:** las seis preguntas de control dan respuestas idénticas, con los mismos bits del juez, al nido viejo,
con el traductor y con el intérprete. La primera comparación dio 36 hechos de diferencia en todas: no era el lector,
sino que la casa vieja tenía dos libros y la nueva uno. Con los mismos libros, idéntico. Tarda 0,08 s más por pregunta
(0,50 s contra 0,41 s). ARM64 no se probó: el teléfono no estaba conectado.

**Ojo:** `pregunta` ya no lee los nidos de la versión 2. Una casa vieja tiene que volver a comer sus libros (`come
<dirección>`): el índice nuevo reemplaza al viejo.

## La biblioteca de pistas para todos los Razares (2026-11-07)

Pedido del Capitán: *"la biblioteca de pistas para todos los Razars, así no duplican memoria"*. Y la regla para escribir
en ella: *"lee el nombre, revisa las pistas sobre esa base y solo agrega lo que aporta algo nuevo"*.

- **Dónde vive:** en el tablero (`JANAX_TABLERO`), la carpeta del anfitrión que ya comparten todos los Janax de la PC.
  Todo lo que se llama `tablero/...` va ahí; si no hay tablero, queda en la carpeta propia. Son solo archivos: nada
  sale de la máquina. `charla.sh` usa `~/razar_tablero` si no se le dice otro.
- **Los nombres salen de lo que guardan, no de un contador.** El índice es `tablero/pistas<huella de la dirección>`; cada
  pedazo es `tablero/pieza<huella de los bytes del libro>-<n>`. Con un contador compartido, dos Razares comiendo a la
  vez tomaban el mismo número y uno pisaba al otro. Con la huella, como Janax es determinista, dos que comen el mismo
  libro escriben los mismos bytes con el mismo nombre (lo mismo que hace git con sus objetos).
- **Solo se agrega lo nuevo:** al comer, cada pedazo se compara con el que ya está con ese nombre; si es idéntico, no se
  escribe. Una regla general que cubre a la vez a otro Razar que ya lo comió, al mismo libro en otra carpeta, a un comer
  cortado a la mitad y a un pedazo roto (que se repara).
- **Lo viejo se devuelve solo si nadie lo nombra:** si el libro cambió, sus pedazos nuevos tienen otra huella. Los
  viejos se borran únicamente si ningún índice de la biblioteca nombra esos bytes (el mismo libro puede estar en otro
  lugar).
- **Formato versión 5:** igual que la 4, con la huella de los bytes en la cabecera (el byte 152) y la dirección en el
  160. El nido viejo de la carpeta propia se borra al volver a comer ese libro.

**Probado** (dos casas, A y B, y un tablero):

| caso | pedazos nuevos | ya estaban |
|---|---|---|
| A come el Nuevo Testamento | 109 | 0 |
| B come el mismo libro | 0 | 109 |
| A lo come otra vez (intérprete) | 0 | 109 |
| B come una copia en otra carpeta | 0 | 109 |
| la copia cambia y B la come (el original sigue usando los viejos) | 109 | 0 |
| la copia cambia otra vez | 109 | 0 (los de la huella anterior se borran: nadie la nombraba) |

El tablero es idéntico byte a byte al modelo. **Un Razar que no comió nada contesta desde la biblioteca:** las seis
preguntas de control dan idénticas al nido viejo, con el traductor y con el intérprete. Una huella FNV de 64 bits puede
repetirse entre dos libros distintos con probabilidad del orden de n²/2⁶⁵ (para diez mil libros, 10⁻¹¹): es criterio,
no medición, y si pasara, comer vería bytes distintos y reescribiría el pedazo.

## El vigía: come solo lo que se escribe en la PC (2026-11-07)

Pedido del Capitán: *"cuando detecte el proceso de nuevo libro escrito, vaya hasta ahí, lo coma y vuelva con las
pistas"*, y *"me sirven todos los de texto o código, lo que sí entiende"*.

- **`vigia.sh [carpetas]`** (`JANAX_VIGIA`, `E:\Comida` si no se le dice otra cosa: la misma carpeta de
  comida que mira Luma; desde el 2026-12-01, porque mirando todo C: y E: gastaba 348 s de procesador cada 10 minutos)
  arranca `vigia.jsm`. El programa duerme
  hasta que el núcleo le da un archivo nuevo y tranquilo (39, ver `documentacion/so/janaxos.md`), mira si es texto y,
  si lo es, escribe su dirección en `come` y lanza `comer` como hijo, firmándole lo que pide. Después vuelve a dormir.
  El libro no se mueve: `comer` lo lee donde está y la biblioteca guarda solo sus pistas.
- **Qué es un libro:** lo que Razar entiende, que es texto. UTF-8 válido y ningún byte cero, mirando el archivo entero,
  sin listas de extensiones. Vale para `.txt`, `.md`, cualquier código, `.json`. Un archivo vacío no es nada para comer.
- **Si no pasa nada, no corre nada.**


**Por defecto en la PC del Capitán** (2026-11-07): el vigía arranca escondido con Windows, desde `razar_vigia.vbs` en la carpeta de Inicio, con su propia casa (`~/razar_vigia`, para no pisarse con la charla en el archivo `come`) y la biblioteca compartida. Lo que hace queda en `~/razar_vigia/vigia.log`. Para que no arranque más, se borra ese `.vbs`. La charla se abre con el comando `razar` (`C:\Users\Nico\bin\razar.cmd`).

## Una pregunta corta tumbaba a Razar (2026-11-07)

Buscando por qué una "á" mal codificada hacía caer una pregunta (código 5, tocar memoria fuera de una sala), apareció
que la letra no era la causa: **toda pregunta de una o dos palabras se caía**, y también preguntar sin ningún libro.
La letra rota solo achicaba la pregunta.

- **Cómo se encontró:** un núcleo de diagnóstico (fuera del repo) que dice en qué instrucción quedó la cabina, corrido
  con el intérprete, dio la instrucción 756. Decodificada, era la lectura de la fila en `windows` (`pulso.inc`).
- **La causa:** las rutinas que recorren ventanas de varias unidades seguidas contaban lo que les quedaba como
  "unidades menos el ancho" y repetían *mientras no fuera cero*. Con menos unidades que el ancho, la cuenta arrancaba
  negativa, nunca pasaba por cero, y seguían de largo fuera de la fila. Eran cuatro: `windows` en `pulso.inc` (ancho
  3) y tres en `negacion.inc` (anchos 2, 3 y 2).
- **La regla, una para las cuatro:** una cuenta de lo que queda nunca arranca debajo de cero. Con menos unidades que la
  ventana, no hay ventana.
- **Y una del lector** (`tok_byte`, `lectura.inc`): una letra de varios bytes tomaba los bytes siguientes aunque no la
  continuaran (`10xxxxxx`), y armaba palabras que no existen ("á" rota + " s"). Ahora un byte que no la continúa la
  termina y se lee solo, que es lo que ya hacía la otra rama del lector.
- **Y la charla:** una vuelta que se caía dejaba escrito su `camino`, y las preguntas siguientes lo heredaban y se caían
  calladas (en una medición corrieron 30 de 297). Ahora cada pregunta empieza su camino de cero.

**Verificado:** "jesus x", "x", "? podr\xe1 salvarse", "jesus \xc3 x", "a \xe1 b", "\xe1" y "? padre de \xe1" terminan
bien en traductor e intérprete (la de la letra rota dice "no conoce una de sus palabras", que es la verdad); preguntar
sin libros también. Con libros sanos nada cambia: las seis preguntas de control dan idénticas, y comer el Nuevo
Testamento da el tablero idéntico byte a byte al modelo.

## Razar entiende preguntas por el mueble, la relación y las flechas que descubre (2026-11-07)

El Capitán, después de verme meterle a mano qué es una pregunta (los bytes de `¿`, las mayúsculas, "la mayoría"):
*"regla general, no le digas nada que lo descubra... es razonamiento artificial"*. Lo hecho a mano se deshizo. Después:
*"solo hay que buscar el mueble y la relación lógica que se adapta a la pregunta"*, y *"necesitamos la silueta lógica
'quién' = '⇒'"*, con la condición de que Razar la descubra.

**Lo que Razar ya había descubierto sola** (`pulso` sobre el Nuevo Testamento, imprimiendo todas sus piezas):
- el `?` es un **interruptor** (165 pares): la misma frase dicha como afirmación y como pregunta;
- entre las asociaciones que surgen, `¿` y `?` van con **no, ni, acaso, sino**;
- los asociados **qué/quién, dónde/qué, quién/cómo, qué/cómo, quién/cuál, acaso/cómo** forman una familia, y además
  aparecen **¿/¡**, **?/!**, **¿/dinos** y **cuando/cuándo**;
- `sentido` descubre los **límites**, los signos que cierran un edificio: `: . « » " ¿ ? ¡ ! [ (`.

**Lo nuevo, en `sentido.jsm`:**
- **Una línea de varias piezas en `q` es una pregunta.** Cada mueble de la pregunta trae los hechos donde está, y
  **encaja** el hecho cuyo esqueleto tiene su medio dicho en la pregunta pegado al mueble, del lado que el hecho lo
  tiene (las marcas aparte, como las decide el lector). La respuesta es el otro núcleo, si la pregunta no lo dice ya. Puede
  venir dicha por el libro o deducida de un esqueleto que se da vuelta, con su porqué.
- **Gana la relación que explica más de la pregunta**: el mueble más las palabras del medio que encajan. Dos pasadas:
  la primera mide cuánto explica la mejor, la segunda dice las que explican eso. Si empatan, quedan todas.
- **Las flechas, descubiertas:** a cada palabra se le vota (Boyer-Moore) el límite que cierra la mayoría de sus
  edificios, y se cuenta. Es **flecha** si ese límite cierra la mayoría de sus edificios, al menos dos (la regla de la
  anécdota, la misma que usa todo Razar), y **no** cierra la mayoría de los del libro. Ningún límite ni ninguna palabra
  se nombra. En el Nuevo Testamento salen dos familias:
  - **flechas de `?`**: qué (271/386), quién (113/145), acaso (89/92), dónde (40/69);
  - **flechas de `:`**: dijo, respondió, dijeron, diciendo, preguntó, decían, voz, escritura, ángel;
  - y "ay", flecha de `!`.

  Son palabras que apuntan a lo que viene después de su límite: "quién" a lo que se pregunta, "dijo" a lo que se dice.
- **Una flecha no es un mueble**, y un hecho que tiene una flecha en su medio **no contesta nada**, porque repite la
  pregunta en vez de llenar el lugar al que apunta. Sin esta regla, "¿quién es el padre de jacob?" contestaba "sabe",
  por "sabe quién es el padre".

**Medido:**

| pregunta | respuesta | el libro dice |
|---|---|---|
| ¿quién es el padre de jacob? | isaac, matán | "isaac, padre de jacob" (las dos genealogías) |
| el padre de jacob | isaac, matán | lo mismo, con o sin "quién" |
| ¿quién fue padre de josé? | jacob | "jacob fue padre de josé" |
| ¿qué es la verdad? | espíritu | "el espíritu es la verdad" (1 Juan 5:6) |
| ¿de quién es hijo jacob? | mesías ❌ | (antes de los enganches, abajo) |

**El orden, con lógica: las palabras son instrucciones** (Capitán: *"las palabras son instrucciones escondidas, así
que resolvé el orden con lógica"*). El encaje ya no pide que el medio esté seguido y en el mismo orden: pide que cada
palabra del medio cumpla lo que la engancha. Todas las palabras del medio están en la pregunta. La que en el hecho
toca al mueble, lo toca en la pregunta (de cualquier lado). La que toca al otro núcleo tiene, de algún lado, un
**lugar libre**: una flecha, el borde de la pregunta o una pieza que no es mueble. Así "padre de isaac" ya no contesta
"¿quién es el padre de jacob?", porque su "de" toca a "jacob", que es un mueble ocupado. Y "jacob, hijo de isaac" sí
contesta "¿de quién es hijo jacob?", porque "hijo" toca a "jacob" y "de" toca a "quién", una flecha.

| pregunta | respuesta | por qué |
|---|---|---|
| ¿quién es el padre de jacob? | isaac, matán | "isaac, padre de jacob" |
| el padre de jacob | isaac, matán | lo mismo |
| ¿de quién es hijo jacob? | isaac | "jacob, hijo de isaac" |
| | matán | **deducido**: "padre de" dado vuelta es "hijo de" (el libro dice "matán, padre de jacob") |
| ¿quién fue padre de josé? | jacob | "jacob fue padre de josé" |
| ¿qué es la verdad? | espíritu | "el espíritu es la verdad" |
| ¿de quién es padre isaac? | jacob | "isaac, padre de jacob" |
| ¿quién es hijo de isaac? | jacob | "jacob, hijo de isaac" |

Siete de siete, con su porqué.

**Lo que falta:**
- pasar esto a la charla, que usa la biblioteca de pistas. `sentido` lee el libro entero en cada consulta: unos 10.000
  millones de instrucciones y 12 s con estas cinco preguntas.

**En la charla (2026-11-07):** una línea sin un `?` suelto es una pregunta hablada. `pregunta` camina las pistas en
silencio y deja los renglones releídos en `libro` (ya no los borra: la charla limpia antes de cada pregunta), y
`sentido` busca el mueble y la relación sobre ellos. **Medido: 2 de 7** sobre los renglones releídos, contra 7 de 7
con el libro entero. Armando el pedazo solo con los lugares del mueble (idea del Capitán) los hechos están todos ("isaac,
padre de jacob" está entre los 50 renglones de jacob), pero **la lógica no sale de un pedazo**: "quién" no aparece en
él, así que no hay flecha, y en 50 renglones la casa no sabe que "el" es relleno. La casa, las flechas y los esqueletos
que se dan vuelta se aprenden del libro entero, y el paso que sigue es guardarlos en la biblioteca al comer. De paso:
la primera pasada del encaje ya no cuenta como mejor una respuesta que la pregunta ya dice.

## Las siluetas de lectura: lo que el libro entero enseña a leer, sumado entre libros (2026-11-07)

Medido antes: sobre un pedazo releído (los 50 renglones de "jacob") ni "el padre de jacob" contesta, aunque "isaac,
padre de jacob" está ahí. En 50 renglones la casa no sabe que "el" es relleno, y "quién" ni aparece. Releer más
alrededor de cada pista tampoco ayudó (2, 1 y 2 de 7 con ventanas de 0, 1 y 2 renglones), y se deshizo. El Capitán:
*"las reglas de lectura no se tienen que perder, es más, se tienen que enriquecer: son siluetas lógicas"*.

**Paso 1, hecho: cada libro deja sus siluetas al comer** (formato 6). En cada entrada de sus pedazos, junto a sus
cuentas, cada palabra lleva:
- el veredicto de la casa en 2 bits: mueble, sin decidir o relleno;
- en cuántos edificios está;
- cada límite que cierra alguno de esos edificios, con cuántos cierra.

Los edificios se cuentan como los cuenta `sentido` (de límite a límite; el fin de renglón no cierra). Al final del
índice va la lista de límites del libro, con cuántos edificios cierra cada uno y el total. Son cuentas: se suman entre
libros. El formato entra en la huella de los pedazos, así que uno viejo nunca se lee como nuevo.

**Medido:** el nido del Nuevo Testamento pasa de 169.587 a 200.243 bytes (+18 %). Las seis preguntas de control dan
idénticas: el lector salta las siluetas sin correrse un bit.

**Paso 2 y 3, hechos: la biblioteca decide cómo se lee el pedazo.** Al sumar las cuentas del juez, `pregunta`
suma también las siluetas de cada palabra del pedazo en todos los libros. Los límites se juntan por sus letras. Decide
como `sentido` (casa: el signo de los veredictos pesados por sus veces; flecha: la regla de siempre, sobre las sumas) y
lo escribe en el archivo `siluetas`. `sentido` lo carga **antes de aprender un solo hecho del pedazo**, y para cada
palabra que conoce usa la casa y la flecha de la biblioteca.

**Medido en la charla**, sobre la biblioteca del Nuevo Testamento y el Génesis chico:

| | pedazo solo | pedazo + siluetas |
|---|---|---|
| ¿quién es el padre de jacob? | ❌ | isaac, matán |
| el padre de jacob | ✅ | isaac, matán |
| ¿de quién es hijo jacob? | ❌ (david) | isaac |
| ¿quién fue padre de josé? | ❌ | jacob |
| ¿qué es la verdad? | ✅ | espíritu |
| ¿de quién es padre isaac? | ❌ | jacob |
| ¿quién es hijo de isaac? | ❌ (david) | jacob |

Siete de siete, igual que con el libro entero. Lo que el pedazo no alcanza es la deducción de matán (padre de dado
vuelta es hijo de): esa prueba necesita muchos pares, y es la tercera silueta, la de los esqueletos, que todavía no viaja.
**El pedazo sí alcanzaba** (Capitán: *"sí alcanza"*). Lo que faltaba era leerlo con lo que Razar ya había aprendido:
la frase de la sección anterior, *"la lógica no sale de un pedazo"*, valía solo para un pedazo leído sin memoria.

**Falta:**
- que la pregunta mire desde el mueble y amplíe hasta encontrar la respuesta.

Las casas con índices de versión 5 tienen que volver a comer sus libros (el vigía lo hace solo cuando cambian).

**La tercera silueta: las vueltas de los esqueletos** (2026-11-07). "Padre de" dado vuelta es "hijo de" se prueba con
muchos pares, y un pedazo no los tiene: con el libro entero se deducía "matán" para "¿de quién es hijo jacob?", y en
la charla no.
- **`sentido` come:** si la casa tiene un `come`, lee ese libro en el anfitrión, prueba sus esqueletos como siempre y
  deja en la biblioteca `tablero/esqueletos<huella de sus bytes>`. Cada relación entre dos esqueletos va con dos pares
  o más, con si se dan vuelta, cuántos pares la prueban y las letras de los dos medios. Nuevo Testamento: 2.646
  relaciones, 1,9 s. Comer pasa ahora por los dos: la charla (`come`) y el vigía lanzan `comer` y después `sentido`.
- **Al contestar, `sentido` suma las vueltas de todos los libros** por las letras de los dos esqueletos, en los dos
  sentidos, y para cada esqueleto se queda con la vuelta probada por más pares. Al deducir usa primero esa, y si no hay
  ninguna, la del pedazo.
- **Medido en la charla:** "¿de quién es hijo jacob?" da isaac (el libro lo dice) y **matán, deducido**: "porque
  'padre de' dado vuelta es 'hijo de', pares probados en la biblioteca: 4". Con el libro entero todo sigue idéntico.
- **En bits** (formato 2, el mismo día). Antes pesaba 235 KB en cajas de 8 bytes, más que el nido entero. Ahora el
  archivo es así:
  - una cabecera `{2, relaciones, piezas, bits de un índice}`;
  - un **diccionario**: cada pieza distinta una sola vez, con gamma(bytes + 1) y sus letras de 8 bits;
  - las relaciones: 1 bit de si se da vuelta, gamma de sus pares y de las piezas de cada medio, y cada pieza como
    índice del diccionario. Los bits de un índice son los menos que cuentan todas las piezas.

  En memoria todo sigue igual. `eb_encode` traduce al guardar y `ed_decode` traduce al leer, así que el que deduce no
  cambia.
  - Nuevo Testamento: **235.648 → 18.608 bytes (12,7 veces menos)**, con 2.646 relaciones, 580 piezas distintas e
    índices de 10 bits.
  - Las dos preguntas de jacob dan idéntico, con el mismo número de control. Contestar tarda un 6 % más, por leer los
    bits.
  - El lector no confía en el archivo. Rechaza un índice fuera del diccionario, una letra o un número más allá del
    final, y cualquier formato que no sea el 1 o el 2.
  - Al comer, se borra el archivo del formato 1 del mismo libro (su nombre lleva la sal 1, el nuevo la 2), así nada se
    cuenta dos veces. Un formato 1 que nadie vuelva a comer se sigue leyendo.
- **Pendiente:** cuando un libro cambia, su archivo de vueltas viejo queda. Falta devolverlo como se devuelven los
  pedazos.

## La biblioteca guarda huellas, no palabras (2026-11-07)

Regla del Capitán: *"Razar estudia siluetas, no se deja estructuras exactas de nada... solo queremos su estructura, no
su contenido"*. Hasta acá los pedazos guardaban las letras de todas las palabras del libro, empaquetadas en bits, y el
índice tenía en claro la primera palabra de cada pedazo. Ya no.

- **Formato 7:** `comer` cambia cada palabra por los 8 bytes de la huella de sus letras (FNV-1a, el byte más bajo
  primero; `hide_words`), justo antes de ordenar y escribir. El orden, los pedazos y el índice no cambian de forma:
  la "palabra" pasa a ser su huella.
- **Al preguntar**, la palabra propia se esconde igual (`pz_hide`) antes de buscarla en un pedazo (`pz_find`) o de
  contarla (`pz_hprint`). Para marcar los renglones, las palabras caminadas se guardan por su huella escondida
  (`PZHT`), así una palabra del pedazo se reconoce sin letras.
- **Lo que sigue con letras**, a propósito:
  - las siluetas de la casa (`siluetas`), que son de la lectura propia y no van a la biblioteca;
  - los medios de las vueltas de esqueletos ("hijo de"), que son estructura;
  - la dirección del libro, que hace falta para ir a releerlo.
- **Medido:**
  - las 12 preguntas de control dan **idéntico byte por byte** contra la biblioteca de letras: 9 habladas y 3 con
    huecos, incluido matán deducido;
  - en los índices, las palabras legibles bajan de 112 a solo las de la dirección;
  - el nido del Nuevo Testamento sube de 200.243 a **256.488 bytes (+28 %)**. Una huella son 64 bits, más que las
    letras que compartían su comienzo con la palabra anterior. Es el precio de no guardar contenido.
- Un índice de formato 6 ya no se lee: cada libro se vuelve a comer, y sus pedazos viejos con letras se devuelven al
  comerlo (su huella de bytes cambió de sal, de 6 a 7).

## La charla contesta con la oración que pensó (2026-11-07)

El Capitán: *"que no me conteste con siluetas, que me conteste la respuesta que pensó"*. Antes, la respuesta salía
como `-> determinista (el libro dice: janax "_ es _" determinista)`, y el esqueleto entre comillas parecía la
respuesta. Ahora sale la oración armada con el hecho:

- **Lo que dice el libro:** "janax es determinista".
- **Lo deducido:** el hecho dado vuelta, con su marca: "jacob, hijo de matán (lo deduje)".

Las marcas se pegan a la palabra de antes (`put_glue`). El porqué ya no se escribe en la charla. El modo del libro
entero no cambia.

## Las preguntas del propio libro: el instrumento (2026-11-07)

La idea del Capitán: que Razar aprenda a contestar estudiando cómo se contestan las preguntas en los libros, con
formas plásticas (enganches, no orden exacto) que se suman entre libros. Antes de construirlo, se mide si hay con qué.

- **Cómo encuentra una pregunta, sin que se le diga:** un edificio es pregunta cuando una de sus flechas lo cierra con
  el límite propio de esa flecha. Las flechas y los límites ya los descubre solo. La respuesta candidata es el
  edificio de al lado (`qa_count`, una línea más en el informe del libro entero).
- **Nuevo Testamento:**
  - las flechas salen de dos clases: las de "?" (qué, quién, acaso, dónde) y las de ":" (dijo, respondió, preguntó);
  - **3.119 preguntas**, y en **305** la respuesta de al lado vuelve a decir un núcleo de la pregunta;
  - mirando ejemplos, casi todas son retóricas ("¿acaso no profetizamos en tu nombre? ¿no expulsamos...?") o son
    anuncios de un diálogo ("le dijeron:"). Las de la forma "¿qué es X? X es tal" son casi ninguna.
- **Conclusión:** el instrumento anda, pero el Nuevo Testamento casi no enseña a contestar. Hacen falta libros que
  pregunten y contesten de verdad.

## Aprende a contestar de las preguntas de los libros (2026-11-07)

El Capitán: *"que estudie las preguntas de los libros"*, con *"estructuras plásticas, no rígidas"*, y la regla de la
casa: Razar crea sus propias reglas.

- **Qué aprende:** en cada pregunta del libro (`qa_scan`) se mira cada núcleo que la respuesta de al lado vuelve a
  decir, y cada hecho de la respuesta del que ese núcleo es una punta. El enganche es la palabra del hecho pegada al
  núcleo. Se cuentan juntos dos datos: de qué lado del núcleo estaba el enganche en la pregunta (antes o después) y de
  qué lado quedó el núcleo en la respuesta (`qa_learn`, tabla `QLT`).
- **Plástico:** no importa el orden exacto ni que el enganche esté pegado al núcleo en la pregunta. Alcanza con antes o
  después, así una lección de "¿qué es la luz?" sirve para "¿qué es janax?".
- **Cómo lo usa:** cuando un hecho encaja con la pregunta, se mira el enganche (`ql_decide`). Si los libros enseñaron
  con dos respuestas o más (la regla de la anécdota) que el núcleo va de un lado, el hecho tiene que tenerlo de ese
  lado. Si no enseñaron nada, o empataron, no decide.
- **Un pedazo no enseña:** en la charla, el pedazo releído no aprende (son preguntas a medias). Al comer, cada libro
  entero deja sus lecciones en `tablero/preguntas-<huella de sus bytes>`, con qwords {1, cuántas} y cada una {lado en
  la pregunta, respuestas con el núcleo antes, después, bytes del enganche} y sus letras. Los enganches son palabras de
  estructura. Al contestar se suman las de todos los libros (`pq_file`).
- **Medido**, con una biblioteca de Nuevo Testamento, Asimov y esta documentación:
  - entre las lecciones sumadas está `es<2/0`: dos veces, una pregunta con "es" antes del núcleo se contestó con el
    núcleo antes de "es";
  - **"¿qué es janax?"** antes daba "letra es janax" y "janax es determinista". Ahora da solo **"janax es
    determinista"**;
  - las 12 preguntas de control dan idéntico contra el programa anterior sobre la misma biblioteca.
- **Lo que no está probado:** la lección de "es" se apoya en solo dos respuestas, el mínimo. Con más libros que
  pregunten y contesten, se hace firme o se da vuelta. "¿Qué es la ley?" sigue dando "pecado es la ley": lo que se
  engancha a "ley" es "la", y los libros enseñaron que con "la" el núcleo va después.

## El pegamento entre construcciones: el instrumento (2026-11-07)

El Capitán: que Razar *"vuelva rica la respuesta: adjetivos, verbos, construcciones, pegamento, estructura, que pueda
pensar en mecanismos cada vez más complejos recombinando"*. Primer paso: medir cómo une el libro sus propias
construcciones, sin decirle qué es un pegamento.

- **Qué cuenta (`glue_count`):**
  - cada hecho de un esqueleto probado (dos pares o más) se anota en el orden del libro (`GMODE 6`, `f_glue`);
  - cada uno se cruza con los hechos que arrancan donde él termina o hasta dos unidades después;
  - lo que hay entre los dos es el **pegamento**: `=` si el mismo núcleo cierra uno y abre el otro, `+` si van pegados,
    y si no, las unidades del medio (`|` es un fin de renglón);
  - se cuentan los pegamentos y las **construcciones** (esqueleto, pegamento, esqueleto) vistas dos veces o más.
- **Medido:**

  | Libro | Uniones | Pegamentos probados | Construcciones probadas |
  |---|---|---|---|
  | Nuevo Testamento | 114.406 | 2.981 | 10.412 |
  | Asimov | 46.384 | 2.130 | 2.969 |
  | esta documentación | 16.213 | 637 | 1.569 |

  - Los que más unen, descubiertos solos: el núcleo compartido, ",", "de", "y", "que", ", y", "a", ": «" (la cita),
    "se", "por".
  - En la documentación aparecen los propios del markdown: "/", "(", "`".
- Las respuestas no cambian: el número de control del libro entero da igual.
- **Lo que sigue:** usar estas construcciones para componer la respuesta. Primero juntar los hechos del mismo núcleo y
  la misma construcción con el pegamento que el libro usa entre una construcción y sí misma; después enganchar hechos
  por el núcleo compartido.

## Piensa: se pregunta y se contesta (2026-11-07)

El Capitán: la estructura es la subrutina y los muebles son sus argumentos, y las respuestas se recombinan. No es
construir subrutinas de verdad, es aplicar ese concepto a la estructura y a los muebles. *"Que no sean respuestas
solamente sino la pregunta que ella misma se hace o lo que analiza... y eso es un while."*

- **El ciclo (`think`):** después de cada respuesta que dice el libro, Razar sigue desde la palabra en la que la
  respuesta termina.
  - Las composiciones del libro (`GKT`, ahora con sus dos esqueletos) dicen con qué estructura siguió el libro desde
    una palabra donde terminaba otro hecho (`=`), probada dos veces o más.
  - Esa estructura con un hueco es la pregunta que se hace. Un hecho del libro la contesta, y la palabra nueva es
    desde donde sigue.
  - Es un `while`: sigue mientras haya pregunta y respuesta. Una palabra ya pensada no se vuelve a preguntar, así que
    termina solo.
- **Plástico:** vale la estructura que el libro usó para seguir viniera de donde viniera, no solo desde la misma
  estructura de la respuesta. La versión rígida no pensaba nada en un pedazo.
- **Una estructura de pura marca no pregunta nada** (`sk_word`). Es la misma regla que ya había para contestar.
- **Medido en las preguntas de control** (biblioteca NT + Asimov): las respuestas siguen idénticas y aparecen 58
  líneas de pensamiento. Por ejemplo, desde "jacob, hijo de isaac":
  `isaac, hijo de ? -> isaac, hijo de abraham`, `dios de ? -> dios de jacob`; y desde "pecado es la ley":
  `ley de ? -> ley de moisés`. Hay pasos flojos, como "abraham, el dios" o "efecto la promesa".
- **Lo que falta:**
  - en la charla real, con pedazos chicos, todavía no piensa, porque un pedazo no prueba composiciones. Igual que las
    otras siluetas, tienen que venir de la biblioteca;
  - y para seguir a una palabra nueva tiene que poder ir a releer sus renglones.

## Las composiciones viajan a la biblioteca (2026-11-07)

Un pedazo releído no prueba composiciones, así que en la charla real Razar no pensaba. Ahora pasa lo mismo que con las
otras siluetas:

- **Al comer** (`eng_eat`), cada libro entero deja `tablero/enganches-<huella de sus bytes>`, con sal 5. Guarda cuántas
  veces siguió desde una palabra donde terminaba otro hecho, con cada esqueleto, sumado sobre lo que venía antes (lo
  plástico que pregunta `think`).
  - El medio se guarda por sus letras, porque el número de una palabra es solo de esa lectura.
  - El archivo son qwords {1, cuántas}, cada una {veces, piezas}, y cada pieza {bytes, letras rellenas}.
- **Al contestar** (`pe_file`), cada esqueleto cuyas piezas conoce esta lectura rehace su llave igual que `gather` y
  suma sus veces a `GKT`. `glue_count` ahora corre antes de `lib_load`, que es quien suma.
- **Medido** sobre una copia de la biblioteca real (22 libros):
  - "¿qué es janax?" → "janax es determinista", y piensa: `determinista( el ? -> determinista( el libro`,
    `libro de ? -> libro de thomas`;
  - las preguntas de control sobre NT + Asimov dan respuestas y pensamientos idénticos.
- **Lo que falta:**
  - los archivos pesan 643 KB en qwords para 22 libros, y hay que pasarlos a bits como las vueltas;
  - "¿qué es razar?" todavía no piensa, porque el pedazo no tiene hechos que arranquen en "autónomo" ni en
    "determinista". Para seguir a una palabra nueva tiene que ir a releer sus renglones.

## Relee para seguir pensando (2026-11-07)

Pensar es caminar: cuando el pensamiento se queda sin hechos en una palabra, Razar va a releer sus renglones.

- **`sentido`** anota en `pensar` la palabra en la que cada pensamiento se quedó sin hechos (`want_word`, una vez cada
  una). Al terminar la pregunta escribe el archivo, o lo borra si no pidió nada (`want_write`).
- **La charla** (`charla.sh`) hace el `while` entre programas:
  1. suma las palabras pedidas al camino;
  2. `pregunta` relee sus renglones (y los de la pregunta, que agrega sola);
  3. `sentido` piensa de nuevo.

  Corta cuando no pide ninguna palabra que no haya leído ya. Nada corre por las dudas: solo se relee lo que el
  pensamiento pidió.
- **Medido** sobre una copia de la biblioteca real:
  - "¿qué es razar?" ahora piensa: después de "razar es determinista" sigue con `determinista( el ? -> determinista(
    el libro` y `libro de ? -> libro de thomas`. Antes no pensaba nada;
  - las preguntas de control dan idéntico;
  - **costo:** cada vuelta es un `pregunta` y un `sentido` más. Una pregunta pasó a tardar unos 14 a 19 s en la
    charla.
- **Flojo todavía:** los pasos se apoyan en estructuras pobres ("_ ( el _", sacado del markdown) y en palabras que no
  dicen mucho.

## Piensa en anchura: todas las ramas a la vez (2026-11-07)

El Capitán: *"dejá los while tejidos, pero aprovechá el impulso para tejer todo en el camino... quiero que aprenda,
asumo el riesgo"*.

- **`think` en anchura:**
  - desde cada palabra, todas las ramas: cada hecho de la lectura que arranca en ella;
  - la estructura del hecho tiene que ser una con la que los libros siguieron desde una palabra donde terminaba otro
    hecho (`KCT`, sumado de las composiciones `=` de `GKT` con las de la biblioteca), probada dos veces o más y con una
    palabra en su medio;
  - la palabra nueva entra a la fila y se piensa a su turno;
  - una palabra desde la que no siguió ninguna rama se pide para releer, y todas las pedidas van juntas a la vuelta
    siguiente.
- **Índice:** los hechos se encadenan por la palabra en la que arrancan (`th_build`: `THH` por palabra, `THN` por
  hecho), así cada palabra recorre solo sus hechos.
- **El freno, medido:** sin freno, abrir todas las ramas conecta casi todo con todo. El freno es la regla de la
  anécdota aplicada al hecho mismo (`th_twice`): una rama sigue solo si ese par, con esa estructura, la lectura lo dice
  dos veces o más.

  | Pregunta (NT + Asimov) | Pensamientos sin freno | Con freno | Palabras que pide |
  |---|---|---|---|
  | ¿quién es el hijo de dios? | 7.674 | 656 | 218 |
  | ¿dónde nació jesús? | 3.538 | 190 | — |
  | ¿de quién es hijo jacob? | 887 | 86 | 54 |
  | ¿qué es la ley? | 585 | 14 | 11 |

  Con freno, desde "jacob, hijo de isaac" la genealogía se teje sola: "hijo de david", "hijo de judá", "hijo de
  matat", "hijo del hombre", "dios de abraham". Las respuestas siguen idénticas.

## Elige: su genoma y su historia (2026-11-07)

El Capitán: *"no quiero una respuesta determinista de memoria, quiero la de un organismo que elige qué poner, qué no
poner y cómo ponerlo"*; y la semilla, *"una mezcla de su genoma con la libertad"* de su propia historia.

- **Genoma (`GEN`):** cada Razar nace con su primera pregunta y lo que sabía entonces, y lo guarda en su casa
  (`genoma`, 8 bytes, `th_genome`). Desde ahí es suyo.
- **Historia (`HIST`):** la suma de las huellas de cada etiqueta de su biblioteca, así no depende del orden. Cada libro
  que come la cambia.
- **Semilla (`th_seed`):** genoma, historia, la pregunta y la palabra desde la que piensa, todo por letras. Alimenta un
  sorteo propio (`th_rand`, splitmix64).
- **Cómo elige (`th_branches`):** desde cada palabra ya no dice todas las ramas. Cada hecho que puede seguir vota con
  las veces que los libros siguieron con su estructura (un par dicho n veces vota n veces), y el sorteo elige una. Lo
  que no elige no lo dice ni lo piensa: sale una línea de pensamiento suya.
- **Determinismo:** el mismo Razar, con la misma historia y la misma pregunta, elige lo mismo (verificado). Otro
  genoma, u otros libros, otra elección. La regla de la casa sigue en pie.
- **Medido** con "¿de quién es hijo jacob?":
  - el Razar A (nacido preguntando por jacob) piensa "isaac y jacob";
  - el Razar B (nacido preguntando por la ley) piensa "isaac y el dios", y después "dios de abraham";
  - en las preguntas de control, las respuestas siguen idénticas y los pensamientos bajan de 946 líneas a 28.

## Lo que piensa lo forma (2026-11-07)

El Capitán: que lo que piensa también lo cambie.

- **Pensar algo cuenta como leerlo una vez más.**
  - Cada pensamiento elegido queda en el diario de su casa (`diario`: qwords {1, cuántos}, cada uno {huella, veces}).
  - La huella es por letras: la palabra, el medio de la estructura y la respuesta (`th_tkey`). Va solo la huella, nunca
    las letras.
- **Cómo pesa (`th_votes`):** la próxima vez que esa rama es candidata, cada vez que la pensó vota como un hecho más,
  con las mismas veces que los libros siguieron con su estructura. No hay número inventado: un pensamiento vale lo que
  una lectura.
- **Su historia incluye lo que pensó:** la huella del diario (`DIAH`) entra en la semilla, así después de pensar elige
  desde otro lugar.
- **Medido:** el Razar B preguntó cuatro veces "¿de quién es hijo jacob?" en su casa.
  - Las tres primeras pensó "isaac y jacob", y el diario lo fue reforzando.
  - La cuarta, con lo pensado ya en su historia, tomó otro camino: "isaac y el dios", y de ahí "dios de jacob".
  - Las preguntas de control dan respuestas idénticas.

## Un camino, un voto (2026-11-07)

Revisión de la sección anterior. "Pensar algo cuenta como leerlo una vez más" inflaba. Medido con un instrumento
provisorio: preguntando 20 veces lo mismo sin leer nada nuevo, los votos de "isaac y jacob" subían 66 por vuelta
(66, 132, 198 ... 990). Era rumiar, no convicción.

El Capitán: *"pensar de la misma manera, aunque sea siempre diferente, puede ser reafirmación positiva; lo que hace
diferencia es la diversidad de pensamiento y las veces que uno piensa lo mismo"*. Llegar a lo mismo por caminos
distintos es corroboración independiente. Repetir el mismo camino no lo es.

- **La unidad de voto es la ruta:** la cadena de pensamientos que llevó hasta ahí (`THCH`, que arranca en la palabra
  de la respuesta y se pliega con cada pensamiento elegido).
- **El diario (formato 2)** guarda {huella de la ruta, huella del pensamiento, veces}. Por pensamiento se cuentan sus
  rutas distintas (`DRC`).
- **Votos (`th_votes`):** cada ruta distinta vale una lectura. Pensar lo mismo por la misma ruta solo suma veces, que
  quedan para medir rumiar contra convicción, pero no vota.
- **La semilla** usa la suma de las rutas, así repetir no la mueve.
- **Medido**, 20 vueltas sin texto nuevo: 66 la primera, 132 desde la segunda, y ahí se queda. Las preguntas de
  control dan idéntico.

## El pensamiento contesta: preguntas de dos pasos (2026-11-07)

Pedido de la revisión: "respuestas idénticas" no prueba que pensar sirva. Hace falta un juego de preguntas que **solo
se contestan pensando**.

- **El juego (`pasos`)**, sobre el Nuevo Testamento, por la charla con su relectura:
  - "¿de quién es hijo el padre de jacob?" → abraham;
  - "¿de quién es hijo el padre de judá?" → isaac;
  - "¿de quién es padre el hijo de isaac?" → judá.
- **Antes: 0 de 3.** Daba solo el paso intermedio. Medido, encontré dos causas:
  1. pensaba desde la última palabra de la oración ("jacob", lo preguntado) y no desde lo que acababa de aprender (la
     respuesta, "isaac");
  2. nada lo guiaba hacia lo que pedía la pregunta.
- **Lo que cambió:**
  - **Piensa desde la respuesta** (`QOTH`).
  - **La guía son los muebles de la pregunta** (Capitán: *"la guía son los muebles"*). Una rama es guiada cuando el
    medio de su estructura lleva un mueble de la pregunta: dicho en ella y que la casa no tiene por cimiento, como
    "hijo" o "padre"; "de" y "el" son estructura (`th_goal`). El sorteo elige primero entre las guiadas. Si no hay
    ninguna, pide releer esa palabra, porque la pregunta sigue apuntando ahí.
  - **La pregunta es una receta:** cada mueble se gasta una vez (`TCS`, `th_spend`). La respuesta gasta su núcleo y
    los muebles de su medio, y cada rama guiada gasta los suyos. Cuando no queda ninguno, la pregunta está contestada
    y lo que sigue es pensamiento libre. Esto sacó la genealogía entera que seguía de largo.
  - **Una rama guiada no necesita la regla de la anécdota:** la pregunta ya es el filtro, y alcanza con que el libro lo
    diga, igual que para una respuesta directa. El pensamiento libre sigue con su freno.
  - Lo pensado se dice como respuesta: "isaac, hijo de abraham (lo pense)".
- **Ahora: 3 de 3**, cada una con su paso intermedio y sin ruido detrás. Las preguntas de control dan idéntico.
- **Pendiente** (Capitán): una palabra de estructura puede ser el mueble cuando es de lo que se habla ("¿qué significa
  con?"). Eso se sabe por el lugar que ocupa en la pregunta, no por la palabra.

## Una estructura como mueble: "¿qué significa con?" (2026-11-07)

El Capitán: *"la guía son los muebles, a menos que la estructura se trate como un mueble, por ejemplo qué significa
'con'"*. Antes, la pregunta no encajaba con nada: "con" es cimiento y no quedaba ningún mueble que buscar.

- **Cuándo es mueble, por su lugar (`q_struct`).** Una estructura une dos cosas, así que en el libro casi nunca cierra
  un edificio.
  - Si la última palabra de la pregunta es cimiento de la casa (ni marca ni flecha) y el libro la pone justo antes de
    un límite menos seguido de lo que cierra un edificio en cualquier lado, entonces en la pregunta no une nada: se
    está hablando de ella.
  - La comparación es `fin / veces < edificios / unidades`, relativa al propio libro. No hay umbral fijo.
- **Qué contesta:** el significado de una estructura es cómo se usa. Busca el hecho de su esqueleto `_ w _` (con la
  llave que arma `gather`) que la lectura más dice, y lo dice como oración con "(asi se usa)".
- **Medido** (Nuevo Testamento): "¿qué significa con?" → **"dios con nosotros (asi se usa)"**. Antes: ninguna
  relación. Las preguntas de control dan idéntico, y las de dos pasos siguen en 3 de 3.
- Solo entra cuando ningún mueble de la pregunta encontró respuesta.

## Mediciones de la revisión, composiciones en bits y la biblioteca sin huérfanos (2026-11-07)

**Lecciones apoyadas en dos casos** (instrumento provisorio, no quedó en el código). En cada pregunta la biblioteca (NT +
Asimov + documentación) carga entre 63 y 112 lecciones: 14 a 24 de un caso (no deciden), 15 a 20 de dos, y 29 a 32
de tres o más.
- En "¿de quién es hijo jacob?" **todas** las decisiones (34) y rechazos (32) se apoyan en lecciones de dos casos.
- En "¿quién es el padre de jacob?" (818 decisiones), "¿hijo de dios?" (2.982) y "¿qué es la ley?" (120), ninguna.
- Las lecciones flojas deciden poco, pero donde deciden lo hacen solas. Hacen falta más libros que pregunten y
  contesten.

**Pensamientos contra tamaño** (12 preguntas de control):

| Biblioteca | Bytes | Pedazos | Pensamientos | Tiempo |
|---|---|---|---|---|
| NT + génesis | 0,97 MB | 1,08 MB | 10 | 15,1 s |
| NT + Asimov | 1,35 MB | 1,24 MB | 6 | 14,4 s |
| + documentación | 1,51 MB | 1,32 MB | 29 | 15,8 s |
| biblioteca real | 2,27 MB | 1,65 MB | 28 | 21,8 s |

Con una línea de pensamiento por respuesta, la cantidad depende de las composiciones, no del tamaño. El tiempo crece
menos que la biblioteca: 2,3 veces más biblioteca cuesta 1,4 veces más tiempo.

**Composiciones en bits.** El codificador de las vueltas sirve para las dos cosas: comparten el diccionario de piezas
y los índices. `DKIND` dice qué lleva cada entrada (vuelta: dada vuelta, pares y piezas de cada medio; composición:
gamma de sus veces y de sus piezas).
- Medido en la misma biblioteca: **656.800 → 75.603 bytes (8,7 veces menos)**.
- Respuestas y pensamientos idénticos contra la versión en cajas de 8 bytes.

**La biblioteca sin huérfanos.** Cuando un libro cambia, sus vueltas, lecciones y composiciones viejas quedaban, y se
contaban dos veces. En una copia de la biblioteca real había 45 archivos así sobre 95. Ahora vale la misma regla que
para los pedazos: **lo que ningún índice nombra se devuelve** (`lib_sweep`, en `comer`).
- Al comer, `comer` calcula los nombres que da cada índice: la huella de los bytes, sacada de su sal con la inversa
  del primo de FNV (`0xCE965057AFF6957B`), y salada como la sala `sentido` (2 y 1 las vueltas, 3 las lecciones, 5 las
  composiciones).
- Devuelve todo archivo de esos tipos cuyo nombre no salga de ninguno.
- Cubre las versiones viejas de un libro y los libros borrados.
- Medido: 45 huérfanos → 0.

Las preguntas de control dan idéntico, y las de dos pasos y "¿qué significa con?" siguen igual.

## La oración, no el recorrido (2026-11-07)

El Capitán: *"construime la oración, no el recorrido"*. Antes, cada pensamiento salía como "me pregunto: X ? -> X Y".

- **Se enhebra (`th_line`, `th_say`):** cada pensamiento arranca en la palabra donde terminó el anterior, así que sigue
  en la misma oración con su medio y su palabra nueva, igual que el libro compone por el núcleo compartido (`=`). Si
  la respuesta no termina en la palabra desde la que piensa, la oración se cierra y el pensamiento arranca una nueva
  (`LINEO`).
- **Lo que contesta una pregunta guiada** sigue en su propia línea con "(lo pense)", porque es otra respuesta.
- **Medido:** "¿qué es janax?" → "janax es determinista( el libro de cualquier lugar de la pc". "¿de quién es hijo el
  padre de jacob?" → "isaac, padre de jacob" / "isaac, hijo de abraham (lo pense)" / "abraham, el dios de jacob".
  Las 24 respuestas de control siguen empezando igual que antes.

## Sin relación que encaje: lo que el libro dice del mueble (2026-11-07)

"¿quién es jacob?" daba "ninguna relación encaja". Si nada encaja y no se pregunta por una estructura, la pregunta
igual pregunta por su mueble.
- **`q_about`:** de cada núcleo de la pregunta (mueble, no flecha) dice el hecho de un esqueleto probado, con una
  palabra en su medio, que lo tiene en una punta y que la lectura más dice. Después piensa desde la otra punta,
  tejiendo como una respuesta del libro.
- **Medido** (Nuevo Testamento): "¿quién es isaac?" → "dios de isaac"; "¿quién es herodes?" → "herodes, en efecto de
  sus movimientos". Contesta, pero flojo: lo que más se dice suele ser lo que menos informa. Lo que corresponde es
  elegir con la vara del juez (lo que ese hecho dice acá por encima de lo que dice en cualquier lado), no por cantidad.
- **La causa de "¿quién es jacob?" y "¿quién es jesús?" está antes:** en esas lecturas la casa tiene a "jacob" (en la
  biblioteca real) y a "jesús" (en el Nuevo Testamento) por **cimiento**, no por mueble (medido: `g_core` 0). Ningún
  hecho los tiene en una punta, así que no hay qué decir. Los nombres muy frecuentes terminan clasificados como
  estructura. Es un problema de la casa.

## Las reglas de lectura vienen de los libros enteros: el interruptor (2026-11-07)

"¿quién es jesús?" (Nuevo Testamento) y "¿quién es jacob?" (biblioteca real) no contestaban. Medido con un instrumento
provisorio: en esas lecturas, el detector de negación tomaba a "jesús" y a "jacob" por el **interruptor** (el "no"),
y la casa los tenía por cimiento.

**La causa es general:** en la charla, el pedazo se arma con los renglones de la palabra preguntada, así que esa
palabra está en todos los renglones por construcción, y cualquier regla de lectura aprendida del pedazo sobre ella sale
torcida. Antes de esto se probó un parche ("un mueble no es el no") y el Capitán lo frenó: *"no es regla general, es un
caso específico"*. La regla general ya era de la casa: *"las reglas de lectura no se pierden, se enriquecen: son
siluetas"*. Un pedazo releído sirve para buscar hechos, no para aprender a leer.

- **`comer`** corre el detector de negación sobre el libro entero (`distill_no`). En la silueta de cada palabra, el
  veredicto de la casa ocupa 2 bits y usaba tres valores. El cuarto, el 3, queda para "cimiento que es el interruptor
  del libro". El formato no cambia.
- **`pistas`** suma, por palabra y entre libros, las veces que la tomaron por interruptor (`PZOCC`, quinto campo), y
  escribe en `siluetas` un campo más: 1 si la mayoría de sus veces los libros la tomaron por interruptor.
- **`sentido`** toma ese campo de la biblioteca para cada palabra que conoce (`sil_load`), en vez del que aprendió del
  pedazo.
- **Medido** (NT + Asimov + génesis, vueltos a comer):
  - "¿quién es jesús?" → "jesús es realmente", y "¿quién nació en belén?" → "belén de judea". Antes: ninguna
    relación;
  - ninguna respuesta de control de antes se perdió;
  - aparecen respuestas nuevas, porque "jesús" ahora tiene hechos: "eres el mesías, el hijo de dios de abraham, de
    isaac y de jacob", y otras flojas, como "dicen que nació";
  - las de dos pasos siguen en 3 de 3, más "abraham era hijo de tera (lo pense)".
- Hay que volver a comer los libros para que dejen su interruptor.

## El diccionario de instrucciones (2026-11-07)

El Capitán: *"el lenguaje son instrucciones y las oraciones programas"*; *"necesitamos un diccionario de instrucciones:
eso sí se tiene que almacenar y perfeccionar"*; *"no solo nos sirve lo común, sirve todo lo comprobado"*.

- **Qué es una instrucción:** una palabra que la casa tiene por cimiento.
- **Cómo trabaja:** cada aparición trabaja entre lo que tiene a la izquierda y a la derecha, y cada lado es mueble (M),
  estructura (E) o un límite, una marca o un borde (L). Son nueve formas. Además se anota si "_ w _" se da vuelta
  sobre sí mismo (`<>`: une dos que se pueden cambiar de lugar, los pares simétricos de su esqueleto).
- **Todo lo comprobado vale:** cada forma que el libro muestra dos veces o más (la regla de la anécdota) es una función
  probada de esa instrucción. No se la reduce a la mayoría, porque "la" abre un mueble y también ocupa un lugar ("la
  envió"). Cuál está haciendo en cada aparición lo decide su lugar.
- **Se guarda y se perfecciona:**
  - al comer, cada libro deja sus cuentas en `tablero/funciones-<huella>` (sal 9, `ins_scan` y `ins_eat`): por
    instrucción, sus veces, las nueve formas y lo que se da vuelta, con sus letras, porque es estructura;
  - al leer, la biblioteca suma las de todos los libros (`pf_file`), y el informe del libro entero lo muestra
    (`ins_report`);
  - la limpieza (`lib_sweep`) devuelve la parte de un libro que cambió.
- **Medido** (NT + Asimov, 37 KB):
  - "y": M_M 2533, M_E 2506, L_M 1313, L_E 1380, y se da vuelta 29;
  - "la": E_M 4526, M_M 1924, L_M 826;
  - "lo": E_M 723, M_M 467, M_E 445, L_M 262.

  Las respuestas no cambian, y las de dos pasos siguen contestando.
- **Lo que sigue:** usar el diccionario para el sujeto tácito. Hay que reconocer dónde una instrucción ocupa el lugar de
  un sujeto, y dónde une o abre, para no tomar "y" ni "para" por un "él".

## La ortografía que prueban los libros (2026-11-07)

El Capitán: *"a veces la instrucción puede estar mal escrita: debe inferirla por lo que se le parece en el fondo, su
núcleo"*; y la regla: *"las que no respeten la regla: no hay regla para yyyy, ni para dle ('dl'), ni para porqe ('qe')"*.

- **La regla es de los libros:** qué dos letras siguen una a la otra dentro de una palabra. Un par está probado cuando
  lo tienen dos palabras distintas (la regla de la anécdota; una vez por palabra, así "yyyy" no se prueba a sí misma).
  Cada libro deja sus pares al comer (`tablero/ortografia<huella>`, sal 11, `ort_eat`), la biblioteca los suma
  (`ort_load`), y el libro que se está leyendo también es evidencia de su propia ortografía.
- **Mal escrita:** una palabra dicha una sola vez (dicha dos o más, es un término: "kb", "roomv") que tiene un par que
  los libros nunca probaron. Los números no tienen ortografía: un par con un dígito no se juzga.
- **Cómo se corrige (`ort_fix`):** se lee como la palabra que respeta todas las reglas y es la misma con las letras
  repetidas aplastadas o a una letra de distancia, la que la lectura más dice (dos veces al menos). Se reescribe en
  la lectura y en la pregunta. "madre" y "padre" respetan todas las reglas: no se tocan.
- **Medido:** con letras solas (sin la regla de pares), la misma búsqueda proponía 85 parejas en el Nuevo Testamento,
  casi todas falsas ("habías>había", "madre>padre"). Con la regla:

  | Libro | Correcciones |
  |---|---|
  | NT con errores plantados | "yyyy" → "y", "porqe" → "porque" (bien) |
  | NT real | ninguna: no toca nada que esté bien |
  | Asimov | ninguna |
  | esta documentación | "kl", "vg", "roomv", "pq" (mal: nombres de código dichos una vez) |

  "dle" no se corrige: el par "dl" lo tienen dos palabras del Nuevo Testamento. Las preguntas de control dan idéntico.
- **El límite honesto:** un nombre de código dicho una sola vez, que además no respeta la ortografía, es indistinguible
  de un error de escritura.

## Una pregunta por un sujeto: todo su hilo (2026-11-07)

El Capitán, después de "¿quién es jacob?" → "jacob es nuestro (lo deduje)": *"el camino de sujetos de jacob seguro sabía
mucho más"*.

- **Cuándo (`q_subject`):** si el único mueble de la pregunta (sin contar flechas) es un núcleo, la pregunta no pide una
  relación: pide el sujeto entero.
- **Qué contesta:** su hilo, es decir, cada hecho suyo que la lectura prueba (dicho dos veces o más, con un esqueleto
  que tiene una palabra en su medio y el núcleo en una punta), del más dicho al menos dicho, cada uno como oración.
  No repite lo que ya se dijo.
- **Medido:**
  - en la biblioteca real, "¿quién es jacob?" da "isaac, padre de jacob", "matán, padre de jacob", "jacob fue padre
    de josé", "jacob padre de judá", y también ruido de la documentación ("jacob del libro( identidad");
  - en el NT, "¿quién es pedro?" da "simón, llamado pedro", "hermano de simón pedro", "pedro, juan y santiago", "jesús
    tomó a pedro";
  - ninguna respuesta de control de antes se perdió, y las de dos pasos siguen.
- **Lo que queda abierto:** con un sujeto muy dicho es una catarata. "¿quién es jesús?" da 134 hechos y "¿qué es la
  ley?" da 38. Tiene que elegir qué decir, como un organismo, y no volcar todo.

## El hilo del sujeto como párrafo (2026-11-07)

El Capitán: *"que elija con su semilla, pero que encadene todo con instrucciones (palabras) que me den un párrafo rico
en vez de ideas sueltas"*.

- **Cuántas cláusulas:** tantas como hechos mete el libro en un edificio, en promedio (sus hechos sobre sus edificios,
  redondeado para arriba), y como mucho tantas como clases de relación tenga el sujeto. Lo dice el libro, no un número
  fijo.
- **Cuáles (`q_paragraph`):** la semilla del organismo sortea primero una clase de relación (su esqueleto: "hijo de",
  "le dijo", "tomó a"...), pesada por los votos de sus hechos, y después un hecho de esa clase. Solo entran los hechos
  donde el sujeto va primero. Lo que ya dijo no lo repite.
- **Cómo se encadenan:** el sujeto se dice una vez. Las cláusulas se pegan con lo que une, y lo que une es lo que se da
  vuelta: de las unidades cuyo "_ u _" es simétrico en esa lectura, la más simétrica va antes de la última cláusula y
  la siguiente entre las demás (en el NT, "y" y ","). Una marca se pega a la palabra de antes.
- **Medido** (NT):
  - "¿quién es jesús?" → "jesús le respondió y les respondió y tomó a pedro y se estremeció, dijo a sus discípulos";
  - "¿quién es pedro?" → "pedro le dijo, juan y santiago, tomando la palabra";
  - ninguna respuesta de control se perdió, y las de dos pasos siguen.
- **Lo flojo:**
  - en la biblioteca real, la documentación da párrafos pobres ("jacob, hijo de matán; jacob, padre hijo de isaac
    ..."), porque su texto tiene la estructura del código y de las tablas;
  - los hechos donde el sujeto va al final ("isaac, padre de jacob") todavía no entran: hay que darlos vuelta;
  - como el diario cambia la semilla, el párrafo cambia de una vez a la otra.

## La cláusula completa: qué cosa (2026-11-07)

El Capitán: *"falta el qué cosa: ¿por qué se truncan? 'jesús les respondió'... ¿qué les respondió?"*. Un hecho es solo
lo que hay entre dos núcleos, y la cláusula se cortaba ahí.

- **Hasta el fin de su edificio (`qp_rest`):** después del hecho, la cláusula sigue con lo que el libro dice ahí hasta
  el límite que cierra el edificio.
- **Lo que anuncia una flecha:** si ese límite es el que cierra una flecha del edificio ("respondió" con ":", como
  "qué" con "?"), lo que la flecha anuncia es el siguiente edificio que dice algo. Los límites seguidos (": «") se
  dicen y se saltan. Es la misma estructura que Razar usa para encontrar las respuestas a las preguntas de los libros.
- **Medido** (NT): "pedro le dijo: «eneas, jesucristo te devuelve la salud ..."; "les dijo: «ustedes saben que
  aquellos a quienes se considera gobernantes, dominan a las naciones ...". Ninguna respuesta de control se perdió.
- **Lo flojo:** no cierra las comillas que abrió, y la cláusula siguiente se pega después de la cita.

## La instrucción de la pregunta guía el párrafo (2026-11-07)

El Capitán: en "¿quién es pedro?" salía "pedro le dijo", y tendría que ser "tú eres pedro, y sobre esta piedra
edificaré mi iglesia". "le dijo" cuenta qué hizo, no quién es.

- **Los dos extremos:** entran también los hechos donde el sujeto va al final ("tú eres pedro"), dichos tal cual.
- **La guía es la instrucción de la pregunta (`qp_guided`):** una clase de relación cuyo medio lleva una palabra de
  estructura de la pregunta (no una flecha, no un mueble), como el "es" de "¿quién es...?", va antes que todas. Como
  para una respuesta, alcanza con que el libro la diga una vez. El resto del hilo sigue por el sorteo.
- **Probado y descartado:** contar como guía "una palabra que contiene las letras" ("eres" contiene "es"). "es" también
  está dentro de "estaba", y así salía "pedro estaba bajo custodia".
- **Medido** (NT): "¿quién es jesús?" → "jesús es el hijo de dios y salvador, que es jesús y les dijo: «vengan a
  comer ...". Ninguna respuesta de control se perdió, y las de dos pasos siguen.
- **Lo que falta para pedro:** el NT dice "tú eres pedro" una sola vez y nunca "pedro es". Para que "eres" cuente como
  "es" hace falta una señal más firme que las letras.

## Familias de instrucciones en el diccionario (2026-11-07)

El Capitán: *"falta la familia de palabras: él es → tú eres, familias que las deduzca"*; *"con este mecanismo por
contexto, encontrá la función de la instrucción y agregá la familia al diccionario"*.

- **El contexto de una instrucción** es lo que une: cada mueble justo antes o justo después de ella. Dos instrucciones
  son parientes por **la parte de sus contextos que comparten** (lo compartido sobre lo que tiene cualquiera de las
  dos). Medido para "es" en el NT: las más cercanas son "será", "era", "está", "fue", "sea" y "ha". El verbo sale solo,
  por lo que une.
- **Se guarda y se perfecciona (formato 2 de `tablero/funciones-`):**
  - cada instrucción guarda además cuántos contextos tiene;
  - el archivo trae, por cada dos instrucciones, cuántos contextos comparten, si son dos o más (`fam_scan`, `ie_pairs`);
  - la biblioteca suma las cuentas (`pf_file`), y el pariente de cada una es la que más comparte con ella
    (`fam_build`).
  - El informe muestra cada instrucción con su pariente: "la ~una", "el ~un", "a ~en", "en ~de", "los ~lo".
- **Encadenar parientes no sirve:** "de~y", "y~que" y "no~que" juntan en una sola familia todas las palabras comunes.
  Por eso la familia que importa es la cercana: la palabra, su pariente, y los que la tienen de pariente.
- **Probado y descartado como guía de la pregunta:** el pariente de "es" por contexto es "estaba". Las dos van antes de
  las mismas cosas, pero "estar" no dice quién es alguien. "¿Quién es jesús?" empeoraba ("jesús estaba en la orilla").
  La guía queda en la instrucción exacta.
- **Pedro sigue sin "tú eres pedro":** "eres" casi no comparte contextos con "es" en el Nuevo Testamento. Falta la
  familia de las personas ("él es" / "tú eres"), que explica la conjugación.
- Ninguna respuesta de control se perdió. Los pensamientos tejidos después de las respuestas cambian porque el
  organismo elige distinto.


## La oración procesada, no copiada (2026-11-07)

El Capitán: *"no me hagas copy paste de fragmentos de oración: que Razar procese todo y me dé su propia respuesta, una
que pensó; incluso puede variar la forma de decirla con la original, y ahí está la gracia"*; *"que dé un equivalente,
o distinga si va o no, o le quiera agregar o quitar algo"*.

- **Antes**, cada cláusula del párrafo era el hecho más el resto de su edificio, copiado unidad por unidad hasta el
  límite (`qr_walk`).
- **Ahora** el resto se recorre en silencio hasta el límite, y lo que se dice son **los hechos comprobados** de ese
  tramo (`qr_span` → `sk_span`), uno detrás del otro, cada uno dicho a su manera (`sk_say`):
  - **lo que ya dijo no lo repite:** el mismo esqueleto con los mismos extremos se dice una vez (`SKD`);
  - **lo que no comprobó no lo dice:** las palabras del tramo que ningún hecho probado cubre quedan afuera;
  - **encadena:** si un hecho empieza donde terminó el anterior, su primera palabra no se repite; si es el sujeto
    otra vez, queda tácito; un hueco corto (hasta tres unidades) lleva su propio pegamento y uno largo, el que une.
- **Estructuras equivalentes (`sk_scan`, `sk_pick`):** dos esqueletos son parientes por la parte de los **pares de
  muebles que unen en común** (lo compartido sobre lo que une cualquiera de los dos). Es el mismo principio que las
  familias de instrucciones, un nivel más arriba, y en el oficio es DIRT (Lin y Pantel, 2001). Para decir un hecho,
  la semilla sortea entre su esqueleto (pesa 1000, un entero) y cada pariente que comparte dos pares o más (pesa su
  parte). La forma nueva siempre es una que algún libro usó: varía sin inventar gramática.
- **Medido en "¿quién es jesús?" (NT, tablero TA2):** 1.012 esqueletos y 52 pares de parientes. Hay parientes buenos de
  verdad ("piedad de ~ compasión de", "de nuestro señor ~ de cristo", "les dijo ~ dijo", "sus ~ los") y ruido
  (", ~ dijo", "de ~ a"). El ruido comparte poco y casi no gana. En una lectura de pocos renglones cambia una forma
  por respuesta: hacen falta más pares.
- **Controles:** de 12, 10 respuestas idénticas. Los otros 2 párrafos cambian porque ahora quitan lo no comprobado.
- **Lo que falta:** los parientes de estructura en la biblioteca, sumados entre libros como las familias, para que la
  variación crezca con lo leído; y agregar (traer lo que se sabe del mueble con que termina un hecho).

## Las estructuras entran al diccionario, con su sutileza (2026-11-07)

El Capitán: *"que el diccionario crezca: cada variación es una instrucción que hace lo mismo, pero tiene una sutileza;
una puede ser equivalente al if y otra el if mejorado o distinto"*; *"las palabras tienen un límite que estoy dispuesto
a tomar, porque cada palabra es una valiosa instrucción"*.

- **Una estructura es una instrucción de varias palabras** ("le respondió a", "piedad de"). Lo que hace son los pares
  de muebles que une.
- **El diccionario `tablero/funciones-` pasa al formato 3.** Después de las palabras y sus pares de contextos, trae
  las estructuras (`sk_sect`):
  - cada estructura de un par que comparte dos pares de muebles o más (la regla de la anécdota), por las letras de
    sus piezas, con cuántos pares une;
  - y cada dos de ellas, con cuántos comparten.
  - Al contestar, la biblioteca suma todos los libros (`pf_file` → `sk_sread`). El formato 2 se sigue leyendo.
- **La sutileza:** lo que comparten es lo que hacen igual; lo que une cada una sola es lo que la distingue. La que va
  sola en más pares es la más ancha, como un if mejorado lo es de un if. El informe la muestra (`sk_kinrep`):
  - "bueno ~ malo": el if y el if not, que se usan en los mismos lugares;
  - "piedad de ~ compasión de", "poseído de un ~ poseído por un", "jesús permanezca con ~ jesucristo esté con";
  - "dijo a sus ~ mandó a sus": hacen lo mismo en 2, y "dijo" va solo en 4. Es el más ancho.
- **Una forma que la lectura nunca vio se dice con las letras que guardó el libro** (`sk_lit`, `sk_put`).
- **Medido (NT):** el diccionario pasa de 96 KB a 136 KB. En las respuestas cambian unas cuatro formas por párrafo.
  Algunas salen bien ("tomó a otro niño" → "tomó a un niño") y otras mal ("se detuvo y mandó" → "se detuvo y del
  mandó"): parientes que comparten apenas 2 pares de 2 pesan como la forma original. Con más libros ese peso baja solo.
- **Controles** con la biblioteca de formato 2: idénticos.
- **Corrección:** las claves de 64 bits se comparan sin signo, por mitades (`sk_lt`). Restarlas desborda.

## Lo que se escribe no tiene techo (2026-11-07)

El Capitán: *"no quiero techos: si mañana crece más tenemos desbordamiento; que se autoajuste"*.

- **El techo que había:** todo lo que Razar escribe se arma en `TEXT` (4 KB, de `2000h` a `2FFFh`), y nadie miraba el
  borde. Un párrafo o un informe de más de 4 KB entre dos vaciados pisaba en silencio la palabra que se está leyendo
  (`WBUF`, `3000h`), los dígitos y las variables de las siluetas (`3100h`). El órgano de `pulso.jsm` arma
  `organo.inc` entero ahí adentro (hoy son 519 bytes, pero no tenía tope).
- **La regla general:** nadie escribe directo en `TEXT`. Todo pasa por `putch` (`puts`, `putnum`, `putword`, la
  dirección de `comer`, las rutas del vigía), y `putch`, cuando el texto se llena, lo vacía primero (`pc_out` guarda
  y devuelve todos los registros de quien lo llamó). El texto tiene un **destino**, `SINK`: la consola, o el archivo
  que se está escribiendo (el órgano abre su archivo antes de armarlo, y lo que se llena va derecho ahí).
- **Prueba (`razar/lectura/pruebas/texto_largo.jsm`):** escribe 10.000 letras sin vaciar a mano. Salen exactas en el
  intérprete y en el traductor, y un registro que `putch` no usa queda como estaba.
- **Controles:** los 12 idénticos y el informe idéntico byte por byte. Cuesta unas 20.000 instrucciones más sobre
  30 millones (0,07%).
- **Topes fijos que quedan** (no desbordan: recortan; pendientes): una palabra de más de 255 letras (`WBUF`), una
  dirección de más de 511 bytes (`PATHB`), una pregunta de más de 512 unidades (`QMAX`).

## Sin topes: la palabra, la pregunta y la dirección crecen solas (2026-11-07)

El Capitán: *"sí, sacalos"* (los tres topes que recortaban).

- **Una sola regla para todo buffer que crece: `buf_need`** (`lectura.inc`). El buffer se describe con su bloque
  {dónde están sus bytes, cuántos tiene, cuántos tiene que tener, uno guardado, los registros guardados}. Cuando va a
  quedar chico, pide una habitación del doble y muda lo que tenía. Es lo mismo que hacen las tablas (`pl_take`). Guarda
  y devuelve todos los registros de quien lo llama.
- **La palabra** (`WBP`, antes `WBUF` de 255 bytes): `w_put` la hace crecer letra por letra. Los cargadores de la
  biblioteca (lecciones, diccionario, composiciones, siluetas, vueltas, estructuras) ya no rechazan una pieza de más de
  255 letras: el único límite es el fin del archivo.
- **La pregunta** (`QBP`, antes `QBUF` de 512 unidades): `t_put` la hace crecer. Las 23 lecturas pasan por `QBP`.
  `pulso.jsm` usaba ese mismo buffer como lista de trabajo (`GN`), que con más de 512 entradas pisaba las variables de
  `5000h`: ahora también crece.
- **La dirección del libro** (`PTHP` en `comer`, antes `PATHB` de 511 bytes): se lee mientras el archivo `come`
  tenga más, duplicando la habitación.
- **Pruebas:**
  - dos palabras de 600 letras que comparten las primeras 300: antes quedaban recortadas a 255 y eran la misma
    (10 palabras en el libro); ahora son dos (11), y la pregunta llega con la palabra entera;
  - una pregunta de 605 unidades: antes llegaban 506 de las 600 repeticiones, ahora las 600;
  - un `come` de 818 bytes (la ruta y 700 espacios) se lee entero, duplicando de 512 a 1024. Una ruta real de más
    de 511 bytes no se pudo armar: Windows corta en 260 si no tiene habilitadas las rutas largas.
  - controles idénticos; texto largo exacto en los dos motores.
- **Pendientes que aparecieron:** `MLEFT` está definido dos veces, en `pregunta.jsm` (`1708h`) y en `lectura.inc`
  (`1128h`), desde antes de este cambio. `pulso.jsm` anota sus habitaciones en una lista de 4.096 para devolverlas:
  las que pasan de ahí no se devuelven.

## Los dos pendientes: MLEFT separado y la lista de habitaciones sin techo (2026-11-07)

- **`MLEFT` estaba definido dos veces** con valores distintos: en `lectura.inc` (`1128h`, lo que falta de una marca
  que se está leyendo) y en `pregunta.jsm` (`1708h`, lo que queda del medio de una puerta). Son dos cosas distintas
  con el mismo nombre. La de `pregunta.jsm` pasa a llamarse `DLEFT`. Los controles dan idénticos.
- **La lista de habitaciones de `pulso`** (`RLIST`, para devolverlas todas cuando renace) tenía lugar para 4.096: las
  que pasaban de ahí no se anotaban y nunca se devolvían. Ahora arranca con 64 y, cuando se llena, `room` pide una del
  doble, muda lo anotado y devuelve la vieja. La capacidad viaja **en la lista misma** (su primer casillero), porque
  el renacer pone en cero las variables de `lectura.inc` y sólo respeta `AUTH`, `RLIST` y `RLN`.
- **Pruebas:**
  - `razar/lectura/pruebas/habitaciones.jsm`: 300 habitaciones con una lista de 64. Las 300 quedan anotadas, cada
    una la que se dio, y la lista termina con lugar para 512. Da bien en el intérprete y en el traductor.
  - `organos.sh` con 2 intentos: Razar escribe su `organo.inc` por el destino nuevo (1.468 bytes, bien formado), se
    arma a sí mismo y lanza 4 candidatos, todos con código 0.
  - Controles idénticos.

## El barrido también devuelve las piezas huérfanas (2026-11-07)

- `lib_sweep` devolvía sólo lo que deja `sentido`. Las piezas de un libro (`tablero/pieza<huella>-<n>`) se devolvían
  sólo cuando ese mismo libro cambiaba: si se sacaba un índice, sus piezas quedaban para siempre.
- **Regla general:** cada índice nombra sus piezas con la huella de los bytes de su libro (byte 152 del índice). Una
  pieza cuya huella no nombra ningún índice se devuelve, igual que los derivados.
- **Causa que tapaba todo:** al devolver, el barrido le pasaba al sistema un nombre de 34 bytes fijos. Las piezas miden
  de 31 a 34. Ahora usa el largo que dice la lista.
- **Probado en una copia de la biblioteca real:** de 1.332 archivos quedan 1.021 (311 piezas huérfanas de 14 libros
  sacados). Quedan 33 huellas de piezas, las mismas 33 de los índices vivos, y a ningún índice le falta una pieza.
- **Sin terminar** (el Capitán lo dejó así): la biblioteca real todavía no se barrió con esta versión, y una
  comparación de respuestas entre la copia y la real dio distinto sin que se viera la causa. Puede ser que el vigía
  haya comido archivos nuevos entre las dos corridas.

## Cohesión: cada libro un mundo (2026-11-07, primer intento)

El Capitán, mirando "¿quién es pedro?" en la charla: *"me cuesta entender su explicación… tiene que tener cohesión"*;
*"eso nos pasa porque come de todo: se atragantó con datos del proyecto"*.

- **Lo que se ve:** el párrafo mezcla el Evangelio con la documentación del proyecto ("quién es pedro" sale de
  `lectura.md`, "j11" del código), salta de escena en escena y deja comillas abiertas. Además contesta sobre "quién" y
  no sobre Pedro.
- **Queda (infraestructura, controles idénticos):**
  - `pz_read` deja un salto de página (`0Ch`) al terminar cada libro en `libro`, y el lector anota dónde empieza cada
    uno (`bk_mark`, `BKP`/`BKN`, una habitación que crece). La lectura ya sabe de qué libro viene cada unidad.
  - **Cada lectura con las reglas de sus libros:** `clue_counts` sumaba las siluetas de todos los índices de la
    biblioteca; ahora sólo las de los libros que esta ronda lee de nuevo (`PZRD`, `pz_read_it`). En la primera ronda,
    que sólo lee la pregunta, cuentan todos.
- **Probado y sacado** (empeoró los controles): quedarse en el libro que más hechos tiene del sujeto y decir las
  cláusulas en el orden del libro. "¿Quién es jesús?" pasó a empezar por "le dijo:«" y "¿qué es la ley?" quedó en
  "coma de la ley". Poner primero lo que contesta la pregunta tampoco alcanzó.
- **La causa de fondo, encontrada:** el vigía come todo lo que cambia en `C:\` y `E:\`, también logs. Comió
  `E:\Program Files (x86)\Steam\logs\webhelper.txt` (186 KB). Las flechas de la biblioteca real salen de ahí ("type",
  "x86", "program", "files", "user", "enable": 2.433 de 3.002 palabras son flechas), y "quién" no es flecha. Por eso
  contesta sobre "quién". Es además un dato privado del Capitán dentro de la biblioteca.

## Idiomas por contexto, con su manual (2026-11-07, pasos 1 y 2)

El Capitán: *"fijate que el de Steam habla en inglés: otras reglas, reglas por idioma"*; *"el idioma se detecta por
contexto, así sabés cómo separar los idiomas y no se te escapa ninguna instrucción"*; *"se crea un manual de
diccionario por cada idioma, con su puntuación incluida"*.

- **Probado y sacado antes:** agrupar libros por vocabulario. Un libro no tiene un idioma (la documentación es
  castellano y código en el mismo renglón), y dio 37 grupos chiquitos: la pregunta leía uno solo.
- **Paso 1, `idioma.inc` (`ln_scan`):** cada dos unidades vecinas de un renglón unen sus palabras, signos incluidos.
  Cada palabra toma, vuelta tras vuelta, el idioma que más pesa entre sus vecinas, hasta que ninguna cambia
  (*Chinese Whispers*, Biemann 2006). Orden y desempates fijos: da siempre igual. Ningún idioma tiene nombre
  puesto: cada uno se llama por lo que más dice.
- **El manual de cada idioma** sale en el informe (`ln_report`): su nombre, sus unidades y palabras, sus signos y sus
  palabras más dichas. En una lectura de la biblioteca real (con logs de Steam) encontró tres idiomas grandes:
  - `,`: el castellano (`, . ? ¿ « » ; —`; "de el y que la es a no");
  - `:`: los números y fechas de los logs (`: " - / → =`; "11 2026 0 06 07");
  - `)`: código y siglas (`) ( + ±`; "x86", "kb", "nt").
- **Paso 2 (`ln_ask`):** la pregunta se lee al principio. Su idioma es el de la mayoría de sus palabras, y los
  renglones de otro idioma (los que no tienen mayoría del idioma de la pregunta) salen de la lectura.
- **Medido:** de los 12 controles, uno pierde dos líneas flojas ("¿quién nació en belén?" ya no dice "dicen que
  nació" ni "dicen que soy"; sigue diciendo "belén de judea"). El resto, idéntico.
- **Lo que todavía falla, y por qué (paso 3):** "¿quién es pedro?" sigue contestando sobre "quién", porque "pedro"
  figura como flecha (`pedro(. 104/204)`). Esas flechas vienen de las siluetas de la biblioteca, que se suman sin
  separar idiomas: en el mundo del castellano "." cierra la mayoría de los edificios, pero sumado con logs y código
  deja de ser la mayoría, y entonces "pedro" parece vivir en un límite raro. Hace falta que la biblioteca guarde las
  cuentas de límites por idioma.

## Idiomas por contexto, paso 3: las reglas de la biblioteca en el idioma de la pregunta (2026-11-07)

- **`pregunta` separa sus idiomas igual que `sentido`** (`ln_scan`, `ln_ask`, ahora en `idioma.inc`): la caminata y
  sus cuentas se hacen sólo con los renglones del idioma de la pregunta.
- **Cada cuenta "palabra × límite" (`PZWL`) guarda de qué palabra y de qué límite es**, y cada palabra leída anota su
  idioma por su huella (`lg_print`, `PLB`).
- **La regla de la flecha** ("el límite que cierra la mayoría de sus edificios no cierra la mayoría de los
  edificios") **cuenta esa mayoría sólo con las palabras del idioma de la pregunta** (`lg_tot`, `lg_closes`). Ojo: es
  una mayoría pesada por palabras (cada edificio cuenta una vez por cada palabra que tiene), no por edificios, porque
  la biblioteca no guarda de qué idioma es cada edificio. Está dicho en el código.
- **Medido en una copia de la biblioteca real (con logs de Steam), "¿quién es pedro?":**
  - flechas: de 2.439 a 359. Las que quedan tienen sentido: "dijo", "respondió", "preguntó" y "dijeron" anuncian
    una cita (`«`), y "qué" pregunta (`.`);
  - "pedro" ya no es flecha, y el párrafo habla de él: "pedro le dijo, respondió y tomó a pedro, juan y santiago…".
    Todavía arrastra hechos de otro ("hijo de isaac, padre de josé");
  - controles: mismas respuestas (cambia sólo una cuenta interna de hechos, 4.458 → 3.714); dos pasos: 3/3.
- **Pendiente:** guardar en la biblioteca los manuales por idioma (que sus cuentas de límites ya vengan por idioma, sin
  el peso por palabras), y el tope de 4.095 bytes con que `sentido` lee `come`.

## Manuales por idioma en la biblioteca: probado y sacado (2026-11-07)

El Capitán: *"guardá los manuales"*.

- **Lo que se armó:** al comer, cada libro dejaba `tablero/lenguajes-` con el manual de cada idioma suyo (edificios,
  qué signo cierra cuántos, contado por edificio, y su vocabulario de base). Al preguntar, cada manual votaba con sus
  palabras a qué idioma de la lectura pertenece, y los de la pregunta sumaban sus cuentas.
- **Por qué no entra:** el separador de idiomas sobre un libro entero corta un idioma en pedazos. El Nuevo
  Testamento solo salió como 15 "idiomas" (agrupados alrededor de la coma, el punto…), cada uno con 2 palabras de
  vocabulario. Con el peso "cuánto más que el azar" (la cura de Biemann), peor: 301. Con esos manuales, la pregunta por
  Pedro pasó de 359 flechas a 2.472. En una lectura (más chica y con idiomas de verdad distintos) separa bien; sobre
  un libro de un solo idioma, no.
- **Queda** la versión que funciona: los idiomas se separan en cada lectura y las reglas se cuentan en el idioma de la
  pregunta, pesadas por palabras.
- **Lo que falta entender:** cuándo dos grupos son el mismo idioma. Los pedazos del castellano se tocan muchísimo
  entre sí, y el castellano con el código casi nada. Esa diferencia está medida en el grafo y no la estamos usando.

## Un libro, un idioma: los idiomas se agrupan entre libros (2026-11-07)

El Capitán: *"cada libro habla un idioma; varios libros sí pueden hablar idiomas distintos; a veces mezclan, pero es
raro"*.

- **Al comer**, cada índice guarda al final el vocabulario de base de su libro (`vc_base`): las palabras más dichas
  que, juntas, son la mitad de sus palabras (los signos no, porque los comparten todos). Termina con su marca
  ("vocabula").
- **Al preguntar**, `lg_scan` lee el vocabulario de cada libro y calcula lo que comparten cada dos (lo común sobre lo
  que tiene cualquiera de los dos). Después, cada libro toma el idioma que más pesa entre los libros con los que
  comparte, hasta que ninguno cambia (el mismo algoritmo de vecinas, pero entre libros). Antes se exigía que dos
  libros se eligieran mutuamente, y eso dejaba islas de a dos (37 grupos).
- El idioma de la pregunta es el que más palabras de la caminata tiene en el vocabulario de sus libros, y la caminata
  lee sólo los libros de ese idioma (`lg_ok`). Un índice viejo, sin vocabulario, se lee siempre.
- **Medido en una copia de la biblioteca real, re-comida:**
  - grupos: el código Janax (`.jsm`, `.inc`), los datos (`.datos.jsm`), los mapas de nombres de DEDYA, y el
    castellano (Nuevo Testamento, documentación, `ciencia+`, las cartas). Los dos archivos de Steam cayeron en el
    castellano: la documentación, que mezcla castellano y términos en inglés, hace de puente;
  - "¿quién es pedro?": 368 flechas, y el párrafo habla de Pedro;
  - controles idénticos.

## Lo que la pregunta ya dice no es respuesta (2026-11-07)

El Capitán: *"nadie responde quién es pedro con quién es pedro: es una misma pregunta, sin signos pero pregunta"*.

- **Regla de información:** un hecho entra en el párrafo sólo si trae al menos una palabra (los signos aparte) que la
  pregunta no tiene (`qp_adds`). Vale para cualquier pregunta y cualquier libro, sin mirar signos.
- **Medido en la biblioteca real:** con "¿quién es pedro?" el párrafo ya no repite la pregunta; controles idénticos.
- **Lo que sigue a la vista:**
  - "quien" sin tilde y "quién" son dos palabras distintas para Razar: escrita sin tilde, la pregunta no reconoce a
    "quién es pedro" como la misma pregunta;
  - la primera línea ("quién es hijo de melquí") sale de otro camino de respuesta, que toma "quién" como el sujeto:
    en esta biblioteca Razar todavía no reconoce "quién" como la palabra que pregunta.

## El párrafo por niveles: primero lo que nombra al sujeto (2026-11-07)

El Capitán: *"lo normal sería llenar el espacio con cosas del sujeto principal primero, y después con la herencia, si
existe, en los pronombres"*; *"cuando los pedro son tan escasos puede que escoja no ponerlo"*.

- **Niveles (`QPTI`):** primero los hechos comprobados (dichos dos veces o más) o guiados por la instrucción de la
  pregunta; si con ellos no se llenan las cláusulas, entran los dichos una vez que nombran al sujeto. La lotería elige
  entre todos; un hecho del primer nivel no se cuenta dos veces.
- **Lo que todavía no aparece, y por qué:** "tú eres Pedro" está una sola vez en el Nuevo Testamento. El párrafo de
  Pedro tiene una cláusula (los hechos del libro por edificio dan 1), y la llena un hecho comprobado. Para que salga
  hace falta que "eres" cuente como "es" (la familia de las personas), y para eso faltan libros en castellano.
- **La herencia por pronombres** queda pendiente: se midió floja antes y no entra sin medirla de nuevo.
- **La palabra que pregunta:** en la biblioteca real, "¿" quedó como límite pero "?" no, así que los edificios de
  "quién" terminan en signos distintos, ninguno es mayoría, y "quién" no sale flecha. Por eso otro camino de respuesta
  lo toma como sujeto ("quién es hijo de…").
- **Controles:** una cláusula cambia en el párrafo de Jesús (empieza igual); ninguna respuesta se pierde.

## Qué hace cada signo, por contexto (2026-11-07, el instrumento)

El Capitán: *"detectar qué es un separador, como el punto o la coma en un número, qué divide como un paréntesis o un
corchete, como una mayúscula y un punto, o dos signos de exclamación, o dos de interrogación"*; *"no te olvides del
salto de línea: también habla"*; y su calculadora (`nicoconvoz/calculadora`, `profundidad()`): cada símbolo con su
profundidad, lo más hondo se resuelve primero.

- **El lector anota si cada unidad venía pegada a la anterior** (sin espacio ni salto: `WSP`, `ROOMGL`, un byte por
  unidad, al lado del de la mayúscula).
- **`mk_report`** cuenta, para cada signo (y la mayúscula y el salto de línea como signos): cuántas veces se pega a la
  palabra de antes, cuántas se le pega la de después, cuántas va pegado entre dos dígitos, y con cuál otro se compensa
  de ida y vuelta (cada uno aparece con el otro visto desde su propia última vez, la mayoría de sus veces). Por mayoría:
  - el que se le pega la palabra siguiente, **abre**; la mayúscula abre;
  - el que se pega a la anterior **cierra** si una apertura se compensa con él de ida y vuelta, y si no, **separa**;
  - el que va pegado entre dígitos **separa números**.
- **Lo que encontró en el Nuevo Testamento, solo:** "» cierra «", "? cierra ¿", "! cierra ¡", "] cierra [";
  abren la mayúscula, «, ¿, ¡, [ y (; separan , ; . – y el salto de línea.
- **Lo que falta:**
  - ":" sale como "cierra «", pero anuncia la cita. El lado de adentro de un par es el corto (de ":" a "«" no hay
    nada; de "«" a ":" hay toda la cita);
  - la mayúscula y el punto no salen como par, por los nombres propios: la que abre la oración es la que viene
    después de un cierre o de un salto;
  - el paso 3: que cada edificio se cierre con el signo de su propia profundidad.
- Es sólo el instrumento: no cambia cómo lee. Controles idénticos.
- **Los pares, como una pila (la calculadora del Capitán: cada cierre cierra al último que abrió):** los candidatos se
  prueban del más fuerte al más débil, y cada uno queda si, leyendo la fila con una pila de los ya aceptados, la
  mayoría de sus cierres encuentran arriba a su propia apertura (`mk_stack`, `mk_run`). Así ":" queda como separador:
  cuando aparece, la "«" anterior ya la cerró "»". La mayúscula queda fuera de la pila (los nombres abren y nunca
  cierran). Se probaron y se sacaron "el lado de adentro es el corto" (rompe el par de la oración, que va pegada a la
  siguiente) y "la mayúscula que abre es la que viene después de un signo" (la de "Pedro, Santiago" también).

## La profundidad al leer: primer intento, en pausa (2026-11-07)

- **Por qué "?" no es límite en la biblioteca real:** la regla de `limits` (Capitán, 2026-11-06) dice que un signo
  cierra un edificio si la palabra que le sigue empieza con mayúscula. "¿" pasa ("¿Quién"), "?" casi nunca ("?,
  dijo"). En el Nuevo Testamento solo, "?" igual queda como límite y "quién" sale flecha (`quién(? 113/145)`); en la
  biblioteca mezclada, no.
- **Movido al lector común:** el aprendizaje de los signos y de sus pares como pila (`mk_learn` y lo que usa) vive ahora
  en `lectura.inc`, con sus variables en `3700h`–`37D7h`, libres en todos los programas. `limits` lo llama primero.
  El informe de `sentido` sólo imprime. Controles idénticos.
- **Probado y apagado:** "lo que abre una apertura, lo cierra su cierre" (si "¿" es límite, "?" también; `mk_limits`).
  En el Nuevo Testamento sólo agrega "]" (14 veces), y eso basta para que "de", "y", "que", "la" salgan flechas en
  todo el libro. Un signo tan raro no puede mover tanto: algo en cómo se cuentan las flechas es frágil. Queda apagado
  hasta entenderlo, sin parche encima.

## La regla de la flecha estaba sobre un filo (2026-11-07)

- **Medido:** en el Nuevo Testamento hay 12.432 edificios y "." cierra 6.217: el 50,01 %. La regla decía "el límite
  de una flecha cierra menos de la mitad de los edificios del libro". Con los 14 "]" de más, "." quedó en 6.214 de
  12.431 (49,99 %), cruzó la raya, y toda palabra de oraciones con punto ("de", "y", "que") pasó por flecha. No era
  el "]": era la regla.
- **La regla general, por lo que la flecha quiere decir:** una flecha vive donde el libro no termina normalmente. El
  final normal de un libro es el límite que más edificios cierra (`ARML` en `sentido`; `pz_mend`/`PZMX` en la
  biblioteca, en el idioma de la pregunta). Ese nunca es límite de flecha; los demás pueden serlo. Para moverlo habría
  que dar vuelta la proporción entre "." (6.217) y ":" (2.569), no correrla dos edificios.
- **Con eso vuelve la regla de los pares** (`mk_limits`: lo que abre una apertura lo cierra su cierre). En el Nuevo
  Testamento las flechas quedan las de siempre (dijo, qué, quién, respondió, acaso…). En la biblioteca mezclada, "?"
  pasa a ser límite y aparecen "qué(? 35/61)" y "acaso(? 7/9)".
- **Controles idénticos**; dos pasos 3/3.
- **Lo que falta:** "quién" todavía no sale flecha en la biblioteca mezclada, y la primera línea de "¿quién es
  pedro?" lo sigue tomando como sujeto.

## La comida del cardumen: los pares pregunta → respuesta de los libros (2026-11-07, instrumento)

El Capitán: *"que la oración sea la comida del cardumen; responde con melodía a la oración, y si hila fino, a la
palabra"*.

- **Instrumento (`qa_pairs_on`, `qa_pair_say`):** si la casa tiene un archivo `pares` que no está vacío, `sentido`
  escribe cada pregunta que encuentra en el libro (el edificio que una flecha cierra con su propio límite) y el
  edificio que la contesta, en dos renglones, "P:" y "R:". No cambia nada más (controles idénticos).
- **Del Nuevo Testamento salen 3.100 pares.** Pocos son preguntas con signos ("¿dónde está el rey de los judíos…?" →
  "porque vimos su estrella en oriente…"). La mayoría son anuncios con lo que anuncian ("…y le dijo:" → "José, hijo de
  David, no temas…").
- **Lo que el cardumen puede hoy (revisado en `documentacion/razar/cardumen.md` y sus programas):**
  - deletrea cualquier palabra en Morse, pero sólo letras a..z (sin tildes, ñ ni dígitos), y reconoce sólo palabras de
    una lista fija (9 en los acertijos, 30 en las oraciones);
  - una melodía junta hasta 8 palabras y hasta 255 saludos; el acertijo oído como una sola melodía dio 0 %
    (contestaba siempre la primera palabra);
  - la memoria en el cubo (practicar A y recuperar B) no funcionó: el cubo sonaba igual antes y después de practicar.
    Completa entradas con ruido, pero no distingue entre respuestas;
  - capacidad medida: unas 16 cosas en un cubo de 7³.
- **Conclusión, sin adornar:** con 3.100 pares y un vocabulario de miles de palabras, el cardumen de hoy no alcanza.
  Primero tiene que oír cualquier palabra (no una lista), y tener una memoria que asocie una melodía con otra.
- **Corregido en el camino:** el nombre "pares" se había puesto justo después de "libro" en los datos, donde se arman
  los nombres de la estantería ("libro1"…), y se pisaba: `sentido` caía con código 5. Ahora vive en un hueco libre.

## El órgano leído, no compilado: la huella idéntica (2026-11-08)

El Capitán: *"¿se puede hacer que el código en caliente cambie sin recompilarse?"*, para los órganos de Razar. En
Janax el programa no puede escribir su código (código y datos separados, la pila de retorno intocable) ni saltar a una
dirección guardada: parchear bytes o una entrada no se puede, y está bien. Lo que sí: que el órgano sea **datos**. Su
tira de letras ya es un qword y sus 9 letras son un repertorio cerrado; un `organ:` fijo que **lee** las letras de un
casillero en memoria (`ORGW`) y hace el bloque de cada una (los mismos del molde, en el mismo orden) cambia de órgano
con una escritura, sin recompilar.

- **Medido** (copia aparte, no en el repo; el NT, motor traductor, el órgano "la palabra que sigue", letras 1-2-3-8):

  | | huella | instrucciones |
  |---|---|---|
  | compilado (el de siempre) | `0000DDE5FD0394D4` | 2.223,5 millones |
  | leído del casillero | `0000DDE5FD0394D4` | 2.239,4 millones (+0,7 %) |

  La salida, idéntica renglón por renglón.
- **Lo que costó encontrar:** las letras se pasan el resumen del marco de una a la siguiente en el registro `j2` (cada
  `hw` lo recibe y lo devuelve); el lector tiene que leer con registros que ninguna letra toca entre una y otra
  (`j13`, `j14`). La primera versión usaba `j2` y la huella daba otra.
- **Lo que abre:** como cada letra hace un trabajo fijo, un mutante leído no puede colgarse: el examen podría correr
  dentro de la misma vida, escribiendo el casillero, sin jaula ni recompilar.
- **Probado y descartado: el examen dentro de la misma vida.** De 100 candidatos, solo 25 dieron la misma nota que en
  su jaula: el examen hecho adentro arrastra estado de los anteriores (las mismas notas repetidas, 13213, 2649, 869,
  −1586). La jaula del hijo es lo que da un estado limpio, así que se queda.

## El hijo de siempre, sin recompilar (2026-11-08)

El Capitán, a la propuesta *"el hijo de siempre, pero sin recompilar"*: *"siiii"*. Cada candidato sigue rindiendo en
su jaula, como hijo, pero **todos corren el mismo programa ya armado**: lo único que cambia son sus letras, y viajan en
sus **datos iniciales** (`X.datos`, la regla del SO: *"cualquiera puede cambiar los datos de un programa sin tocar el
programa"*).

- **El órgano vive en el `.datos`**, en el hueco libre después de la etiqueta `p`: `20h` candidato (1), `28h` el
  genoma cuyo examen rinde, `30h` sus letras (`ORGW`), `38h` la basura del auditor. El Razar de siempre trae ceros: sin
  órgano. `organo.inc` es el órgano leído, fijo en el repo; el molde quedó solo con las etiquetas.
- **El ciclo:** al empezar, Razar copia `pulso.bin` como `hijo.bin` (una vez). Para cada candidato escribe
  `hijo.datos`: su propio `pulso.datos` con esas cuatro palabras, 4 KB. Lo lanza con su presupuesto y oye su nota, como
  siempre. **Ya no escribe `organo.inc` ni lanza el ensamblador.**
- **El que gana queda como dato:** Razar escribe sus letras en su `pulso.datos` (pasando por `hijo.datos`: un archivo
  nunca se lee y se escribe a la vez) y se rehace (36) con el mismo programa. La vida siguiente nace con ese órgano.
- `organos.sh` ya no lleva a la casa ni las fuentes ni el ensamblador: solo `pulso.bin`, `pulso.datos` y el molde.
- **Medido** (el mismo libro, 6 intentos, motor traductor, el viejo y el nuevo lado a lado):

  | | procesos | instrucciones | notas | huella final |
  |---|---|---|---|---|
  | compilando cada candidato | 47 | 30.468 millones | | `00005FCD04441AB1` |
  | el mismo programa, sus datos | 23 | 29.402 millones (−3,5 %) | idénticas, en el mismo orden | `00005FCD04441AB1` |

  El ganador (`5`, nota 208 contra −3554 sin órgano) quedó en `pulso.datos` y la segunda vida arrancó con él. El
  tiempo de reloj casi no cambia (77 s contra 74 s): lo caro es el examen, no el armado. Lo que se gana es que el
  ciclo no depende del ensamblador ni de sus fuentes, y que la mitad de los procesos desaparece.
- **La basura del auditor:** con la basura del auditor en 1 los registros `j13` y `j14` llegan a las letras con el
  estado del lector, no con la basura. Ninguna letra los lee. **Medido:** la auditoría de 3 órganos da la misma salida que la
  vieja, renglón por renglón (`orden y basura 3, escritura 3`), con 9 procesos en vez de 17.

## La receta de los órganos: que uno bueno no se pierda (2026-11-08)

El Capitán: *"que pueda guardar la receta de los órganos, porque un órgano bueno se puede perder si no se sabe cómo
está construido"*. Se perdía de dos maneras: `organos.sh` borraba la casa entera en cada corrida (nichos incluidos), y
rearmar desde el repo deja `pulso.datos` en ceros. Y había una tercera, más fina: las letras solas no son la receta.
`5` quiere decir "el hueco es la primera palabra" solo con **este** alfabeto; si una letra cambia, el `5` guardado
pasa a ser otro órgano sin que nadie se entere.

- **El alfabeto, leído y con huella:** `organos.sh` lleva `organo.inc` a la casa; Razar lo lee entero y saca su huella
  (FNV-1a de sus bytes, sin los `` del anfitrión).
- **La receta** (en el tablero que comparten todos los Razares de la PC: `tablero/Receta de Organos/recetas`, y su
  número si lo tiene; Capitán: *"guardalo en la carpeta del tablero, en Receta de Organos"*): cada vez que un órgano gana, Razar agrega una, en texto, con
  lugares fijos para que la lea una persona y también él:
  `receta <letras, 16 hex> alfabeto <huella, 16 hex> nota <nota> genoma <16 hex>`, y abajo **el código de cada una de
  sus letras, en el orden en que corren, copiado tal cual de su alfabeto**.
- **Qué mejora y qué hace** (Capitán: *"anotar también qué mejora con el órgano o qué hace"*): debajo del encabezado,
  `mejora: <nota con el que tenía> -> <nota> (+diferencia), antes: <el órgano que tenía>`, y cada letra con lo que
  hace en castellano (los bloques `1` a `9` del molde: son texto para leer, no código). Así quedó la del 5:

  ```
  receta 0000000000000005 alfabeto c53a5ba6979a2cf2 nota 208 genoma 0000000000010105
    mejora: -1586 -> 208 (+1794), antes: 6
    letra 5: el hueco es la primera palabra: el marco la anuncia (y vuelve a empezar)
    <su código>
  ```
- **Al nacer sin órgano**, Razar lee sus recetas hasta el final y toma la última. Si su alfabeto es este, la hace suya
  ("receta 5: suya"): la escribe en su `pulso.datos` y se rehace. Si el alfabeto cambió, la dice ("de otro alfabeto,
  no se usa") y sigue sin órgano: nunca un número leído a ciegas.
- `organos.sh` usa el tablero de siempre (`JANAX_TABLERO`, o `~/razar_tablero`). Al terminar deja una copia que se abre
  desde Windows: `<tablero>/Receta de Organos/recetas.txt` (`recetas1.txt`… para cada Razar de una vigilia). Adentro
  del tablero el archivo se llama con el hexadecimal de su etiqueta, como todo archivo de Janax.
- **Ojo:** con el tablero compartido, **cualquier** Razar de la PC que nace sin órgano adopta la última receta, venga
  del libro que venga. Las pruebas de `tablero.sh` usan su propio tablero y no se mezclan. Dos `organos.sh` sin número
  corriendo a la vez escribirían la misma receta: queda para cuando haga falta.
- **Probado:** una corrida de 6 intentos escribió dos recetas (el `6`, nota −1586, y el `5`, nota 208), con la huella
  final de siempre (`00005FCD04441AB1`: la receta no entra en lo que leyó). Una segunda corrida en la misma carpeta nació
  sin órgano, leyó "receta 5: suya", se rehízo y arrancó con 208 de base. Con una línea agregada a `organo.inc`: "receta
  5: de otro alfabeto, no se usa", y siguió sin órgano.
- **En el tablero, probado** (con un tablero de prueba): la primera corrida dejó ahí sus dos recetas y la copia
  legible; la segunda, en una carpeta nueva, la encontró en el tablero y la adoptó ("receta 5: suya"). Las dos recetas
  quedaron copiadas en el tablero del Capitán (`~/razar_tablero/Receta de Organos/recetas.txt`).

## Arreglado: comer y sentido no armaban (2026-11-08)

El Capitán preguntó por qué había solo dos recetas. Las razones: Razar no hace crecer órganos solo (el vigía lanza
`comer` y `sentido`, que leen con el órgano pero no lo cambian; el ciclo corre con `organos.sh`), y el vigía que corre
es de ayer. Buscando eso apareció un error mío: **desde `7f51cb2`, `comer`, `sentido` y `pregunta` no armaban**.
También incluyen `organo.inc`, y `ORGW`/`ORGF` estaban definidos solo en `pulso.jsm`. El vigía siguió andando porque
corre con lo armado ayer; la próxima vez que arrancara no iba a armar.

- **La regla, no un parche:** el órgano es dueño de sus palabras. `ORGW` y `ORGF` se definen en `organo.inc`, y todo
  programa que lo incluye deja `30h`–`3Fh` de sus datos para él (los cuatro ya los tenían en cero). `ORGK` y `ORGG`
  (candidato y genoma) son solo de `pulso` y quedan ahí.
- **Sin letras no hay órgano:** si `ORGW` es 0, `organ` vuelve en el acto, como el `organ: jret` que tenían antes.
- **Verificado:** arman los cinco (`vigia`, `comer`, `sentido`, `pregunta`, `pulso`). `comer` contra el de `6aabe65`,
  sobre el mismo libro: la misma salida y el mismo tablero, byte por byte (+0,04 % de instrucciones). `pulso` con
  6 intentos: las mismas notas y la misma huella (`00005FCD04441AB1`).

## Las recetas por modelo y por tipo, y ninguna se descarta por la huella (2026-11-08)

Al juntar recetas aparecieron dos problemas: una receta de otro libro se adoptaba igual (la última del tablero), y
la huella del alfabeto, que mira el archivo entero, dejó fuera las recetas viejas por un cambio que no tocaba ninguna
letra. El Capitán: *"una carpeta por modelo y una carpeta dentro de cada modelo por tipo, y los txt repartidos;
además las recetas no deben colapsar los txt: guardá las 10 mejores"*. *"Receta de otro libro = modelo; otro órgano,
otro tipo de receta = tipo."* Y sobre la huella: *"eso se arregla con el resultado: eso te dice si es mejor. Los
ingredientes nunca se descartan; lo que se mira es qué hace y en qué es mejor."*

- **El lugar:** `tablero/Receta de Organos/<modelo>/<tipo>/recetas`. El **modelo** es la huella del estante (los
  libros que lee, sus nombres y sus bytes: `shelf_print`). El **tipo** es el órgano, sus letras en el orden en que
  corren (`16`, `5`…). Cada tipo guarda **sus 10 mejores**, de mayor a menor nota. Una que ya está (mismo alfabeto,
  misma nota) no se escribe dos veces. `<modelo>/indice` tiene una línea por tipo: su mejor cabeza.
- **La huella informa, no decide.** Al empezar los intentos, la mejor receta de **cada tipo de su modelo** rinde
  primero como candidata, en su jaula, sea del alfabeto que sea. Si gana, se adopta. Esos intentos no le restan
  intentos a la búsqueda. Ya no hay adopción a ciegas al nacer.
- `organos.sh` deja la copia legible en carpetas de verdad: `<tablero>/Receta de Organos/<modelo>/<tipo>/recetas.txt`
  y `<modelo>/indice.txt`. El archivo viejo de una sola lista (`recetas`) queda donde estaba: no se borra.
- **Probado** (tablero de prueba; libro A, A otra vez, B; 6 intentos cada una):
  - A: modelo `76951bbb9c47d761`, tipos `6` (−1586) y `5` (208), y el índice con los dos.
  - A otra vez: el `6` y el `5` rinden primero (`organo 6 = -1586 (sin -3554) *`, `organo 5 = 208 (sin -1586) *`) y
    ninguno se escribe dos veces.
  - B: su propio modelo (`ac0a752b3f07db6c`), con su `6` (−1659). No ve las de A.
  - La huella final de A cambió (`00005B1D48AA530F`, antes `00005FCD04441AB1`) con las mismas notas: en su tercera
    vida el índice le ofreció el `6`, que rindió como candidato extra, y esa línea entra en lo que escribe.
- **Corregido en el camino:** `flush` usa `j11` y `j12`, y `og_wopen` los perdía. Los archivos se abrían vacíos.
- **Cada órgano que gana deja su receta**, no solo el campeón al final de la vida. Al juntar en el tablero del Capitán
  ganaron el `6`, el `5` y el `16` en el libro A, y el `6` no tenía receta: fue campeón un rato de la misma vida que
  terminó con el `5`. Ahora cada triunfo escribe la suya, y su `mejora` se mide contra el campeón al que le ganó en
  ese momento (`208 -> 2649 (+2441), antes: 5`). Probado con 30 intentos: quedan las tres.
- **Lo que no cubre:** un índice o un tipo de más de 64 KB se lee cortado (criterio: diez recetas son unos 15 KB). Dos
  Razares del mismo libro escribiendo a la vez pisarían el mismo archivo. Un libro del anfitrión (no un estante) cae
  en un modelo solo para todos los libros así.

## Separadas por huella genética, y sin el tope de 64 KB (2026-11-08)

El Capitán: *"que se separen por huella genética. Arreglá lo de los 64."*

- **El lugar:** `tablero/Receta de Organos/<modelo>/<tipo>/<genoma>/recetas`. Cada Razar escribe solo en la carpeta de
  su genoma (el del campeón cuando gana), así dos Razares del mismo libro nunca escriben el mismo archivo.
- **Sin índice:** era el único archivo que compartían todos. Para saber qué hay, Razar lista (pedido 14) y toma cada
  archivo que esté en la carpeta de su modelo y termine en `/recetas`: de cualquier tipo y de cualquier genoma, y
  también los del formato anterior, sin carpeta de genoma. La primera receta de cada uno (la mejor) rinde primero, y
  cada órgano una sola vez.
- **Sin tope:** lo que se lee de un archivo de recetas crece a la medida (cuando la sala se llena, una del doble con lo
  leído adentro). El listado también: el SO dice cuántas etiquetas entraron, no cuántas hay. Si ocupan más de la mitad
  de la sala, se lista de nuevo en una del doble. Así la mitad libre siempre es más que la etiqueta más larga
  (144 bytes) y ninguna queda afuera. Eso vale con la sala de 288 bytes o más, y arranca en 4.096.
- **Probado:** la versión normal y una con las salas arrancando en 64 y 288 bytes (crece muchas veces), sobre tres
  corridas (A, A otra vez, B), dan las mismas notas, las mismas huellas y las mismas recetas byte por byte. En la
  segunda corrida de A los tipos guardados rinden primero (`organo 5 = 208 (sin -3554) *`, después el `6`).
- **Corregido en el camino:** al cambiar la cola se había ido `og_rec_block` (el que copia el código de cada letra), y
  `pulso` no armaba. Volvió del commit anterior.

## Un libro grande se come por pedazos (2026-11-09)

El vigía llegó a 3,9 GB comiéndose `E:\enciclopedia\texto.txt` (132 MB) y la PC se quedó sin memoria. Medido con
contadores en una copia aparte: `comer` pide unos **115 bytes de memoria por byte de texto** (2 MB, 243 MB; 4 MB,
473 MB), porque los pulsos cuelgan cada pedido del libro entero a la vez (la tabla de pedidos, 32 bytes cada uno, ocupa
128 MB con 2 MB de texto; las demás, unos 70). Para 132 MB serían ~15 GB.

El Capitán: *"por pedazos"*. Un libro más largo que un pedazo se come como varios libros seguidos, y lo aprendido pasa
de uno al siguiente por el tablero, como de libro a libro:

- **El vigía corta** (`vg_cut`): desde `FROM`, el pedazo termina pasado el primer fin de renglón después de `PIECE`
  bytes (un renglón nunca se parte). Para cada pedazo escribe en `come` la dirección y una línea `<desde> <hasta>`, y
  lanza `comer` y `sentido`, cada uno un proceso nuevo: la memoria empieza limpia en cada pedazo. `PIECE` es 4 MB:
  **criterio, no medición**, elegido porque cuesta ~medio GB.
- **`come_piece`** (lectura.inc) lee esa línea → `HOSTF`, `HOSTE`; sin la línea, el libro entero, como siempre.
- **La lectura** va directo al byte `HOSTF` (pedido 38) y para en `HOSTE`; los lugares y el comienzo de cada renglón
  se cuentan desde el principio del archivo, así una pregunta va al renglón justo.
- **El nombre**: la huella de los bytes del pedazo (`host_print`) y, en el índice, la de la dirección con el comienzo
  del pedazo mezclado (el primero, como siempre). Cada pedazo es un índice propio.

Mediciones:
- **Un libro chico, entero:** el tablero sale **idéntico byte por byte** al de antes.
- **Prueba (`comer_pedazos_prueba.sh`):** seis renglones; enteros, 6 renglones y 12 pistas; en dos pedazos, 3 + 3 y
  6 + 6, y las preguntas encuentran *rio*, *ana* y *mar* en el pedazo que corresponde.
- **El vigía con 10 MB de enciclopedia:** tres pedazos (28.399, 27.111 y 10.427 renglones), 123 s, **pico de 599 MB**
  para el proceso entero (antes, 10 MB de un saque habrían pedido ~1,2 GB, y 132 MB, ~15 GB).

Lo que no se probó: que el resultado de los pulsos aprendidos por pedazos sea el mismo que de un saque; no lo es bit
por bit (cada pedazo cuenta sus palabras por su cuenta), como no lo es leer dos libros por separado o juntos.
