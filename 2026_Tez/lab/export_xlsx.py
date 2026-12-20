"""Veritabanının tamamını Excel'e aktarır (salt-okunur).

Kullanım (sunucu):
    docker compose --profile eval run --rm lab python -m lab.export_xlsx /repo/Data_export </dev/null

- Her tablo ayrı .xlsx dosyası (tek sayfa); satır sırası birincil anahtara göre.
- Excel hücre sınırı 32.767 karakter: daha uzun metinler kayıpsız biçimde
  `<sütun>__devam1`, `__devam2` … sütunlarına bölünür (birleştirince özgün metin).
- jsonb → JSON metni; zaman damgaları UTC, 'YYYY-MM-DD HH:MM:SS' metni.
- Excel'in kabul etmediği kontrol karakterleri boşlukla değiştirilir (sayısı rapora yazılır).
- CR ('\r'): XML satır sonu normalizasyonu '\r\n'i okurken '\n'e çevirir (7a0e5c3 dökümünde CR kayboldu;
  bkz. docs/reports/pum_D22_D27_*). 2026-12-20'den itibaren CR, OOXML kaçışı `_x000D_` olarak yazılır
  (Excel bunu satır sonu gösterir); lab.pum.xlsx_io manifestteki `cr_escape` alanını görünce geri çevirir.
- Ayrıca 00_OZET_tablolar.xlsx: hazır özet/pivot tablolar.
"""
from __future__ import annotations

import datetime as dt
import decimal
import json
import os
import sys

import psycopg2
from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

LIMIT = 32000  # Excel sınırı 32.767; güvenlik payı

TABLES = [
    # (dosya, tablo, sıralama)
    ("01_questions.xlsx", "questions", "question_id"),
    ("02_model_responses.xlsx", "model_responses", "id"),
    ("03_lab_questions.xlsx", "lab_questions", "question_id"),
    ("04_lab_experiments.xlsx", "lab_experiments", "created_at, experiment_id"),
    ("05_lab_results.xlsx", "lab_results", "id"),
    ("06_lab_prompts.xlsx", "lab_prompts", "created_at, prompt_hash"),
    ("07_lab_enrichments.xlsx", "lab_enrichments", "created_at, cache_key"),
    ("08_lab_samples.xlsx", "lab_samples", "manifest_id, position"),
    ("09_lab_methods.xlsx", "lab_methods", "method_id, version"),
    ("10_lab_models.xlsx", "lab_models", "model_id"),
    ("11_lab_model_prices.xlsx", "lab_model_prices", "id"),
    ("12_lab_reports.xlsx", "lab_reports", "id"),
    ("13_lab_decisions.xlsx", "lab_decisions", "id"),
]

SUMMARIES = [
    ("dashboard_dogruluk",
     "Ana veri (model_responses): benchmark × model × prompt türü doğruluğu",
     """select dataset, model, prompt_type, count(*) as n,
               sum(case when is_correct then 1 else 0 end) as dogru,
               round(100.0*avg(case when is_correct then 1 else 0 end),2) as dogruluk_yuzde
          from model_responses group by 1,2,3 order by 1,2,3"""),
    ("dashboard_kosular",
     "Ana veri: run_tag (koşu) × prompt türü doğruluğu",
     """select run_tag, dataset, enrich_target, prompt_type, count(*) as n,
               round(100.0*avg(case when is_correct then 1 else 0 end),2) as dogruluk_yuzde,
               min(created_at) as ilk, max(created_at) as son
          from model_responses group by 1,2,3,4 order by 1,4"""),
    ("lab_deneyler",
     "Lab deneyleri: sonuç sayısı, harcama, yöntemler, modeller",
     """select e.experiment_id, e.phase, e.manifest_id, e.status, e.dry_run, e.budget_usd,
               e.created_at, e.started_at, e.finished_at,
               count(r.id) as yeni_sonuc, round(coalesce(sum(r.cost_usd),0)::numeric,4) as harcama_usd,
               string_agg(distinct r.method_id, ', ') as yontemler,
               string_agg(distinct r.model, ', ') as modeller, e.notes
          from lab_experiments e left join lab_results r on r.experiment_id = e.experiment_id
         group by e.experiment_id order by e.created_at"""),
    ("lab_dogruluk_deney_yontem",
     "Lab: deney (sonucu üreten) × yöntem × tekrar doğruluğu. Not: yeniden kullanılan B00 sonuçları ilk üretildikleri deneyde sayılır.",
     """select experiment_id, method_id, repeat_id, count(*) as n,
               sum(case when is_correct then 1 else 0 end) as dogru,
               round(100.0*avg(case when is_correct then 1 else 0 end),2) as dogruluk_yuzde,
               round(sum(cost_usd)::numeric,4) as harcama_usd
          from lab_results group by 1,2,3 order by 1,2,3"""),
    ("lab_dogruluk_yontem_model",
     "Lab: yöntem × model doğruluğu (bütün deneyler birleşik; soru kümeleri farklı olduğundan yöntemler arası doğrudan karşılaştırma için değil)",
     """select method_id, model, count(*) as n,
               round(100.0*avg(case when is_correct then 1 else 0 end),2) as dogruluk_yuzde
          from lab_results group by 1,2 order by 1,2"""),
    ("lab_harcama_model",
     "Lab: model bazında çağrı, token ve harcama",
     """select model, count(*) as cagri, sum(input_tokens) as input_token, sum(output_tokens) as output_token,
               sum(reasoning_tokens) as reasoning_token, round(sum(cost_usd)::numeric,4) as harcama_usd,
               round(avg(latency_ms)) as ort_gecikme_ms
          from lab_results group by 1 order by harcama_usd desc"""),
    ("lab_hata_turleri",
     "Lab: error_kind dağılımı (ok = sorunsuz)",
     """select model, error_kind, count(*) from lab_results group by 1,2 order by 1,2"""),
    ("yontem_kararlari",
     "lab_reports içindeki method_verdict kayıtları (panel /lab/methods)",
     """select id, experiment_id, phase, created_at, payload from lab_reports
         where report_type = 'method_verdict' order by id"""),
]


def conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"), port=int(os.getenv("DB_PORT", 5432)),
        dbname=os.getenv("DB_NAME", "tez_db"), user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
    )


CR_ESCAPE = "_x000D_"


class Stats:
    illegal = 0
    split_cells = 0
    cr_cells = 0


def norm(v):
    if v is None:
        return None
    if isinstance(v, (dict, list)):
        v = json.dumps(v, ensure_ascii=False, sort_keys=True)
    elif isinstance(v, dt.datetime):
        if v.tzinfo is not None:
            v = v.astimezone(dt.timezone.utc).replace(tzinfo=None)
        return v.strftime("%Y-%m-%d %H:%M:%S")
    elif isinstance(v, dt.date):
        return v.isoformat()
    elif isinstance(v, decimal.Decimal):
        return float(v)
    elif isinstance(v, memoryview):
        v = v.hex()
    if isinstance(v, str):
        if "\r" in v:
            v = v.replace("\r", CR_ESCAPE)
            Stats.cr_cells += 1
        cleaned = ILLEGAL_CHARACTERS_RE.sub(" ", v)
        if cleaned != v:
            Stats.illegal += 1
        return cleaned
    return v


def write_sheet(ws, cols, rows):
    rows = [[norm(v) for v in r] for r in rows]
    # her sütun için gereken parça sayısı
    parts = [1] * len(cols)
    for r in rows:
        for i, v in enumerate(r):
            if isinstance(v, str) and len(v) > LIMIT:
                parts[i] = max(parts[i], -(-len(v) // LIMIT))
    header = []
    for c, p in zip(cols, parts):
        header.append(c)
        header += [f"{c}__devam{k}" for k in range(1, p)]
    ws.append(header)
    for r in rows:
        out = []
        for v, p in zip(r, parts):
            if p == 1:
                out.append(v)
                continue
            s = v if isinstance(v, str) else ("" if v is None else str(v))
            if len(s) > LIMIT:
                Stats.split_cells += 1
            chunks = [s[k * LIMIT:(k + 1) * LIMIT] for k in range(p)]
            out += [ch if ch else None for ch in chunks]
        ws.append(out)
    bold = Font(bold=True, color="FFFFFF")
    fill = PatternFill("solid", fgColor="305496")
    for i, c in enumerate(header, 1):
        cell = ws.cell(row=1, column=i)
        cell.font, cell.fill = bold, fill
        ws.column_dimensions[get_column_letter(i)].width = min(max(len(c) + 2, 12), 60)
    ws.freeze_panes = "A2"
    if rows:
        ws.auto_filter.ref = ws.dimensions
    return len(rows), sum(parts) - len(cols)


def main(outdir):
    Stats.illegal = Stats.split_cells = Stats.cr_cells = 0
    os.makedirs(outdir, exist_ok=True)
    c = conn()
    c.set_session(readonly=True)
    cur = c.cursor()
    manifest = []
    for fname, table, order in TABLES:
        cur.execute(f"select * from {table} order by {order}")
        cols = [d[0] for d in cur.description]
        rows = cur.fetchall()
        wb = Workbook()
        ws = wb.active
        ws.title = table[:31]
        n, extra = write_sheet(ws, cols, rows)
        wb.save(os.path.join(outdir, fname))
        manifest.append((fname, table, n, len(cols), extra))
        print(f"{fname}: {n} satır, {len(cols)} sütun, +{extra} devam sütunu", flush=True)

    wb = Workbook()
    wb.remove(wb.active)
    for sheet, desc, sql in SUMMARIES:
        cur.execute(sql)
        cols = [d[0] for d in cur.description]
        ws = wb.create_sheet(sheet[:31])
        write_sheet(ws, cols, cur.fetchall())
        ws.insert_rows(1)
        ws["A1"] = desc
        ws["A1"].font = Font(italic=True)
        ws.freeze_panes = "A3"
    ws = wb.create_sheet("dosya_listesi", 0)
    write_sheet(ws, ["dosya", "tablo", "satir", "sutun", "devam_sutunu"], manifest)
    wb.save(os.path.join(outdir, "00_OZET_tablolar.xlsx"))

    cur.execute("select now()")
    ts = cur.fetchone()[0]
    with open(os.path.join(outdir, "export_manifest.json"), "w", encoding="utf-8") as f:
        json.dump({
            "exported_at_utc": norm(ts),
            "files": [dict(file=a, table=b, rows=n, columns=k, continuation_columns=e)
                      for a, b, n, k, e in manifest],
            "cells_split_over_32000_chars": Stats.split_cells,
            "cells_with_illegal_chars_replaced": Stats.illegal,
            "cr_escape": CR_ESCAPE,
            "cells_with_cr_escaped": Stats.cr_cells,
        }, f, ensure_ascii=False, indent=2)
    print(f"bölünen hücre {Stats.split_cells}, kontrol karakteri temizlenen hücre {Stats.illegal}")
    c.close()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/repo/Data_export")
