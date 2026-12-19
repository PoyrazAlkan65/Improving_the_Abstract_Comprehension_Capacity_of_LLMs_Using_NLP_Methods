"""
Faz G raporları (Türkçe) — kayıtlı JSON sonuçlarından (g0_results.json, g6_quality.json, g6_design_cost.json).
Hesaplama yapmaz; DB'ye bağlanmaz.  python -m lab.phaseg.g0 --report
"""
import json
import os

from . import data as D
from .data import tr

FEATURE_TR = {"sentence_count": "cümle sayısı", "token_count": "token sayısı", "entity_count": "varlık (NER) sayısı",
              "verb_count": "fiil sayısı", "event_count": "olay (yüklem) sayısı",
              "temporal_marker_count": "zaman işareti", "negation_count": "olumsuzluk", "contrast_marker_count":
              "karşıtlık işareti", "causal_marker_count": "neden-sonuç işareti", "pronoun_density": "zamir yoğunluğu",
              "lexical_diversity_mattr": "sözcük çeşitliliği (MATTR)", "dependency_depth_mean": "bağımlılık derinliği",
              "goal_indicator_count": "amaç göstergesi", "outcome_indicator_count": "sonuç göstergesi"}


def _load(name):
    p = os.path.join(D.OUTDIR, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def _p(p):
    if p is None:
        return "—"
    return "< 0,001" if p < 0.001 else tr(p, 3)


def _ci(c):
    return f"[{tr(c[0])}, {tr(c[1])}]"


# ── G0.1 + G0.3 + doğrulama ──────────────────────────────────────────────────
def historical(r):
    A, F = r["agreement"], r["features"]
    L = ["# Faz G0 — Tarihsel veri analizi (model uyuşması, anlatı öznitelikleri)", "",
         "Kaynak: `python -m lab.phaseg.g0` (API çağrısı yok; `questions`, `model_responses`, `lab_results` yalnız okundu). "
         "Ham çıktılar: `docs/reports/phaseG/g0_results.json`, `g0_analysis.xlsx`.", "",
         "## 1. Bildirilen durumun doğrulanması", "",
         "| Bildirilen | Kayıtlardan | Durum |", "|---|---|---|",
         "| 12.600 ana cevap, 7 çalıştırma × 1.800 | 12.600 (7 run_tag × 1.800) | doğrulandı |",
         "| Doğruluk tablosu (BB 89,5 … ANB v2 70,2) | SQL ile aynı değerler | doğrulandı |",
         "| 18 deney, 2.665 lab sonucu | `lab_experiments` 18 kayıt (planlananlar dahil), `lab_results` 2.665 | doğrulandı |",
         "| 22 koşu/yöntem değerlendirmesi, başarılı 0 | `lab_yontem_kararlari.md` 22 satır, 0 'İŞE YARADI' | doğrulandı |",
         "| Harcama ≈ $10,77, bütçe $12,75, kalan ≈ $1,98 | SUM(cost_usd) = $10,768; kalan $1,982 | doğrulandı |",
         "| 19 şüpheli etiket | LLM kodlayıcı `label_suspect = yes` 19 / unclear 8 / no 8 | doğrulandı |",
         "| 35 zor sorunun 30'u çözülemedi | CDPE koşusundaki 3 modelin B00'ında 30/35 (Faz E 5 modelde 26/35) | doğrulandı (koşula bağlı) |",
         "| X01 +5,1 [0, +10,8]; yanlışların %78'i aynı | verdict tablosu ile aynı (bu analizdeki yeniden eşleştirme +5,2 [0, 11,1]) | doğrulandı |",
         "| **Aynı prompt tekrarında ≈ %20 cevap değişimi** | **Yalnız Faz 1 pilot modellerinde (40 soru × 2 model, 80 çift): %22,5. "
         "Ana verideki 6 güçlü modelde aynı original prompt'un iki çekilişi: %6,0 (1.800 çift)** | **FARKLILIK — bkz. gürültü raporu** |",
         "| B00 tekrarları arası ≈ 5 puan | yalnız bir tekrar çifti (Faz 1 pilot): −5,0 [−15, +5] | doğrulandı; tek çiftten genelleme yapılamaz |",
         "", "Sonuç: bildirilen sayılar kayıtlarla tutarlı. Tek önemli farklılık, %20'lik değişim oranının bütün modeller için "
             "geçerli olmamasıdır. Bu oran ucuz pilot modellere ve küçük, zorluğa ağırlık verilmiş örnekleme aittir; "
             "tez modellerinde aynı prompt'un tekrarında değişim %3–9 aralığındadır.", "",
         "## 2. G0.1 — Model uyuşması (birincil çalıştırma, original prompt, 6 model; tekrarlar ayrı model sayılmadı)", "",
         "| Veri seti | Soru | Şık | Ort. doğruluk | Geçersiz cevap | Oybirliği doğru | Hepsi yanlış | Hepsi AYNI yanlış | "
         "Çoğunluk doğru / yanlış / eşit | Ort. entropi (bit) | İkili uyuşma | Fleiss κ | En kalabalık yanlış şıkkın payı (gözlenen / şans) |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in A["summary"]:
        L.append(f"| {s['dataset']} | {s['n_questions']} | {s['n_options']} | %{tr(s['accuracy_mean'])} | {s['invalid_answers']} | "
                 f"{s['unanimous_success']} | {s['unanimous_failure']} | {s['unanimous_same_wrong']} | "
                 f"{s['majority_correct']} / {s['majority_wrong']} / {s['majority_tie']} | {tr(s['mean_entropy_bits'], 3)} | "
                 f"{tr(s['mean_pairwise_agreement'], 3)} | {tr(A['fleiss_kappa'].get(s['dataset']), 3)} | "
                 f"{tr(s['mean_wrong_convergence'], 3)} / {tr(s['chance_wrong_convergence'], 3)} |")
    L += ["", "Notlar:",
          "- Geçersiz cevaplar (`?`) ayrı sayıldı: ARN 20 ve ANB 11 geçersiz cevabın tamamı Grok-4.7'nin 'Neither' / şık dışı "
          "cevapları; BB'deki 2 tanesi Grok-3 (1 API hatası). Geçersiz cevap yanlış sayılmadı, uyuşma ölçülerinde dışarıda bırakıldı.",
          "- 'En kalabalık yanlış şıkkın payı': en az 2 modelin yanıldığı sorularda yanlış cevapların ne kadarının TEK bir "
          "çeldiricide toplandığı. Şans değeri, yanlışlar çeldiricilere rastgele dağılsaydı beklenen pay (simülasyon). "
          "BB, MOR ve ANB'de gözlenen yakınsama (0,87–0,90) şansın (0,54–0,60) çok üstünde: **modeller yanıldıklarında "
          "büyük ölçüde AYNI yanlış şıkkı seçiyor.** ARN'de tek çeldirici olduğundan bu ölçü anlamsızdır (1,0).",
          "- Yüksek ortak yanlış, ya ortak bir model yanlılığına ya da etiketin/şıkların kendisine işaret eder; iki açıklama bu veriyle "
          "ayrıştırılamaz (bkz. etiket denetimi desteği raporu).", "",
          "## 3. G0.3 — Anlatı öznitelikleri ve hata oranı", "",
          "Her anlatı için 14 öznitelik `lab/nlp/narrative_core.features()` ile yalnız metinden hesaplandı (spaCy en_core_web_sm). "
          "Hata oranı = soru başına 6 modelin original cevaplarındaki yanlış payı. Spearman korelasyonu; havuzlanmış sütun veri seti "
          f"içi sıra-merkezleme kullanır (veri seti farkı karışmasın). Toplam {r['features']['n_tests']} test → Holm düzeltmesi.", "",
          "| Öznitelik | Havuzlanmış ρ (veri seti içi) | p | p (Holm) |", "|---|---|---|---|"]
    for c in F["pooled"]:
        L.append(f"| {FEATURE_TR[c['feature']]} | {tr(c['rho_within_dataset'], 3)} | {_p(c['p'])} | {_p(c['p_holm'])} |")
    sig = [c for c in F["corr"] if c["p"] is not None and c["p"] < 0.05]
    L += ["", "Veri seti bazında nominal p < 0,05 olan ilişki: " + (", ".join(
        f"{c['dataset']} {FEATURE_TR[c['feature']]} ρ = {tr(c['rho'], 3)} (p = {_p(c['p'])}, Holm {_p(c['p_holm'])})" for c in sig)
        or "yok") + ".", "",
          "**Bulgu:** Hiçbir yüzey/yapı özniteliği, çoklu karşılaştırma düzeltmesinden sonra soru düzeyindeki hata oranıyla "
          "anlamlı ilişki göstermiyor. En güçlü havuzlanmış eğilim sözcük çeşitliliği (ρ = −0,125, nominal p = 0,013, Holm sonrası "
          "anlamsız). Yani hata, anlatının uzunluğu, olay sayısı, zaman/karşıtlık/olumsuzluk işareti gibi ölçülebilir yüzey "
          "özellikleriyle açıklanmıyor. Bu, genel amaçlı NLP zenginleştirmelerinin neden işe yaramadığıyla tutarlı. Hedefli "
          "yöntemlerin de **yalnız bu özniteliklere dayalı bir yönlendirmeden (D25) büyük kazanç beklememek gerektiğini** gösteriyor.", "",
          "Model bazında (havuzlanmış, keşif amaçlı, düzeltmesiz) p < 0,01 olan ilişkiler:"]
    for x in [x for x in F["per_model"] if x["p"] < 0.01]:
        L.append(f"- {x['model']}: {FEATURE_TR[x['feature']]} ρ = {tr(x['rho'], 3)} (p = {_p(x['p'])})")
    L += ["", "Neden-sonuç işareti (because/so/therefore …) GPT-5.2, Gemini ve R1'de hatayla küçük ama tutarlı pozitif ilişkide. "
              "Bu bir hipotez olarak not edildi: açık nedensel işaret, modelin metindeki AÇIK neden-sonucu ders yerine koymasına yol "
              "açıyor olabilir (literalizmin olay düzeyindeki bir biçimi). Keşifseldir; doğrulama gerekir.", "",
          "## 4. Mevcut 22 değerlendirmenin tamamlayıcı sınıflaması (mevcut verdict DEĞİŞTİRİLMEDİ)", "",
          "Aynı eşleştirme (soru × model, B00 repeat 0), soru-kümeli bootstrap %95 GA, kesin McNemar, 22 test üzerinde Holm. "
          "Eşleştirme verdict modülünden bağımsız yapıldığından bazı Δ değerleri birkaç onda bir puan farklıdır.", "",
          "| Deney | Yöntem | n | Δ (puan) [%95 GA] | Net düzeltme | McNemar p | Holm p | Tamamlayıcı kategori |",
          "|---|---|---|---|---|---|---|---|"]
    CAT = {"Statistically supported improvement": "İstatistiksel olarak desteklenen iyileşme",
           "Positive but inconclusive": "Pozitif ama sonuçsuz", "Inconclusive": "Sonuçsuz",
           "Negative but inconclusive": "Negatif ama sonuçsuz",
           "Statistically supported degradation": "İstatistiksel olarak desteklenen bozulma"}
    for v in r["verdict_ext"]:
        L.append(f"| {v['experiment_id']} | {v['method']} | {v['n']} | {tr(v['delta_pp'])} {_ci(v['ci'])} | {v['net_corrected']:+d} | "
                 f"{_p(v['mcnemar_p'])} | {_p(v['mcnemar_p_holm'])} | {CAT[v['category']]} |")
    L += ["", "Holm düzeltmesinden sonra hiçbir yöntemin etkisi (olumlu ya da olumsuz) anlamlı değil. Bootstrap GA'sına göre "
              "D08, D09, D10 ve D07-rb-ng Faz 1'de (pilot modeller, 40 soru) 'bozulma' sınıfında; ancak McNemar + Holm bu bozulmayı "
              "desteklemiyor (en küçük Holm p = 0,40). Mevcut verdict'teki 'sınırda' ifadesi bu ikiliği zaten yansıtıyor.", ""]
    return "\n".join(L)


# ── G0.2 ──────────────────────────────────────────────────────────────────────
def literalism(r):
    Lr = r["literalism"]
    q1 = Lr["q1"]
    L = ["# Faz G0.2 — Literalizm (yüzeysel benzerlik) analizi", "",
         "Literalizm burada **kanıtlanmış bir mekanizma olarak değil, ölçülebilir bir hipotez olarak** ele alındı: "
         "\"Modeller yanıldıklarında anlatıyla yüzeyde en çok örtüşen seçeneği tercih eder.\" Doğru cevap yalnız değerlendirmede "
         "kullanıldı; hesaplanan benzerlikler NLP yöntemlerine aktarılmadı.", "",
         "## Ölçüler (hikâye × her seçenek)", "",
         "token örtüşmesi (seçeneğin içerik tokenlarının hikâyede geçen payı) · lemma örtüşmesi · Jaccard (lemma) · TF-IDF kosinüs "
         "(IDF veri seti içinde, hikâye + seçenekler) · ortak adlandırılmış varlık sayısı · fiil / isim lemma örtüşmesi · bigram örtüşmesi. "
         "Birincil ölçü TF-IDF kosinüs; diğerleri sağlamlık için. Bütün görevler çoktan seçmeli. Q1'de ARN dışarıda kaldı, çünkü "
         "tek çeldirici olunca 'en benzer çeldirici' karşılaştırması tanımsız. ARN Q2'de yer alıyor.", "",
         "## Q1 — Yanlış cevaplarda en benzer çeldirici daha sık mı seçiliyor?", "",
         "Gözlenen: yanlış cevabın çeldiriciler arasında en yüksek benzerlikli seçenek olma oranı. Şans: eşitlikler dahil, "
         "çeldiriciler arasında rastgele seçimde beklenen oran. Fark için soru-kümeli bootstrap %95 GA.", "",
         "| Kapsam | Yanlış cevap | Soru | En benzer seçildi | Şans | Fark (puan) [%95 GA] | Ort. yüzdelik sıra [%95 GA] (0,5 = şans) |",
         "|---|---|---|---|---|---|---|"]
    for k in ("all", "BB", "MOR", "ANB"):
        s = q1.get(k)
        if s:
            L.append(f"| {'Tümü (BB+MOR+ANB)' if k == 'all' else k} | {s['n_wrong']} | {s['n_questions']} | %{tr(s['chose_most_similar_pct'])} | "
                     f"%{tr(s['chance_pct'])} | {tr(s['excess_pp'])} {_ci(s['excess_ci'])} | {tr(s['mean_rank_pct'], 3)} "
                     f"[{tr(s['rank_ci'][0], 3)}, {tr(s['rank_ci'][1], 3)}] |")
    L += ["", "Model bazında (TF-IDF):", "", "| Model | Yanlış | En benzer | Şans | Fark [%95 GA] |", "|---|---|---|---|---|"]
    for m, s in Lr["q1_models"].items():
        if s:
            L.append(f"| {m} | {s['n_wrong']} | %{tr(s['chose_most_similar_pct'])} | %{tr(s['chance_pct'])} | "
                     f"{tr(s['excess_pp'])} {_ci(s['excess_ci'])} |")
    L += ["", "Ölçü bazında (tümü):", "", "| Ölçü | En benzer | Şans | Fark [%95 GA] |", "|---|---|---|---|"]
    for m, s in Lr["q1_measures"].items():
        L.append(f"| {m} | %{tr(s['chose_most_similar_pct'])} | %{tr(s['chance_pct'])} | {tr(s['excess_pp'])} {_ci(s['excess_ci'])} |")
    L += ["", "**Sonuç (Q1):** Yanlış cevaplar yüzeyde en benzer çeldiriciye şanstan yalnız 3–7 puan daha sık gidiyor ve bu fark "
              "hiçbir ölçüde, hiçbir veri setinde ya da modelde %95 GA'da sıfırdan ayrışmıyor. Kelime düzeyindeki yüzeysel "
              "benzerlik, ortak yanlış şıkların (G0.1'de yakınsama 0,87–0,90) **başlıca açıklaması değil**. Bu, Faz D'deki D12 ön "
              "kontrolüyle ('literalizm kelime düzeyinde değil') tutarlı.", "",
          "## Q2 — Doğru cevabın göreli benzerliği düşükken hata artıyor mu?", "",
          "Göreli benzerlik (marj) = sim(doğru) − max sim(çeldirici). Soru düzeyi hata oranı ile Spearman; ayrıca doğru cevabın en "
          "benzer seçenek olduğu / olmadığı sorulardaki hata oranı.", "",
          "| Veri seti | Ölçü | ρ (marj, hata) | p | Hata: doğru en benzer (n) | Hata: doğru en benzer değil (n) |", "|---|---|---|---|---|---|"]
    for ds in ("BB", "ARN", "MOR", "ANB", "all"):
        for m in ("tfidf_cosine", "lemma_overlap"):
            s = Lr["q2"][ds][m]
            L.append(f"| {'Tümü' if ds == 'all' else ds} | {m} | {tr(s['spearman_margin_vs_error'], 3)} | {_p(s['p'])} | "
                     f"%{tr(s['error_gold_most_similar'])} ({s['n_gold_most_similar']}) | "
                     f"%{tr(s['error_gold_not_most_similar'])} ({s['n_gold_not_most_similar']}) |")
    L += ["", "**Sonuç (Q2):** Yön tutarlı ama etki küçük. Havuzlanmış veride doğru cevabın göreli benzerliği azaldıkça hata "
              "hafifçe artıyor (TF-IDF ρ = −0,12, p = 0,014; doğru en benzer olduğunda hata %17,1, değilken %22,5). Etki tek tek "
              "veri setlerinde anlamlı değil (yalnız ARN'de Jaccard p = 0,043, düzeltmesiz). MORABLES'ta hiç yok.", "",
          "## Q3 — NER / NER+W2V yüzeysel benzerlik eğilimini artırıyor mu?", "",
          "| Çalıştırma | Hedef | Prompt | Doğruluk | Doğruluk (doğru en benzer DEĞİL) | Yanlışta en benzer çeldirici | Şans |",
          "|---|---|---|---|---|---|---|"]
    for x in Lr["q3"]:
        L.append(f"| {x['run_tag']} | {x['target']} | {x['prompt_type']} | %{tr(x['accuracy'])} | "
                 f"%{tr(x['accuracy_gold_not_most_similar'])} | {('%' + tr(x['chose_most_similar_pct'])) if x['chose_most_similar_pct'] is not None else '—'} | "
                 f"{('%' + tr(x['chance_pct'])) if x['chance_pct'] is not None else '—'} |")
    L += ["", "**Sonuç (Q3):** Tek tutarlı örüntü AnaloBench **seçenek** zenginleştirmesinde (v1) var. NER+W2V burada doğruluğu "
              "%71,7'den %67,7'ye düşürürken yanlış cevapların en benzer çeldiriciye gitme oranını %41,5'ten %46,2'ye çıkarıyor. "
              "Seçeneklere eklenen GloVe komşu kelimeleri yüzey örtüşmesini yapay olarak artırıyor olabilir. Soru zenginleştirmesinde "
              "(v2) ve diğer veri setlerinde benzer bir kayma yok. Tek çalıştırma çifti olduğundan bu bir hipotezdir.", "",
          "## MORABLES çeldirici sınıfları (yalnız değerlendirme amaçlı meta)", "",
          f"`choice_classes` ile doğru şık hizalaması: {Lr['morables_gold_class_aligned']}/100 soruda 'ground_truth' doğru harfte.", "",
          "| Çeldirici sınıfı | Yanlış cevap sayısı (6 model) | Ort. TF-IDF benzerliği |", "|---|---|---|"]
    for k, v in sorted(Lr["morables_wrong_by_class"].items(), key=lambda x: -x[1]):
        L.append(f"| {k} | {v} | {tr(Lr['morables_mean_tfidf_by_class'].get(k), 4)} |")
    L.append(f"| ground_truth (doğru) | — | {tr(Lr['morables_mean_tfidf_by_class'].get('ground_truth'), 4)} |")
    L += ["", "MORABLES yanlışlarının %79'u 'partial_story' (64) ve 'based_on_adjectives' (53) çeldiricilerinde. Ancak "
              "partial_story derslerinin hikâyeyle TF-IDF benzerliği doğru dersten bile DÜŞÜK (0,018 / 0,025). Bu çeldiriciler "
              "kelime paylaşarak değil, **hikâyenin bir alt olayını / karakter sıfatını ders gibi sunarak** çekiyor. Literalizm "
              "varsa kelime düzeyinde değil, **olay / öz düzeyinde** (S1: kısmi olaydan ders çıkarma).", "",
          "## Genel değerlendirme", "",
          "1. Kelime düzeyindeki literalizm hipotezi bu veride **desteklenmedi** (Q1). Yalnız küçük, havuzlanmış bir eğilim var (Q2).",
          "2. Ortak yanlış şıklar güçlü (G0.1), ama yüzeysel örtüşmeyle açıklanmıyor. Olası açıklamalar: (a) olay düzeyinde "
          "kısmi okuma (MORABLES partial_story), (b) etiket belirsizliği (19 şüpheli etiket), (c) modeller arası ortak öğrenilmiş öncül. "
          "Bu üçü bu veriyle ayrıştırılamaz.",
          "3. Yöntem tasarımına sonuç: yüzey kelimeyi bastıran (D17) ya da örtüşmeyi işaretleyen (D12) yöntemlerin etkisi sınırlı "
          "beklenmeli. Olay yapısını görünür kılan (D18/D21/D22) ve yapısal soyutlama yapan yöntemler hipotez açısından daha "
          "tutarlı, ama bu da kanıt değil, beklentidir.", ""]
    return "\n".join(L)


# ── G0.4 ──────────────────────────────────────────────────────────────────────
def noise(r):
    N = r["noise"]
    L = ["# Faz G0.4 — Gürültü tabanı (aynı prompt'un tekrarları)", "",
         "## Kaynaklar", "",
         "| Kaynak | Çift | Soru | Değişim oranı [%95 GA] | Doğru→Yanlış | Yanlış→Doğru | Yanlış→Başka yanlış | Doğruluk A → B | "
         "Doğruluk farkı [%95 GA] | McNemar p | Prompt eşitliği |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in N["sources"]:
        L.append(f"| {s['source']} | {s['n_pairs']} | {s['n_questions']} | %{tr(s['flip_rate_pct'])} {_ci(s['flip_ci'])} | "
                 f"{s['correct_to_incorrect']} | {s['incorrect_to_correct']} | {s['incorrect_to_different_incorrect']} | "
                 f"%{tr(s['acc_a_pct'])} → %{tr(s['acc_b_pct'])} | {tr(s['acc_diff_pp'])} {_ci(s['acc_diff_ci'])} | "
                 f"{_p(s['mcnemar_p'])} | {s['prompt_identical_verified']} |")
    pm, ph = N["pooled_main"], N["pooled_main_hard"]
    L += ["", f"Ana veri havuzu (ARN+MOR+ANB, 6 model): {pm['n_pairs']} çift, değişim %{tr(pm['flip_rate_pct'])} {_ci(pm['flip_ci'])}, "
              f"doğruluk farkı {tr(pm['acc_diff_pp'])} {_ci(pm['acc_diff_ci'])} puan.",
          f"Yalnız zor sorular (original doğruluğu ≤ %20): {ph['n_pairs']} çift, değişim %{tr(ph['flip_rate_pct'])} {_ci(ph['flip_ci'])}; "
          f"değişimlerin {ph['incorrect_to_different_incorrect']}/{ph['correct_to_incorrect'] + ph['incorrect_to_correct'] + ph['incorrect_to_different_incorrect']}'i "
          f"yanlıştan başka bir yanlışa.", "",
          "ARN v1 çalıştırmasında `prompt_text` kaydı tutulmadığından ARN çiftlerinde prompt eşitliği **doğrulanamadı** (0/600). "
          "MORABLES ve AnaloBench'te 600/600 çiftte original prompt birebir aynı (md5). Çalıştırmalar aynı gün yapıldı. Her "
          "çalıştırmadaki o anki sağlayıcı yönlendirmesi kayıtlı değil, bu yüzden 'tekrar' burada aynı prompt'un aynı model adıyla "
          "iki çekilişi anlamına geliyor.", "",
          "## Model bazında (ana veri havuzu)", "", "| Model | Değişim | Doğru→Yanlış | Yanlış→Doğru | Yanlış→Başka yanlış | Doğruluk farkı |",
          "|---|---|---|---|---|---|"]
    for p in N["per_model"]:
        L.append(f"| {p['model']} | %{tr(p['flip_rate_pct'])} | {p['correct_to_incorrect']} | {p['incorrect_to_correct']} | "
                 f"{p['incorrect_to_different_incorrect']} | {tr(p['acc_diff_pp'])} |")
    L += ["", "Lab pilot modelleri (Faz 1): gpt-6-luna ve nemotron-free (40 soru):", "", "| Model | Değişim | D→Y | Y→D | Y→Y' | Doğruluk farkı |",
          "|---|---|---|---|---|---|"]
    for p in [x for x in N["per_source_model"] if x["source"] == "LAB-P1"]:
        L.append(f"| {p['model']} | %{tr(p['flip_rate_pct'])} | {p['correct_to_incorrect']} | {p['incorrect_to_correct']} | "
                 f"{p['incorrect_to_different_incorrect']} | {tr(p['acc_diff_pp'])} |")
    L += ["", "## %20 cevap değişimi neden %20 doğruluk değişimi değildir", "",
          "Bir cevabın değişmesi üç farklı olaydır: doğru→yanlış (−1), yanlış→doğru (+1) ve yanlış→başka yanlış (0). "
          "Doğruluk farkı yalnız ilk ikisinin **net** farkıdır: Δ = (Y→D − D→Y) / n. Faz 1 pilotunda 80 çiftte 18 değişim (%22,5) "
          "var: 9 D→Y, 5 Y→D, 4 Y→Y'. Net etki (5 − 9)/80 = −5,0 puan. Değişimlerin yalnız %22'si net farka yansıdı. Ana veride "
          "1.800 çiftte 108 değişim (%6,0) var: 47 D→Y, 43 Y→D, 18 Y→Y'. Net etki −0,2 puan. Değişimler iki yöne neredeyse eşit "
          "dağıldığı için toplamda birbirini götürüyor. Yine de aynı değişimler, tek bir koşuda **±(birkaç) puanlık** rastgele "
          "doğruluk oynamasının kaynağıdır. Küçük örneklemde (40–35 soru) bu oynama 5 puana kadar çıkabiliyor.", "",
          "## Belirsizlik ve uyarılar", "",
          "- Lab'daki B00 tekrarı tek bir çiftten ibaret (Faz 1, pilot modeller). **Evrensel bir gürültü eşiği üretilmedi.** "
          "Değişim oranı modele (Opus %2,7 … Grok-4.7 %8,7), soru zorluğuna (tüm sorular %6,0, zor sorular %13,5) ve örnekleme "
          "(pilot %22,5) güçlü biçimde bağlı.",
          "- Zor sorularda değişimin yarısına yakını yanlış→başka yanlış. Doğruluk tabanı ≈ %5–7 olduğu için bu sorularda bir "
          "yöntemin 'doğruluğu düşürme' alanı da çok dar. Etki asimetrik ölçülür.", "",
          "## Minimum saptanabilir etki (MDE)", "",
          "Aynı prompt'un iki çekilişi arasındaki farkın, 35 soru × 3 model (GPT-5.2, Llama-4-Scout, R1) örnekleminde soru-kümeli "
          "yeniden örneklemeyle dağılımı (H0: gerçek etki yok); MDE ≈ 2,80 × SE (α = 0,05 iki yönlü, %80 güç).", "",
          "| Havuz | Havuzdaki soru | Gözlem | SE (puan) | MDE80 (puan) | H0 altında %95 aralık | Uyuşmazlık |", "|---|---|---|---|---|---|---|"]
    for k, v in N["mde"].items():
        if v:
            L.append(f"| {'tüm sorular' if k == 'all' else 'zor sorular (≤ %20)'} | {v['pool_questions']} | {v['n_obs']} | {tr(v['se_pp'], 2)} | "
                     f"**{tr(v['mde80_pp'])}** | {_ci(v['null_95_range_pp'])} | %{tr(v['discordance_pct'])} |")
    L += ["", "35 soruluk pilotun anlamı: zor sorularda gerçek iyileşmenin %80 olasılıkla saptanabilmesi için etkinin **≈ +8 puan** "
              "olması gerekir. Bu, 105 cevaptan yaklaşık 9 net düzeltme demek. Daha küçük gerçek etkiler (+2–5 puan) bu tasarımda "
              "çoğunlukla 'pozitif ama sonuçsuz' görünür. Tasarım yalnız büyük etkileri yakalamaya ve hiç çalışmayan yöntemleri "
              "elemeye uygundur.", ""]
    return "\n".join(L)


# ── G0.5 ──────────────────────────────────────────────────────────────────────
def labels(r, blind=False):
    rows = r["labels"]["rows"]
    if blind:
        L = ["# Faz D zor sorular — KÖR insan değerlendirme görünümü", "",
             "Bu görünüm veri seti etiketini, model cevaplarını, benzerlik skorlarını ve LLM kodlayıcı görüşünü **göstermez**. "
             "Her soru için önce kendi cevabınızı seçin, sonra (isterseniz) destek raporuyla karşılaştırın. Bu dosya bilgi amaçlıdır. "
             "İnsan kararlarının kaydı `phaseD_etiket_denetimi_TR.md` dosyasında kalır; o dosya değiştirilmedi.", ""]
        for x in rows:
            L += [f"## {x['no']}. {x['label']} ({x['dataset']})", "", "```", x["narrative"].strip(), "```", ""]
            for k, v in x["options"].items():
                L.append(f"- **{k})** {v}")
            L += ["", "Sizin seçiminiz: ☐ " + "  ☐ ".join(x["options"].keys()) + "   ·   Güven: ☐ yüksek ☐ orta ☐ düşük   ·   "
                  "Birden çok şık savunulabilir mi? ☐ evet ☐ hayır", "", "---", ""]
        return "\n".join(L)
    L = ["# Faz G0.5 — Etiket denetimi destek raporu (35 zor soru)", "",
         "Amaç: insan denetimini kolaylaştırmak. **İnsan incelemesi tamamlanmadan hiçbir etiket hatalı kabul edilmez.** "
         "Mevcut insan karar dosyası (`phaseD_etiket_denetimi_TR.md`) okundu, değiştirilmedi: "
         f"**{r['labels']['n_human_decided']}/35 soruda insan kararı var** (☒ işaretli satır bulunamadı). "
         "Kör görünüm: `phaseG_label_audit_blind_TR.md`.", "",
         "Duyarlılık analizi: insan tarafından doğrulanmış etiket olmadığından **yapılmadı**. Kararlar girildiğinde orijinal "
         "etiketle ve doğrulanmış etiketle hesaplanan sonuçlar AYRI raporlanacak (`g0.human_decisions()` okuma işlevi hazır).", "",
         "## Özet", "",
         "| # | Soru | Set | Etiket | Ana veri original (birincil, model başına) | Lab B00 | Lab X01 (CoT) | Oybirliği yanlış | "
         "TF-IDF (şık: skor) | LLM kodlayıcı | İnsan kararı |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in rows:
        ans = Counter_str(x["main_original_by_model"])
        tf = ", ".join(f"{k}:{tr(v, 2)}" for k, v in (x["similarity_tfidf"] or {}).items())
        L.append(f"| {x['no']} | {x['label']} | {x['dataset']} | {x['dataset_label']} | {ans} | {dist(x['lab_B00'])} | {dist(x['lab_X01_cot'])} | "
                 f"{x['unanimous_wrong_answer'] or '—'} | {tf} | {x['llm_coder_label_suspect'] or '—'} | {x['human_decision']} |")
    n_uw = sum(1 for x in rows if x["unanimous_wrong_answer"])
    n_uw_top = sum(1 for x in rows if x["unanimous_wrong_answer"] and x["similarity_tfidf"] and
                   max(x["similarity_tfidf"], key=x["similarity_tfidf"].get) == x["unanimous_wrong_answer"])
    L += ["", f"- 35 sorunun {n_uw}'inde birincil çalıştırmadaki bütün modeller aynı yanlış şıkta birleşiyor; bunların "
              f"{n_uw_top}'inde o şık TF-IDF'e göre en benzer seçenek.",
          "- LLM kodlayıcının 'şüpheli' dediği 19 soru, bir LLM'in görüşüdür. İnsan kararı yerine geçmez; aynı model ailelerinin "
          "yanlılığını taşıyabilir.", "", "## Soru ayrıntıları", ""]
    for x in rows:
        L += [f"### {x['no']}. {x['label']} ({x['dataset']}) — veri seti etiketi: **{x['dataset_label']}**", "", "```",
              x["narrative"].strip(), "```", ""]
        for k, v in x["options"].items():
            sim = x["similarity_tfidf"] or {}
            lo = x["similarity_lemma_overlap"] or {}
            L.append(f"- **{k})** {v}  ·  TF-IDF {tr(sim.get(k), 3)} · lemma örtüşmesi {tr(lo.get(k), 3)}")
        L += ["", f"- Ana veri (original, birincil çalıştırma): {x['main_original_by_model']}",
              f"- Ana veri (original, bütün çalıştırmalar): {x['main_original_all_runs']} · Lab B00: {x['lab_B00']} · Lab X01: {x['lab_X01_cot']}",
              f"- LLM kodlayıcı: {x['llm_coder_label_suspect'] or '—'} — {x['llm_coder_reason'] or ''}",
              f"- Çeken çeldirici (kodlayıcı): {x['llm_coder_attracting_distractor'] or '—'}",
              f"- İnsan kararı: {x['human_decision']}", ""]
    return "\n".join(L)


def Counter_str(d):
    from collections import Counter
    c = Counter(d.values())
    return ", ".join(f"{k}×{v}" for k, v in sorted(c.items()))


def dist(d):
    return ", ".join(f"{k}×{v}" for k, v in sorted(d.items())) or "—"


# ── G6 önizleme + kalite ─────────────────────────────────────────────────────
def preview(q):
    RECO = {
        "D17": "Kapsam düşük (%31; zor 35'te 7). MORABLES'ta karakterler hayvan / unvan olduğu için neredeyse hiç uygulanmıyor. Tek başına pilot için önerilmez; D25 içinde kalabilir.",
        "D17-sup": "D17 ile aynı kapsam; anlatının tamamını tekrarladığı için ek token çok yüksek (ort. ≈ 194). Pilot için önerilmez.",
        "D18": "Kapsam %51 (zor 35'te 18). Gerçekleşme durumu çoğunlukla UNKNOWN (muhafazakâr). Olumsuzluk %87. Aday (S1).",
        "D19": "Kapsam %51 (zor 18/35). Tek kırılma noktası, olumsuzluk %98. D11 ile benzer bilgi veriyor ve D11 işe yaramadı. Düşük öncelik.",
        "D20": "Kapsam %16 (zor 6/35). Yalnız ters çevrilmede devreye giriyor ve çelişki 0. Zor kümede etkisi istatistiksel olarak ölçülemez; S4 için ayrı, zaman ağırlıklı örneklem gerekir.",
        "D21": "Kapsam %55 (zor 17/35). İki durumlu (başlangıç + sonuç) geçiş nadir; çoğu satır yalnız eylem + boyut. Aday (D26 bileşeni).",
        "D22": "Hassasiyet düzeltmelerinden sonra kapsam %51 (zor 16/35); önce %75'ti, hafif fiil / parçacıklı fiil / öznesiz ilişkiler elendi. Ek token en düşük (ort. 26), olumsuzluk 54/54. Mevcut yöntemlerden en farklı bilgi (ilişkisel soyutlama). **Güçlü aday.**",
        "D23": "Kapsam %1 (zor 1/35): açık beklenti cümlesi çok nadir. Pilot için anlamsız; D18 içinde 'NOT_ACHIEVED' olarak zaten var.",
        "D24": "Kapsam %100, ek token yüksek (ort. 80,5). Yoğun annotation, Faz 1'de (D09/D10) zarar vermişti. Kontrol koşulu olarak değerli, ana aday değil.",
        "D25": "Kapsam %70 (zor 26/35, 9'u B00'a dönüyor), soru başına tek yöntem, kural izi kayıtlı. Tezin özgün katkı adayı. **Güçlü aday.**",
        "D26": "Pilotta kapalı. Kapsam %90, ek token ort. 73. Bireysel pilotlardan sonra ablation (x18/x21/x22) ile değerlendirilmeli.",
    }
    L = ["# Faz G6 — NLP çıkarım kalitesi ve önizleme (ücretsiz)", "",
         "Kaynak: `python -m lab.phaseg.quality` (API yok, DB'ye yazma yok). Nicel ölçümler 400 sorunun tamamında yalnız metinden "
         "hesaplandı. **Nitel örnekler yalnız geliştirme havuzundan** (daha önce lab'da kullanılmış 74 soru) seçildi; G2/G3 "
         "adayları yöntem geliştirmede gözle incelenmedi. İnsan doğrulaması olmayan çıkarımlara 'doğru' etiketi verilmedi. "
         "Aşağıdaki tablo yalnız otomatik denetlenebilen özellikleri gösteriyor. **Kapsam tek başına kalite göstergesi değildir.**", "",
         "## Kalite tablosu", "",
         "| Yöntem | Kapsam (400) | Zor 35 | Fallback | Ort. öğe | Ort. ek token (maks) | Süre (ms) | Determinizm | Kaynakta bulunmayan alıntı | "
         "Olumsuzluk korunumu | Gözlenen hatalar / not | Öneri |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in q["quality"]:
        neg = f"{x['negation_preserved']}/{x['negated_events_rendered']}" if x["negated_events_rendered"] else "—"
        extra = []
        if x["method"].startswith("D17"):
            extra.append(f"atlanan güvenilmez ad {x['names_skipped_unreliable']}, tutarlılık hatası {x['entity_consistency_errors']}")
        if x["method"] == "D20":
            extra.append(f"ters çevrilme {x['temporal_inversions']}, çelişki {x['temporal_conflicts']}")
        top = ", ".join(f"{k} {v}" for k, v in list(x["fallback_reasons"].items())[:2])
        L.append(f"| {x['method']} | %{tr(x['coverage_pct'])} | {x['coverage_hard35']} | %{tr(x['fallback_pct'])} ({top}) | "
                 f"{tr(x['avg_items'], 2)} | {tr(x['avg_extra_tokens'])} ({x['max_extra_tokens']}) | {tr(x['avg_ms'], 2)} | "
                 f"%{tr(x['deterministic_pct'])} | {x['unsupported_quotes']}/{x['quotes']} | {neg} | {'; '.join(extra) or '—'} | "
                 f"{RECO.get(x['method'], '—')} |")
    ra, rh = q["routing_all"], q["routing_hard35"]
    L += ["", "Notlar:",
          "- 'Kaynakta bulunmayan alıntı': bloktaki tırnaklı metnin kelimeleri kaynakta aynı sırayla geçmiyor. 1–5 vaka, "
          "spaCy cümle bölme / tırnak içi konuşma sınırı kaynaklı. Uydurma bilgi değil, birleştirme kusuru.",
          "- 'Olumsuzluk korunumu': çıkarılan bir aralık olumsuzlanmış bir olay fiilini içeriyorsa, aynı aralıkta olumsuzluk "
          "işaretinin bulunma oranı. D22'de olumsuz olaydan üretilen ilişkinin 'NOT' ile yazılma oranı.",
          "- Geliştirme sırasında bulunup düzeltilen hatalar: spaCy Token kimlik karşılaştırması (sonsuz döngü); NER kapsam taşması "
          "('John apologized' → PERSON); 'She suspected that X' içeriğinin gerçek olay sayılması (→ 'reported' kipliği); "
          "'only to X' kalıbının amaç sayılması; 'didn't want to X' kalıbının amaç sayılması; xcomp zinciri üzerinden yanlış özne "
          "devralma; 'in/at/from + Ad' yer adlarının kişi gibi anonimleştirilmesi. Hepsi için birim test eklendi.", "",
          "## D25 yönlendirme dağılımı", "",
          "| Seçilen | 400 soru | zor 35 |", "|---|---|---|"]
    for k in sorted(set(ra[0]) | set(rh[0]), key=lambda k: -ra[0].get(k, 0)):
        L.append(f"| {k} | {ra[0].get(k, 0)} | {rh[0].get(k, 0)} |")
    L += ["", "Kural sırası (yapılandırılabilir, henüz DONDURULMADI): zaman ters çevrilmesi → D20; açık amaç + bilinen durum → D18; "
              "iki durumlu geçiş → D21; güvenilir kırılma → D19; ≥ 2 kişi adı → D17; ≥ 2 ilişki → D22; aksi B00. Karar girdisi "
              "yalnız `narrative_core.features(text)` ve aday yöntemin fallback durumu.", "",
          "Zor 35 soruda yönlendirme izi (karar girdileri):", "",
          "| Soru | Seçilen | Kural | ters çevrilme | durumlu amaç | iki durumlu geçiş | kişi | ilişki |", "|---|---|---|---|---|---|---|---|"]
    for d in q["d25_hard_detail"]:
        f = d["features"]
        L.append(f"| {d['label']} | {d['selected']} | {d['rule'] or '—'} | {f['temporal_inversions']} | {f['goals_with_status']} | "
                 f"{f['state_transitions_both']} | {f['person_count']} | {f['relation_count']} |")
    L += ["", "## Önizlemeler (yöntem başına ≤ 10, geliştirme havuzundan, benchmarklar sırayla)", ""]
    for mid, items in q["previews"].items():
        L += [f"### {mid}", ""]
        if not items:
            L += ["(geliştirme havuzunda fallback olmayan örnek yok)", ""]
        for it in items:
            txt = it["text"].strip().replace("\n", " ")
            L += [f"**{it['label']} ({it['dataset']})** — metin (ilk 400 karakter): _{txt[:400]}{'…' if len(txt) > 400 else ''}_", ""]
            if it.get("routing"):
                L.append(f"Yönlendirme: `{it['routing']}`")
                L.append("")
            if it.get("replacement_text"):
                rt = it["replacement_text"].strip().replace("\n", " ")
                L += ["Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):", "", f"> {rt[:400]}{'…' if len(rt) > 400 else ''}", ""]
            if it["block"]:
                L += ["```", it["block"], "```", ""]
            if it.get("debug"):
                best = max(it["debug"], key=lambda c: c["score"])
                L += [f"Debug (en yüksek skorlu aday): cümle {best['sent'] + 1}, skor {tr(best['score'], 2)}, bileşenler {best['components']}", ""]
    return "\n".join(L)


# ── maliyet ───────────────────────────────────────────────────────────────────
def cost(c):
    ADV = {"A": ("En ucuz; tarihsel B00 (105/105 önbellekte) ile karşılaştırma.",
                 "B00 6 Aralık'ta çekildi. Model sürümü / sağlayıcı yönlendirmesi değişmişse fark yöntemden değil zamandan gelebilir. Tek B00 çekilişine karşı karar (verdict'in iki-çekiliş sağlamlık denetimi yapılamaz)."),
           "B": ("İki yöntem aynı B00'a karşı. Yöntemler birbirleriyle de karşılaştırılabilir.",
                 "A'nın zaman kayması riski aynen geçerli. İki test olduğu için Holm düzeltmesi gerekir; MDE büyür. Üst tahmin bütçeyi neredeyse tüketiyor."),
           "C": ("Eşzamanlı yeni B00 (repeat 1) zaman kaymasını kontrol eder. Eski B00 ile birlikte ikinci B00 çekilişi elde edilir (verdict sağlamlık denetimi + gürültü ölçümü). Fallback soruları (D25'te 9/35) B00 ile birebir aynı prompt'u ikinci kez çeker ve doğal bir gürültü kontrolü sağlar.",
                 "Tek yöntem. Maliyet B ile aynı. Zor kümede MDE ≈ 8 puan; daha küçük etkiler sonuçsuz kalır."),
           "D": ("Kolay / orta / zor dengeli, daha önce geliştirmede kullanılmamış sorular. Genellenebilirlik ve 'kolay soruları bozuyor mu?' sorusunu yanıtlar.",
                 "BB'de zor stratum 1 soru, MOR'da 2 (doldurma yapılmadı, toplam 43). Üst tahmin kalan bütçeyi AŞIYOR. Model sayısı (R1 hariç) azaltılmadan ya da bütçe artırılmadan çalıştırılamaz."),
           }
    L = ["# Faz G6 — Maliyet tahmini ve dry-run senaryoları", "",
         "Kaynak: `python -m lab.phaseg.design`. API çağrısı yok, DB'ye yazma yok: manifest ve deney kaydı **oluşturulmadı**. Prompt'lar "
         "gerçek V2 şablonuyla kuruldu; istek anahtarları pipeline formülüyle hesaplanıp mevcut `lab_results` ile karşılaştırıldı.", "",
         f"- Harcanan (lab toplam): **${tr(c['spent_usd'], 4)}** · geliştirme bütçesi ${tr(c['total_budget_usd'], 2)} · "
         f"**kalan ${tr(c['remaining_usd'], 4)}** (bildirilen değerle aynı).",
         "- Modeller: GPT-5.2, Llama-4-Scout (deepinfra), DeepSeek-R1. Bu üçü D15/D16 ve CDPE koşularında kullanıldı ve zor 35 soruda "
         "B00 önbelleği var. 'Düşük maliyetli' nitelemesi göreli: çağrı maliyetinin ≈ %80'i R1'in akıl yürütme token'larından geliyor.",
         "- Fiyatlar (`lab_model_prices`, 2026-12-03 anlık görüntüsü; $/1M in/out): " + "; ".join(
             f"{m}: {p['input_per_m']}/{p['output_per_m']}" for m, p in c["prices"].items()),
         "- Gözlenen çağrı maliyeti (aynı modellerin yalnız-cevap koşuları, PE-175100/182430/221555): " + "; ".join(
             f"{m}: ort. ${tr(v['mean'], 5)}, p95 ${tr(v['p95'], 5)} (n = {v['n']})" for m, v in c["empirical_costs"].items()), "",
         "Tahmin türleri: **token** = yaklaşık token × liste fiyatı (output: config `est_output_tokens`); **gözlenen** = çağrı başına "
         "önceki ortalama maliyet; **muhafazakâr üst** = max(her çağrı p95 toplamı, 1,5 × max(token, gözlenen)).", "",
         "| Plan | Soru | Yöntem(ler) | Yeni çağrı (yöntem + B00) | B00 önbelleği | Input / output token | Token tahmini | Gözlenen tahmin | "
         "Muhafazakâr üst | Üst sonrası kalan | Fallback çağrısı |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for p in c["plans"]:
        cache = f"{p['b00_cache_reusable']}/{p['b00_cache_needed']} yeniden kullanılır" if p["b00_cache_needed"] else "yeni B00 (repeat 1)"
        L.append(f"| **{p['plan']}** | {p['n_questions']} | {', '.join(p['methods'])} | {p['calls']} ({p['method_calls']} + {p['b00_calls_new']}) | {cache} | "
                 f"{tr(p['input_tokens'])} / {tr(p['output_tokens'])} | ${tr(p['est_cost_tokens_usd'], 3)} | ${tr(p['est_cost_empirical_usd'], 3)} | "
                 f"${tr(p['upper_usd'], 3)} | ${tr(p['remaining_after_upper_usd'], 3)} | {p['fallback_calls']} |")
    L += ["", "Plan D örneklemi: benchmark başına 4 kolay + 4 orta + 4 zor, geliştirmede kullanılmış "
              f"{c['g2']['excluded_dev']} soru hariç. Zor stratumda yeterli soru yok (" + ", ".join(
                  f"{k}: {v.get('hard', 0)}" for k, v in c["g2"]["available_by_stratum"].items()) + "), bu yüzden toplam "
              f"{len(c['g2']['proposal'])} soru.", "",
          "## Bilimsel avantaj ve risk", "", "| Plan | Avantaj | Risk |", "|---|---|---|"]
    for k, (a, r) in ADV.items():
        L.append(f"| {k} | {a} | {r} |")
    L += ["", "## Önbellekteki B00 ile yeni B00 farkı", "",
          "Önbellekteki B00 (repeat 0) aynı prompt ve aynı generation ayarlarıyla 6 Aralık 2026'da çekildi. İstek anahtarı eşleştiği için "
          "Plan A/B'de yeniden kullanılır. Ancak (a) sağlayıcı arkasındaki model sürümü kayıtlı değil (`model_version` çoğu satırda boş), "
          "(b) Llama deepinfra'ya sabitli ama diğer modellerin yönlendirmesi değişebilir, (c) aynı prompt'un tekrarı tek başına %3–9 "
          "(zor sorularda %13,5) cevap değiştiriyor. Tarihsel B00 ile karşılaştırma, yöntem etkisini zaman / sürüm kaymasından "
          "ayıramaz. Eşzamanlı yeni B00 (Plan C/D) bunu kontrol eder. Eski B00 ile birlikte ikinci bir B00 çekilişi de verir.", "",
          "## Onaydan sonra çalıştırma (bu raporda ÇALIŞTIRILMADI)", "", "```",
          "# 1) dry-run planı (çağrı yok; lab_experiments'e 'planned' kaydı + G1 manifesti yazar)",
          "docker compose --profile eval run --rm lab python -m lab.cli plan --phase G1 --methods D25 --repeat-id 1 </dev/null",
          "# 2) yalnız açık kullanıcı onayıyla",
          "docker compose --profile eval run --rm lab python -m lab.cli run --experiment-id <PG1-...> --confirm-paid </dev/null",
          "# 3) karar paneli",
          "docker compose --profile eval run --rm lab python -m lab.verdict </dev/null", "```", "",
          "Not: Plan C'de `--repeat-id 1` hem B00'ı hem yöntemi repeat 1 ile çeker (yeni B00). Eski B00 (repeat 0), verdict'in iki-çekiliş "
          "sağlamlık denetiminde ikinci karşılaştırma olarak otomatik kullanılır.", ""]
    return "\n".join(L)


def write_all():
    r = _load(D.__dict__.get("RESULTS", "g0_results.json")) or _load("g0_results.json")
    q = _load("g6_quality.json")
    c = _load("g6_design_cost.json")
    out = []
    if r:
        out.append(D.write_md("phaseG_historical_analysis_TR.md", historical(r)))
        out.append(D.write_md("phaseG_literalism_analysis_TR.md", literalism(r)))
        out.append(D.write_md("phaseG_noise_analysis_TR.md", noise(r)))
        out.append(D.write_md("phaseG_label_audit_support_TR.md", labels(r)))
        out.append(D.write_md("phaseG_label_audit_blind_TR.md", labels(r, blind=True)))
        A = r["agreement"]
        sheets = {"G0.1 soru": A["rows"], "G0.1 özet": A["summary"], "G0.1 model çifti": A["pairwise_models"],
                  "G0.2 seçenek benzerlik": r["literalism"]["options"], "G0.2 Q3 prompt": r["literalism"]["q3"],
                  "G0.3 öznitelik": r["features"]["rows"], "G0.3 korelasyon": r["features"]["corr"],
                  "G0.3 havuz": r["features"]["pooled"], "G0.4 kaynak": r["noise"]["sources"],
                  "G0.4 model": r["noise"]["per_source_model"], "Verdict ek": r["verdict_ext"]}
        try:
            out.append(D.write_xlsx("g0_analysis.xlsx", sheets))
        except ImportError:
            pass
        for name, rows in (("g0_agreement.csv", A["rows"]), ("g0_option_similarity.csv", r["literalism"]["options"]),
                           ("g0_narrative_features.csv", r["features"]["rows"]), ("g0_noise_sources.csv", r["noise"]["sources"])):
            out.append(D.write_csv(name, rows))
    if q:
        out.append(D.write_md("phaseG_preview_TR.md", preview(q)))
    if c:
        out.append(D.write_md("phaseG_cost_estimation_TR.md", cost(c)))
    for p in out:
        print("→", p)
