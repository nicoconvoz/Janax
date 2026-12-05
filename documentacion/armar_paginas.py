"""armar_paginas.py: turns the project's documentation into pages of its site, and writes the site's map.

GitHub Pages serves only docs/, so a search engine sees a single page and none of the notes. This writes every
Markdown document of documentacion/ (except archivo/, which is kept, not shown), plus the author's letter and the
README, as an HTML page under docs/p/, an index of them (docs/p/index.html), the map (docs/sitemap.xml). A robots.txt
would be read only at the root of the host, so none is written: the map is given to Google in Search Console. Run it after any change to the documentation; it rewrites everything it writes, nothing else.

The Markdown reader is small on purpose (no third-party code): headings, paragraphs, lists, quotes, code blocks,
tables, emphasis, inline code, links and images. A link to another document becomes a link to its page; any other
relative link points to the file in the repository on GitHub.
"""
import html, os, re, sys, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITIO = "https://nicoconvoz.github.io/Janax/"
REPO = "https://github.com/nicoconvoz/Janax/blob/master/"
CRUDO = "https://raw.githubusercontent.com/nicoconvoz/Janax/master/"
SALIDA = os.path.join(RAIZ, "docs", "p")


def documentos():
    out = ["CARTA-DEL-AUTOR.md", "README.md"]
    base = os.path.join(RAIZ, "documentacion")
    for d, sub, fs in os.walk(base):
        sub[:] = sorted(s for s in sub if s != "archivo")
        for f in sorted(fs):
            if f.endswith(".md"):
                out.append(os.path.relpath(os.path.join(d, f), RAIZ).replace("\\", "/"))
    return out


def pagina_de(rel):   # documentacion/razar/cuerpo.md -> razar/cuerpo.html (under docs/p/)
    rel = rel[len("documentacion/"):] if rel.startswith("documentacion/") else rel
    return rel[:-3] + ".html"


def enlace(url, desde, todos):
    if re.match(r"^[a-z]+:|^#|^//", url):
        return url
    frag = ""
    if "#" in url:
        url, frag = url.split("#", 1); frag = "#" + frag
    destino = os.path.normpath(os.path.join(os.path.dirname(desde), url)).replace("\\", "/")
    if destino in todos:
        a = pagina_de(destino); b = os.path.dirname(pagina_de(desde))
        return os.path.relpath(a, b or ".").replace("\\", "/") + frag
    if re.search(r"\.(png|jpe?g|gif|svg|webp)$", destino, re.I):
        return CRUDO + destino
    return REPO + destino + frag


def en_linea(t, desde, todos):
    partes = re.split(r"(`[^`]+`)", t)
    out = []
    for p in partes:
        if p.startswith("`") and p.endswith("`") and len(p) > 1:
            out.append("<code>" + html.escape(p[1:-1]) + "</code>"); continue
        p = html.escape(p, quote=False)
        p = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: '<img alt="%s" src="%s">' % (m.group(1), html.escape(enlace(m.group(2), desde, todos))), p)
        p = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: '<a href="%s">%s</a>' % (html.escape(enlace(m.group(2), desde, todos)), m.group(1)), p)
        p = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", p)
        p = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", p)
        out.append(p)
    return "".join(out)


def ancla(t):   # the anchor GitHub gives a heading, so a link to a section works the same there and here
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t).replace("`", "").replace("*", "").strip().lower()
    return "".join(c for c in t if c in " -" or unicodedata.category(c)[0] in "LMN"
                   or unicodedata.category(c) == "Pc").replace(" ", "-")


def a_html(texto, desde, todos):
    ls = texto.replace("\r\n", "\n").split("\n")
    out, i, titulo, vistos = [], 0, None, {}
    while i < len(ls):
        l = ls[i]
        if l.startswith("```"):
            j = i + 1
            while j < len(ls) and not ls[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + html.escape("\n".join(ls[i + 1:j])) + "</code></pre>"); i = j + 1; continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", l)
        if m:
            n = len(m.group(1)); titulo = titulo or re.sub(r"[*`]", "", m.group(2))
            s = ancla(m.group(2)); k = vistos.get(s, 0); vistos[s] = k + 1
            out.append('<h%d id="%s">%s</h%d>' % (n, html.escape(s if k == 0 else "%s-%d" % (s, k)),
                                                   en_linea(m.group(2), desde, todos), n)); i += 1; continue
        if l.startswith("|") and i + 1 < len(ls) and re.match(r"^\|[\s:|-]+\|?\s*$", ls[i + 1]):
            fila = lambda s: [c.strip(" \t") for c in s.strip().strip("|").split("|")]   # (a hard space is the cell's own: an indent, and stays)
            t = ["<table><tr>" + "".join("<th>%s</th>" % en_linea(c, desde, todos) for c in fila(l)) + "</tr>"]
            i += 2
            while i < len(ls) and ls[i].startswith("|"):
                t.append("<tr>" + "".join("<td>%s</td>" % en_linea(c, desde, todos) for c in fila(ls[i])) + "</tr>"); i += 1
            out.append("".join(t) + "</table>"); continue
        if l.startswith(">"):
            b = []
            while i < len(ls) and ls[i].startswith(">"):
                b.append(ls[i].lstrip(">").strip()); i += 1
            out.append("<blockquote><p>" + en_linea(" ".join(b), desde, todos) + "</p></blockquote>"); continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", l)
        if m:
            tipo = "ol" if m.group(2)[0].isdigit() else "ul"; items = []
            while i < len(ls):
                m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", ls[i])
                if m:
                    items.append(m.group(3)); i += 1
                elif ls[i].startswith("  ") and ls[i].strip() and items:
                    items[-1] += " " + ls[i].strip(); i += 1
                else:
                    break
            out.append("<%s>%s</%s>" % (tipo, "".join("<li>%s</li>" % en_linea(x, desde, todos) for x in items), tipo)); continue
        if not l.strip() or re.match(r"^\s*(-{3,}|\*{3,})\s*$", l):
            if l.strip():
                out.append("<hr>")
            i += 1; continue
        p = []
        while i < len(ls) and ls[i].strip() and not re.match(r"^(#{1,6}\s|```|>|\||\s*([-*]|\d+\.)\s)", ls[i]):
            p.append(ls[i].strip()); i += 1
        out.append("<p>" + en_linea(" ".join(p), desde, todos) + "</p>")
    return titulo, "\n".join(out)


ESTILO = """body{font-family:Georgia,serif;max-width:780px;margin:2rem auto;padding:0 1rem;line-height:1.6;color:#2a2233;background:#faf5ec}html{border-top:8px solid;border-image:linear-gradient(90deg,#7b1e3a,#b8743a,#d9a21b,#6b7a3a,#48691f,#6a5578) 1;background:#faf5ec}
a{color:#48691f}pre{background:#f2eadb;padding:.8rem;overflow:auto}code{background:#f2eadb;padding:0 .2rem}
table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:.3rem .5rem}blockquote{border-left:3px solid #7b1e3a;margin-left:0;padding-left:1rem;color:#555}
img{max-width:100%}nav{font-size:.9rem;margin-bottom:1.5rem}"""


def envolver(titulo, cuerpo, raiz_rel, fuente):
    nav = ('<nav><a href="%s">Janax y Razar</a> · <a href="%sp/index.html">Manifiesto</a> · '
           '<a href="%sp/especificacion/00-indice-y-arquitectura.html">Documentación Técnica</a>%s</nav>') % (
        raiz_rel, raiz_rel, raiz_rel, (' · <a href="%s">Ver en GitHub</a>' % (REPO + fuente)) if fuente else "")
    return ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s · Janax y Razar</title>\n<style>%s</style>\n'
            # (the language selector, docs/idioma.js: the same file for every page, wherever it is)
            '<script src="%sidioma.js" defer></script>\n</head>\n<body>\n%s\n%s\n</body>\n</html>\n') % (html.escape(titulo), ESTILO, raiz_rel, nav, cuerpo)


def escribir(ruta, texto):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    open(ruta, "w", encoding="utf-8", newline="\n").write(texto)


def ficha():
    """Writes the front page's structured data (schema.org JSON-LD), so a search engine reads who made it, which
    version is current and its DOI instead of guessing them from what others wrote. Every value comes from
    CITATION.cff and the README's current-version line, so each release refreshes it by running this script."""
    cff = open(os.path.join(RAIZ, "CITATION.cff"), encoding="utf-8").read()
    campo = lambda k: (re.search(r'^%s:\s*"([^"]*)"' % k, cff, re.M) or [None, None])[1]
    autor = lambda k: (re.search(r'%s:\s*"([^"]*)"' % k, cff) or [None, ""])[1]
    nombre = (autor("given-names") + " " + autor("family-names")).strip()
    claves = re.findall(r'^  - "([^"]*)"', cff.split("keywords:", 1)[1], re.M) if "keywords:" in cff else []
    readme = open(os.path.join(RAIZ, "README.md"), encoding="utf-8").read()
    actual = re.search(r"versión actual, v([\d.]+):\*\* \[(10\.\d+/[^\]]+)\]", readme)
    datos = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": campo("title"),
             "description": campo("abstract"), "url": SITIO, "codeRepository": campo("repository-code"),
             "programmingLanguage": "Assembly", "license": "https://www.apache.org/licenses/LICENSE-2.0",
             "inLanguage": "es", "author": {"@type": "Person", "name": nombre}, "keywords": claves,
             "version": campo("version"), "identifier": "https://doi.org/" + campo("doi"),
             "sameAs": ["https://doi.org/" + campo("doi")]}
    if actual and actual.group(1) == datos["version"]:   # during a release the DOI is still pending: left out
        datos["sameAs"].append("https://doi.org/" + actual.group(2))
    import json
    bloque = ('<script type="application/ld+json" id="ficha">\n%s\n</script>\n'
              % json.dumps(datos, ensure_ascii=False, indent=2))
    ruta = os.path.join(RAIZ, "docs", "index.html"); s = open(ruta, encoding="utf-8").read()
    s, n = re.subn(r'<script type="application/ld\+json" id="ficha">.*?</script>\n', lambda m: bloque, s, flags=re.S)
    if not n:
        s = s.replace("<style>", bloque + "<style>", 1)
    open(ruta, "w", encoding="utf-8", newline="").write(s)
    codemeta(campo, nombre, autor, claves, actual)


# What the project is, in English: a catalogue of research software reads this language, and the README is in Spanish
EN_INGLES = ("Janax is a small operating system kernel, its own instruction language and its own self-hosting assembler, "
             "written by hand in assembly with no third-party engines or libraries. It was built to host Razar, a "
             "non-neural machine learning and reasoning system: no neural networks, no gradients, no trained weights. "
             "Razar reads plain text and keeps whatever lets it say the same thing in fewer bits (minimum description "
             "length, with compression as the only judge). The documentation is in Spanish.")


def codemeta(campo, nombre, autor, claves, actual):
    """Writes codemeta.json at the top of the project (CodeMeta 3.0, the description of research software that
    catalogues such as science.ecosyste.ms look for). Every value comes from CITATION.cff, as the front page's
    data does, so running this script at each release keeps it true."""
    import json
    doi = "https://doi.org/" + campo("doi")
    d = {"@context": "https://w3id.org/codemeta/3.0", "@type": "SoftwareSourceCode", "name": campo("title"),
         "description": EN_INGLES + " / " + campo("abstract"),
         "codeRepository": campo("repository-code"), "url": SITIO, "identifier": doi,
         "license": "https://spdx.org/licenses/" + (re.search(r"^license:\s*(\S+)", cff_texto(), re.M) or [None, "Apache-2.0"])[1],
         "version": campo("version"), "dateModified": campo("date-released"),
         "programmingLanguage": [{"@type": "ComputerLanguage", "name": "Assembly"}, {"@type": "ComputerLanguage", "name": "Janax"}],
         "operatingSystem": "Windows", "applicationCategory": "Research software",
         "developmentStatus": "active", "inLanguage": "es", "keywords": claves,
         "author": [{"@type": "Person", "givenName": autor("given-names"), "familyName": autor("family-names"), "name": nombre}],
         "issueTracker": campo("repository-code") + "/issues",
         "releaseNotes": campo("repository-code") + "/blob/master/documentacion/release-v%s.md" % campo("version"),
         "sameAs": [doi]}
    if actual and actual.group(1) == d["version"]:
        d["sameAs"].append("https://doi.org/" + actual.group(2))
    open(os.path.join(RAIZ, "codemeta.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")


def cff_texto():
    return open(os.path.join(RAIZ, "CITATION.cff"), encoding="utf-8").read()


def main():
    ficha()
    todos = documentos(); conjunto = set(todos); hechas = []
    for rel in todos:
        titulo, cuerpo = a_html(open(os.path.join(RAIZ, rel), encoding="utf-8").read(), rel, conjunto)
        destino = pagina_de(rel); profundidad = destino.count("/") + 1
        escribir(os.path.join(SALIDA, destino), envolver(titulo or rel, cuerpo, "../" * profundidad, rel))
        hechas.append((destino, titulo or rel, rel))
    notas = sorted((h for h in hechas if re.match(r"release-v[\d.]+\.html$", h[0])),
                   key=lambda h: [int(x) for x in re.findall(r"\d+", h[0])], reverse=True)
    tecnica = [h for h in hechas if h[0].startswith("especificacion/")]
    resto = [h for h in hechas if h not in notas and h not in tecnica]
    lista = lambda hs: "<ul>" + "".join('<li><a href="%s">%s</a></li>' % (d, html.escape(t)) for d, t, _ in hs) + "</ul>"
    cartel = ('<div style="border:3px solid #7b1e3a;background:#f8eef1;padding:1rem;margin:1rem 0">'
              '<strong>IMPORTANTE: Documentación Técnica para ingenieros expertos.</strong> La especificación del sistema '
              'tal como está implementado (protocolos, formatos, pedidos, estructuras y algoritmos, con su referencia en el '
              'código): <a href="especificacion/00-indice-y-arquitectura.html">entrá por el índice</a>.</div>')
    indice = ("<h1>Janax y Razar</h1>\n%s\n<h2>Documentación Técnica</h2>\n%s\n<h2>Manifiesto</h2>\n%s\n"
              "<h2>Notas de cada versión</h2>\n%s") % (cartel, lista(tecnica), lista(resto), lista(notas))
    escribir(os.path.join(SALIDA, "index.html"), envolver("Manifiesto y Documentación Técnica", indice, "../", None))
    urls = [SITIO, SITIO + "p/index.html"] + [SITIO + "p/" + d for d, _, _ in hechas]
    escribir(os.path.join(RAIZ, "docs", "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
             + "".join("  <url><loc>%s</loc></url>\n" % html.escape(u) for u in urls) + "</urlset>\n")
    print("%d páginas, %d direcciones en el mapa" % (len(hechas) + 1, len(urls)))


if __name__ == "__main__":
    sys.exit(main())
