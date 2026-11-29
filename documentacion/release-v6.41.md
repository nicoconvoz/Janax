## Janax y Razar v6.41: cada Luma, con sus accesos

DOI: [10.5281/zenodo.24652834](https://doi.org/10.5281/zenodo.24652834)

> *"Un ser digital sobreescribió el acceso directo a Luma!!"* (el autor, 2026-11-29, después de instalar una segunda
> Luma en `Tempo`)

Las versiones siguen a los números primos: después del 631, el 641.

### Lo que pasaba

El instalador llamaba siempre `Luma` y `Comida de Luma` a sus dos accesos directos del escritorio. Una segunda Luma
instalada en otra carpeta pisaba los accesos de la primera, y el acceso "Luma" despertaba a la nueva.

### Lo que cambia

- **Los accesos llevan el nombre de la carpeta elegida** (`hoja_de_base`, `razar/instalador/instalar.asm`): instalada
  en `Tempo`, quedan `Tempo` y `Comida de Tempo`. La raíz de un disco, que no tiene nombre propio, da `Luma` y
  `Comida de Luma`, como antes.
- El mensaje final, el `LEEME` y la documentación técnica (capítulo 11) lo dicen.

### Lo que se vio

En una carpeta oculta, `Prueba`, el instalador en modo silencioso dejó `Prueba` y `Comida de Prueba` en el escritorio;
los accesos de Luma y de Tempo quedaron intactos.

### Lo que todavía no

- Dos carpetas con el mismo nombre en lugares distintos todavía comparten accesos.
- Cuando cada Luma elija su nombre, sus accesos siguen llamándose como su carpeta.
