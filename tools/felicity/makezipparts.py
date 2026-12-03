"""Pack a set of Felicity xiangqi tablebases (White-to-move files, NAME.w.fexq) into stored zips of at most 1.9 GB
each (GitHub release assets must be under 2 GiB). The general form of makezip11.py (2026-12-03, first used for 2-0).

usage: python -I makezipparts.py SRC OUTDIR GROUP
SRC is the stamped set, e.g. D:/share-phampc/xq/felicity-cut-repack/2-0 on PhamPC (the 810 NAME.w.fexq files of
two attackers against none, made by FelicityEGTBBK's tbrepack-xq make from xq/felicity/2, FelicityEGTBBK
docs/XqCutRepack.md section 8); GROUP is the set's name (2-0), the folder inside the zips and the zip names.
Every zip holds felicity-xq/GROUP/NAME.w.fexq, so all parts (and the other sets' zips) unpack into the same
felicity-xq folder. Files are taken in name order and a part is closed before it would pass 1.9 GB.
Stored, not compressed: the files are LZMA blocks already (as makezip.py for 1-0).
Writes OUTDIR/felicity-xq-GROUP-partNN.zip, OUTDIR/SHA256SUMS.txt (every zip, then every file inside them) and
OUTDIR/parts.tsv (zip, size, files, first, last, biggest file = the catalogue's "main").
"""
import hashlib, os, sys, zipfile

src, out, GROUP = sys.argv[1:4]
TOP = "felicity-xq"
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
    zname = "felicity-xq-%s-part%02d.zip" % (GROUP, i)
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
