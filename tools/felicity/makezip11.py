"""Pack the Felicity xiangqi tablebases of one attacker on each side (1-1, White-to-move files with rebuild-exception
tables) into stored zips of at most 1.9 GB each (GitHub release assets must be under 2 GiB).

usage: python -I makezip11.py SRC OUTDIR
SRC is the stamped set (D:/share-phampc/xq/felicity-cut-repack/1-1 on PhamPC: the 666 NAME.w.fexq files made by
FelicityEGTBBK's tbrepack-xq make + except from xq/felicity/1-1, FelicityEGTBBK docs/XqCutRepack.md section 7).
Every zip holds felicity-xq/1-1/NAME.w.fexq, so all parts (and the 1-0 zip) unpack into the same felicity-xq
folder. Files are taken in name order and a part is closed before it would pass 1.9 GB (the biggest file is
1.24 GB). Stored, not compressed: the files are LZMA blocks already (as makezip.py for 1-0).
Writes OUTDIR/felicity-xq-1-1-partNN.zip, OUTDIR/SHA256SUMS.txt (every zip, then every file inside them) and
OUTDIR/parts.tsv (zip, size, files, first, last, biggest file = the catalogue's "main").
"""
import hashlib, os, sys, zipfile

src, out = sys.argv[1:3]
TOP, GROUP = "felicity-xq", "1-1"
LIMIT = 1_900_000_000


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


names = sorted(n for n in os.listdir(src) if n.endswith(".w.fexq"))
others = sorted(n for n in os.listdir(src) if not n.endswith(".w.fexq"))
if others:
    sys.exit("unexpected files in %s: %s" % (src, others))
parts, cur, size = [], [], 0
for n in names:
    s = os.path.getsize(os.path.join(src, n))
    if cur and size + s > LIMIT:
        parts.append(cur)
        cur, size = [], 0
    cur.append(n)
    size += s
parts.append(cur)

os.makedirs(out, exist_ok=True)
zsums, fsums, rows = [], [], []
for i, part in enumerate(parts, 1):
    zname = "felicity-xq-1-1-part%02d.zip" % i
    zpath = os.path.join(out, zname)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_STORED, allowZip64=False) as z:
        for n in part:
            p = os.path.join(src, n)
            fsums.append(f"{sha(p)}  {TOP}/{GROUP}/{n}")
            z.write(p, f"{TOP}/{GROUP}/{n}")
    with zipfile.ZipFile(zpath) as z:
        t = z.testzip()
        if t is not None or len(z.namelist()) != len(part):
            sys.exit(f"{zname}: bad member {t}")
    zs = os.path.getsize(zpath)
    if zs >= 2 ** 31:
        sys.exit(f"{zname}: {zs} bytes, too big")
    zsums.append(f"{sha(zpath)}  {zname}")
    big = max(part, key=lambda n: os.path.getsize(os.path.join(src, n)))
    rows.append(f"{zname}\t{zs}\t{len(part)}\t{part[0]}\t{part[-1]}\t{TOP}/{GROUP}/{big}")
    print(rows[-1], flush=True)
with open(os.path.join(out, "SHA256SUMS.txt"), "w", newline="\n") as f:
    f.write("\n".join(zsums + fsums) + "\n")
with open(os.path.join(out, "parts.tsv"), "w", newline="\n") as f:
    f.write("\n".join(rows) + "\n")
print(f"{len(parts)} zips, {len(names)} files")
