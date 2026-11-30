"""abrir_despensa.py <casa> <carpeta de nubes> [tanda]: adds the clouds of a folder to Luma's pantry (casa propia): one line each, '<bytes> <path>', as luma.sh writes them.
Her old entries (prints of what she already ate) stay. A copy of the pantry is kept first, beside her house (despensa-copias). She reads her pantry when she is born: the new clouds are eaten from
her next birth on (the Capitan, 2026-11-30: "si, abrila").
"""
import os, sys, shutil, time
CASA, NUBES = sys.argv[1], sys.argv[2]
TANDA = int(sys.argv[3]) if len(sys.argv) > 3 else None   # at most this many new clouds now (the Capitan, 2026-11-30:
# "de 10 en 10": 251 at once and she choked)
p = os.path.join(CASA, "despensa".encode().hex())
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(CASA)), "despensa-copias"), exist_ok=True)
bak = os.path.join(os.path.dirname(os.path.abspath(CASA)), "despensa-copias", "despensa.antes-%s" % time.strftime("%Y%m%d-%H%M%S")); shutil.copy2(p, bak)
b = open(p, "rb").read(); head, body = b[:37], b[37:]
assert head.startswith(b"despensa1 ") and len(body) == int(head[27:36])
n, mx = int(head[10:16]), int(head[17:26])
ya = set(body.split(b"\n"))
nuevas = []
for f in sorted(os.listdir(NUBES)):
    if not f.endswith(".nube"): continue
    q = os.path.join(NUBES, f).replace("\\", "/"); s = os.path.getsize(q)
    ln = b"%09d %s" % (s, q.encode())
    if ln in ya: continue
    if TANDA is not None and len(nuevas) >= TANDA: break
    nuevas.append(ln + b"\n"); mx = max(mx, s)
body += b"".join(nuevas); n += len(nuevas)
open(p, "wb").write(b"despensa1 %06d %09d %09d\n" % (n, mx, len(body)) + body)
print("copia", bak, "| nuevas", len(nuevas), "| total", n, "| mayor", mx)
