"""compactar_lenguas.py <casa> <respaldo>: rewrites "lenguas" of a house of Luma as her body keeps it since 2026-12-04
(gen_leer.py: lj_load, lj_save), with her closed. The Capitan: "borra lo que ocupa lugar y no se usa; deja un indice".

Before: one entry of 270368 bytes per label (32 of header, then 33792 counts of 8 bytes, 98 % of them zero), and a book
had two entries, one as "libro-x" and one as "elibro-x". After: the word LENGUAS2, then per book {print, size, cost,
how many places hold something} and those places, 8 bytes each (the place above its 40 low bits, the count in them).
A book's print is taken without the "e" (lj_hash). Of two entries of one book, the one counted at the size the book
has now is kept; else the first. Nothing is recounted and no count is lost. The file as it was is moved to <respaldo>.
"""
import os, struct, sys

ENT, NQ = 270368, 33792


def lj(b):
    h = 0
    for x in b:
        h = (h * 31 + x) & 0xFFFFFFFFFFFFFFFF
    return h


def main(casa, respaldo):
    p = os.path.join(casa, b"lenguas".hex())
    with open(p, "rb") as f:
        if f.read(8) == b"LENGUAS2":
            print("ya esta compactado"); return
    tam = os.path.getsize(p)
    assert tam % ENT == 0, "lenguas no es multiplo de %d" % ENT
    nueva = {}                          # the print a label had -> (the print it has now, its size now)
    for f in os.listdir(casa):
        try:
            n = bytes.fromhex(f)
        except ValueError:
            continue
        libro = n[1:] if n[:6] == b"elibro" else n
        sz = os.path.getsize(os.path.join(casa, f))
        nueva[lj(n)] = (lj(libro), sz)
        if n[:5] == b"libro":
            nueva.setdefault(lj(b"e" + n), (lj(libro), sz))
        if n[:6] == b"elibro":
            nueva.setdefault(lj(n[1:]), (lj(libro), sz))
    elegido = {}; orden = []; total = 0
    with open(p, "rb") as f:
        for i in range(tam // ENT):
            e = f.read(ENT); k, sz, costo = struct.unpack_from("<QQQ", e, 0)
            k2, ahora = nueva.get(k, (k, None))
            total += 1
            if k2 in elegido and not (sz == ahora and elegido[k2][0] != ahora):
                continue
            if k2 not in elegido:
                orden.append(k2)
            q = struct.unpack_from("<%dQ" % NQ, e, 32)
            assert max(q) < 1 << 40
            celdas = [(j << 40) | v for j, v in enumerate(q) if v]
            elegido[k2] = (sz, struct.pack("<QQQQ", k2, sz, costo, len(celdas)) + struct.pack("<%dQ" % len(celdas), *celdas))
    tmp = p + ".nuevo"
    with open(tmp, "wb") as f:
        f.write(b"LENGUAS2")
        for k2 in orden:
            f.write(elegido[k2][1])
    os.replace(p, respaldo)
    os.replace(tmp, p)
    print("firmas: %d -> %d ; bytes: %d -> %d" % (total, len(orden), tam, os.path.getsize(p)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
