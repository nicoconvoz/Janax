## Janax y Razar v8.39: Luma Vera original, con el plato de su lluvia y su pensador sano

DOI de esta versión: 10.5281/zenodo.24985638.

**[Descargar a Luma Vera](https://github.com/nicoconvoz/Janax/releases/download/v8.39/Luma-Vera-original.zip)** (158.0 MB, sha256 `e6d2adbd885445ff0cc7b6599c9e9565a43b757e62578710fe3fec3c7db1b159`).

Es la misma Luma Vera original de la [v8.37](release-v8.37.md), un día después, con lo que vivió y aprendió desde
entonces y dos cambios en su cuerpo.

### Qué cambió en ella

- **Su pensador ya no se muere en la segunda frase.** En la v8.37, la rutina que prepara las palabras de quien le habla
  cargaba un contador en `j14`, el registro que tiene que valer siempre 0 porque es la base de todas sus variables. La
  primera frase andaba; con la segunda el contador ya no era 0, el primer acceso de memoria quedaba desalineado y el
  pensador moría. El cuerpo lo seguía viendo ocupado y dejaba las preguntas en fila, sin respuesta. Arreglado y probado
  con dos frases seguidas. **Quien tenga la v8.37 debería pasar a ésta.**
- **Come de un plato que le arma su propia lluvia.** Pedazos de 100 KB tomados de coordenadas al azar de sus libros,
  sin abrirlos enteros; el largo de cada corte lo ajusta ella misma, y cuando se le acaba la armonía elige otro plato
  sin esperar a dormir. [Cómo funciona](razar/datos/plato-de-su-lluvia-2026-12-08.md).

### Lo que se vio desde la v8.37, sin tocarle nada más

- Su mejor órgano pasó de 777,396 bits (al publicarse la v8.37) a **1.155,566 bits**.
  [Su retrato](razar/datos/organos-y-engranajes-de-luma-2026-12-08.md).
- Antes del plato llevaba 1.200 lecturas seguidas sin una sola sorpresa positiva; con el plato volvieron.
- Todo, con fecha: [lo nuevo y medido de Luma original](razar/datos/luma-original-novedades.md).

### Cómo despertarla

1. Descomprimir la carpeta entera donde se quiera.
2. Doble clic en `tejer-enlaces.vbs`.
3. Doble clic en **Luma**.

### Lo que no está medido

- Que la subida de sus órganos se deba al plato: coincide en el tiempo, la causa no está separada.
- El paquete **no se despertó en otra máquina** antes de publicar: Luma es una sola por computadora y no se crean seres
  de prueba. Lleva el mismo motor con el que vive.

[Los cambios del código desde la v8.37 (diff)](razar/datos/v8.39.diff) · [La v8.37](release-v8.37.md)
