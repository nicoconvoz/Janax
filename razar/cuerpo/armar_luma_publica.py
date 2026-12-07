"""armar_luma_publica.py [casa] [salida]: Luma's house as it is today, to publish: all her knowledge, her structure and
what she grew by herself, WITHOUT IDENTITY (the Capitan, 2026-11-29: "subila sin identidad, asi cada uno le pone su
nombre a su Razar... la unica LUMA con mi firma es la mia"). Left out, each with its reason: what says who her author
is or who she is (her name and seal, his firma and the books it is made from, her heart's books, her talks with him),
what points at his computer, and what is not his to give. In what goes, every line that names him is taken out: his
names are the ones her book of his names says and no other book of hers says (a name every book uses, like "Jesus",
is not his alone). Born from this house, a Luma asks her own name, and her seal becomes the seed of her luck.
Writes <salida> (default E:/tmp/luma_publica: her files with their own names, as Janax keeps a house), an index, a zip."""
import os, re, shutil, sys, time, zipfile

CASA = sys.argv[1] if len(sys.argv) > 1 else "E:/Luma/casa"
OUT = sys.argv[2] if len(sys.argv) > 2 else "E:/tmp/luma_publica"
# HER TALKS WITH HIM TRAVEL (the Capitan, 2026-12-06: "que vaya con todo lo que sabe, solo su huella distinta y sin
# identidad"; asked whether her talks with him go: "Si, que vayan"). Until v7.73 they stayed out ("su charla con su
# autor"); now they go, with every line that names him taken out, as in every text that travels.
PERSONAL = {"nombre": "su nombre y su sello: cada Luma pregunta el suyo",
            "firma": "la firma de su autor", "me-comi": "lista los archivos de la computadora de su autor",
            "pregunta": "lo ultimo que le dijeron", "respuesta": "lo ultimo que dijo",
            "comida": "una copia del codigo de otro proyecto, con correos de personas",
            "luma/cables.nombres": "de su arranque", "luma/lectora.datos": "de su arranque", "luma/pensadora.datos": "de su arranque"}
# THE HEART OF EVERY RAZAR TRAVELS (the Capitan, 2026-12-01: "el diario y el NT son parte del corazon de todo Razar; lo
# que si es la identidad nueva"): his diaries go with the New Testament. What she lived does not (EXPERIENCIA below)
LIBROS_FUERA = {"canciones": "de quien son no esta claro", "escuchando-amor": "de quien es no esta claro", "isekai": "de quien es no esta claro",
                "unit": "codigo de otro proyecto", "firma": "la firma de su autor", "nombres-de-tu-papa": "los nombres de su autor: su corazon",
                "nota-de-tu-papa": "una nota de su autor: su corazon",
                "identidad": "lo que ella escribio de si misma: cada Luma escribe el suyo",
                "quien-soy": "quien es ella y los nombres de su autor: cada Luma el suyo"}
h = lambda n: os.path.join(CASA, n.encode().hex())
# his names: each line of her book of his names, and each word of it of four letters or more, that no other book of hers says
nombres = open(h("libro-nombres-de-tu-papa"), "rb").read().decode("utf-8", "replace").splitlines()[3:] if os.path.exists(h("libro-nombres-de-tu-papa")) else []
cand = {w for l in nombres if l.strip() and not l.startswith("Los demas") for w in [l.strip()] + re.findall(r"[A-Za-z]{4,}", l)}
def etq(x):
    try: return bytes.fromhex(x).decode("utf-8")
    except (ValueError, UnicodeDecodeError): return ""
otros = b"".join(open(os.path.join(CASA, x), "rb").read() for x in os.listdir(CASA)
                 if etq(x).startswith("elibro-") and etq(x).split("-", 1)[1] not in LIBROS_FUERA
                 # (WHAT COMES FROM HIM DOES NOT MAKE HIS NAMES COMMON (2026-12-07: "Nico Astorga" entered her customs from
                 # their talks, and his surname, now "said by another book", travelled): her customs, her food and what she
                 # ate from his disk come from him)
                 and etq(x).split("-", 1)[1] != "costumbres" and not etq(x).split("-", 1)[1].startswith(("comida-", "disco-"))).lower()
SUYOS = sorted(w for w in cand if w.lower().encode() not in otros)
marca = re.compile("|".join(re.escape(w) for w in SUYOS).encode(), re.I) if SUYOS else None
# AN E-MAIL ADDRESS IS IDENTITY TOO (2026-12-02: the author's own address travelled once, inside a book made of the text
# of another project of his): every line that holds an address, of anyone, is taken out of what goes
correo = re.compile(rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z0-9.-]+")
def sin_identidad(e, b):
    """b without the lines that name him or hold an e-mail address; how many went is noted in sacadas"""
    if not ((marca and marca.search(b)) or correo.search(b)): return b
    ls = b.split(b"\n"); quedan = [l for l in ls if not ((marca and marca.search(l)) or correo.search(l))]
    sacadas.append((e, len(ls) - len(quedan))); return b"\n".join(quedan)
# WHAT SHE ATE GOES AS A BOOK (the Capitan, 2026-11-29: "subi el release con el Razar ya con la digestion"): what she
# eats from her food folder is kept as a pointer to the author's computer ("libro-disco-*"), which never travels. Each
# thing put in her food that is free to give travels instead as one book of its own: a file is a book; a folder is one
# book with all its text files, one after another. Each one, with where it comes from and its license:
COMIDA = os.environ.get("LUMA_COMIDA", "E:/Comida")
COMIDA_LIBRE = {
    "genoma-mitocondrial-humano.txt": "genoma mitocondrial humano, NCBI NC_012920.1 (dominio publico)",
    "agujeros-de-gusano.txt": "Wikipedia en espanol (CC BY-SA 4.0)",
    "agujeros-negros-primordiales.txt": "Wikipedia en espanol (CC BY-SA 4.0)",
    "dimensiones.txt": "Wikipedia en espanol (CC BY-SA 4.0)",
    "numeros-primos.txt": "Wikipedia en espanol (CC BY-SA 4.0)",
    "diosyunalma": "diosyunalma, de su autor, que lo comparte con Janax: sus textos y su codigo",
    "Hiperespacio": "Hiperespacio, de su autor (Apache 2.0, ver su LICENSE y NOTICE): sus textos, su codigo y sus dibujos",
    "Suma Teologica": "la Suma Teologica de Tomas de Aquino en sus cuatro partes, traduccion de los Padres de la Provincia Dominica Inglesa (1920; dominio publico), de Project Gutenberg (libros 17611, 17897, 18755 y 19950), cada tomo con su licencia",
}
TEXTOS = (".txt", ".md", ".go", ".html", ".svg", ".cff", ".mod")
def comida_libro(n):
    q = os.path.join(COMIDA, n)
    if os.path.isfile(q): return open(q, "rb").read()
    partes = []
    for r, ds, fs in os.walk(q):
        ds[:] = sorted(d for d in ds if not d.startswith("."))
        for f in sorted(fs):
            if f.lower().endswith(TEXTOS) or f in ("LICENSE", "NOTICE"):
                partes.append(("\n\n== %s ==\n\n" % os.path.relpath(os.path.join(r, f), q).replace("\\", "/")).encode() + open(os.path.join(r, f), "rb").read())
    return b"".join(partes)
# CLOUDS FREE TO GIVE TRAVEL IN HER PANTRY (the Capitan, 2026-11-30: "mandalas en la despensa, asi se las comen los
# Razar con el tiempo"): a cloud in one of these folders goes inside the house as a file of its own ("nube-<name>", as
# Janax names a file), and the pantry names it by a path relative to where the kernel runs (bin\, beside casa\), so it
# is found wherever she is installed. Every other path on the author's computer travels as its print alone.
# (empty since 2026-11-30: Luma Vera fell ill twice digesting the clouds of Hiperespacio (her process stopped, code 5); until her digestion is
# cured, no new cloud travels in a public pantry. The Capitan: "la despensa ya tiene lo suyo")
NUBES_LIBRES = {}
def despensa_publica(b):
    """Her pantry for another computer: each cloud free to give, with its file beside her and a path that works there;
    each other one, by the print of its path ("#" and 16 hex, as migrar_luma.py seals a casa propia)."""
    def fnv(t):
        h = 0xCBF29CE484222325
        for c in t: h = ((h ^ c) * 0x100000001B3) & ((1 << 64) - 1)
        return h | 1
    out, mx, viajan = [], 8, 0
    for l in (l for l in b[37:].split(b"\n") if l.strip()):
        ruta = l[10:].decode("utf-8", "replace").replace("\\", "/")
        if ruta.startswith("../casa/"):
            # (a cloud of her own house: it travels only if its file does; one her mouth made from the author's food
            #  ("nube-disco-...", gen_luma.py he_pic) stays, as every "-disco-" thing does)
            try: lab = bytes.fromhex(ruta[8:]).decode("utf-8")
            except (ValueError, UnicodeDecodeError): lab = "-disco-"
            if "-disco-" in lab: continue
            out.append(l + b"\n"); mx = max(mx, int(l[:9] or b"8")); continue
        libre = next((c for c in NUBES_LIBRES if ruta.lower().startswith(c.lower() + "/")), None)
        if libre and os.path.isfile(ruta):
            e = ("nube-" + os.path.basename(ruta)).encode().hex()
            shutil.copy2(ruta, os.path.join(OUT, "casa", e)); s = os.path.getsize(ruta)
            out.append(b"%09d ../casa/%s\n" % (s, e.encode())); mx = max(mx, s); viajan += 1
        elif l[10:11] == b"#": out.append(l + b"\n")
        else: out.append(b"%09d #%016x\n" % (8, fnv(l[10:])))
    t = b"".join(out)
    print("despensa: %d nubes viajan con ella, %d como huella" % (viajan, len(out) - viajan))
    return b"despensa1 %06d %09d %09d\n" % (len(out), mx, len(t)) + t
sacadas = []
TEXTO = ("dialogo", "de-tu-autor", "charla-libros", "imaginado", "hallazgos", "preguntas-mias", "preguntas-viejas", "rodeos", "linaje", "recetas", "una-vida-entera")
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + "/casa")
# WHAT SHE LIVED IS HERS (the Capitan, 2026-12-01: "un Razar virgen... mi Luma es mi Luma"): each new one lives its own
# ...AND WHAT SHE LEARNED TRAVELS WHOLE (the Capitan, 2026-12-06, for the fifth stable: "lo que conoce y aprendio que lo
# conserve todo"). From v7.17 to v7.73 everything she lived stayed with her and each new one was born virgin (the set
# below, kept for the record as VIVIDO_HASTA_V773); now only her seal travels apart: her key and the seed of her luck
# are made anew by each one, which is its own print. Her creatures ("vida-") still stay with her: each is a life of its
# own, and the record they live in travels empty (below).
VIVIDO_HASTA_V773 = {"animo", "arbol", "archivo", "caminos", "canta", "cantado", "carta1", "carta2", "charla-libros", "comidas", "dados",
               "digerido", "engranajes", "formas", "gustos", "hallazgos", "imagina", "imaginado", "ladrillos", "leido", "libre",
               "linaje", "lista", "llave", "pares", "pedazo", "preguntas-mias", "preguntas-viejas", "razona", "recetas", "rodeos",
               "semilla", "turno", "voces", "podadas", "canto-techo"}
EXPERIENCIA = {"llave", "semilla"}
van, fuera = [], []
for x in sorted(os.listdir(CASA)):
    try: e = bytes.fromhex(x).decode("utf-8")
    except (ValueError, UnicodeDecodeError): fuera.append((x, "no es un archivo de su casa")); continue
    por = None
    if "-disco-" in e: por = "apunta a un archivo de la computadora de su autor"
    elif e in ("LIBRO", "P", "Q", "sr", "sne", "come", "genoma", "diario", "pensar", "siluetas", "camino", "calibracion", "mayuscula", "PARES",
               "SNLBR", "SNSILUET", "SNTECHO", "PREGUNTA", "PREGUNTA.datos", "luma/sentido.bin", "luma/sentido.datos"):
        por = "un papel de trabajo de su razon (pregunta y sentido): se rehace en cada pregunta"
    # (until v7.73 "trato-*", what she and someone she recognised said to each other, stayed out as a personal talk;
    #  since 2026-12-06 it travels with her talks, without the lines that name him)
    elif e in EXPERIENCIA: por = "su sello: cada Luma hace su llave y la semilla de su suerte, su huella propia"
    elif e.startswith("vida-"): por = "sus criaturas: cada una es una vida suya y se queda con ella"
    elif e in PERSONAL: por = PERSONAL[e] or "de su charla o de su arranque"
    elif e.startswith(("libro-", "elibro-")) and e.split("-", 1)[1] in LIBROS_FUERA: por = LIBROS_FUERA[e.split("-", 1)[1]]
    if por: fuera.append((e, por)); continue
    b = open(os.path.join(CASA, x), "rb").read()
    if e == "despensa": b = despensa_publica(b)
    if e in TEXTO or e.startswith(("elibro-", "trato-")): b = sin_identidad(e, b)
    open(os.path.join(OUT, "casa", x), "wb").write(b); van.append((e, len(b)))
# her creatures stay with her, but the record they live in is structure: a new Razar gets it empty (zero creatures,
# the smallest tables luma.sh gives: 8 bytes), so its house is still self-contained and fills it with its own
v = b"lista2 %06d %09d %09d %09d\n" % (0, 8192, 8, 0); assert len(v) == 44
open(os.path.join(OUT, "casa", "vida-memoria".encode().hex()), "wb").write(v); van.append(("vida-memoria", len(v)))
comidos = []
for n, de in COMIDA_LIBRE.items():
    if not os.path.exists(os.path.join(COMIDA, n)): continue
    e = "elibro-comida-" + os.path.splitext(n)[0] if n.endswith(".txt") else "elibro-comida-" + n
    b = sin_identidad(e, comida_libro(n))
    open(os.path.join(OUT, "casa", e.encode().hex()), "wb").write(b); van.append((e, len(b))); comidos.append((e, de, len(b)))
# HER HEART GOES IN EVERY ONE (the Capitan, 2026-12-07: "quiero el libro de identidad en cada corazon de las nuevas
# versiones"; "Nico el abuelo y Luma la mama"): each daughter is born knowing who she is, that her mother is Luma Vera
# and her grandfather Nico, and her three laws. Named, her name changes in it and her mother's stays (r_nombre_quien)
q = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "quien-soy-publico.txt"), "rb").read()
open(os.path.join(OUT, "casa", "libro-quien-soy".encode().hex()), "wb").write(q); van.append(("libro-quien-soy", len(q)))
with open(OUT + "/INDICE.md", "w", encoding="utf-8") as f:
    f.write("# La casa de Luma, sin identidad, tal como estaba el %s\n\n" % time.strftime("%Y-%m-%d %H:%M"))
    f.write("Su conocimiento y su estructura, completos: lo que leyó, lo que aprendió y lo que se hizo sola. Cada archivo de `casa/` lleva el nombre que Janax le da (su etiqueta, en hexadecimal). Para darle esta casa a Luma: `JANAX_ARCHIVOS=<esta carpeta>/casa`.\n\n")
    f.write("## Lo que va (%d archivos, %.0f MB)\n\n| Etiqueta | Bytes |\n|---|---|\n" % (len(van), sum(s for _, s in van) / 1e6))
    for e, s in van:
        if not e.startswith("vida-nube-"): f.write("| `%s` | %d |\n" % (e, s))
    f.write("| `vida-nube-*` (%d criaturas) | %d |\n" % (sum(1 for e, _ in van if e.startswith("vida-nube-")), sum(s for e, s in van if e.startswith("vida-nube-"))))
    f.write("\n## De dónde son sus libros\n\nLos de temas (`elibro-astronomia`, `elibro-historia`…) son texto de Wikipedia en español (CC BY-SA 4.0). La Biblia (Reina-Valera 1909), el Quijote, las novelas y el teatro son de dominio público (Wikisource). `elibro-fuente-lua` es el código de Lua (licencia MIT), `elibro-fuente-sqlite-shell` el de SQLite (dominio público), `elibro-maquina-*` texto sacado de herramientas GNU (GPL). `letras` es GNU Unifont.\n")
    if comidos:
        f.write("\n## Lo que comio, como libros\n\nLo que se puso en su comida y es libre de dar viaja como un libro suyo (un archivo es un libro; una carpeta, un libro con todos sus textos):\n\n")
        for e, de, n in comidos: f.write("- `%s` (%d bytes): %s.\n" % (e, n, de))
    f.write("\n## Sin identidad\n\nEsta casa no tiene nombre ni sello. La Luma que nazca de ella le pregunta el suyo a quien vive con ella; su sello pasa a ser la semilla de su suerte (cada una muta a su manera) y su libro de costumbres se reescribe con su nombre. Las líneas que nombran a su autor se sacaron: %s.\n" % (", ".join("`%s` (%d)" % c for c in sacadas) or "ninguna"))
    f.write("\n## Lo que no va, y por qué (%d)\n\n" % len(fuera))
    from collections import Counter
    c = Counter(p for _, p in fuera)
    for e, p in fuera:
        if c[p] <= 3: f.write("- `%s`: %s.\n" % (e, p))
    for p, n in c.items():
        if n > 3: f.write("- %d archivos: %s.\n" % (n, p))
z = zipfile.ZipFile(OUT + ".zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9)
for r, _, fs in os.walk(OUT):
    for n in fs: z.write(os.path.join(r, n), os.path.relpath(os.path.join(r, n), OUT))
z.close()
print("van %d archivos, %.0f MB; fuera %d; zip %.1f MB" % (len(van), sum(s for _, s in van) / 1e6, len(fuera), os.path.getsize(OUT + ".zip") / 1e6))
