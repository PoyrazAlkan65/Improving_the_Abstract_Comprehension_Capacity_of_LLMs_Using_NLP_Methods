"""Data_export Excel dökümünü salt-okunur okur.

- Sözlük (Data_export/README_VERI_SOZLUGU.md §5): 32.000 karakteri aşan hücreler `<sütun>__devam1..N`
  sütunlarına bölündü; özgün metin = sırayla birleştirme. Burada birleştirilir, devam sütunları kaldırılır.
- JSON sütunları (meta, config, output, payload, gen_config, selection, info, estimate, tags, raw) çözülür.
- Dosyalar yalnız okunur (openpyxl read_only); hash'leri manifest için hesaplanır.
"""
import hashlib
import json
import os
import re

JSON_COLS = {"meta", "config", "output", "payload", "gen_config", "selection", "info", "estimate", "tags", "raw",
             "choices_ner", "choices_nerw2v", "methods", "models", "rules"}
_DEVAM = re.compile(r"^(.*)__devam(\d+)$")

FILES = {
    "questions": "01_questions.xlsx", "model_responses": "02_model_responses.xlsx",
    "lab_questions": "03_lab_questions.xlsx", "lab_experiments": "04_lab_experiments.xlsx",
    "lab_results": "05_lab_results.xlsx", "lab_prompts": "06_lab_prompts.xlsx",
    "lab_enrichments": "07_lab_enrichments.xlsx", "lab_samples": "08_lab_samples.xlsx",
    "lab_methods": "09_lab_methods.xlsx", "lab_models": "10_lab_models.xlsx",
    "lab_model_prices": "11_lab_model_prices.xlsx", "lab_reports": "12_lab_reports.xlsx",
    "lab_decisions": "13_lab_decisions.xlsx",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def merge_continuations(header, row):
    """header: sütun adları (devam sütunları dahil), row: değerler → {sütun: birleştirilmiş değer}."""
    out, order = {}, []
    for col, val in zip(header, row):
        m = _DEVAM.match(col or "")
        if m:
            base = m.group(1)
            if val not in (None, ""):
                out[base] = (out.get(base) or "") + str(val)
            continue
        out[col] = val
        order.append(col)
    return {c: out[c] for c in order}


def _decode(col, v):
    if v is None or v == "":
        return None if v is None else v
    if col in JSON_COLS and isinstance(v, str):
        try:
            return json.loads(v)
        except ValueError:
            return v
    return v


def cr_escape_token(input_dir):
    """Döküm manifesti `cr_escape` içeriyorsa (2026-12-20 sonrası export_xlsx) o belirteç; yoksa None (7a0e5c3:
    CR kaybı var, d22_audit.restore_crlf hash doğrulamalı onarım yapar)."""
    try:
        with open(os.path.join(input_dir, "export_manifest.json"), encoding="utf-8") as f:
            return json.load(f).get("cr_escape")
    except (OSError, ValueError):
        return None


def read_table(input_dir, table, columns=None, where=None):
    """Bir tabloyu dict listesi olarak okur. where(row) → bool (birleştirme ve JSON çözümünden sonra)."""
    from openpyxl import load_workbook
    tok = cr_escape_token(input_dir)
    path = os.path.join(input_dir, FILES[table])
    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb.active
    it = ws.iter_rows(values_only=True)
    header = list(next(it))
    rows = []
    for raw in it:
        if raw is None or all(v is None for v in raw):
            continue
        r = merge_continuations(header, raw)
        if tok:
            r = {k: (v.replace(tok, "\r") if isinstance(v, str) else v) for k, v in r.items()}
        r = {k: _decode(k, v) for k, v in r.items() if columns is None or k in columns}
        if where is None or where(r):
            rows.append(r)
    wb.close()
    return rows


def input_hashes(input_dir):
    out = {}
    for name in sorted(os.listdir(input_dir)):
        p = os.path.join(input_dir, name)
        if os.path.isfile(p) and (name.endswith(".xlsx") or name == "export_manifest.json"):
            out[name] = sha256_file(p)
    return out
