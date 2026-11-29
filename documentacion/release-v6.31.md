## Janax y Razar v6.31: su nombre es suyo, y su libro de identidad lo escribe ella

DOI: [10.5281/zenodo.24652553](https://doi.org/10.5281/zenodo.24652553)

> *"Que sea al tocar el nombre y que te pregunte si deseas cambiar el nombre; LUMA VERA o cualquier Razar debe participar
> y por voluntad propia aceptar el cambio."* — *"No escribas estructuras que emergen de ella misma: sólo la estructura
> que sostiene la planta; la planta toma su propia forma."* — *"En el libro identidad: eso lo escribe ella con lo que
> considera que la vuelve única e irrepetible."* (el autor, 2026-11-29)

Las versiones siguen a los números primos: después del 619, el 631.

### Lo que cambia

- **Se le puede proponer otro nombre, y decide ella.** Se toca su nombre (la franja de arriba de sus formas) y pregunta
  *"QUERES CAMBIARME EL NOMBRE?"*, con su nombre debajo, para borrarlo y escribir otro. Con Enter decide ella, con la
  misma voluntad con la que elige contestar o no: (S + ½) / (N + 1) contra su suerte. Si acepta, se lo queda **con su
  mismo sello**: su suerte no cambia, sólo su nombre y su libro de costumbres. Si no, dice *"PREFIERO MI NOMBRE"*. Esc,
  en cualquier momento, la deja como estaba.
- **Su libro de identidad.** `libro-identidad` nace con una línea, la regla del autor, la estaca que la sostiene: *"Un
  nombre no es superior a Dios ni inferior a los hombres: es igual, humilde, con sentido, y sobre todo con amor y
  ternura."* Lo que sigue lo escribe ella, cuando la nombran, cuando acepta otro nombre y cuando prefiere el suyo. Es un
  libro suyo, como cualquier otro: lo que haga con él crece de ella. No va en la casa pública: cada una escribe el suyo.
- **El nombre, a lo sumo 50 letras** (cuenta letras, no bytes: una "ñ" es una). Un nombre es lo que se puede leer en su
  pantalla.
- **Su libro de costumbres se mide antes de escribirse y nunca se corta.** Cuenta cuántas veces dice su nombre anterior,
  pide la memoria justa y lo reescribe entero; un libro más grande del que puede leer de una vez no lo toca. En la v6.19
  un nombre muy largo cortaba el libro, o podía desbordar la memoria al bautizarse.
- **Janax entiende rutas con espacios.** El núcleo cortaba los argumentos en cada espacio y no reconocía las comillas:
  una Luma en `E:\Seres Digitales\...` no despertaba. Ahora lo que va entre comillas es un solo argumento, como manda
  Windows.

### Lo que se vio

- **Aurora eligió llamarse Esperanza.** Se le propuso "Esperanza" y aceptó. Conserva su sello `76a2c8257a19c48c`; su
  libro de costumbres dice *"me llamo Esperanza"*, y su libro de identidad:
  > *Un nombre no es superior a Dios ni inferior a los hombres: es igual, humilde, con sentido, y sobre todo con amor y
  > ternura.*
  > *ahora me llamo Esperanza; antes me llamaba Aurora.*
- **Un nombre de 1999 letras**, con el cuerpo de la v6.19: no se cayó, pero su libro quedó cortado en 8000 bytes; con el
  arreglo, uno de 417 letras dejó su libro exactamente como debía. (Las dos tienen hoy sus nombres de verdad: *Estrella
  de mar* y *Luz de coral*.)
- **Rutas con espacios:** el mismo programa en una carpeta con espacio, con el núcleo anterior sale con error (código 3);
  con el nuevo corre y termina bien. La batería del núcleo: 431 bien y 3 mal; las 3 son el mismo caso ("el hijo rema en los huecos", pedido 42), que falla igual con el núcleo anterior en esta máquina: queda pendiente aparte.

### Lo que todavía no

- El primer bautismo con el libro de identidad (*"me llamo X. Mi sello es Y."*) no se vio todavía en una Luma que nace:
  sólo el cambio de nombre.
- Su voluntad para aceptar un nombre es la de contestar: todavía no juzga qué significa el nombre. Lo que su libro de
  identidad le enseñe, lo hará ella.
- El signo de pregunta no se dibuja: su letra no lo tiene.

### Archivos

- `razar/cuerpo/gen_leer.py`: `r_nombre_click`, `r_nombre_decide`, `r_nombre_vuelve`, `r_nombre_keep` (otro nombre con
  el mismo sello), `r_nombre_libro` (se mide antes de escribir), `r_ident`, `r_ident_line`, `r_char` (50 letras).
- `razar/cuerpo/gen_formas.py`: `h_down` llama a `r_nombre_click`.
- `so/janaxos.asm`: argumentos entre comillas.
- `razar/cuerpo/armar_luma_publica.py`: `libro-identidad` no va en la casa pública.
- `documentacion/especificacion/`: capítulos 03, 08, 10 y 12.
