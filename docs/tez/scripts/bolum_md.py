"""Tez_Taslak_v2.docx dosyasını dil çalışması için bölüm bölüm Markdown'a ayırır (yalnız stdlib).

Kullanım: python docs/tez/scripts/bolum_md.py [docx] [çıktı klasörü]
Var olan bölüm dosyasının ÜZERİNE YAZMAZ (içinde elle yazılmış metin olabilir).
"""
import os, re, sys, zipfile
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8")
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOCX = sys.argv[1] if len(sys.argv) > 1 else os.path.join(KOK, "Tez_Taslak_v2.docx")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(KOK, "bolumler")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

ORTAK = """Sen Türkçe akademik yazım konusunda deneyimli bir tez editörüsün. Aşağıda bir yüksek lisans tezinin "{ad}" bölümü var.
Tez: Büyük Dil Modellerinin Soyut Konuşma Anlama Yeteneğinin Doğal Dil İşleme Yöntemleri ile İyileştirilmesinin Karşılaştırmalı Analizi.
Son metni ben kendi cümlelerimle yazacağım; senden dil önerisi ve gerekçe istiyorum.

Her paragraf için [kimlik] vererek şunları yaz:
1. Dil ve anlatım sorunları (belirsiz özne, uzun cümle, tekrar, çeviri kokan ifade, kopuk geçiş).
2. Daha açık ve akademik bir anlatım önerisi.
3. Önerinin anlamı değiştirebileceği yer varsa uyarı.

Değiştirme kuralları:
- Sayıları, yüzdeleri, güven aralıklarını, p değerlerini ve atıfları aynen koru. Ondalık ayırıcı noktadır (0.4).
- Yeni bilgi, yorum, sonuç veya kaynak ekleme. Emin olmadığın yeri soru olarak yaz.
- İddianın gücünü değiştirme: "anlamlı bir artış saptanmamıştır" ifadesi "etkisizdir" veya "etkilidir" olamaz.
- Yöntem ve deney adları (ör. temel istem, ilişkisel soyutlama, doğrulama deneyi) aynen kalır; eş anlamlısını kullanma.
- Terimler: istem, temel istem, yanıt, doğruluk, puan, çeldirici, gürültü tabanı, anlatı, DDİ, BDM. "Cevap", "prompt", "tablo" kullanma; "çizelge" kullan.
- Edilgen ve nesnel anlatım kullan; "ben/biz" kullanma. Süslü ve abartılı ifadelerden kaçın.
- Şekil ve çizelge başlıkları ile çizelge içerikleri yalnız bağlam içindir, onları yeniden yazma.

Bu bölüme özel:
{ozel}"""

EN = """You are an experienced editor of academic English. Below is the Abstract of a Turkish master's thesis.
I will write the final version in my own words; I want language suggestions with reasons.

For each paragraph, quote its [id] and give:
1. Language problems (ambiguity, long sentences, repetition, awkward phrasing).
2. A clearer suggestion.
3. A warning wherever the suggestion might change the meaning.

Rules:
- Keep every number, confidence interval and method name (relational abstraction) unchanged.
- Do not add information, interpretation or references.
- Do not change the strength of any claim: "no statistically significant improvement" must not become "no effect".
- Use British spelling, past tense for methods and results, and an impersonal style.

For this section:
{ozel}"""

# (dosya, ad, seçici, bölüme özel istem maddeleri)
P = [
 ("01_ozet", "Özet", "OZET",
  ["Sıra şöyle olmalı: problem, amaç, yöntem, bulgular, sonuç. Eksik veya yeri yanlış olan varsa belirt.",
   "Metin tek paragraf ve bir sayfa kalmalı; uzatma.", "Tezi okumamış birinin anlayamayacağı ifadeleri işaretle."]),
 ("02_abstract", "Abstract", "ABSTRACT",
  ["It must stay a single paragraph that fits on one page.", "It must match the Turkish Özet in content; do not add or drop findings."]),
 ("03_giris", "1. Giriş", ["1"],
  ["Akış genelden özele olmalı: problem, boşluk, amaç, araştırma soruları, kapsam, tez planı. Kopuk geçişleri göster.",
   "Araştırma sorularının (AS1–AS4) anlamını değiştirme; yalnız açıklık önerisi ver.",
   "Karşılaştırmalı analiz amacının yeterince açık olup olmadığını değerlendir."]),
 ("04a_kaynak_bildirisleri_2.1-2.3", "2. Kaynak Bildirişleri (2.1–2.3)", ["2", "2.1", "2.2", "2.3"],
  ["Kaynakların art arda sıralandığı, aralarındaki ilişkinin kurulmadığı yerleri göster.",
   "Bir atfın hangi iddiayı desteklediği belirsizse soru olarak yaz; atfın yerini değiştirme.", "Yeni kaynak önerme."]),
 ("04b_kaynak_bildirisleri_2.4-2.7", "2. Kaynak Bildirişleri (2.4–2.7)", ["2.4", "2.5", "2.6", "2.7"],
  ["Literatürden araştırma boşluğuna geçişin mantığını denetle.",
   "2.7'deki \"rastlanmamıştır\" ifadesi incelenen literatürle sınırlıdır; bunu genelleme.", "Yeni kaynak önerme."]),
 ("05a_materyal_yontem_3.1-3.4", "3. Materyal ve Yöntem (3.1–3.4)", ["3", "3.1", "3.2", "3.3", "3.4"],
  ["Ölçüt tekrarlanabilirliktir: başka bir araştırmacının deneyi yinelemesi için belirsiz kalan yeri soru olarak yaz.",
   "Teknik adları (Vercel AI Gateway, PostgreSQL, tablo ve şablon adları) değiştirme.", "Geçmiş zamanlı edilgen anlatımı koru."]),
 ("05b_materyal_yontem_3.5-3.8", "3. Materyal ve Yöntem (3.5–3.9)", ["3.5", "3.6", "3.7", "3.8", "3.9"],
  ["Yöntem açıklamalarında ne yapıldığı ile neden yapıldığını ayır.",
   "İstatistik terimlerini (eşleştirilmiş fark, bootstrap, McNemar, Holm, MDE80) ve formülleri değiştirme.",
   "Listelerde maddelerin dilbilgisi yapısını birbirine uydur."]),
 ("06a_bulgular_4.1-4.3", "4. Bulgular (4.1–4.3)", ["4", "4.1", "4.2", "4.3"], None),
 ("06b_bulgular_4.4-4.6", "4. Bulgular (4.4–4.6)", ["4.4", "4.5", "4.6"],
  ["4.5'te %12.4, %6.0 ve +5.2 farklı karşılaştırma gruplarından gelir; bu ayrımı bozma veya birleştirme."]),
 ("06c_bulgular_4.7-4.9", "4. Bulgular (4.7–4.9)", ["4.7", "4.8", "4.9"],
  ["Önceden kayıtlı hipotez sonuçları ile betimsel (keşifsel) sonuçların ayrımını koru."]),
 ("06d_bulgular_4.10-4.11", "4. Bulgular (4.10–4.11)", ["4.10", "4.11"],
  ["İlişki etiketleri bir dil modeline aittir ve insan doğrulaması yoktur; bu çekinceyi zayıflatma."]),
 ("07a_tartisma_5.1-5.3", "5. Tartışma ve Sonuç (5.1–5.3)", ["5", "5.1", "5.2", "5.3"], []),
 ("07b_tartisma_5.4-5.5", "5. Tartışma ve Sonuç (5.4–5.5)", ["5.4", "5.5"],
  ["5.4'teki açıklamalar olası nedenlerdir, kanıtlanmış neden değildir; kesinleştirme."]),
 ("07c_tartisma_5.6-5.7", "5. Tartışma ve Sonuç (5.6–5.7)", ["5.6", "5.7"],
  ["Sonuç bölümünün AS1–AS4'ün her birine açık yanıt verip vermediğini denetle.",
   "Sınırlılıkları yumuşatma; önerilerin bulgulardan çıkıp çıkmadığını değerlendir.",
   "Yöntem ailelerinin aralıkları bir üstünlük sıralaması değildir; bu uyarıyı koru."]),
 ("08_ekler", "Ekler", "EKLER",
  ["İngilizce istem örneklerini aynen bırak; bunlar deneyde kullanılan özgün metinlerdir.",
   "Yalnız Türkçe açıklama cümleleri için öneri ver."]),
]
BULGU = ["Yalnız sonucu sunan cümleleri koru; yorum içeren cümle görürsen Tartışma'ya taşınması için işaretle.",
         "Şekil veya çizelgedeki sayıların metinde gereksiz tekrarlandığı yerleri göster.",
         "Karşılaştırmanın hangi gruplar arasında yapıldığı belirsizse soru olarak yaz."]
TART = ["Bulguyu tekrarlayan cümle ile yorumlayan cümleyi ayırt et; gereksiz tekrarı göster.",
        "Nedensellik bildiren ifadeleri denetle; veriyle desteklenmeyen kesinlik varsa uyar."]

z = zipfile.ZipFile(DOCX)
body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
stil = {s.get(W + "styleId"): s.find(W + "name").get(W + "val") for s in ET.fromstring(z.read("word/styles.xml")).iter(W + "style")}


def metin(p):
    o = []
    for e in p.iter():
        if e.tag == W + "t": o.append(e.text or "")
        elif e.tag == W + "tab": o.append(" ")
        elif e.tag == W + "br" and e.get(W + "type") is None: o.append("\n")
    return "".join(o).strip()


def tablo(t):
    R = [[" ".join(filter(None, map(metin, c.iter(W + "p")))).replace("|", "\\|").replace("\n", " ") for c in r.findall(W + "tc")] for r in t.findall(W + "tr")]
    n = max(map(len, R)); R = [r + [""] * (n - len(r)) for r in R]
    return "\n".join("| " + " | ".join(r) + " |" for r in [R[0], ["---"] * n] + R[1:])


# bölüm anahtarı -> [(tür, metin)]
B, ad, key, h1, h2 = {}, {}, None, 0, 0
for e in body:
    if e.tag == W + "tbl":
        if key: B[key].append(("tablo", tablo(e)))
        continue
    if e.tag != W + "p": continue
    s = e.find(f"{W}pPr/{W}pStyle"); s = stil.get(s.get(W + "val"), "") if s is not None else ""
    t = metin(e)
    if not t: continue
    if s.startswith("Numarasız Bölüm"):
        key = {"ÖZET": "OZET", "ABSTRACT": "ABSTRACT", "EKLER": "EKLER"}.get(t)
    elif t == "KAYNAKLAR": key = None
    elif t == "EKLER": key = "EKLER"
    elif s == "heading 1": h1 += 1; h2 = 0; key = str(h1)
    elif s == "heading 2": h2 += 1; key = f"{h1}.{h2}"
    elif key:
        B[key].append(("baslik" if s == "Ek Adı" else "caption" if s == "caption" or re.match(r"(Şekil|Çizelge) \d+\.\d+ ", t) and len(t.split()) < 45 and s != "Tez Metin (1.5)" else "p", t))
        continue
    if key: B.setdefault(key, []); ad[key] = t

SAYI = re.compile(r"(?<![\w.-])[+−]?%?\d+(?:[.,]\d+)*(?:–%?\d+(?:[.,]\d+)*)?")
ATIF = re.compile(r"\([^()]*?\b(?:19|20)\d{2}[a-z]?\b[^()]*\)|[A-ZÇĞİÖŞÜ]\w+ (?:vd\. |ve \w+ )?\((?:19|20)\d{2}[a-z]?\)")
os.makedirs(OUT, exist_ok=True)
liste, kullanilan = [], set()
for dosya, isim, sec, ozel in P:
    anahtar = [sec] if isinstance(sec, str) else sec
    ozel = list(ozel or [])
    if dosya.startswith("06"): ozel = BULGU + ozel
    if dosya.startswith("07"): ozel = TART + ozel
    T, K, Y, kelime, np = [], [], [], 0, 0
    for k in anahtar:
        kullanilan.add(k)
        bas = ad[k] if isinstance(sec, str) else f"{k}{'.' if '.' not in k else ''} {ad[k]}"
        T.append(f"### {bas}"); Y.append(f"### {bas}"); n = 0
        for tur, t in B[k]:
            if tur == "tablo": T.append(t)
            elif tur == "caption": T.append(f"> *{t}*")
            elif tur == "baslik": T.append(f"#### {t}")
            elif sec == "EKLER" and not re.search(r"[çğıöşüÇĞİÖŞÜ]", t):   # deneyde kullanılan özgün istem
                T.append("    " + t.replace("\n", "\n    "))
            else:
                if isinstance(sec, str) and sec != "EKLER" and len(t) < 300 and not t.startswith(("Anahtar", "Keywords")): continue
                n += 1; np += 1; kid = f"{k}-P{n}"; kelime += len(t.split())
                T.append(f"**[{kid}]** " + t.replace("\n", "  \n").replace("<", "\\<").replace("*", "\\*"))
                Y.append(f"**[{kid}]**\n\n<!-- kendi cümleleriniz -->\n")
                a = ATIF.findall(t); r = SAYI.findall(ATIF.sub(" ", t))
                if a or r: K.append(f"| {kid} | {', '.join(r) or '–'} | {'; '.join(a) or '–'} |")
    istem = (EN if dosya.startswith("02") else ORTAK).format(ad=isim, ozel="\n".join("- " + o for o in ozel))
    md = f"""# {isim}

{np} paragraf, {kelime} kelime. Kaynak: `{os.path.basename(DOCX)}`

## 1. ChatGPT istemi

```text
{istem}
```

## 2. Mevcut metin

{chr(10).join(x + chr(10) for x in T)}
## 3. Korunacak sayılar ve atıflar

Kendi metninizi yazdıktan sonra bu listeyle karşılaştırın.

{("| Paragraf | Sayılar | Atıflar |" + chr(10) + "|---|---|---|" + chr(10) + chr(10).join(x for x in K)) if K else "Yok."}

## 4. Benim metnim

{chr(10).join(x + chr(10) for x in Y)}"""
    yol = os.path.join(OUT, dosya + ".md")
    liste.append((dosya, isim, np, kelime))
    if os.path.exists(yol): print("ATLANDI (var)", dosya); continue
    open(yol, "w", encoding="utf-8", newline="\n").write(md.rstrip() + "\n")
    print("yazıldı", dosya, np, "paragraf", kelime, "kelime")
print("dışarıda kalan anahtar:", [k for k in B if k not in kullanilan])
