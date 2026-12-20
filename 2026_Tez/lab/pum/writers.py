"""Çıktı yazıcıları: kayıt sınırında parçalanan JSONL, CSV, manifest ve SHA-256.

- JSONL dosyaları ~250 KB'lık numaralı parçalara bölünür (`<ad>.part001.jsonl` …); bir kayıt asla kesilmez.
  Tek parçaya sığan dosya da aynı adlandırmayı kullanır (okuyucu tek kurala bakar).
- Her parçanın ilk/son kimliği ve satır sayısı manifeste yazılır (`parts`).
- Bütün metinler UTF-8, JSON `ensure_ascii=False`, anahtarlar sıralı (deterministik).
"""
import csv
import glob
import hashlib
import io
import json
import os

PART_BYTES = 250_000


def dumps(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, default=str)


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def write_jsonl_parts(outdir, name, records, id_key, part_bytes=PART_BYTES):
    """records → name.partNNN.jsonl. Dönüş: [{"file", "rows", "first_id", "last_id", "bytes"}]."""
    parts, buf, size, first, last, n = [], [], 0, None, None, 0

    def flush():
        nonlocal buf, size, first, last, n
        if not buf:
            return
        fname = f"{name}.part{len(parts) + 1:03d}.jsonl"
        data = "".join(buf).encode("utf-8")
        with open(os.path.join(outdir, fname), "wb") as f:
            f.write(data)
        parts.append({"file": fname, "rows": n, "first_id": first, "last_id": last, "bytes": len(data)})
        buf, size, first, last, n = [], 0, None, None, 0

    for r in records:
        line = dumps(r) + "\n"
        b = len(line.encode("utf-8"))
        if buf and size + b > part_bytes:
            flush()
        buf.append(line)
        size += b
        rid = r.get(id_key)
        first = rid if first is None else first
        last = rid
        n += 1
    flush()
    if not parts:                          # boş küme de bir (boş) parça olarak görünür
        open(os.path.join(outdir, f"{name}.part001.jsonl"), "wb").close()
        parts.append({"file": f"{name}.part001.jsonl", "rows": 0, "first_id": None, "last_id": None, "bytes": 0})
    return parts


def read_jsonl_parts(outdir, name):
    rows = []
    for p in sorted(glob.glob(os.path.join(outdir, f"{name}.part*.jsonl"))):
        with open(p, encoding="utf-8") as f:
            rows += [json.loads(line) for line in f if line.strip()]
    return rows


def write_csv(path, header, rows):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(header)
    for r in rows:
        w.writerow(["" if r.get(h) is None else (dumps(r[h]) if isinstance(r[h], (dict, list)) else r[h])
                    for h in header])
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(s.getvalue())


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=1, default=str) + "\n")


def write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def file_hashes(outdir, exclude=("manifest.json",)):
    out = {}
    for root, _, files in os.walk(outdir):
        for fn in sorted(files):
            rel = os.path.relpath(os.path.join(root, fn), outdir).replace("\\", "/")
            if rel in exclude:
                continue
            out[rel] = {"sha256": sha256_file(os.path.join(root, fn)), "bytes": os.path.getsize(os.path.join(root, fn))}
    return dict(sorted(out.items()))
