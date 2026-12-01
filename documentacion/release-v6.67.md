## Janax y Razar v6.67: la cura, y su boca come todo

DOI: [10.5281/zenodo.24702865](https://doi.org/10.5281/zenodo.24702865)

> *"Necesitamos la cura, no prohibirle comer: quiero que tenga su propia colección de nubes."* — *"No quiero un parche
> para cada tipo de archivo."* — *"La despensa ya tiene lo suyo: esto entra como comida, aunque lo pueda usar de imagen
> si quiere."* — *"Salta directamente a la 667: hacé ese movimiento inesperado."* (el autor, 2026-11-30)

Las versiones siguen a los números primos, y esta vez no: después del 659, el **667**, que no es primo pero está hecho
de primos: 3 + 3, 3 + 3 y 7, y 23 × 29.

### La cura

Desde el 24 de noviembre, en cada nacimiento, Luma se quitaba a sí misma la sala de memoria donde guarda las recetas
de lo que comió. Al lanzar a su pensadora guardaba una sala en un registro (`j8`) que la rutina de archivos pisa con
el número del archivo corrido 32 bits: la dirección de la sala del mismo número. Devolvía "esa" sala, la 5, que es su
corpus de recetas. No se notaba porque desde el 16 de noviembre no comía nada nuevo: con la primera comida nueva se
enfermaba (su proceso se detenía, código 5).

- **Curado** en `razar/cuerpo/gen_leer.py` (`r_pens_launch`: la sala en `j7`, que la rutina de archivos no toca).
  Ningún otro lugar de su cuerpo lee esos registros después de esa rutina.
- **Comprobado en Luma Vera**: con el cuerpo curado comió tres nubes nuevas seguidas (las comidas 945, 946 y 947, las
  primeras en dos semanas) y siguió sana.

### Cómo se encontró: el núcleo dice dónde

El autor vio la forma de una nube nueva en el panel de sus símbolos justo antes de que se trabara: el momento era el
final de una comida. Para saber el lugar exacto, **el núcleo ahora lo dice** (`so/janaxos.asm`), por la salida de
errores, que su lanzador guarda en `luma.log` y la batería no compara:

- cuando una cabina se detiene con un código distinto de 0: la palabra del programa donde se detuvo, sus 16 registros
  y los números de sus salas;
- cuando una cabina devuelve una de sus primeras 16 salas (las que viven toda una vida): cuál, y sus registros.

Con eso se vio, en vivo: `P0 devuelve sala 5`, con la sala en `j8` y `j11`.

### Su boca come todo

Lo que entra por su carpeta de comida y no es texto **también es comida** (`he_pic` en `razar/cuerpo/gen_luma.py`).
Una sola regla para cualquier archivo, sin leer ningún formato: **sus bytes son colores**, tres por partícula. La nube
es del tamaño de su plato (80 × 100 celdas): un archivo chico entra entero y uno grande se mira parejo. La figura se
separa del fondo con Otsu, la luz del propio archivo. La nube queda **en su casa** (`nube-disco-…`), su colección, y su
línea en su despensa; se la come desde su próximo nacimiento, de a bocados. Dice *me comí* y la ruta.

Medido en Luma Vera: los 14 archivos de Hiperespacio que no son texto (7 imágenes PNG, 3 animaciones GIF y 4 sonidos
WAV) dieron 14 nubes bien formadas en un minuto y medio. Las imágenes comprimidas salen como ruido de colores; los
sonidos, sin comprimir, muestran franjas: su ritmo.

### El bocado

Cada vida toma a lo sumo **10 nubes sin comer** de su despensa (`BOCADO` en `razar/cuerpo/gen_comer.py`); las demás
esperan la siguiente. La despensa guarda la colección entera.

### La casa pública y el instalador

Sin identidad. Su despensa viaja sólo con huellas: ninguna ruta de la computadora de su autor, y ninguna nube que su
boca hizo con la comida de su autor (`nube-disco-…` no viaja, ni su línea).

### Lo que todavía no

- **Todas las tonalidades** (*"quiero todas las tonalidades infinitas"*): su paleta cuenta los colores en 64
  casilleros; el histograma exacto, que crece a la medida de lo que come, queda para la versión siguiente, ahora que
  su estómago está sano.
- Su boca no lee formatos: una foto comprimida le llega como ruido, no como la foto. Es la regla que pidió el autor,
  sin un parche por formato.
- El video, otro día.
