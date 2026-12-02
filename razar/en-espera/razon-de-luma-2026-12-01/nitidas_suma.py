"""nitidas_suma.py <diary> <out>: Razar's sharpness ("nitidas", hilos' diary: a line {the pair's key, places shared in a
piece, a word, the other} by pair and piece; a pair is the sum of its lines) summed, and only the sharp pairs kept, in
the same line form, so sentido reads them as any "nitidas" (sentido.jsm: nit_load).

A pair is sharp when (both rules are Razar's own, no number chosen here):
  - its two words share two places or more (nitidez: "for the ones that share two or more"; one shared place is any two
    words that met once);
  - and it is the best pair of at least one of its words: the most places that word shares with anyone (the outside
    judge's rule, juez_nitidas.py: a pair counts when it is sharper than the word's other pairs, never by a fixed
    threshold). Ties are all kept.
The diary can be bigger than memory: it is sorted on disk by the pair's key first (sort), then summed in one pass."""
import os, subprocess, sys

diary, out = sys.argv[1], sys.argv[2]
tmp = out + ".ordenado"
env = dict(os.environ, LC_ALL="C")
# (GNU sort: on Windows a bare "sort" is the system's, which takes none of these options)
SORT = next((s for s in (r"C:\Program Files\Git\usr\bin\sort.exe", "/usr/bin/sort") if os.path.exists(s)), "sort")
subprocess.run([SORT,"-k1,1", "-S", "1G", "-T", os.path.dirname(os.path.abspath(out)), "-o", tmp, diary], check=True, env=env)

pairs = []                                    # (places, a, b, its key): summed, two or more
key = None; n = 0; a = b = None
def close():
    if key is not None and n >= 2: pairs.append((n, a, b, key))
with open(tmp, "rb") as f:
    for l in f:
        p = l.split()
        if len(p) != 4: continue
        if p[0] != key:
            close(); key, n, a, b = p[0], 0, p[2], p[3]
        n += int(p[1])
close()
os.remove(tmp)

best = {}
for n, a, b, _ in pairs:
    for w in (a, b):
        if n > best.get(w, 0): best[w] = n
kept = [(n, a, b, k) for n, a, b, k in pairs if n == best[a] or n == best[b]]
with open(out, "wb") as f:
    for n, a, b, k in kept:
        f.write(b"%s %d %s %s\n" % (k, n, a, b))
print("parejas sumadas con dos lugares o mas: %d; nitidas (la mejor de alguna de sus palabras): %d" % (len(pairs), len(kept)))
