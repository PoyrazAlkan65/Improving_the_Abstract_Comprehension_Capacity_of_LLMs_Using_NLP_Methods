"""
Faz D etiket denetimi tablosu (insan doğrulaması için, API çağrısı yok).

Girdi : yerel soru JSON'ları (2026_Tez/*_selected_100.json, abstract_understanding_100.json)
        + LLM kodlayıcı çıktısı docs/reports/phaseD_coding/coding_*.json
Çıktı : docs/reports/phaseD_etiket_denetimi.xlsx
        Sayfa 'Denetim'   — soru başına bir satır; hikâye, şıklar, altın, CoT seçimleri,
                            kodlayıcı gerekçesi ve DOLDURULACAK karar sütunları
        Sayfa 'Model notları' — (soru, model) başına kodlayıcı notu
        Sayfa 'Açıklama'  — sütunlar ve karar seçenekleri

Kullanım (sunucuda, openpyxl lab imajında var):
  docker compose --profile eval run --rm lab python -m lab.label_review </dev/null
Doldurulan dosya daha sonra `python -m lab.label_review --read <xlsx>` ile özetlenir.
"""
import argparse
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
TEZ = os.path.dirname(HERE)
REPO = os.path.dirname(TEZ)
REPORTS = os.environ.get("LAB_REPORT_DIR", os.path.join(REPO, "docs", "reports"))
CODING = os.path.join(REPORTS, "phaseD_coding")
OUT = os.path.join(REPORTS, "phaseD_etiket_denetimi.xlsx")

SOURCES = {
    "bigbench_abstract_narrative": ("abstract_understanding_100.json", 0),
    "arn": ("arn_selected_100.json", 0),
    "morables": ("morables_selected_100.json", 0),
    "analobench": ("analobench_selected_100.json", 0),
}
SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}
MODEL_SHORT = {
    "anthropic/claude-opus-4.5": "Opus", "deepseek/deepseek-r1": "DeepSeek", "google/gemini-2.5-pro": "Gemini",
    "meta/llama-4-scout": "Llama", "openai/gpt-5.2": "GPT", "spacexai/grok-4.7": "Grok",
}
SUSPECT_ORDER = {"yes": 0, "unclear": 1, "no": 2}
SUSPECT_TR = {"yes": "evet", "unclear": "belirsiz", "no": "hayır (sağlam)"}
DECISIONS = ["Etiket doğru", "Etiket tartışmalı", "Etiket yanlış", "Emin değilim"]
HEADERS = [
    ("Sıra", 6), ("Soru ID", 9), ("Veri seti", 8), ("Kodlayıcı: etiket şüphesi", 12),
    ("Hikâye / sorgu", 70), ("A", 40), ("B", 40), ("C", 40), ("D", 40), ("E", 40),
    ("Altın", 7), ("CoT seçimleri (6 model)", 22), ("Çoğunluk seçimi", 10),
    ("Kodlayıcı: altının dersi", 30), ("Kodlayıcı: gerekçe", 45), ("Kodlayıcı: ortak mekanizma", 45),
    ("Çeldirici sınıfları (MORABLES)", 28),
    ("KARAR", 18), ("Daha iyi / eşdeğer şık(lar)", 14), ("Denetçi notu", 40), ("Denetçi", 12),
]


def load_questions() -> dict:
    out = {}
    for ds, (fname, _) in SOURCES.items():
        with open(os.path.join(TEZ, fname), encoding="utf-8") as f:
            data = json.load(f)
        for q in data["questions"]:
            letter = q.get("correct_letter") or "ABCDE"[q["choices"].index(q["correct_answer"])]
            out[q["id"]] = {"question_id": q["id"], "dataset": ds, "input": q["input"],
                            "choices": q["choices"], "gold": letter, "meta": q.get("meta") or {}}
    return out


def load_coding() -> tuple:
    qs, rs = [], []
    for name in ("coding_other.json", "coding_analobench.json"):
        with open(os.path.join(CODING, name), encoding="utf-8") as f:
            d = json.load(f)
        qs += d["questions"]
        rs += d["responses"]
    return qs, rs


def build_rows():
    questions = load_questions()
    coded, responses = load_coding()
    by_q = {}
    for r in responses:
        by_q.setdefault(r["question_id"], []).append(r)
    rows = []
    for c in coded:
        qid = c["question_id"]
        q = questions[qid]
        if c.get("gold") and c["gold"] != q["gold"]:
            raise ValueError(f"{qid}: kodlayıcı altını {c['gold']} ≠ veri altını {q['gold']}")
        rs = sorted(by_q.get(qid, []), key=lambda r: r["model"])
        picks = [(MODEL_SHORT.get(r["model"], r["model"]), r["predicted"] or "?") for r in rs]
        cnt = Counter(p for _, p in picks)
        maj = cnt.most_common(1)[0] if cnt else ("", 0)
        cls = q["meta"].get("choice_classes")
        rows.append({
            "question_id": qid, "dataset": q["dataset"], "suspect": c["label_suspect"],
            "input": q["input"], "choices": q["choices"], "gold": q["gold"],
            "picks": " ".join(f"{m}={p}" for m, p in picks), "majority": f"{maj[0]} ({maj[1]}/{len(picks)})",
            "gold_lesson": c.get("gold_lesson", ""), "reason": c.get("label_reason", ""),
            "mechanism": c.get("mechanism", ""),
            "classes": ", ".join(f"{L}={k}" for L, k in zip("ABCDE", cls)) if cls else "",
            "responses": rs,
        })
    rows.sort(key=lambda r: (SUSPECT_ORDER.get(r["suspect"], 9), r["question_id"]))
    return rows


def write_xlsx(rows, path=OUT):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    wb = Workbook()
    ws = wb.active
    ws.title = "Denetim"
    head_fill = PatternFill("solid", fgColor="DDE3EA")
    todo_fill = PatternFill("solid", fgColor="FFF4CC")
    gold_fill = PatternFill("solid", fgColor="D9EAD3")
    maj_fill = PatternFill("solid", fgColor="F4CCCC")
    wrap = Alignment(wrap_text=True, vertical="top")
    for j, (h, w) in enumerate(HEADERS, 1):
        cell = ws.cell(row=1, column=j, value=h)
        cell.font = Font(bold=True)
        cell.fill = todo_fill if j >= 18 else head_fill
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[cell.column_letter].width = w
    dv = DataValidation(type="list", formula1='"' + ",".join(DECISIONS) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    for i, r in enumerate(rows, 2):
        ch = list(r["choices"]) + [""] * (5 - len(r["choices"]))
        maj_letter = r["majority"].split(" ")[0]
        vals = [i - 1, r["question_id"], SHORT[r["dataset"]], SUSPECT_TR.get(r["suspect"], r["suspect"]),
                r["input"], *ch, r["gold"], r["picks"], r["majority"], r["gold_lesson"], r["reason"],
                r["mechanism"], r["classes"], "", "", "", ""]
        for j, v in enumerate(vals, 1):
            cell = ws.cell(row=i, column=j, value=v)
            cell.alignment = wrap
            if j >= 18:
                cell.fill = todo_fill
        for k, L in enumerate("ABCDE"):
            if L == r["gold"]:
                ws.cell(row=i, column=6 + k).fill = gold_fill
            elif L == maj_letter:
                ws.cell(row=i, column=6 + k).fill = maj_fill
        dv.add(ws.cell(row=i, column=18))
        ws.row_dimensions[i].height = 260
    ws.freeze_panes = "F2"
    ws.auto_filter.ref = f"A1:{ws.cell(row=1, column=len(HEADERS)).column_letter}{len(rows) + 1}"

    ws2 = wb.create_sheet("Model notları")
    h2 = [("Soru ID", 9), ("Veri seti", 8), ("Model", 10), ("Seçim", 7), ("Altın", 7), ("Hata adımı", 16),
          ("Öz doğru mu", 10), ("Model altını nasıl okudu", 50), ("Kodlayıcı notu", 70)]
    for j, (h, w) in enumerate(h2, 1):
        cell = ws2.cell(row=1, column=j, value=h)
        cell.font = Font(bold=True)
        cell.fill = head_fill
        ws2.column_dimensions[cell.column_letter].width = w
    n = 2
    for r in rows:
        for x in r["responses"]:
            vals = [r["question_id"], SHORT[r["dataset"]], MODEL_SHORT.get(x["model"], x["model"]),
                    x.get("predicted"), r["gold"], x.get("error_stage"), x.get("core_ok"),
                    x.get("gold_reading"), x.get("note")]
            for j, v in enumerate(vals, 1):
                ws2.cell(row=n, column=j, value=v).alignment = wrap
            n += 1
    ws2.freeze_panes = "A2"
    ws2.auto_filter.ref = f"A1:I{n - 1}"

    ws3 = wb.create_sheet("Açıklama")
    notes = [
        "Faz D etiket denetimi — PD-20261205-065740 (35 zor soru × 6 model, X01 düşünce zinciri).",
        "Amaç: LLM kodlayıcının 'etiket şüphesi' yargısını insan olarak doğrulamak. Kodlayıcı yargısı kanıt değildir.",
        "Sıralama: önce şüphe=evet (19), sonra belirsiz (8), en sonda sağlam (8, kontrol amaçlı).",
        "Renkler: yeşil şık = altın etiket, kırmızı şık = modellerin çoğunluk seçimi (altından farklıysa).",
        "",
        "Doldurulacak sütunlar (sarı):",
        "  KARAR: " + " / ".join(DECISIONS),
        "    Etiket doğru       — altın açıkça en iyi şık; modeller hatalı.",
        "    Etiket tartışmalı  — başka bir şık en az altın kadar savunulabilir.",
        "    Etiket yanlış      — başka bir şık açıkça daha iyi.",
        "    Emin değilim       — ikinci denetçiye (danışman) gönder.",
        "  Daha iyi / eşdeğer şık(lar): ör. 'E' veya 'A,D' (tartışmalı/yanlış ise).",
        "  Denetçi notu, Denetçi: kısa gerekçe ve ad.",
        "",
        "Öneri: kararı vermeden önce kodlayıcı gerekçesini okumayın (önce hikâye + şıklar, sonra karar,",
        "en son gerekçe) — kodlayıcı yargısına çapalanmayı azaltır.",
        "Doldurduktan sonra: python -m lab.label_review --read <dosya> (özet ve tartışmalı soru listesi).",
    ]
    for i, t in enumerate(notes, 1):
        ws3.cell(row=i, column=1, value=t)
    ws3.column_dimensions["A"].width = 120
    wb.save(path)
    return path


def read_back(path):
    from openpyxl import load_workbook
    ws = load_workbook(path, read_only=True)["Denetim"]
    it = ws.iter_rows(values_only=True)
    header = list(next(it))
    ci = {h: i for i, h in enumerate(header)}
    out = []
    for row in it:
        if row[ci["Soru ID"]] is None:
            continue
        out.append({"question_id": row[ci["Soru ID"]], "dataset": row[ci["Veri seti"]],
                    "coder": row[ci["Kodlayıcı: etiket şüphesi"]], "decision": row[ci["KARAR"]] or "",
                    "better": row[ci["Daha iyi / eşdeğer şık(lar)"]] or "", "note": row[ci["Denetçi notu"]] or ""})
    return out


def summarize(items) -> str:
    done = [x for x in items if x["decision"]]
    lines = [f"Doldurulan: {len(done)}/{len(items)}", ""]
    tab = Counter((x["coder"], x["decision"]) for x in done)
    for coder in ("evet", "belirsiz", "hayır (sağlam)"):
        parts = [f"{d}={tab[(coder, d)]}" for d in DECISIONS if tab[(coder, d)]]
        lines.append(f"Kodlayıcı '{coder}': " + (", ".join(parts) or "-"))
    disputed = [x for x in done if x["decision"] in ("Etiket tartışmalı", "Etiket yanlış")]
    lines += ["", f"Tartışmalı/yanlış ({len(disputed)}): " +
              " ".join(f"{x['dataset']} {x['question_id']}" for x in disputed)]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Faz D etiket denetimi tablosu")
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--read", help="doldurulmuş xlsx'i özetle")
    a = ap.parse_args(argv)
    if a.read:
        print(summarize(read_back(a.read)))
        return
    rows = build_rows()
    path = write_xlsx(rows, a.out)
    print(f"{len(rows)} soru → {path}")
    print(Counter(r["suspect"] for r in rows))


if __name__ == "__main__":
    main()
