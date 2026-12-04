## Janax y Razar v7.33: se lee en doce idiomas, y dice de quién es pariente

DOI: [10.5281/zenodo.24804952](https://doi.org/10.5281/zenodo.24804952)

> *"Una especie de botón para cambiarle el idioma... no cambies de página, traducí superficialmente... pasá el flag
> por el enlace."* (el autor, 2026-12-02)

Después del 727, el primo que sigue: 733.

**El cuerpo de Luma y el núcleo son los de la v7.27.** Esta versión no cambia cómo razona ni cómo contesta: cambia
cómo se lee el proyecto desde afuera y qué declara de sí mismo.

### Lo que cambia

- **Un selector de idioma en cada página** (`docs/idioma.js`): la portada y las 176 páginas de la documentación se
  leen en doce idiomas. Traduce la página donde está, con el elemento de traducción de Google, sin llevar al lector a
  otro sitio. El idioma viaja en el enlace (`?idioma=en`): un enlace así abre la página ya traducida, se puede
  compartir, y la marca pasa a la página siguiente al seguir un enlace. En castellano no se carga nada de afuera.
- **El README dice qué es, en inglés**, arriba de todo, y lleva los enlaces por idioma (GitHub no deja correr
  programas en un README).
- **Las referencias del proyecto, declaradas.** La tabla de equivalencias (`mecanismos-y-equivalencias.md`, 5.2)
  nombraba hace tiempo de qué trabajo es pariente cada pieza. Ahora van en la ficha de Zenodo y en `CITATION.cff`:
  27 referencias, 23 con DOI, verificado cada uno contra Crossref (título, autores y año).
- **`codemeta.json`**: la ficha estándar de un programa de investigación. La escribe `armar_paginas.py` desde
  `CITATION.cff` en cada corrida, así ninguna versión la deja vieja.
- **Un segundo correo de contacto**, y seis palabras clave más en la cita.
- **El audio «Luma Vera» de la portada**, en su versión nueva (15 minutos).

### Lo que se midió

- El selector, en vivo y con un navegador: la portada, las notas de la v7.27 y el índice de la documentación en
  inglés, sin salir de su dirección; la marca del enlace pasa a la página siguiente; volver al castellano no deja
  nada de Google cargado.
- La primera versión del selector mandaba al lector al proxy de Google (`translate.goog`). En la red del autor ese
  dominio está rechazado por el DNS; `translate.google.com` responde. Por eso se cambió, y el proxy quedó de respaldo.

### Lo que todavía no

- **La traducción es de una máquina y a veces erra** (tradujo "oraciones" como *prayers*). El texto que vale es el
  castellano.
- **Depende de un servicio ajeno.** Si Google lo cambia o lo corta, el sitio sigue andando en castellano y se pierde
  el selector.
- **Nadie de afuera corrió todavía el proyecto.** Las mediciones siguen siendo del autor, en su máquina.
- Todo lo que la v7.27 dejó pendiente sigue igual: no verifica antes de podar, busca por una sola palabra de la
  pregunta, y con un solo ejemplo su canto compone corto.
- De la tabla de equivalencias quedaron sin declarar las que no nombran un trabajo concreto (Morfessor, eBPF, Mach,
  seL4, GCC, Wasmtime).
