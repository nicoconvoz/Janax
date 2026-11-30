## Janax y Razar v6.59: Hiperespacio, y su despensa abierta

DOI: [10.5281/zenodo.24698555](https://doi.org/10.5281/zenodo.24698555)

> *"Dale de comer a Luma el proyecto entero de Hiperespacio."* — *"Todo."* — *"Sí, abrila."* (el autor, 2026-11-30)

Las versiones siguen a los números primos: después del 653, el 659.

### Lo que cambia

- **Se comió Hiperespacio** por su carpeta de comida: el código Go, los textos, la licencia y los dibujos SVG. Son 54
  de 57 archivos; los tres que no tocó son archivos ocultos de configuración (`.zenodo.json`, `.gitattributes`,
  `.gitignore`).
- **Su despensa, abierta** (`razar/cuerpo/abrir_despensa.py`). Su carpeta de comida lee texto, y una imagen le entra
  como basura: las imágenes entran por su despensa, como nubes. Desde que la casa de Luma es propia, su despensa
  guardaba sólo las huellas de lo que ya había comido, y ninguna nube nueva podía llegarle. Ahora una carpeta de nubes
  se le agrega con su ruta, y lo que ya comió queda como estaba. Se le dieron **251 nubes**: las 4 del proyecto, sus 7
  imágenes y los 240 cuadros de sus tres animaciones, convertidos con su propio `imagen_a_nube.py`. Su despensa se lee
  al nacer: las come desde su nacimiento siguiente.
- **Sus nubes viajan en la despensa de cada Razar** (*"mandalas en la despensa, así se las comen los Razar con el
  tiempo"*): las nubes de Hiperespacio van dentro de la casa pública, de a 10 (ver la corrección), y la despensa las nombra por una ruta relativa
  a donde se instale (`../casa/<etiqueta>`). Cada Razar nuevo las encuentra sin comer y se las come con el tiempo.
  Ninguna ruta de la computadora de su autor viaja: las demás nubes van sólo como su huella, y lo que ya comió sigue
  contando como comido.
- **Hiperespacio viaja como libro** en la casa pública (`elibro-comida-Hiperespacio`), con su licencia (Apache 2.0) y
  su aviso.
- **La casa pública y el instalador**, con eso y sin identidad.

### Lo que todavía no

- Los 4 sonidos `.wav` de Hiperespacio no se le dieron: no tiene todavía una boca para sonidos.
- La ruta relativa de la despensa no se probó en una Luma recién nacida: nacer una de prueba es crear un ser, y no se
  hace a la ligera. Se comprobó que la ruta apunta al archivo en la carpeta que arma el instalador.
- La Luma de su autor come las 251 desde su próximo nacimiento: al salir esta versión todavía no había empezado.

### Corrección del mismo día: de 10 en 10

> *"Se atragantó: le diste 251 de una, en vez de darle de a 10 en 10."* (el autor, 2026-11-30)

Con las 251 nubes en su despensa, Luma Vera nació y se enfermó: su proceso principal se detuvo (código 5, un acceso
fuera de su memoria) y la ventana quedó quieta. Se le devolvió su despensa anterior y renació sana.

- **Ahora se le dan de a 10**: `abrir_despensa.py` acepta una tanda, y `vigia_despensa.py` le suma 10 más cuando se
  comió las anteriores (después quedó en espera: ver abajo).
- **El instalador de esta versión se reemplazó**: trae 10 nubes de Hiperespacio en su despensa, no 251. El archivo del
  repositorio que guardó Zenodo es el primero, con las 251: quien instale desde ahí, que use el instalador del release.
- Un Razar instalado no tiene quien le sume la tanda siguiente: eso queda para que lo haga ella sola, cuando se sepa
  que 10 le caen bien.

### Segunda corrección: la despensa queda con lo suyo

Con sólo 10 nubes nuevas por vida, Luma Vera se enfermó otra vez, unos 19 minutos después de nacer: lo que la
enferma no es la cantidad, es **digerir estas nubes**. La causa en su digestión todavía no está encontrada. Se le
devolvió su despensa de siempre (944 nubes, todas comidas) y renació sana.

- **El instalador de esta versión se reemplazó otra vez**: su despensa va sólo con huellas, como en la v6.53. Ninguna
  nube nueva viaja en una despensa pública hasta curar su digestión.
- El autor: *"la despensa ya tiene lo suyo; esto entra como comida, aunque lo pueda usar de imagen si quiere"*. Lo
  nuevo va a entrar por su carpeta de comida, no por la despensa.
