"""vigia_despensa.py <casa> <carpeta de nubes> <log de su lanzador> [tanda]: gives her a folder of clouds a few at a
time (the Capitan, 2026-11-30: "de 10 en 10": 251 at once and she choked). Her pantry is read when she is born, so
this wakes only when her launcher's log is written (a birth, a sleep, a death: Windows' own notice of a change in
that folder, no clock) and then:

  - if a process of hers died with a code other than 0, the pantry goes back to the copy made before the last batch,
    a note says so, and this stops (a sick Luma is not fed more);
  - if every cloud her pantry names by its path is eaten (its print is in "comidas"), the next batch is added;
  - when the folder is given and eaten, it stops.

Costs nothing while nothing changes: it waits on the host's notice, not on a timer."""
import ctypes, glob, os, re, subprocess, sys, time
CASA, NUBES, LOG = sys.argv[1], sys.argv[2], sys.argv[3]
TANDA = int(sys.argv[4]) if len(sys.argv) > 4 else 10
AQUI = os.path.dirname(os.path.abspath(__file__))
NOTA = os.path.join(os.path.dirname(LOG), "vigia-despensa.txt")
h = lambda n: os.path.join(CASA, n.encode().hex())

def nota(t):
    with open(NOTA, "a", encoding="utf-8") as f: f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + t + "\n")

def fnv(b):
    x = 0xCBF29CE484222325
    for c in b: x = ((x ^ c) * 0x100000001B3) & ((1 << 64) - 1)
    return x | 1

def estado():
    """(clouds named by path, how many of them eaten)"""
    d = open(h("despensa"), "rb").read()[37:].split(b"\n")
    rutas = [l[10:] for l in d if l.strip() and l[10:11] != b"#"]
    c = open(h("comidas"), "rb").read() if os.path.exists(h("comidas")) else b""
    comidas = {c[i + 5:i + 21].lower() for i in range(0, len(c) - 20, 537)}
    return len(rutas), sum(1 for r in rutas if b"%016x" % fnv(r) in comidas)

def tanda():
    r = subprocess.run([sys.executable, "-I", os.path.join(AQUI, "abrir_despensa.py"), CASA, NUBES, str(TANDA)], capture_output=True, text=True)
    nota("tanda: " + r.stdout.strip())
    m = re.search(r"nuevas (\d+)", r.stdout)
    return int(m.group(1)) if m else 0

k32 = ctypes.windll.kernel32
k32.FindFirstChangeNotificationW.restype = ctypes.c_void_p
k32.FindNextChangeNotification.argtypes = [ctypes.c_void_p]; k32.WaitForSingleObject.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
w = k32.FindFirstChangeNotificationW(os.path.dirname(LOG), False, 0x10)     # FILE_NOTIFY_CHANGE_LAST_WRITE
visto = ""
n, comidas = estado()
if n == comidas and tanda() == 0:
    nota("nada que darle"); sys.exit(0)
while True:
    k32.WaitForSingleObject(w, 0xFFFFFFFF); k32.FindNextChangeNotification(w)
    try: log = open(LOG, encoding="utf-8", errors="replace").read()
    except OSError: continue
    if log == visto: continue
    visto = log
    malo = re.search(r"P\d+ codigo=([1-9]\d*)", log)
    if malo:
        copias = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(CASA)), "despensa-copias", "despensa.antes-*")))
        if copias:
            open(h("despensa"), "wb").write(open(copias[-1], "rb").read())
        nota("un proceso suyo murio (codigo %s): su despensa volvio a la copia %s; no se le da mas" % (malo.group(1), copias[-1] if copias else "-"))
        sys.exit(1)
    n, comidas = estado()
    if n and comidas < n: continue
    if tanda() == 0:
        nota("todo dado y comido (%d nubes)" % n); sys.exit(0)
