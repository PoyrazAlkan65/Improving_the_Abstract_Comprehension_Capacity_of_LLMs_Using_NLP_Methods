"""Tez BULGULAR ve TARTIŞMA VE SONUÇ şekilleri.

Bütün sayılar depodaki kaynaklardan alınır; kaynak her şeklin üstündeki yorumda yazılıdır:
  R  = docs/reports/TEZ_GENEL_DURUM_RAPORU_2026-12-20.md
  G8 = docs/reports/phaseG/g8_results.json, G0 = docs/reports/phaseG/g0_results.json
  P1 = docs/reports/phase1_report_P1-*.md
  X  = Data_export/02_model_responses.xlsx (temel ölçüm; bu betik doğrudan hesaplar)
  PUM01/02 = Data_export/pum/<koşu>/summary.json, variant_metrics.csv

Çalıştırma: python docs/tez/scripts/sekiller.py   (matplotlib, openpyxl gerekir)
Çıktı: docs/tez/sekiller/sekil_*.png (300 dpi)
"""
import csv
import json
import os
from collections import defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib.colors import LinearSegmentedColormap

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "docs", "tez", "sekiller")
os.makedirs(OUT, exist_ok=True)

# Palet (dataviz referans paleti, açık yüzey)
S1, S2, S3 = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE_RAMP = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0f4a96"]
DIVERGE = LinearSegmentedColormap.from_list("div", ["#b3292a", "#ec4647", "#efefef", "#338ced", "#1757ac"])
SEQ = LinearSegmentedColormap.from_list("seq", BLUE_RAMP)

plt.rcParams.update({"axes.unicode_minus": True,
    "font.family": "Times New Roman", "font.size": 10, "axes.edgecolor": AXIS,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False,
    "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.facecolor": "white",
})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name))
    plt.close(fig)
    print("yazıldı", name)


def fmt(v):
    if not v:
        return "0.0"
    return f"+{v:.1f}" if v > 0 else f"\u2212{abs(v):.1f}"


def forest(ax, rows, xlabel="Δ doğruluk (yüzde puanı), %95 GA", groups=None, color=S1):
    """rows: (etiket, delta, lo, hi). groups: [(başlangıç, bitiş, ad)] → her grubun önüne başlık satırı."""
    items = []
    if groups:
        for gi, (a, b, name) in enumerate(groups):
            items.append(("H", name, gi))
            items += [("R", rows[i], gi) for i in range(a, b + 1)]
    else:
        items = [("R", r, 0) for r in rows]
    n = len(items)
    ys = list(range(n))[::-1]
    for y, (kind, r, gi) in zip(ys, items):
        if groups and gi % 2 == 1:
            ax.axhspan(y - 0.5, y + 0.5, color="#f5f5f5", zorder=0, lw=0)
        if kind == "H":
            continue
        lab, d, lo, hi = r
        if lo is not None:
            ax.plot([lo, hi], [y, y], color=color, lw=1.6, solid_capstyle="round", zorder=2)
        ax.plot(d, y, "o", ms=6, color=color, mec="white", mew=1.2, zorder=3)
        ax.text(1.01, y, fmt(d), transform=ax.get_yaxis_transform(), va="center", ha="left", fontsize=9, color=INK)
    ax.axvline(0, color=AXIS, lw=1, zorder=1)
    ax.set_yticks(ys)
    labels = ax.set_yticklabels([("" if k == "H" else r[0]) for k, r, _ in items])
    for y, (kind, r, gi) in zip(ys, items):
        if kind == "H":
            ax.text(-0.01, y, r, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=9.5,
                    fontweight="bold", color=INK)
    ax.set_xlabel(xlabel)
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(-0.7, n - 0.3)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: fmt(v) if v else "0"))


# ---------------------------------------------------------------- 4.1 temel doğruluk (X)
def base_accuracy():
    import openpyxl
    ws = openpyxl.load_workbook(os.path.join(ROOT, "Data_export", "02_model_responses.xlsx"), read_only=True).worksheets[0]
    rows = ws.iter_rows(values_only=True)
    h = next(rows)
    acc = defaultdict(lambda: [0, 0])
    delta = defaultdict(lambda: [0, 0])
    norm = {"anthropic/claude-opus-4-5": "Opus-4.5", "anthropic/claude-opus-4.5": "Opus-4.5",
            "deepseek/deepseek-r1": "DeepSeek-R1", "google/gemini-2.5-pro": "Gemini-2.5-Pro",
            "meta-llama/llama-4-scout": "Llama-4-Scout", "meta/llama-4-scout": "Llama-4-Scout",
            "openai/gpt-5.2": "GPT-5.2", "spacexai/grok-4.7": "Grok", "xai/grok-3": "Grok"}
    ds = {"bigbench_abstract_narrative": "BIG-bench", "arn": "ARN", "morables": "MORABLES", "analobench": "AnaloBench"}
    for r in rows:
        d = dict(zip(h, r))
        key = (norm[d["model"]], ds[d["dataset"]], d["prompt_type"])
        acc[key][0] += bool(d["is_correct"])
        acc[key][1] += 1
        delta[(d["run_tag"], d["prompt_type"])][0] += bool(d["is_correct"])
        delta[(d["run_tag"], d["prompt_type"])][1] += 1
    return acc, delta


def fig_base(acc):
    models = ["Opus-4.5", "Gemini-2.5-Pro", "GPT-5.2", "Grok", "DeepSeek-R1", "Llama-4-Scout"]
    sets = ["BIG-bench", "ARN", "MORABLES", "AnaloBench"]
    M = [[100 * acc[(m, s, "original")][0] / acc[(m, s, "original")][1] for s in sets] for m in models]
    fig, ax = plt.subplots(figsize=(6.0, 3.4))
    im = ax.imshow(M, cmap=SEQ, vmin=55, vmax=95, aspect="auto")
    ax.set_xticks(range(len(sets)), sets)
    ax.set_yticks(range(len(models)), models)
    for i, row in enumerate(M):
        for j, v in enumerate(row):
            ax.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=9, color="white" if v > 80 else INK)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label("Doğruluk (%)")
    cb.outline.set_visible(False)
    save(fig, "sekil_4_01_temel_dogruluk.png")
    return M


def fig_ner(delta):
    runs = [("v1_bigbench_2026-04", "BIG-bench\n(soru)"), ("arn_v1_2026-12-02", "ARN\n(soru)"),
            ("arn_v2_choices_2026-12-02", "ARN\n(şık)"), ("morables_v2_question_2026-12-02", "MORABLES\n(soru)"),
            ("morables_v1_choices_2026-12-02", "MORABLES\n(şık)"), ("analobench_v2_question_2026-12-02", "AnaloBench\n(soru)"),
            ("analobench_v1_choices_2026-12-02", "AnaloBench\n(şık)")]
    fig, ax = plt.subplots(figsize=(6.3, 3.0))
    xs = range(len(runs))
    for k, (pt, col, lab, off) in enumerate([("ner", S1, "NER", -0.12), ("nerw2v", S2, "NER+W2V", 0.12)]):
        vals = []
        for run, _ in runs:
            o = delta[(run, "original")]
            v = delta[(run, pt)]
            vals.append(100 * v[0] / v[1] - 100 * o[0] / o[1])
        ax.bar([x + off for x in xs], vals, width=0.22, color=col, label=lab, zorder=2)
    ax.axhline(0, color=AXIS, lw=1)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: fmt(v) if v else "0"))
    ax.set_xticks(list(xs), [r[1] for r in runs], fontsize=8.5)
    ax.set_ylabel("Δ doğruluk (puan)")
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="lower left", ncol=2)
    save(fig, "sekil_4_02_ner_w2v.png")


# ---------------------------------------------------------------- 4.3 gürültü tabanı (R §5.4, §5.1, §5.6, G8)
def fig_noise():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw={"width_ratios": [1, 1.15]})
    m = [("Opus-4.5", 2.7), ("GPT-5.2", 3.0), ("Llama-4-Scout", 6.3), ("Gemini-2.5-Pro", 7.0), ("DeepSeek-R1", 8.3), ("Grok-4.7", 8.7)]
    a.barh([x[0] for x in m][::-1], [x[1] for x in m][::-1], color=S1, height=0.55, zorder=2)
    for i, (_, v) in enumerate(m[::-1]):
        a.text(v + 0.2, i, f"{v:.1f}", va="center", fontsize=9)
    a.set_xlabel("Yanıt değişimi (%)")
    a.set_title("(a) Model bazında (tez modelleri)", fontsize=10, color=INK)
    s = [("Tez modelleri, tümü", 6.0), ("Doğrulama deneyi", 3.8), ("Zor sorular", 13.5),
         ("Dengeli soru deneyi", 16.3), ("Pilot modeller", 22.5)]
    b.barh([x[0] for x in s][::-1], [x[1] for x in s][::-1], color=S1, height=0.55, zorder=2)
    for i, (_, v) in enumerate(s[::-1]):
        b.text(v + 0.3, i, f"{v:.1f}", va="center", fontsize=9)
    b.set_xlabel("Yanıt değişimi (%)")
    b.set_title("(b) Koşula göre", fontsize=10, color=INK)
    for ax in (a, b):
        ax.xaxis.grid(True, color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
    fig.tight_layout(w_pad=2.5)
    save(fig, "sekil_4_03_gurultu_tabani.png")


# ---------------------------------------------------------------- 4.4 Faz 1 (R §5.1, P1)
FAZ1 = [("Üst kavram", -5.0, -12.5, 2.5), ("Anlam ayrımı", -5.0, -13.8, 3.8),
        ("Kural tabanlı rol", -7.5, -17.5, 2.5), ("Söylem ilişkisi", -8.8, -17.5, -1.2),
        ("Bağımlılık", -10.0, -21.2, 0.0), ("Yoğun birleşim", -12.5, -23.8, -1.2),
        ("Seçici birleşim", -13.8, -25.0, -3.8), ("Rehber cümle kontrolü", -6.2, -17.5, 5.0),
        ("Üst kavram (rehbersiz)", -5.0, -13.8, 3.8), ("Anlam ayrımı (rehbersiz)", -6.2, -15.0, 1.2), ("Kural tabanlı rol (rehbersiz)", -11.2, -18.8, -2.5),
        ("Dönüm noktası", -10.0, -20.0, 0.0), ("Dönüm noktası (rehbersiz)", -7.5, -16.2, 0.0)]


def fig_faz1():
    fig, ax = plt.subplots(figsize=(6.2, 4.3))
    forest(ax, FAZ1)
    save(fig, "sekil_4_04_faz1_orman.png")


def fig_faz1_heat():
    rows = [("Üst kavram", [-10, -15, 5, 0]), ("Anlam ayrımı", [-10, -15, 10, -5]), ("Kural tabanlı rol", [-10, -20, 15, -15]),
            ("Söylem ilişkisi", [-25, -10, 5, -5]), ("Bağımlılık", [-15, -5, 5, -25]), ("Yoğun birleşim", [-15, -20, 5, -20]),
            ("Seçici birleşim", [-10, -25, 5, -25]), ("Rehber cümle kontrolü", [-10, -5, 10, -20])]
    sets = ["BIG-bench", "ARN", "MORABLES", "AnaloBench"]
    M = [r[1] for r in rows]
    fig, ax = plt.subplots(figsize=(5.6, 3.6))
    im = ax.imshow(M, cmap=DIVERGE, vmin=-25, vmax=25, aspect="auto")
    ax.set_xticks(range(4), sets)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    for i, row in enumerate(M):
        for j, v in enumerate(row):
            ax.text(j, i, fmt(v), ha="center", va="center", fontsize=9, color="white" if abs(v) >= 20 else INK)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label("Δ doğruluk (puan)")
    cb.outline.set_visible(False)
    save(fig, "sekil_4_05_faz1_veri_seti.png")


# ---------------------------------------------------------------- 4.6 Faz D (R §5.2)
def fig_fazd():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.7), gridspec_kw={"width_ratios": [1, 1.2]})
    comp = [("Çoğunluğun\nyanlışıyla aynı", 163), ("Doğru", 26), ("Diğer", 21)]
    a.bar([c[0] for c in comp], [c[1] for c in comp], color=S1, width=0.55, zorder=2)
    for i, (_, v) in enumerate(comp):
        a.text(i, v + 3, str(v), ha="center", fontsize=9)
    a.set_ylabel("Yanıt sayısı (n = 210)")
    a.set_title("(a) Düşünce zinciri yanıtları", fontsize=10)
    codes = [("Etiket şüphesi", 116), ("Öz yanlış", 32), ("Doğru", 26), ("Seçeneği yanlış okuma", 13),
             ("Tercih hatası", 13), ("Yüzeysel eşleşme", 7)]
    b.barh([c[0] for c in codes][::-1], [c[1] for c in codes][::-1], color=S1, height=0.55, zorder=2)
    for i, (_, v) in enumerate(codes[::-1]):
        b.text(v + 2, i, str(v), va="center", fontsize=9)
    b.set_xlabel("Yanıt sayısı")
    b.set_title("(b) Hata türleri (BDM kodlaması)", fontsize=10)
    for ax in (a, b):
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
    a.yaxis.grid(True, color=GRID, lw=0.6)
    b.xaxis.grid(True, color=GRID, lw=0.6)
    b.spines["left"].set_visible(False)
    fig.tight_layout(w_pad=2)
    save(fig, "sekil_4_06_faz_d_cot.png")


# ---------------------------------------------------------------- 4.7 bağlaç (R §5.3)
BAGLAC = [("Söylem ilişkisi (5 model)", -0.6, -4.0, 3.4), ("Bağlaç NER (5 model)", -2.3, -5.7, 1.1),
          ("Bağlaç NER+W2V (5 model)", -1.1, -4.6, 2.3), ("Bağlaç eş anlamlısı", 1.9, 0.0, 4.8),
          ("Eş anlamlı seçenek önceliği", -1.0, -6.7, 5.7), ("Bağlaç çözümleme: temel", -1.9, -6.7, 2.9),
          ("Bağlaç çözümleme: açıklamalı", -1.0, -4.8, 2.9), ("Bağlaç çözümleme: genişletilmiş", -1.0, -4.8, 2.9)]


def fig_baglac():
    fig, ax = plt.subplots(figsize=(6.2, 3.0))
    forest(ax, BAGLAC)
    save(fig, "sekil_4_07_baglac_orman.png")


# ---------------------------------------------------------------- 4.8 G0 yanlış birleşmesi (G0)
def fig_g0():
    g0 = json.load(open(os.path.join(ROOT, "docs/reports/phaseG/g0_results.json"), encoding="utf-8"))["agreement"]["summary"]
    name = {"BB": "BIG-bench", "MOR": "MORABLES", "ANB": "AnaloBench"}
    rows = [s for s in g0 if s["dataset"] in name]
    fig, ax = plt.subplots(figsize=(5.4, 2.6))
    y = range(len(rows))
    for i, s in enumerate(rows):
        ax.plot([s["chance_wrong_convergence"], s["mean_wrong_convergence"]], [i, i], color=AXIS, lw=1.5, zorder=1)
        ax.plot(s["chance_wrong_convergence"], i, "o", ms=7, color=INK2, mec="white", zorder=2)
        ax.plot(s["mean_wrong_convergence"], i, "o", ms=7, color=S1, mec="white", zorder=3)
        ax.text(s["mean_wrong_convergence"] + 0.012, i, f"{s['mean_wrong_convergence']:.2f}", va="center", fontsize=9)
        ax.text(s["chance_wrong_convergence"] - 0.012, i, f"{s['chance_wrong_convergence']:.2f}", va="center", ha="right", fontsize=9, color=INK2)
    ax.set_yticks(list(y), [name[s["dataset"]] for s in rows])
    ax.set_xlim(0.4, 1.0)
    ax.set_xlabel("Yanlış yanıtların en sık seçilen çeldiricide toplanma oranı")
    ax.plot([], [], "o", color=S1, label="Gözlenen")
    ax.plot([], [], "o", color=INK2, label="Şans beklentisi")
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=9)
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    save(fig, "sekil_4_08_g0_yanlis_birlesmesi.png")


# ---------------------------------------------------------------- 4.9 G1 + G2 (G8)
def g8():
    return json.load(open(os.path.join(ROOT, "docs/reports/phaseG/g8_results.json"), encoding="utf-8"))


# Koddaki kimlik -> tezdeki ad (tam karşılık listesi: docs/ADLANDIRMA.md)
HEDEFLI = {"D25": "Uyarlanabilir yönlendirme", "D18": "Amaç–sonuç", "D19": "Kırılma noktası",
           "D21": "Durum geçişi", "D22": "İlişkisel soyutlama", "D24": "Hedefsiz kontrol"}


def fig_g12(d):
    lab = HEDEFLI
    rows = []
    for g, ms in (("G1", ["D25", "D18", "D19", "D21", "D22", "D24"]), ("G2", ["D25", "D18", "D22"])):
        for m in ms:
            a = d[g]["methods"][m]["all"]
            rows.append((lab[m], a["delta_pp"], a["ci"][0], a["ci"][1]))
    fig, ax = plt.subplots(figsize=(6.2, 4.0))
    forest(ax, rows, groups=[(0, 5, "Zor soru deneyi: 35 soru × 3 model"), (6, 8, "Dengeli soru deneyi: 43 soru × 3 model")])
    save(fig, "sekil_4_09_g1_g2_orman.png")


def fig_g2_strata():
    st = ["Kolay", "Orta", "Zor"]
    data = {"D25": [2.1, -6.2, 3.0], "D18": [-2.1, -4.2, 9.1], "D22": [2.1, 4.2, 0.0]}
    fig, ax = plt.subplots(figsize=(5.6, 2.8))
    for k, (m, col) in enumerate([("D25", S1), ("D18", S2), ("D22", S3)]):
        ax.bar([x + (k - 1) * 0.24 for x in range(3)], data[m], width=0.22, color=col, label=HEDEFLI[m], zorder=2)
    ax.axhline(0, color=AXIS, lw=1)
    ax.set_xticks(range(3), [f"{s}\n(temel istem %{b})" for s, b in zip(st, ["93.8", "52.1", "18.2"])])
    ax.set_ylabel("Δ doğruluk (puan)")
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, ncol=1, loc="upper left", fontsize=8.5)
    save(fig, "sekil_5_01_zorluk_bandi.png")


# ---------------------------------------------------------------- 4.10 G3 (G8, R §5.7, PUM01)
def fig_g3(d):
    g = d["G3"]["methods"]["D22"]
    rows = [("Tümü (1. hipotez)", g["all"]), ("MORABLES (2. hipotez)", g["by_dataset"]["MOR"]), ("ARN", g["by_dataset"]["ARN"]),
            ("AnaloBench", g["by_dataset"]["ANB"]), ("İlişki eklenen sorular", g["applied"]),
            ("İstem değişmeyen sorular", g["fallback"]), ("GPT-5.2", g["by_model"]["GPT-5.2"]),
            ("Llama-4-Scout", g["by_model"]["Llama-4-Scout"]), ("DeepSeek-R1", g["by_model"]["R1"])]
    rr = [(f"{a} (n = {v['n']})", v["delta_pp"], v["ci"][0], v["ci"][1]) for a, v in rows]
    rr += [("Tek etkili soru hariç", 0.0, -2.0, 1.8), ("Örtüşen 17 soru hariç", -0.2, -2.2, 1.7), ("Örtüşen 66 soru hariç", -1.6, -4.7, 1.2)]
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.9, 4.6), gridspec_kw={"width_ratios": [1.9, 1]})
    forest(a, rr, groups=[(0, 3, "Genel ve veri seti"), (4, 5, "Kapsam"), (6, 8, "Model"), (9, 11, "Duyarlılık")])
    tr = [("İkisinde de doğru", 337), ("İkisinde de yanlış", 101), ("Düzelen", 10), ("Bozulan", 8)]
    b.barh([t[0] for t in tr][::-1], [t[1] for t in tr][::-1], color=S1, height=0.55, zorder=2)
    for i, (_, v) in enumerate(tr[::-1]):
        b.text(v + 6, i, str(v), va="center", fontsize=9)
    b.set_xlabel("Çift sayısı (n = 456)")
    b.set_title("(b) Yanıt geçişleri", fontsize=10)
    a.set_title("(a) Δ ve %95 GA", fontsize=10)
    b.xaxis.grid(True, color=GRID, lw=0.6)
    b.set_axisbelow(True)
    b.tick_params(axis="y", length=0)
    b.spines["left"].set_visible(False)
    b.set_xlim(0, 400)
    fig.tight_layout(w_pad=1.5)
    save(fig, "sekil_4_10_g3_dogrulama.png")


# ---------------------------------------------------------------- 4.11 PUM 01 (R PUM01 raporu, LATEST)
def fig_pum01():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.6), gridspec_kw={"width_ratios": [1, 1.1]})
    aud = [("Doğru", 75), ("Yanlış", 65), ("Belirsiz", 14)]
    a.bar([x[0] for x in aud], [x[1] for x in aud], color=S1, width=0.55, zorder=2)
    for i, (_, v) in enumerate(aud):
        a.text(i, v + 1.5, str(v), ha="center", fontsize=9)
    a.set_ylabel("İlişki sayısı (n = 154)")
    a.set_title("(a) İsteme eklenen ilişkiler", fontsize=10)
    a.yaxis.grid(True, color=GRID, lw=0.6)
    grp = [("Bütün ilişkileri yanlış\n(18 soru, 54 çift)", 5.6, 4, 1), ("Bütün ilişkileri doğru\n(32 soru, 96 çift)", 0.0, 2, 2)]
    b.barh([g[0] for g in grp][::-1], [g[1] for g in grp][::-1], color=S1, height=0.5, zorder=2)
    for i, g in enumerate(grp[::-1]):
        b.text(max(g[1], 0) + 0.2, i, f"{fmt(g[1])}  (düzelen {g[2]} / bozulan {g[3]})", va="center", fontsize=9)
    b.axvline(0, color=AXIS, lw=1)
    b.set_xlim(-1, 12)
    b.set_xlabel("Δ doğruluk (puan)")
    b.set_title("(b) İlişki doğruluğuna göre fark", fontsize=10)
    b.tick_params(axis="y", length=0)
    b.spines["left"].set_visible(False)
    for ax in (a, b):
        ax.set_axisbelow(True)
    fig.tight_layout(w_pad=2)
    save(fig, "sekil_4_11_pum01_iliski_denetimi.png")


# ---------------------------------------------------------------- 4.12 PUM 02 (variant_metrics.csv)
def fig_pum02():
    p = os.path.join(ROOT, "Data_export/pum/20261220T014956Z-71d5e1a/variant_metrics.csv")
    vm = {r["variant"]: r for r in csv.DictReader(open(p, encoding="utf-8"))}
    SUZGEC = {"D22": "Süzgeçsiz", "D27": "İlk sürüm", "D27v11-sal": "Aday: önem süzgeci",
              "D27v11-sr": "Aday: anlam ve rol süzgeci", "D27v11": "Birleşik aday"}
    order = ["D22", "D27", "D27v11-sal", "D27v11-sr", "D27v11"]

    def ci(s):
        s = (s or "").strip("[] ")
        if not s or s == "None":
            return None
        a, b = s.split(",")
        return float(a), float(b)

    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.8), sharey=True)
    for ax, key, cik, tgt, title in ((axes[0], "cc_retention_unchanged", "cc_retention_unchanged_ci95", 0.80, "(a) Doğru-merkezi ilişkiyi koruma"),
                                     (axes[1], "wrong_rejection", "wrong_rejection_ci95", 0.70, "(b) Yanlış ilişkiyi eleme")):
        for i, v in enumerate(order[::-1]):
            r = vm[v]
            x = float(r[key])
            c = ci(r.get(cik))
            if c:
                ax.plot(c, [i, i], color=S1, lw=1.6, zorder=2)
            ax.plot(x, i, "o", ms=6, color=S1, mec="white", mew=1.2, zorder=3)
            ax.text(x, i + 0.28, f"{x:.2f}", ha="center", fontsize=8.5)
        ax.axvline(tgt, color=INK2, lw=0.8)
        ax.text(tgt + 0.02, len(order) - 0.45, f"hedef {tgt:.2f}", ha="left", fontsize=8.5, color=INK2)
        ax.set_xlim(-0.05, 1.05)
        ax.set_title(title, fontsize=10)
        ax.xaxis.grid(True, color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
    axes[0].set_yticks(range(len(order)), [SUZGEC[v] for v in order[::-1]])
    axes[0].set_ylim(-0.6, len(order) - 0.2)
    fig.supxlabel("Oran (geliştirme verisi, BDM ön etiketleri)", fontsize=9.5, color=INK2)
    fig.tight_layout(w_pad=2)
    save(fig, "sekil_4_12_pum02_d27.png")


# ---------------------------------------------------------------- 4.13 toplu (32 değerlendirme)
def fig_all(d):
    g = []
    g += [(r[0], *r[1:]) for r in FAZ1]
    g += [("Yapılandırılmış düşünce zinciri", 5.2, 0.0, 11.1)]
    g += [(r[0].replace(" (5 model)", ""), *r[1:]) for r in BAGLAC]
    for gg, ms in (("G1", ["D25", "D18", "D19", "D21", "D22", "D24"]), ("G2", ["D25", "D18", "D22"])):
        for m in ms:
            a = d[gg]["methods"][m]["all"]
            g.append((HEDEFLI[m], a["delta_pp"], a["ci"][0], a["ci"][1]))
    a = d["G3"]["methods"]["D22"]["all"]
    g.append(("İlişkisel soyutlama (ön kayıtlı)", a["delta_pp"], a["ci"][0], a["ci"][1]))
    fig, ax = plt.subplots(figsize=(6.4, 9.2))
    forest(ax, g, groups=[(0, 12, "Eleme deneyi (pilot modeller)"), (13, 13, "Teşhis deneyi (35 zor soru, 6 model)"), (14, 21, "Bağlaç deneyleri (35 zor soru)"), (22, 27, "Zor soru deneyi (35 soru)"), (28, 30, "Dengeli soru deneyi (43 soru)"), (31, 31, "Doğrulama deneyi (152 soru)")])
    ax.tick_params(axis="y", labelsize=8.5)
    save(fig, "sekil_4_13_toplu_orman.png")
    return len(g)


def fig_flow():
    """Şekil 3.1: bir (soru, model, koşul) gözleminin işlem akışı."""
    from matplotlib.patches import FancyBboxPatch
    steps = [("Soru kaydı", "hikâye + seçenekler\n(doğru yanıt ayrı tutulur)"),
             ("DDİ yöntemi", "enrich(metin) → ek blok\n(kural tabanlı, yerel)"),
             ("İstem", "temel istem + blok\n(şablon v2.0)"),
             ("Hedef model", "tek çağrı\n(ağ geçidi üzerinden)"),
             ("Ayrıştırma", "\"Answer: <harf>\"\n→ doğru / yanlış"),
             ("Kayıt ve analiz", "PostgreSQL lab_*\nΔ, GA, McNemar, Holm")]
    fig, ax = plt.subplots(figsize=(6.6, 3.3))
    ax.set_xlim(0, 3); ax.set_ylim(0, 2); ax.axis("off")
    pos = [(0, 1), (1, 1), (2, 1), (2, 0), (1, 0), (0, 0)]
    for i, ((t, sub), (cx, cy)) in enumerate(zip(steps, pos)):
        x, y = cx + 0.08, cy + 0.14
        ax.add_patch(FancyBboxPatch((x, y), 0.84, 0.72, boxstyle="round,pad=0.0,rounding_size=0.06",
                                    fc="#eef5fd" if i != 1 else "#cce3fd", ec=S1, lw=1.2))
        ax.text(x + 0.42, y + 0.52, f"{i + 1}. {t}", ha="center", va="center", fontsize=10, fontweight="bold", color=INK)
        ax.text(x + 0.42, y + 0.24, sub, ha="center", va="center", fontsize=8.2, color=INK2, linespacing=1.2)
    arrows = [((0.92, 1.5), (1.08, 1.5)), ((1.92, 1.5), (2.08, 1.5)), ((2.5, 1.14), (2.5, 0.86)),
              ((2.08, 0.5), (1.92, 0.5)), ((1.08, 0.5), (0.92, 0.5))]
    for a, b in arrows:
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.2))
    save(fig, "sekil_3_01_deney_akisi.png")


if __name__ == "__main__":
    fig_flow()
    acc, delta = base_accuracy()
    fig_base(acc)
    fig_ner(delta)
    fig_noise()
    fig_faz1()
    fig_faz1_heat()
    fig_fazd()
    fig_baglac()
    fig_g0()
    d = g8()
    fig_g12(d)
    fig_g3(d)
    fig_pum01()
    fig_pum02()
    n = fig_all(d)
    fig_g2_strata()
    print("toplu orman değerlendirme sayısı:", n)
