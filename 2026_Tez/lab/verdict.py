"""
Yöntem deneyi kararları — her (koşu, yöntem) AYRI bir deney olarak değerlendirilir.

  python -m lab.verdict                      # tamamlanmış bütün koşular
  python -m lab.verdict --experiment-id ID   # yalnız bir koşu

Çıktı: lab_reports('method_verdict', koşu başına bir kayıt; panel /lab/methods bunu gösterir) ve
docs/reports/lab_yontem_kararlari.md. API çağrısı YOK; questions/model_responses yalnız OKUNUR.

Karar kuralı (otomatik, %95 soru-kümeli bootstrap güven aralığı, B00'a göre eşleştirilmiş):
  İŞE YARADI   : alt sınır > 0
  ZARAR VERDİ  : üst sınır < 0
  İŞE YARAMADI : aralık sıfırı kapsıyor (eğilim pozitif / negatif / yok olarak belirtilir)
  Sağlamlık: aynı sorularda B00 tekrarı (repeat_id=1) varsa yöntem İKİ B00 çekilişine karşı da sınanır; karar iki
  çekilişte aynı değilse "İŞE YARAMADI (sınırda)" yazılır — tek bir şanslı/şanssız B00 çekilişi kararı belirlemez.
Gerekçeler iki katmanlıdır:
  1) veri tanıları (otomatik): cevap değişim oranı, düzeltme/bozma dengesi, gürültü tabanı (aynı prompt
     tekrarındaki değişim), benchmark/model tutarlılığı, taban doğruluğu, örneklem büyüklüğü, parse hatası,
     dashboard karşılaştırması;
  2) araştırmacı yorumu (NOTES): deney günlüğündeki (docs/EXPERIMENT_LOG.md) bulgulara dayanır; "olası neden"
     ifadeleri yorumdur, ölçüm değildir.
Dashboard karşılaştırması: aynı sorular × eşleşen modeller için model_responses (question hedefli çalıştırmalar)
original / ner / nerw2v doğruluğu. Lab modeli dashboard'da yoksa (ör. gpt-6-luna) aynı soruların dashboard'daki
bütün modelleri kullanılır ve bu açıkça belirtilir. Dashboard prompt şablonu eskidir (evaluate_*.py); lab V2'dir.
"""
import argparse
import os
from collections import defaultdict

from .common import DATASET_ORDER
from .metrics import evaluate

SHORT = {"bigbench_abstract_narrative": "BB", "arn": "ARN", "morables": "MOR", "analobench": "ANB"}
PROMPT_TYPES = ["original", "ner", "nerw2v"]
LOWER = {"İŞE YARADI": "işe yaradı", "ZARAR VERDİ": "zarar verdi", "İŞE YARAMADI": "işe yaramadı",
         "ÖLÇÜLEMEDİ": "ölçülemedi"}     # str.lower() Türkçe İ'yi bozar (i̇)
VERDICT_COLORS = {"İŞE YARADI": "success", "ZARAR VERDİ": "danger", "İŞE YARAMADI": "secondary",
                  "ÖLÇÜLEMEDİ": "light", "ÇALIŞTIRILMADI": "light"}

# Araştırmacı yorumu: (koşu, yöntem) ya da yöntem anahtarı. Kaynak: docs/EXPERIMENT_LOG.md.
NOTES = {
    "C01": {"bulgu": "Faz 1'de yalnız rehber cümle (annotation yok) B00'ın 6,2 puan altında kaldı.",
            "neden": "Olası neden: rehber cümle modele yeni bilgi vermiyor; B00 tekrarı aynı prompt'ta cevapların "
                     "%20'sinin değiştiğini gösterdi, bu fark o oynamanın içinde. Rehber cümlenin zararı kanıtlanmadı, "
                     "yararı da yok; sonraki fazlarda -ng (rehbersiz) varyantlar kullanıldı."},
    "D04": {"bulgu": "WordNet üst kavramı −5 puan (Faz 1); rehbersiz hali D04-ng de −5.",
            "neden": "Olası neden: üst kavram etiketleri kelimenin sözlük kategorisini veriyor; sorular ise ders/benzetme "
                     "düzeyinde soyut ilişki istiyor. Bilgi görevin hatasıyla aynı düzeyde değil. Fark gürültü tabanı içinde."},
    "D05": {"bulgu": "WSD + WordNet −5 puan (Faz 1), rehbersiz hali −6,2.",
            "neden": "Olası neden: D04 ile aynı (sözcük düzeyi bilgi); Lesk anlam seçimi de hatalı anlam ekleyebiliyor. "
                     "Fark gürültü tabanı içinde."},
    "D06": {"bulgu": "Bağımlılık ilişkileri Faz 1'de B00'ı geçmedi.",
            "neden": "Olası neden: sözdizimsel yapı modelin zaten çözebildiği bilgi; soyut ders seçimindeki hatayı hedeflemiyor."},
    "D07-rb": {"bulgu": "Kural tabanlı rol çıkarımı −7,5 puan (Faz 1); rehbersiz hali D07-rb-ng −11,2 (gürültünün ~2 katı).",
               "neden": "Olası neden: kural tabanlı roller (gerçek SRL değil) hatalı/eksik etiket üretebiliyor ve prompt'u "
                        "uzatıyor; rehber cümleyi çıkarmak kaybı gidermedi, yani kayıp annotation'ın kendisinden geliyor."},
    "D08": {"bulgu": "Söylem ilişkisi etiketleme Faz 1'de B00'ı geçmedi; Faz E'de (D08-ng) zor 35 soruda −0,6 puan.",
            "neden": "Olası neden: bağlaç ilişkileri metinde zaten açık; modeller ilişkiyi görüyor ama hata soyut dersin "
                     "seçiminde (Faz D: öz çıkarımı, son kıvrım, kanonik dersi reddetme)."},
    "D09": {"bulgu": "SRPE (D07-rb + D08) −12,5 puan (Faz 1), gürültünün ~2 katı.",
            "neden": "Olası neden: iki annotation türünün birleşimi prompt'u uzatıyor, dikkati olay ayrıntısına çekiyor."},
    "D10": {"bulgu": "Yoğun annotation kontrolü −13,8 puan (Faz 1), en kötü koşul.",
            "neden": "Filtresiz yoğun annotation en çok zarar veren koşul: annotation miktarı arttıkça kayıp artıyor. "
                     "Bu, 'daha fazla dilbilgisel bilgi = daha iyi' varsayımına karşı bir bulgu."},
    "D04-ng": {"bulgu": "Rehbersiz WordNet −5,0 (rehberli ile aynı).",
               "neden": "Hipotez (kayıp rehber cümleden geliyor) desteklenmedi; kayıp annotation'dan bağımsız da değil."},
    "D05-ng": {"bulgu": "Rehbersiz WSD+WordNet −6,2.", "neden": "Rehber cümleyi çıkarmak kaybı gidermedi."},
    "D07-rb-ng": {"bulgu": "Rehbersiz rol çıkarımı −11,2 (gürültünün ~2 katı).",
                  "neden": "Rehber cümle olmadan kayıp büyüdü: zarar annotation içeriğinden geliyor."},
    "D11": {"bulgu": "Dönüm noktası çıkarımı −10 puan [−20, 0]; örneklemdeki 12 zor sorunun hiçbirini düzeltmedi.",
            "neden": "Faz D'de görülen 'son kıvrımı atlama' hatasına yönelikti ama işe yaramadı. Pilot modeller de güçlü "
                     "modellerin seçtiği aynı yanlış şıkları seçiyor: hata modelden bağımsız, sorunun/etiketin kendisinde "
                     "olabilir (etiket denetimi bekliyor)."},
    "D11-ng": {"bulgu": "Rehbersiz dönüm noktası −7,5 [−16,2, 0], gürültü tabanında.",
               "neden": "D11 ile aynı: zor sorularda düzeltme yok."},
    "X01": {"bulgu": "Yapılandırılmış düşünce zinciri (teşhis koşulu) zor 35 soruda 210 cevabın 163'ünde (%78) orijinaldeki "
                     "çoğunluk yanlış şıkkını tekrarladı.",
            "neden": "Bu bir NLP yöntemi değil, teşhis koşuludur (aynı soru, düşünce zinciriyle). Lab B00'a göre küçük, "
                     "sınırda bir artış var; ama cevapların çoğu yine ortak yanlış şıkta kalıyor: akıl yürütme adımı "
                     "sistematik hatayı büyük ölçüde düzeltmiyor. Hata kodlaması: etiket şüphesi baskın (19 soruda), "
                     "gerçek hatalar öz çıkarımı (S1) ve sıralama (S4)."},
    "D08-ng": {"bulgu": "Zor 35 soru × 5 güçlü model: −0,6 [−4,0, 3,4]; 5 düzeltme / 6 bozma; cevapların %87–89'u B00 ile aynı.",
               "neden": "Bağlaç ilişkisini açıkça yazmak modelin seçtiği yanlış şıkkı değiştirmiyor; hata bağlaç/ilişki "
                        "düzeyinde değil, soyut dersin seçiminde."},
    "D13-ng": {"bulgu": "Bağlaç yan cümlelerine NER/POS: −2,3 [−5,7, 1,1]; 4 düzeltme / 8 bozma.",
               "neden": "Varlık/sözcük türü etiketi soyut anlam hakkında bilgi taşımıyor (eski D02 NER'in dashboard'daki "
                        "etkisizliğiyle tutarlı); bağlaçla sınırlamak bunu değiştirmedi."},
    "D14-ng": {"bulgu": "Bağlaç yan cümlelerine NER + GloVe komşuları: −1,1 [−4,6, 2,3]; 5 düzeltme / 7 bozma.",
               "neden": "Kelime komşuları (eski D03'ün sınırlı hali) yüzey benzerliğini artırıyor; zor sorulardaki hata "
                        "zaten yüzeysel çekim (literalizm) olduğu için yardım etmiyor."},
    "D15-ng": {"bulgu": "Danışman önerisi (yalnız bağlaçların eş anlamlıları): +1,9 [0,0, 4,8]; 5 düzeltme / 3 bozma, "
                        "net +2 cevap; cevapların %83–85'i B00 ile aynı.",
               "neden": "Şimdiye kadarki tek pozitif eğilim ama gürültü tabanında: aynı sorular (100319, 200580, 300111) bir "
                        "modelde düzelip başka modelde bozuluyor. Daha büyük örneklemde (C3 benzeri) test edilmeden "
                        "kazanım iddia edilemez."},
    "D16-ng": {"bulgu": "Eş anlamlı bağlaçlı şıkka öncelik: −1,0 [−6,7, 5,7]; ARN'de −13,3.",
               "neden": "Ücretsiz ön kontrol bunu öngördü: eş anlamlı bağlaç paylaşan şık altınla şans düzeyinde örtüşüyor "
                        "(%33, şans %35; ARN'de şansın altında). 'Öncelik ver' kuralı modeli yüzeysel benzer şıkka itiyor."},
    "CDPE_V1_MINIMAL": {"bulgu": "", "neden": "Kullanıcının connective_analyzer modülü; bağlaç + aday ilişki + aile. "
                                              "Pilot (C1) sonucu bekleniyor."},
    "CDPE_V1_SEMANTIC": {"bulgu": "", "neden": "MINIMAL + anlamsal işlev ve mantıksal kalıp. Pilot (C1) sonucu bekleniyor."},
    "CDPE_V1_EXTENDED": {"bulgu": "", "neden": "SEMANTIC + sentaktik özellik, benzer/karşıt işlev. Pilot (C1) sonucu bekleniyor."},
    # 2026-12-07 B seçeneği: Faz D/E zor 35 soru × GPT-5.2 / Llama-4-Scout / DeepSeek-R1 ($1,16)
    "PE-20261206-221555|CDPE_V1_MINIMAL": {
        "bulgu": "Zor 35 soru × 3 model: −1,9 [−6,7, 2,9]; 2 düzeltme / 4 bozma; ARN −13,3. Hikâyelerin %97'sinde, "
                 "şıkların hepsinde bağlaç bulundu (kapsam sorunu yok).",
        "neden": "Bağlaç ve aday ilişki bilgisi modele ulaştı ama seçtiği şıkkı çoğu soruda değiştirmedi. Bu sorulardaki hata "
                 "(Faz D) birbirine yakın dersler/atasözleri arasında seçim ve hikâyenin özünü çıkarma; bağlaç ilişkisi bu "
                 "ayrımı yapan bilgiyi taşımıyor (ör. soru 87: 'Make haste slowly' / 'Haste makes waste' — şıklarda bağlaç "
                 "yok, hikâyede yalnız 'but'). Aynı sorularda D08-ng (benzer ilişki etiketi) −0,6, D15-ng +1,9 ile tutarlı."},
    "PE-20261206-221555|CDPE_V1_SEMANTIC": {
        "bulgu": "Zor 35 soru × 3 model: −1,0 [−4,8, 2,9]; 2 düzeltme / 3 bozma; ortalama +680 token.",
        "neden": "İlişkilerin anlamsal açıklaması MINIMAL'den biraz iyi ama B00'ı geçmiyor. BB'deki +11,1 tek cevaptır "
                 "(BB'de 3 soru × 3 model). Açıklama genel bir okuma talimatı; doğru dersi yanlıştan ayıran bilgiyi vermiyor."},
    "PE-20261206-221555|CDPE_V1_EXTENDED": {
        "bulgu": "Zor 35 soru × 3 model: −1,0 [−4,8, 2,9]; 2 düzeltme / 3 bozma; ortalama +948 token.",
        "neden": "Benzer/karşıt işlevli bağlaçlar ve sentaktik ipuçları eklemek SEMANTIC'e bir şey katmadı; daha uzun prompt "
                 "daha fazla bozma getirmedi ama düzeltme de getirmedi."},
}


def norm_model(m: str) -> str:
    s = m.split("/")[-1]
    if s.startswith("grok"):
        return "grok"
    return {"claude-opus-4-5": "claude-opus-4.5"}.get(s, s)


def decide(e: dict) -> tuple:
    """(karar, eğilim)"""
    if not e or not e.get("pairs"):
        return "ÖLÇÜLEMEDİ", ""
    d, (lo, hi) = e["delta_pp"], e["delta_ci"]
    trend = "pozitif eğilim" if d > 0 else "negatif eğilim" if d < 0 else "fark yok"
    if lo is not None and lo > 0:
        return "İŞE YARADI", trend
    if hi is not None and hi < 0:
        return "ZARAR VERDİ", trend
    return "İŞE YARAMADI", trend


def noise_floor(store) -> dict:
    """Aynı B00 prompt'unun tekrarında (repeat 0 ↔ 1) cevap değişim oranı — veriden; yoksa None."""
    rows = [r for r in store.results(methods=["B00"]) if r["error_kind"] != "api_error"]
    by = defaultdict(dict)
    for r in rows:
        by[(r["question_id"], r["model"], r["prompt_hash"])][r.get("repeat_id", 0)] = r["predicted"]
    pairs = [(v[0], v[1]) for v in by.values() if 0 in v and 1 in v]
    if not pairs:
        return {"flip_rate": None, "n": 0}
    return {"flip_rate": sum(a != b for a, b in pairs) / len(pairs), "n": len(pairs)}


def dashboard_compare(store, question_ids: list, lab_models: list) -> dict:
    rows = store.dashboard_accuracy(question_ids)
    dash_models = {norm_model(r["model"]) for r in rows}
    want = {norm_model(m) for m in lab_models}
    matched = sorted(want & dash_models)
    use = set(matched) if matched else dash_models
    # (soru, model, prompt) → aynı normalize modelin çalıştırmaları birleştirilir
    acc = defaultdict(list)
    for r in rows:
        nm = norm_model(r["model"])
        if nm in use:
            acc[(r["question_id"], nm, r["prompt_type"])].append(r["accuracy"])
    out = {}
    for pt in PROMPT_TYPES:
        vals = [sum(v) / len(v) for (q, m, p), v in acc.items() if p == pt]
        out[pt] = (sum(vals) / len(vals)) if vals else None
        out[f"{pt}_n"] = len(vals)
    for pt in ("ner", "nerw2v"):
        out[f"{pt}_delta_pp"] = (100 * (out[pt] - out["original"])) if out[pt] is not None and out["original"] is not None else None
    out.update({"matched_models": matched, "scope": "aynı sorular, aynı modeller" if matched else
                "aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)",
                "models_used": sorted(use)})
    return out


def _pct(x):
    return "—" if x is None else f"%{100 * x:.1f}".replace(".", ",")


def _uns(u):
    return "—" if not u or not u.get("n") else f"{u['b00']} → {u['method']} / {u['n']}"


def _pp(x):
    return "—" if x is None else f"{x:+.1f}".replace(".", ",")


def reasons(e: dict, agree: float, noise: dict, dash: dict, n_questions: int) -> list:
    R = []
    d, (lo, hi) = e["delta_pp"], e["delta_ci"]
    R.append(f"Doğruluk B00 {_pct(e['baseline_accuracy'])} → yöntem {_pct(e['accuracy'])} (Δ {_pp(d)} puan, %95 GA "
             f"[{_pp(lo)}, {_pp(hi)}], McNemar p = {e['mcnemar_p']:.2f})." if e.get("mcnemar_p") is not None else
             f"Doğruluk B00 {_pct(e['baseline_accuracy'])} → yöntem {_pct(e['accuracy'])} (Δ {_pp(d)} puan).")
    if lo is not None and lo <= 0 <= hi:
        R.append("Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.")
    if agree is not None:
        if agree >= 0.75:
            R.append(f"Cevapların {_pct(agree)}'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.")
        else:
            R.append(f"Cevapların {_pct(1 - agree)}'i değişti: yöntem modelin kararını etkiliyor (yönü aşağıda).")
    f, b = e["fixed"], e["broken"]
    if f + b:
        bal = "değişimler iki yöne de gidiyor (yönsüz oynama)" if f and b and abs(f - b) <= max(2, (f + b) // 3) else \
            ("ağırlıkla düzeltme" if f > b else "ağırlıkla bozma")
        R.append(f"{f} yanlış cevap düzeldi, {b} doğru cevap bozuldu: {bal}.")
    else:
        R.append("Hiçbir cevabın doğruluğu değişmedi.")
    if noise.get("flip_rate") is not None and agree is not None and (1 - agree) <= noise["flip_rate"] * 1.1:
        R.append(f"Değişen cevap oranı ({_pct(1 - agree)}) aynı prompt'un kendi tekrarındaki değişim oranını "
                 f"({_pct(noise['flip_rate'])}, {noise['n']} cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan "
                 "daha fazla cevap değiştirmiyor.")
    alt = e.get("alt")
    if alt:
        R.append(f"B00 tekrarına (aynı prompt, 2. çekiliş: {_pct(alt['baseline_accuracy'])}) göre Δ {_pp(alt['delta_pp'])} "
                 f"[{_pp(alt['delta_ci'][0])}, {_pp(alt['delta_ci'][1])}] → {alt['verdict']}. B00'ın kendisi iki çekiliş "
                 f"arasında {_pp(100 * (alt['baseline_accuracy'] - e['baseline_accuracy']))} puan oynadı."
                 + (" Karar iki çekilişte farklı: sonuç sağlam değil (sınırda)." if alt["verdict"] != e["raw_verdict"]
                    else " Karar iki çekilişte de aynı."))
    if e.get("datasets_total"):
        R.append(f"Δ {e['datasets_positive']}/{e['datasets_total']} benchmark'ta ve {e['models_positive']}/"
                 f"{e['models_total']} modelde pozitif.")
    u = e.get("unsolved")
    if u and u["n"]:
        R.append(f"Hiçbir modelin çözemediği soru: B00 {u['b00']}/{u['n']} → yöntem {u['method']}/{u['n']} "
                 f"({u['rescued']} soru en az bir modelde çözüldü, {u['lost']} soru hiçbir modelde çözülemez hâle geldi).")
    if e["baseline_accuracy"] is not None and e["baseline_accuracy"] < 0.15:
        R.append(f"Taban doğruluk çok düşük ({_pct(e['baseline_accuracy'])}): zor kümede modeller çoğunlukla ortak bir "
                 "yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.")
    if n_questions <= 12:
        R.append(f"Örneklem küçük ({n_questions} soru): tek bir cevap {100 / max(e['pairs'], 1):.0f} puan oynatıyor; "
                 "sonuç gösterge niteliğinde.")
    if (e.get("parse_error_rate") or 0) > 0.05:
        R.append(f"Parse/format hata oranı {_pct(e['parse_error_rate'])}: bir kısmı kesik/biçimsiz cevap.")
    if dash and dash.get("original") is not None:
        R.append(f"Dashboard ({dash['scope']}): original {_pct(dash['original'])}, NER {_pct(dash['ner'])} "
                 f"({_pp(dash['ner_delta_pp'])}), NER+W2V {_pct(dash['nerw2v'])} ({_pp(dash['nerw2v_delta_pp'])}). "
                 f"Bu yöntemin lab Δ'sı {_pp(d)}." + (" " + dash["selection_note"] if dash.get("selection_note") else ""))
    return R


def experiment_entries(store, cfg, exp: dict, noise: dict) -> list:
    from .pipeline import build_requests
    conf = exp["config"]
    conds = list(conf["conditions"])
    methods = [c for c in conds if c != "B00"]
    if not methods:
        return []
    items = store.manifest(exp["manifest_id"])
    qids = [i["question_id"] for i in items]
    full = conds if "B00" in conds else ["B00"] + conds     # X01 gibi B00'sız koşular: mevcut B00 ile eşleştirilir
    reqs = build_requests(store, cfg, items, conf["models"], full, conf["target"], conf.get("repeat_id", 0))
    keys = {r["request_key"] for r in reqs}
    rows = [r for r in store.results(question_ids=qids, models=conf["models"], methods=full) if r["request_key"] in keys]
    expected = {(q, m) for q in qids for m in conf["models"]}
    ev = evaluate(rows, methods, expected)
    # sağlamlık: aynı sorular × modeller için B00 2. çekilişi (repeat_id=1) varsa ona karşı da değerlendir
    ev_alt = None
    # deney repeat 0 ise 2. çekiliş repeat 1; deney repeat ≥ 1 ise (Faz G1: eşzamanlı yeni B00) 2. çekiliş repeat 0
    rep = conf.get("repeat_id", 0)
    alt_rep = 1 if rep == 0 else 0
    alt_keys = {r["request_key"] for r in build_requests(store, cfg, items, conf["models"], ["B00"], conf["target"], alt_rep)}
    alt_b00 = [dict(r, repeat_id=rep) for r in store.results(question_ids=qids, models=conf["models"], methods=["B00"])
               if r["request_key"] in alt_keys and r["error_kind"] != "api_error"]
    if len(alt_b00) >= 0.8 * len(expected):
        ev_alt = evaluate([r for r in rows if r["method_id"] != "B00"] + alt_b00, methods, expected)
    idx = {(r["method_id"], r["question_id"], r["model"]): r for r in rows}
    def unsolved(mid):
        """soru → o koşulda en az bir model doğru mu (yalnız B00 ve yöntem cevabı olan sorular)"""
        out = {}
        for (k, q, m_), r in idx.items():
            if k == mid and r["error_kind"] != "api_error":
                out[q] = out.get(q, False) or bool(r["is_correct"])
        return out
    dash = dashboard_compare(store, qids, conf["models"])
    if exp["phase"] in ("D", "E"):     # phaseD/E manifesti: dashboard original doğruluğu ≤ 0,20 olan sorular
        dash["selection_note"] = ("Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; "
                                  "dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir "
                                  "(ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem "
                                  "aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.")
    out = []
    for m in methods:
        e = ev["methods"][m]
        same = [idx[("B00", q, mm)]["predicted"] == r["predicted"] for (mid, q, mm), r in idx.items()
                if mid == m and ("B00", q, mm) in idx and "api_error" not in (r["error_kind"], idx[("B00", q, mm)]["error_kind"])]
        agree = (sum(same) / len(same)) if same else None
        verdict, trend = decide(e)
        e = dict(e, raw_verdict=verdict)
        if ev_alt:
            ea = ev_alt["methods"][m]
            av = decide(ea)[0]
            e["alt"] = {"baseline_accuracy": ea["baseline_accuracy"], "delta_pp": ea["delta_pp"],
                        "delta_ci": ea["delta_ci"], "verdict": av}
            if av != verdict:
                trend = f"sınırda: B00 #1'e göre {LOWER[verdict]}, B00 #2'ye göre {LOWER[av]}"
                verdict = "İŞE YARAMADI"
        note = NOTES.get(f"{exp['experiment_id']}|{m}") or NOTES.get(m) or {}
        sb, sm = unsolved("B00"), unsolved(m)
        common = [q for q in sm if q in sb]
        uns = {"n": len(common), "b00": sum(not sb[q] for q in common), "method": sum(not sm[q] for q in common),
               "rescued": sum((not sb[q]) and sm[q] for q in common), "lost": sum(sb[q] and not sm[q] for q in common)}
        e["unsolved"] = uns
        out.append({
            "id": f"{exp['experiment_id']}/{m}", "experiment_id": exp["experiment_id"], "phase": exp["phase"],
            "method_id": m, "manifest_id": exp["manifest_id"], "models": conf["models"], "n_questions": len(qids),
            "pairs": e["pairs"], "baseline_accuracy": e["baseline_accuracy"], "accuracy": e["accuracy"],
            "delta_pp": e["delta_pp"], "delta_ci": e["delta_ci"], "mcnemar_p": e.get("mcnemar_p"),
            "fixed": e["fixed"], "broken": e["broken"], "agreement_with_b00": agree, "robust": e.get("alt"),
            "by_dataset": {SHORT[d]: e["by_dataset"][d]["delta_pp"] for d in DATASET_ORDER if d in e["by_dataset"]},
            "by_model": {norm_model(k): v["delta_pp"] for k, v in e["by_model"].items()},
            "cost_usd": e["total_cost_usd"], "verdict": verdict, "trend": trend, "unsolved": e.get("unsolved"),
            "verdict_color": VERDICT_COLORS[verdict],
            "reasons": reasons(e, agree, noise, dash, len(qids)) if e["pairs"] else ["Eşleşen B00 sonucu yok."],
            "note": note, "dashboard": dash,
        })
    return out


def planned_entries(store, done_methods: set) -> list:
    """Henüz çalıştırılmamış CDPE (ve benzeri) planları: kart olarak görünür, karar 'ÇALIŞTIRILMADI'."""
    out = []
    latest = {}
    for e in store.experiments():
        if e["status"] == "planned" and e["phase"] in ("C1", "C3"):
            latest[e["phase"]] = e
    for ph, e in sorted(latest.items()):
        for m in e["config"]["conditions"]:
            if m == "B00" or m in done_methods:
                continue
            est = (e.get("estimate") or {}).get("estimate_to_run", {})
            out.append({"id": f"{e['experiment_id']}/{m}", "experiment_id": e["experiment_id"], "phase": ph, "method_id": m,
                        "manifest_id": e["manifest_id"], "models": e["config"]["models"], "verdict": "ÇALIŞTIRILMADI",
                        "verdict_color": "light", "trend": "", "planned": True,
                        "reasons": [f"Dry-run planı hazır: {(e.get('estimate') or {}).get('to_run')} çağrı, tahmini "
                                    f"${est.get('cost_usd', 0):.4f}. Çalıştırma kullanıcı onayı bekliyor."],
                        "note": NOTES.get(m, {}), "dashboard": None})
    return out


def run_all(store, cfg, experiment_ids=None, log=print) -> list:
    noise = noise_floor(store)
    exps = [e for e in store.experiments() if e["status"] == "completed"
            and (experiment_ids is None or e["experiment_id"] in experiment_ids)]
    exps.sort(key=lambda e: e["experiment_id"])
    seen = set()
    entries = []
    for exp in exps:
        es = experiment_entries(store, cfg, exp, noise)
        # aynı yöntem + manifest + modeller daha önceki bir koşuda ölçüldüyse (yeniden kullanılan sonuç) tekrar yazılmaz
        fresh = []
        for x in es:
            k = (x["method_id"], x["manifest_id"], tuple(sorted(x["models"])))
            if k in seen:
                continue
            seen.add(k)
            fresh.append(x)
        if fresh:
            store.save_report("method_verdict", {"experiment_id": exp["experiment_id"], "noise": noise, "entries": fresh},
                              phase=exp["phase"], experiment_id=exp["experiment_id"])
            log(f"{exp['experiment_id']}: {', '.join(x['method_id'] + '=' + x['verdict'] for x in fresh)}")
        entries += fresh
    if experiment_ids is None:
        pl = planned_entries(store, {x["method_id"] for x in entries})
        if pl:
            store.save_report("method_verdict", {"experiment_id": None, "noise": noise, "entries": pl}, phase="planned")
        entries += pl
    return entries


def markdown(entries: list) -> str:
    L = ["# Yöntem deneyleri — karar ve gerekçe", "",
         "Her (koşu, yöntem) ayrı bir deneydir. Karar: B00'a göre eşleştirilmiş doğruluk farkının %95 bootstrap güven "
         "aralığı (alt sınır > 0 → işe yaradı; üst sınır < 0 → zarar verdi; aksi hâlde işe yaramadı). "
         "Dashboard sütunları aynı sorulardaki mevcut 12.600 sonuçtan (original / NER / NER+W2V) gelir.", "",
         "| Deney | Yöntem | Karar | Δ (pp) [%95 GA] | B00 → yöntem | Düzelen / bozulan | Hiç çözülemeyen soru B00 → yöntem | "
         "B00 ile aynı cevap | Dashboard original | NER Δ | NER+W2V Δ |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in entries:
        dsh = x.get("dashboard") or {}
        if x.get("planned"):
            L.append(f"| {x['experiment_id']} | {x['method_id']} | {x['verdict']} | — | — | — | — | — | — | — | — |")
            continue
        ci = x["delta_ci"]
        L.append(f"| {x['experiment_id']} | {x['method_id']} | **{x['verdict']}** ({x['trend']}) | {_pp(x['delta_pp'])} "
                 f"[{_pp(ci[0])}, {_pp(ci[1])}] | {_pct(x['baseline_accuracy'])} → {_pct(x['accuracy'])} | "
                 f"{x['fixed']} / {x['broken']} | {_uns(x.get('unsolved'))} | {_pct(x['agreement_with_b00'])} | {_pct(dsh.get('original'))} | "
                 f"{_pp(dsh.get('ner_delta_pp'))} | {_pp(dsh.get('nerw2v_delta_pp'))} |")
    for x in entries:
        L += ["", f"## {x['method_id']} — {x['experiment_id']} (Faz {x['phase']}) · **{x['verdict']}**", ""]
        L += [f"- {r}" for r in x["reasons"]]
        if x.get("note", {}).get("bulgu"):
            L.append(f"- **Bulgu (günlük):** {x['note']['bulgu']}")
        if x.get("note", {}).get("neden"):
            L.append(f"- **Neden (yorum):** {x['note']['neden']}")
    return "\n".join(L) + "\n"


def main(argv=None):
    from . import config as C
    from .cli import REPORT_DIR, _write
    from .store import PgStore
    ap = argparse.ArgumentParser(prog="lab.verdict")
    ap.add_argument("--experiment-id", nargs="+")
    a = ap.parse_args(argv)
    st = PgStore()
    entries = run_all(st, C.load(), a.experiment_id)
    if a.experiment_id is None:
        _write(os.path.join(REPORT_DIR, "lab_yontem_kararlari.md"), markdown(entries))


if __name__ == "__main__":
    main()
