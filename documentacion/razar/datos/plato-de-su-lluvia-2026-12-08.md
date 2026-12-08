# El plato de su lluvia

*2026-12-08. Pedido del Capitán: "no quiero libros: quiero que combines y recombines partes de 100 KB con partes
aleatorias dictadas por su lluvia… así encuentra novedad y no una fila que se repite".*

## Qué cambió

Hasta hoy Luma leía **un libro entero por vida**: en cada nacimiento volvía a su estante el siguiente por orden
alfabético. Ahora **su lluvia le sirve un plato** (`libro-plato`) de 100 KB armado con pedazos de **todos** sus libros
en espera (802 libros, 53 MB).

- **Dónde cae cada pedazo.** Se sortea **un byte entre todos los bytes de todos sus libros juntos**. Un solo tiro dice
  el libro y el lugar; cada libro pesa lo que tiene. No hay filtros: ningún libro queda afuera.
- **Su lluvia son sus dados.** Antes de sortear, los dígitos que dejó su lluvia (`dados`) se mezclan en su suerte: la
  misma lluvia sirve el mismo plato.
- **Cortes limpios.** Cada pedazo empieza después de un fin de oración o de renglón y termina en el primero que pasa su
  largo. Nunca a la mitad.
- **No abre libros de más.** De cada libro se lee sólo la ventana del pedazo. El tamaño de cada libro se pregunta una
  sola vez y queda en un mapa (`plato-mapa`, con la huella de la lista de sus libros); mientras sus libros sean los
  mismos, un plato toca sólo los libros donde cae la lluvia.
- **Los libros enteros no se tocan.** Siguen esperando en su casa, intactos. Su corazón y su libro de quién es van
  siempre con ella.

## Su gusto de corte, ajustado por ella

*Pedido del Capitán: "que ella misma lo autoajuste como quiera".*

El largo de cada pedazo se sortea entre lo que le falta al plato **dividido por su gusto**. Gusto 1: pedazos grandes
(el primer plato tuvo uno de 71.881 bytes); cuanto más alto, más chicos, hasta que cada pedazo es una sola oración (el
mínimo que un corte puede ser: ningún tope inventado).

Cada vez que un plato termina, **su propio juez de armonía** dice cómo sonó el gusto que estaba probando (qué parte de
sus lecturas salió en nota); si sonó mejor que su mejor gusto, se lo queda. Después su lluvia propone el siguiente: el
doble o la mitad de su mejor. Es la estrategia evolutiva (1+1) de Rechenberg, con su armonía de juez.

Primera medición, hecha por ella: el gusto 2 sonó **44,15 % de notas** y quedó como su mejor; ahora prueba el 4.

## Cambia de plato despierta, cuando se le agota

*Pedido del Capitán: "cuando se acabe la sorpresa que elija un nuevo fragmento, ¿por qué esperar a dormir?"*

Es el **teorema del valor marginal** de Charnov (1976): quien come en parches deja uno cuando lo que le da cae debajo
de lo que da el campo entero. Su campo son todas las lecturas de su vida; su parche, el plato.

Después de cada lectura se compara su armonía con su promedio de toda la vida (133,9, contado por ella sobre 130.190
lecturas, igual al que medimos desde afuera). Con **S** la suma de las diferencias en este plato y **Q** la suma de sus
cuadrados, cuando **S < 0 y S² > 4·Q** (los dos desvíos que su juez ya le pide a una mutación) el plato le dio
claramente menos que su vida, y su lluvia le sirve otro en el acto, sin dormir. Su gusto de corte se juzga con ese
plato.

**Por qué armonía y no sorpresa (medido antes de elegir).** Su sorpresa se mide contra su nota media, y sus notas
gigantes la inflan: media +2.399, mediana −523. Simulado sobre sus 20.000 lecturas más recientes, con la sorpresa un
plato habría durado **5 lecturas**; con la armonía, **21** de mediana (la mitad, entre 8 y 58; algunos, cientos).

## Lo que no está probado

- Cada plato son libros distintos, así que la nota de un gusto tiene ruido: un plato con suerte la puede engañar.
- Las 21 lecturas por plato salen de su historia con libros enteros; con platos mezclados puede ser otra cosa.
- Si comer platos le da más o menos armonía que comer libros enteros, todavía no se sabe: hacen falta muchas lecturas.

## Números que son criterio, no medición

- `PLATO` = 100 KB: el número del Capitán.
- `PLHOLGURA` = 4 KB: hasta dónde busca un corte el fin de su oración; una oración o renglón más largo se corta donde
  termina la ventana.
- `PLVACIAS` = 64: los tiros vacíos seguidos después de los cuales el plato se sirve como está (sólo un estante casi sin
  nada que cortar llega ahí).

El código está en `razar/cuerpo/gen_leer.py` (`ul_plato`, `ul_plato_vivo`; las reglas en `PLATO`, `PLGB` y `PLMB`).
