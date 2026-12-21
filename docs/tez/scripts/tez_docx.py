"""Van YYÜ FBE tez şablonundan tez taslağı üretir: kapak bilgileri + BULGULAR + TARTIŞMA VE SONUÇ.

Şablonun stilleri, bölüm sonları ve otomatik numaralandırma (STYLEREF/SEQ alanları) korunur.
Kullanım: python docs/tez/scripts/tez_docx.py <şablon.docx> <çıktı.docx>
Önce: python docs/tez/scripts/sekiller.py (şekiller docs/tez/sekiller/ altında olmalı)
"""
import copy
import os
import sys

import docx
import tez_metin as T
from tez_metin import c
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
FIG = os.path.join(ROOT, "docs", "tez", "sekiller")

BASLIK = "BÜYÜK DİL MODELLERİNİN SOYUT KONUŞMA ANLAMA YETENEĞİNİN DOĞAL DİL İŞLEME YÖNTEMLERİ İLE İYİLEŞTİRİLMESİ"
BASLIK_EN = "IMPROVING THE ABSTRACT COMPREHENSION CAPACITY OF LARGE LANGUAGE MODELS USING NATURAL LANGUAGE PROCESSING METHODS"
YAZAR = "Poyraz ALKAN"
DANISMAN = "Dr. Öğr. Üyesi Taner UÇKAN"
ABD = "YAPAY ZEKA VE ROBOTİK ANABİLİM DALI"


class Builder:
    def __init__(self, tpl):
        self.doc = docx.Document(tpl)
        self.st = {s.style_id: s for s in self.doc.styles}
        self.anchor = None
        self.chap = 0
        self.nfig = 0
        self.ntab = 0

    # ---------- yardımcılar
    def _move(self, el):
        self.anchor.addprevious(el)

    def p(self, text="", style="TezMetin15", bold_prefix=None, italic=False, align=None):
        par = self.doc.add_paragraph(style=self.st[style])
        if bold_prefix:
            r = par.add_run(bold_prefix)
            r.bold = True
        r = par.add_run(text)
        r.italic = italic
        if align:
            par.alignment = align
        self._move(par._p)
        return par

    def h(self, text, level):
        par = self.doc.add_paragraph(text, style=self.st[{2: "Balk2", 3: "Balk3"}[level]])
        self._move(par._p)

    def bullets(self, items):
        for it in items:
            if isinstance(it, tuple):
                self.p(it[1], bold_prefix=it[0])
            else:
                self.p(it)

    def _caption(self, kind, text):
        par = self.doc.add_paragraph(style=self.st["ResimYazs"])
        n = self.nfig if kind == "Şekil" else self.ntab
        par.add_run(f"{kind} ")
        for instr, val in ((" STYLEREF 1 \\s ", str(self.chap)), (None, "."), (f" SEQ {kind} \\* ARABIC \\s 1 ", str(n))):
            if instr is None:
                par.add_run(val)
                continue
            fld = OxmlElement("w:fldSimple")
            fld.set(qn("w:instr"), instr)
            r = OxmlElement("w:r")
            rpr = OxmlElement("w:rPr")
            rpr.append(OxmlElement("w:noProof"))
            r.append(rpr)
            t = OxmlElement("w:t")
            t.text = val
            r.append(t)
            fld.append(r)
            par._p.append(fld)
        par.add_run(" " + text)
        return par

    def fig(self, fname, caption, width=15.0):
        self.nfig += 1
        self.p("")
        par = self.doc.add_paragraph()
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.add_run().add_picture(os.path.join(FIG, fname), width=Cm(width))
        par.paragraph_format.keep_with_next = True
        self._move(par._p)
        cap = self._caption("Şekil", caption)
        self._move(cap._p)
        self.p("")
        return f"Şekil {self.chap}.{self.nfig}"

    def table(self, caption, header, rows, widths=None, font=10, left_cols=(0,)):
        self.ntab += 1
        self.p("")
        cap = self._caption("Çizelge", caption)
        cap.paragraph_format.keep_with_next = True
        self._move(cap._p)
        t = self.doc.add_table(rows=1 + len(rows), cols=len(header))
        t.style = self.st["izelgeVanYYFBE"]
        for i, row in enumerate([header] + rows):
            for j, val in enumerate(row):
                c = t.cell(i, j)
                c.text = ""
                par = c.paragraphs[0]
                run = par.add_run(str(val))
                run.font.size = Pt(font)
                run.bold = i == 0
                par.alignment = WD_ALIGN_PARAGRAPH.LEFT if j in left_cols else WD_ALIGN_PARAGRAPH.CENTER
                par.paragraph_format.space_before = Pt(1)
                par.paragraph_format.space_after = Pt(1)
                if widths:
                    c.width = Cm(widths[j])
        self._move(t._tbl)
        self.p("")
        return f"Çizelge {self.chap}.{self.ntab}"

    # ---------- şablon gövdesi
    def body(self):
        return self.doc.element.body

    def heading_el(self, text):
        for p in self.doc.paragraphs:
            if p.style.style_id == "Balk1" and p.text.strip().startswith(text):
                return p
        raise KeyError(text)

    def clear_chapter(self, title, new_title=None):
        """Başlıktan sonraki, bir sonraki bölüm sonuna (sectPr) kadarki içeriği siler; çapa = bölüm sonu paragrafı."""
        hp = self.heading_el(title)
        if new_title:
            for r in hp.runs[1:]:
                r.text = ""
            hp.runs[0].text = new_title
        el = hp._p.getnext()
        while el is not None:
            if el.tag == qn("w:p") and el.find(qn("w:pPr")) is not None and el.find(qn("w:pPr")).find(qn("w:sectPr")) is not None:
                break
            nxt = el.getnext()
            self.body().remove(el)
            el = nxt
        self.anchor = el
        self.nfig = self.ntab = 0

    @staticmethod
    def _ptext(el):
        return "".join(x.text or "" for x in el.iter(qn("w:t")))

    @staticmethod
    def _set(el, text):
        ts = list(el.iter(qn("w:t")))
        for t in ts:
            t.text = ""
        if ts:
            ts[0].text = text

    def replace_text(self, old, new):
        """Gövdedeki bütün paragraflarda (metin kutuları ve hücreler dahil) birebir eşleşen metni değiştirir."""
        done = 0
        for el in list(self.body().iter(qn("w:p"))):
            if self._ptext(el).strip() == old:
                if new is None:
                    el.getparent().remove(el)
                else:
                    self._set(el, new)
                done += 1
        return done

    def front_matter(self):
        R = self.replace_text
        R("TEZ BAŞLIĞI", BASLIK)
        R("THE TITLE OF THESIS", BASLIK_EN)
        R(".............................. ANABİLİM DALI", ABD)
        R("YÜKSEK LİSANS / DOKTORA TEZİ", "YÜKSEK LİSANS TEZİ")
        R("Ad SOYAD", YAZAR)
        R("Adı SOYADI", YAZAR)
        R("Danışman: Unvan Ad SOYAD", f"Danışman: {DANISMAN}")
        R("İkinci Danışman: Unvan Ad SOYAD", "")
        R("Unvan Ad SOYAD (Danışman)", f"{DANISMAN} (Danışman)")
        R("VAN – 2024", "VAN – 2026")
        R("SOYADI, Adı", "ALKAN, Poyraz")
        R("SURNAME, Name", "ALKAN, Poyraz")
        R("Yüksek Lisans / Doktora Tezi, …….. Anabilim Dalı", "Yüksek Lisans Tezi, Yapay Zeka ve Robotik Anabilim Dalı")
        R("M.Sc. Thesis / Ph.D. Thesis, Department of ……..", "M.Sc. Thesis, Department of Artificial Intelligence and Robotics")
        R("Supervisor: Title Name SURNAME", "Supervisor: Asst. Prof. Dr. Taner UÇKAN")
        R("Second Supervisor: Title Name SURNAME (If there is)", None)
        R("İkinci Danışman: Unvan Ad SOYAD (Eğer varsa)", None)
        for el in self.body().iter(qn("w:p")):
            if self._ptext(el).strip().startswith("Bu çalışma Van YYÜ Bilimsel Araştırma Projeleri"):
                self._set(el, "[Proje desteği varsa bu satır doldurulacak, yoksa silinecek.]")
        # Özet / Abstract gövde metni → yer tutucu (künye satırları korunur)
        kunye = ("ALKAN, Poyraz", "Yüksek Lisans Tezi", "M.Sc. Thesis", "Danışman:", "Supervisor:", "Ay Yıl", "Month Year")
        for start, ph, kw in (("ÖZET", T.OZET, T.OZET_KW),
                              ("ABSTRACT", T.ABSTRACT, T.ABSTRACT_KW)):
            hp = next(e for e in self.body().iter(qn("w:p")) if self._ptext(e).strip() == start)
            el, first = hp.getnext(), True
            while el is not None:
                sty = el.find(qn("w:pPr") + "/" + qn("w:pStyle")) if el.tag == qn("w:p") else None
                sid = sty.get(qn("w:val")) if sty is not None else ""
                if sid == "NumaraszBlmBal":
                    break
                nxt = el.getnext()
                txt = self._ptext(el).strip()
                if sid == "zetMetin" and txt and not txt.startswith(kunye):
                    if txt.startswith(("Anahtar", "Keywords")):
                        ts = list(el.iter(qn("w:t")))
                        lab, rest = kw.split(": ", 1)
                        for t in ts:
                            t.text = ""
                        ts[0].text = lab + ": "
                        for rr in el.iter(qn("w:r")):
                            rp = rr.find(qn("w:rPr"))
                            if rp is not None and rp.find(qn("w:color")) is not None:
                                rp.remove(rp.find(qn("w:color")))
                        if len(ts) > 1:
                            ts[-1].text = rest
                            r = ts[-1].getparent()
                            rpr = r.find(qn("w:rPr"))
                            if rpr is not None and rpr.find(qn("w:b")) is not None:
                                rpr.remove(rpr.find(qn("w:b")))
                        else:
                            ts[0].text = kw
                    elif first:
                        self._set(el, ph)
                        first = False
                    else:
                        self.body().remove(el)
                el = nxt

    def update_fields_on_open(self):
        settings = self.doc.settings.element
        uf = settings.find(qn("w:updateFields"))
        if uf is None:
            uf = OxmlElement("w:updateFields")
            settings.append(uf)
        uf.set(qn("w:val"), "true")


M = "\u2212"  # eksi


def build(tpl, out):
    b = Builder(tpl)
    b.front_matter()

    # ---------------- yer tutucu bölümler
    for i, (title, new, fn) in enumerate((("GİRİŞ", None, T.giris), ("KAYNAK BİLDİRİŞLERİ", None, T.kaynak_bildirisleri),
                                          ("MATERYAL VE YÖNTEM", "MATERYAL VE YÖNTEM", T.yontem)), 1):
        b.clear_chapter(title, new)
        b.chap = i
        fn(b)

    # =====================================================================  4. BULGULAR
    b.clear_chapter("BULGULAR")
    b.chap = 4
    b.p("Bu bölümde tez kapsamında yürütülen bütün deneylerin sonuçları, yürütülme sırasıyla verilmiştir. "
        "Sonuçlar yorum yapılmadan sunulmuş; değerlendirme ve karşılaştırma TARTIŞMA VE SONUÇ bölümüne bırakılmıştır. "
        "Bütün sayılar proje veritabanındaki kayıtlardan ve bu kayıtlardan üretilen raporlardan alınmıştır.")

    b.h("Deneylerin Genel Görünümü", 2)
    b.p("Her yöntem, aynı soru ve model çiftlerinde temel istemle (B00) karşılaştırılmıştır. B00; hikâye, seçenekler ve "
        "cevabın harfle verilmesi talimatından oluşur ve ek bilgi içermez. Yöntemler (Dxx), B00'a kural tabanlı doğal dil "
        "işleme (DDİ) araçlarıyla üretilen ayrı bir bilgi bloğu ekler. Etki, eşleştirilmiş doğruluk farkı (Δ, yüzde puanı) "
        "olarak raporlanmıştır. Güven aralıkları (GA) soru kümeli bootstrap ile 10000 yeniden örneklemeyle " + c("efron1979") + ", "
        "anlamlılık eşleştirilmiş McNemar testiyle " + c("mcnemar1947") + " hesaplanmış, çoklu karşılaştırmalar için Holm düzeltmesi "
        + c("holm1979") + " uygulanmıştır. B00'da yanlış olup yöntemde doğru olan çiftler \"düzelen\", tersi \"bozulan\" olarak adlandırılmıştır.")
    b.p("03.12.2026 ile 19.12.2026 arasında 13 deney adımında toplam 4828 ücretli çağrı yapılmış, 16.90 ABD doları harcanmış "
        "ve 32 (koşu × yöntem) değerlendirmesi üretilmiştir (Çizelge 4.1). Bunlara ek olarak ilk aşamada 4 veri setinde 6 modelin "
        "12600 cevabı toplanmıştır (Bölüm 4.2). 20.12.2026 tarihli mekanizma analizleri (PUM 01–02) yeni model çağrısı yapılmadan, "
        "mevcut kayıtlar üzerinde yürütülmüştür.")
    b.table("Deney adımları, örneklem, çağrı sayısı ve maliyet",
            ["Adım", "Tarih", "Soru × model", "Koşullar", "Çağrı", "Maliyet ($)"],
            [["Faz 0 doğrulama", "03.12", "400 soru (API yok)", "D04–D10 çıktı denetimi", "0", "0.000"],
             ["Faz 1 pilot", "04.12", "40 × 2 pilot", "B00, C01, D04–D10", "739", "0.054"],
             ["Faz 1b", "04.12", "40 × 2 pilot", "D04/D05/D07-rb -ng", "240", "0.017"],
             ["B00 tekrarı", "05.12", "40 × 2 pilot", "B00 (ikinci çekiliş)", "80", "0.005"],
             ["D11 pilotu", "05.12", "40 × 2 pilot", "D11, D11-ng", "160", "0.011"],
             ["Faz D teşhis", "05.12", "Zor 35 × 6", "X01 düşünce zinciri", "210", "3.376"],
             ["Faz E bağlaç", "06.12", "Zor 35 × 5", "B00, D08/D13/D14-ng", "711", "5.378"],
             ["D15/D16", "06.12", "Zor 35 × 3", "D15-ng, D16-ng", "210", "0.768"],
             ["CDPE", "07.12", "Zor 35 × 3", "3 CDPE varyantı", "315", "1.159"],
             ["Faz G0 + G6", "19.12", "API yok", "Tarihsel analiz", "0", "0.000"],
             ["Faz G1", "19.12", "Zor 35 × 3", "B00, D18–D25", "735", "2.357"],
             ["Faz G2", "19.12", "43 × 3", "B00, D18, D22, D25", "516", "1.719"],
             ["Faz G3", "19.12", "152 × 3", "B00, D22", "912", "2.060"],
             ["Toplam", "", "", "", "4828", "16.904"]],
            widths=[3.0, 1.5, 2.8, 4.0, 1.5, 2.0], font=9)
    b.p("Faz 1 ve D11 pilotunda iki ucuz pilot model, Faz D'de altı tez modeli, Faz E'de beş tez modeli, sonraki adımlarda "
        "GPT-5.2, Llama-4-Scout ve DeepSeek-R1 kullanılmıştır. \"Zor 35\", altı tez modelinin özgün istemde doğruluğu %20 ve "
        "altında olan 35 sorudan oluşur. Faz G1–G3 önceden kayıt altına alınmış (ön kayıt) ve G3 için daha önce hiç kullanılmamış "
        "152 soru seçilmiştir.")

    # ---- 4.2 temel ölçüm
    b.h("Temel Ölçüm: Özgün, NER ve NER+W2V İstemleri", 2)
    b.p("Dört veri setinin her birinden 100 soru, altı modele üç istem türüyle sorulmuştur: özgün istem, adlandırılmış varlık "
        "ve sözcük türü etiketleri eklenmiş istem (NER) ve bunlara GloVe komşu sözcükleri eklenmiş istem (NER+W2V). "
        "Özgün istemde model ve veri seti bazında doğruluk Şekil 4.1'de verilmiştir.")
    b.fig("sekil_4_01_temel_dogruluk.png", "Özgün istemde model ve veri seti bazında doğruluk (%). ARN, MORABLES ve "
          "AnaloBench için iki özgün koşunun ortalaması alınmıştır; BIG-bench satırında Grok için Grok-3 kullanılmıştır", 14)
    b.p("Altı modelin ortalama doğruluğu BIG-bench'te %89.5, ARN'de %79.9, MORABLES'ta %75.0 ve AnaloBench'te %71.1 bulunmuştur. "
        "Yedi koşunun (700 cevap) tamamı birlikte alındığında özgün istemde en yüksek doğruluk Opus-4.5'te (%82.6), en düşük doğruluk "
        "Llama-4-Scout'ta (%67.0) ölçülmüştür (Çizelge 4.2).")
    b.table("Modellere göre üç istem türünde doğruluk (%; her hücre 7 koşu, 700 cevap)",
            ["Model", "Özgün", "NER", "NER+W2V"],
            [["Opus-4.5", "82.6", "81.4", "82.0"], ["Gemini-2.5-Pro", "80.4", "80.6", "79.1"],
             ["GPT-5.2", "79.9", "78.9", "77.9"], ["Grok (3 / 4.7)", "79.6", "79.6", "80.0"],
             ["DeepSeek-R1", "74.7", "75.1", "74.9"], ["Llama-4-Scout", "67.0", "65.0", "63.0"]],
            widths=[5, 3, 3, 3])
    b.p(f"Koşu bazında NER ve NER+W2V etkisi {M}4.0 ile +0.3 puan arasında kalmıştır (Şekil 4.2). En büyük düşüş, "
        f"AnaloBench seçeneklerinin zenginleştirildiği koşuda ölçülmüştür: NER+W2V {M}4.0 puan (%71.7 → %67.7). "
        "Bu koşuda yanlış cevapların en benzer çeldiriciye gitme oranı %41.5'ten %46.2'ye yükselmiştir.")
    b.fig("sekil_4_02_ner_w2v.png", "NER ve NER+W2V istemlerinin özgün isteme göre doğruluk farkı (koşu bazında). "
          "\"Soru\": zenginleştirme hikâyeye, \"şık\": seçeneklere uygulanmıştır")

    # ---- 4.3 gürültü
    b.h("Gürültü Tabanı: Aynı İstemin Tekrarında Cevap Değişimi", 2)
    b.p("Bir yöntemin etkisinin yorumlanabilmesi için aynı istemin aynı modele yeniden sorulmasında cevabın ne sıklıkla "
        "değiştiği ayrıca ölçülmüştür (Şekil 4.3). Tez modellerinde aynı özgün istemin iki çekilişinde cevapların %6.0'ı "
        "[%95 GA 4.8, 7.3] değişmiş, doğruluk farkı " + M + "0.2 puan olmuştur. Değişim oranı modele göre %2.7 (Opus-4.5) ile "
        "%8.7 (Grok-4.7) arasında, zor sorularda ise %13.5 bulunmuştur. Pilot modellerde aynı istem tekrarında cevapların "
        "%22.5'i değişmiş ve doğruluk %53.8'den %48.8'e düşmüştür. G2'de yöntem bloğunun boş kaldığı (istemin B00 ile birebir "
        "aynı olduğu) 141 çiftte değişim %16.3 [7.8, 25.2], G3'te eşzamanlı aynı istem tekrarında %3.8 [1.4, 6.7] olmuştur.")
    b.fig("sekil_4_03_gurultu_tabani.png", "Aynı istemin tekrarında cevap değişim oranı: (a) tez modelleri, (b) deney koşulları")

    # ---- 4.4 Faz 1
    b.h("Faz 1: Genel Amaçlı Dilbilimsel Zenginleştirme", 2)
    b.p("Faz 1'de 40 soruluk, zor sorulara ağırlık verilmiş örneklemde iki pilot modelle yedi DDİ yöntemi (D04–D10), yalnız "
        "rehber cümle içeren kontrol koşulu (C01), rehber cümlesiz (-ng) varyantlar ve dönüm noktası yöntemi (D11) denenmiştir. "
        "B00 doğruluğu %53.8'dir. Bütün koşullarda Δ negatif bulunmuş, en küçük kayıp D04 ve D05'te ("
        + M + "5.0), en büyük kayıp D09'da (" + M + "13.8) ölçülmüştür (Şekil 4.4). Holm düzeltmesinden sonra hiçbir fark anlamlı değildir (en küçük düzeltilmiş p = 0.40).")
    b.fig("sekil_4_04_faz1_orman.png", "Faz 1 yöntemlerinin B00'a göre doğruluk farkı ve %95 güven aralığı (40 soru × 2 pilot model)")
    b.p("Veri seti bazında bütün yöntemler MORABLES'ta pozitif, diğer üç veri setinde negatif ya da sıfır sonuç vermiştir "
        "(Şekil 4.5). DDİ çıktısı içermeyen C01 de aynı örüntüyü göstermiştir (MORABLES +10, AnaloBench " + M + "20). "
        "Her hücre 10 cevaptan oluştuğundan 5 puanlık fark tek cevaba karşılık gelir. D11 zor katmanında B00 iki çekilişte "
        "%28.1 ve %18.8, D11 %15.6 bulunmuştur.")
    b.fig("sekil_4_05_faz1_veri_seti.png", "Faz 1'de veri seti bazında doğruluk farkı (puan; her hücre 10 cevap)", 13)

    # ---- 4.5 Faz D
    b.h("Faz D: Zor Sorularda Düşünce Zinciri Teşhisi", 2)
    b.p("Hataların hangi adımda oluştuğunu görmek için zor 35 soru altı tez modeline yapılandırılmış düşünce zinciri istemiyle "
        "(X01: öz → seçenek analizi → karar) sorulmuştur. X01 doğruluğu %12.4 (26/210), aynı sorularda özgün istem doğruluğu %6.0 "
        "bulunmuştur (Δ +5.2 [0.0, 11.1], Holm p = 1.0). 210 cevabın 163'ü (%78), özgün istemde çoğunluğun seçtiği yanlış "
        "seçenekle aynıdır (Şekil 4.6a).")
    b.p("Cevaplar bir LLM kodlayıcıyla hata türlerine ayrılmıştır (Şekil 4.6b); insan doğrulaması yapılmamıştır. 116 cevapta "
        "etiket şüphesi, 32 cevapta özün yanlış çıkarılması (S1), 13 cevapta doğru seçeneğin yanlış okunması (S2), 13 cevapta "
        "doğru seçenek görüldüğü hâlde başka seçeneğin tercih edilmesi (S4), 7 cevapta yüzeysel eşleşme (S3) kodlanmıştır. Soru "
        "düzeyinde 19 soruda etiket şüphesi \"evet\", 8 soruda \"belirsiz\", 8 soruda \"sağlam\" olarak değerlendirilmiştir.")
    b.fig("sekil_4_06_faz_d_cot.png", "Faz D: (a) düşünce zinciri cevaplarının dağılımı, (b) LLM kodlayıcıya göre hata türleri")

    # ---- 4.6 bağlaç
    b.h("Bağlaç Yöntemleri: Faz E, D15/D16 ve CDPE", 2)
    b.p("Zor 35 soruda bağlaç ve söylem ilişkisine dayalı sekiz koşul denenmiştir (Şekil 4.7). B00 doğruluğu beş modelli "
        "Faz E'de %6.3, üç modelli koşularda %4.8'dir. Δ değerleri " + M + "2.3 (D13-ng) ile +1.9 (D15-ng, [0.0, 4.8]) arasında "
        "kalmış ve bütün güven aralıkları sıfırı içermiştir. Cevapların %83–89'u B00 ile aynıdır. D15'in düzelttiği ve bozduğu "
        "sorular örtüşmüştür: aynı soru bir modelde düzelirken başka bir modelde bozulmuştur. Hiçbir modelin çözemediği soru "
        "sayısı B00'da 30/35, CDPE varyantlarında 31–32/35 bulunmuştur. D16'nın \"eş anlamlı bağlaç içeren seçeneğe öncelik\" "
        "kuralı ücretsiz ön kontrolde şans düzeyinde (%33; şans %35) kalmıştır.")
    b.fig("sekil_4_07_baglac_orman.png", "Bağlaç yöntemlerinin B00'a göre doğruluk farkı ve %95 güven aralığı (zor 35 soru)")

    # ---- 4.7 G0
    b.h("Faz G0: Mevcut Cevaplar Üzerinde Tarihsel Analizler", 2)
    b.p("Ana veri setindeki 12600 cevap üzerinde ücretsiz analizler yapılmıştır. Modeller arası uyuşma (Fleiss κ) BIG-bench'te "
        "0.88, ARN'de 0.75, AnaloBench'te 0.74 ve MORABLES'ta 0.71 bulunmuştur. Birden çok modelin yanıldığı sorularda yanlış "
        "cevapların en sık seçilen yanlış seçenekte toplanma oranı 0.87–0.90, şans beklentisi 0.54–0.60'tır (Şekil 4.8; ARN iki "
        "seçenekli olduğundan dışarıda bırakılmıştır).")
    b.fig("sekil_4_08_g0_yanlis_birlesmesi.png", "Yanlış cevapların tek bir yanlış seçenekte toplanma oranı: gözlenen ve şans beklentisi", 13)
    b.bullets([
        ("Literalizm. ", "Yanlış cevabın hikâyeye sözcük düzeyinde en benzer çeldirici olma fazlası +3.8 [" + M + "4.1, 12.1] puan "
         "(TF-IDF) bulunmuş; lemma, Jaccard ve bigram ölçülerinde de anlamlı fark gözlenmemiştir. MORABLES yanlışlarının %79'u "
         "partial_story (64) ve based_on_adjectives (53) çeldiricilerine gitmiştir; partial_story çeldiricisinin hikâyeyle sözcük "
         "benzerliği doğru dersinkinden düşüktür (0.018 ve 0.025)."),
        ("Anlatı öznitelikleri. ", "Uzunluk, olay sayısı, olumsuzluk, karşıtlık, zaman işareti ve bağımlılık derinliği gibi 14 "
         "öznitelik ile soru hata oranı arasındaki 70 ilişkinin hiçbiri Holm düzeltmesinden sonra anlamlı değildir."),
        ("Güç. ", "35 soru × 3 model tasarımında %80 güçle saptanabilir en küçük etki (MDE80) zor havuzda 8.4, tüm havuzda 6.3 "
         "puan hesaplanmıştır."),
    ])

    # ---- 4.8 G1 G2
    b.h("Faz G1 ve G2: Hedefli Anlatı Yöntemleri", 2)
    b.p("Faz G'de anlatının belirli bir yapısını hedefleyen yöntemler önceden kayıt altına alınan hipotezlerle sınanmıştır: "
        "amaç–sonuç (D18), kırılma noktası (D19), durum geçişi (D21), ilişkisel soyutlama (D22), hedefsiz yapı kontrolü (D24) ve "
        "soruya göre tek yöntem seçen uyarlanabilir yönlendirme (D25). G1 zor 35 soruda, G2 daha önce kullanılmamış 43 dengeli "
        "soruda yürütülmüştür (Şekil 4.9).")
    b.fig("sekil_4_09_g1_g2_orman.png", "Faz G1 ve G2'de hedefli yöntemlerin B00'a göre doğruluk farkı ve %95 güven aralığı")
    b.p("G1'de B00 doğruluğu %4.8'dir; Δ değerleri " + M + "1.9 (D19, D21, D22) ile +1.0 (D25, D24) arasında kalmıştır. "
        "Hedefli yöntemlerle hedefsiz kontrol D24 arasında fark gözlenmemiştir. G2'nin birincil hipotezi (H1: D25 > B00) "
        "desteklenmemiştir: Δ " + M + "0.8 [" + M + "5.4, 4.7], 6 düzelen / 7 bozulan. D22 G2'de +2.3 [" + M + "2.3, 7.0] "
        "vermiş, MORABLES alt grubunda +10.0 puan (n = 30) ölçülmüştür. Zorluk bandına göre G2 sonuçları Çizelge 4.3'te verilmiştir.")
    b.table("G2'de zorluk bandına göre B00 ve yöntem doğruluğu (%) ve farkı (puan)",
            ["Yöntem", "Kolay", "Orta", "Zor"],
            [["D25", "93.8 → 95.8 (+2.1)", f"52.1 → 45.8 ({M}6.2)", "18.2 → 21.2 (+3.0)"],
             ["D18", f"93.8 → 91.7 ({M}2.1)", f"52.1 → 47.9 ({M}4.2)", "18.2 → 27.3 (+9.1)"],
             ["D22", "93.8 → 95.8 (+2.1)", "52.1 → 56.2 (+4.2)", "18.2 → 18.2 (0.0)"]],
            widths=[2.5, 4.2, 4.2, 4.2])

    # ---- 4.9 G3
    b.h("Faz G3: D22'nin Bağımsız ve Önceden Kayıtlı Doğrulaması", 2)
    b.p("En umut verici aday olan D22, hiç kullanılmamış 152 soruda (ARN 50, MORABLES 90, AnaloBench 12) üç modelle, ön kaydı "
        "koşudan önce kayıt altına alınarak sınanmıştır (912 çağrı). Her iki önceden kayıtlı hipotez de doğrulanmamıştır (Çizelge 4.4).")
    b.table("G3 önceden kayıtlı hipotezlerinin sonuçları",
            ["Hipotez", "n", "B00 → D22 (%)", "Δ [%95 GA]", "Düzelen / bozulan", "Holm p"],
            [["H1: bütün sorular", "456", "75.7 → 76.1", f"+0.4 [{M}1.5, 2.4]", "10 / 8", "1.0"],
             ["H2: MORABLES", "270", "78.5 → 78.5", f"0.0 [{M}1.9, 2.2]", "4 / 4", "1.0"]],
            widths=[3.5, 1.2, 3.0, 3.3, 2.6, 1.6], font=9.5)
    b.p("Alt gruplar ve duyarlılık analizleri Şekil 4.10'da verilmiştir. D22 bloğunun üretildiği 82 soruda (246 çift) Δ +0.8 "
        "[" + M + "2.0, 4.1], bloğun boş kaldığı ve istemin B00 ile aynı olduğu 70 soruda (210 çift) 0.0 [" + M + "2.9, 2.4] "
        "bulunmuştur. 456 çiftin 337'si her iki koşulda doğru, 101'i her iki koşulda yanlış kalmış; 10 çift düzelmiş, 8 çift "
        "bozulmuştur. Tek bir soru (300007) dışarıda bırakıldığında Δ 0.0 [" + M + "2.0, 1.8], ana veri setiyle metin örtüşmesi "
        "olan 17 soru dışarıda bırakıldığında " + M + "0.2 [" + M + "2.2, 1.7] olmuştur. G2 ve G3 birleştirildiğinde "
        "(betimsel) Δ +0.9 [" + M + "1.0, 2.7] hesaplanmıştır.")
    b.fig("sekil_4_10_g3_dogrulama.png", "G3: (a) alt gruplarda ve duyarlılık analizlerinde doğruluk farkı, (b) B00 → D22 cevap geçişleri")

    # ---- 4.10 PUM
    b.h("Mekanizma Analizleri: İlişki Denetimi ve D27", 2)
    b.p("D22'nin modele gönderdiği ilişkilerin doğru olup olmadığı, G3 kayıtları üzerinde ve yeni model çağrısı yapılmadan "
        "denetlenmiştir (PUM 01). Gönderilen 154 ilişkinin 75'i doğru, 65'i yanlış, 14'ü belirsiz etiketlenmiştir (Şekil 4.11a). "
        "Etiketler kör yürütülen bir LLM denetimine aittir; insan doğrulaması yapılmamıştır.")
    b.p("Bütün ilişkileri yanlış olan 18 soruda (54 çift) Δ +5.6 (4 düzelen / 1 bozulan), bütün ilişkileri doğru olan 32 soruda "
        "(96 çift) 0.0 (2 / 2) bulunmuştur (Şekil 4.11b). D22'nin 7 kazanımının 5'i yanlış ilişki içeren sorularda gerçekleşmiştir. "
        "Llama-4-Scout'un 300007 sorusundaki B00 cevabında akıl yürütme A seçeneğini desteklerken son satırda C seçilmiştir.")
    b.fig("sekil_4_11_pum01_iliski_denetimi.png", "PUM 01: (a) gönderilen D22 ilişkilerinin denetim sonucu, (b) ilişki doğruluğuna göre G3 etkisi")
    b.p("Yanlış ilişkileri elemek için D22'nin üzerine anlam, rol/kip ve önem süzgeçleri ekleyen D27 (bağlama duyarlı ilişkisel "
        "soyutlama) geliştirilmiş, ardından aşırı süzme sorununu gidermek için 1.1.0 adayları hazırlanmıştır (PUM 02). Bu ölçümler "
        "G3'ün geliştirme verisi olarak kullanıldığı ön etiketlere dayanır ve bağımsız kanıt değildir (Şekil 4.12). D27 1.0.0 doğru ve "
        "merkezi ilişkilerin %42'sini korumuş, yanlış ilişkilerin %69'unu elemiştir. Birleşik aday D27v11'de koruma oranı 0.79 "
        "[0.66, 0.91], eleme oranı 0.69 [0.59, 0.80] olmuş; değişmeden tutulan yanlış ilişki sayısı 17'den 7'ye inmiştir. D27 için "
        "doğruluk deneyi yapılmamıştır.")
    b.fig("sekil_4_12_pum02_d27.png", "PUM 02: D27 varyantlarında (a) doğru ve merkezi ilişkiyi koruma, (b) yanlış ilişkiyi eleme oranı. "
          "Dikey çizgiler önceden belirlenen kabul hedefleridir")
    b.p("Ham cevapların taranmasında bir ayrıştırma farkı (100782, Llama-4-Scout, D22: resmi şık B, son açık cevap satırı A) ve "
        "Llama-4-Scout cevaplarında akıl yürütmenin son paragrafı ile son seçeneğin çeliştiği 10 durum bulunmuştur. Resmi "
        "cevaplar değiştirilmemiştir.")

    # ---- 4.11 toplu
    b.h("Bütün Değerlendirmelerin Karşılaştırılması", 2)
    b.p("32 değerlendirmenin tamamı Şekil 4.13'te tek eksende gösterilmiştir. Hiçbir değerlendirmede yöntem, B00'ı Holm "
        "düzeltmesinden sonra anlamlı biçimde geçmemiştir. Gruplara göre özet Çizelge 4.5'te verilmiştir.")
    b.fig("sekil_4_13_toplu_orman.png", "Bütün değerlendirmelerde B00'a göre doğruluk farkı ve %95 güven aralığı (32 değerlendirme)", 14.5)
    b.table("Değerlendirme gruplarının özeti",
            ["Grup", "Değerlendirme", "En iyi Δ", "En kötü Δ", "Anlamlı (Holm)"],
            [["Faz 1 genel (pilot; C01, -ng ve D11 dahil)", "13", f"{M}5.0", f"{M}13.8", "0"],
             ["Faz D düşünce zinciri", "1", "+5.2", "—", "0"],
             ["Bağlaç (E, D15/D16, CDPE)", "8", "+1.9", f"{M}2.3", "0"],
             ["Faz G hedefli (G1 6, G2 3, G3 1)", "10", "+2.3", f"{M}1.9", "0"],
             ["Toplam", "32", "", "", "0"]],
            widths=[6.0, 2.6, 2.0, 2.0, 2.6])

    # =====================================================================  5. TARTIŞMA VE SONUÇ
    b.clear_chapter("TARTIŞMA VE SONUÇ")
    b.chap = 5
    b.p("Bu bölümde bulgular önce kendi aralarında değerlendirilmiş, ardından literatürle karşılaştırılmış ve sonuçlar "
        "araştırma sorularına göre özetlenmiştir.")

    b.h("Bulguların Genel Değerlendirmesi", 2)
    b.p("Tezin sorusu, kural tabanlı DDİ yöntemleriyle isteme dilbilimsel bilgi eklemenin güçlü büyük dil modellerinin soyut "
        "anlatı anlama başarısını artırıp artırmadığıdır. Dört veri setinde, üç ile altı model arasında, genel amaçlı, bağlaç tabanlı "
        "ve hedefli olmak üzere üç yöntem ailesinden toplam 32 değerlendirme yapılmıştır. Hiçbiri B00'ı istatistiksel olarak anlamlı "
        "biçimde geçmemiştir. En umut verici aday olan D22, önceden kayıtlı ve bağımsız 152 soruluk testte +0.4 puan [" + M +
        "1.5, 2.4] vermiştir. G2 ve G3'ün birleşik tahmininde (+0.9 [" + M + "1.0, 2.7]) güven aralığının üst sınırı 2.7 puandır; "
        "gerçek bir etki varsa bile bu büyüklüğü aşması beklenmemektedir.")
    b.p("Sonuç \"etki yok\" biçiminde değil, \"ölçülebilir bir etki gözlenmedi ve olası etkinin üst sınırı küçük\" biçiminde "
        "okunmalıdır. Bulgu, kural tabanlı ve küçük modelli çözümleyicilerle üretilen bilgiye ilişkindir; DDİ'nin hiçbir koşulda "
        "işe yaramayacağı anlamına gelmez.")

    b.h("Yanıltıcı Kazanımlar: Seçim Etkisi, Taban–Tavan Asimetrisi ve Kazananın Laneti", 2)
    b.p("Deneylerin ilerleyen aşamalarında birkaç kez umut verici görünen sonuçlar elde edilmiş, ancak bu sonuçlar bağımsız "
        "tekrarda kaybolmuştur. Bunun üç ortak açıklaması vardır.")
    b.bullets([
        ("Seçim etkisi ve ortalamaya dönüş. ", "Zor 35, özgün doğruluğu %20 ve altında olan sorulardan seçilmiştir. Bir soruyu zor "
         "olarak seçmek, o çekilişteki şanssız cevapları da seçmek demektir. Aynı soru hangi istemle sorulursa sorulsun doğruluk "
         "kendiliğinden yükselir. X01'deki %6.0 → %12.4 artışın bir kısmı ve Faz 1 zor katmanında aynı B00'ın iki çekilişte %28.1 "
         "ve %18.8 çıkması bu etkiyle uyumludur. G1'de eşzamanlı yeni B00 çekildiğinde eski ve yeni B00 arasındaki fark 0.0 "
         "olmuş, yöntemlerin kazancı kaybolmuştur."),
        ("Taban–tavan asimetrisi. ", "Doğruluğu düşük bir soruda gürültü çoğunlukla yukarı, doğruluğu yüksek bir soruda aşağı "
         "yönde etki edebilir. Bu nedenle etkisiz bir müdahale bile zor sorularda \"düzeltiyor\", kolay sorularda \"bozuyor\" gibi "
         "görünür. G2'de D18'in zor bantta +9.1, orta bantta " + M + "4.2 vermesi ve D25'in zor bantta +3.0, orta bantta "
         + M + "6.2 vermesi bu örüntüye uymaktadır (Şekil 5.1)."),
        ("Kazananın laneti. ", "G2'de D22'nin MORABLES'taki +10.0 puanı 30 gözleme, yani yaklaşık 3 net cevaba dayanmaktadır. "
         "Çok sayıda (yöntem × veri seti × zorluk × model) hücresinden en iyisi seçildiğinde, gerçek etki sıfır olsa da birinin büyük "
         "çıkması beklenir. Üç kat büyük bağımsız MORABLES örnekleminde sonuç 0.0 [" + M + "1.9, 2.2] olmuştur."),
    ])
    b.fig("sekil_5_01_zorluk_bandi.png", "G2'de zorluk bandına göre doğruluk farkı. Parantez içinde bandın B00 doğruluğu verilmiştir", 13)

    b.h("Yöntem Ailelerinin Karşılaştırılması", 2)
    b.p("Yöntem aileleri; ekledikleri bilgi, uzunlukları ve sonuçları açısından Çizelge 5.1'de karşılaştırılmıştır.")
    b.table("Yöntem ailelerinin karşılaştırması",
            ["Aile", "Eklenen bilgi", "Modeller", "Δ aralığı", "Gözlem"],
            [["Genel amaçlı (D04–D10, D11)", "Üst kavram, anlam ayrımı, bağımlılık, rol, söylem, dönüm noktası", "2 pilot",
              f"{M}13.8 … {M}5.0", "Uzun ve yoğun bloklar en çok kaybettirdi; C01 de aynı örüntüyü verdi"],
             ["Düşünce zinciri (X01)", "Yapılandırılmış akıl yürütme talimatı", "6 tez", "+5.2", "Cevapların %78'i aynı yanlış"],
             ["Bağlaç (D08-ng, D13–D16, CDPE)", "Bağlaç, söylem ilişkisi, eş anlamlılar", "3–5 tez",
              f"{M}2.3 … +1.9", "Cevapların %83–89'u B00 ile aynı"],
             ["Hedefli anlatı (D18–D25)", "Amaç–sonuç, kırılma, durum geçişi, ilişki, yönlendirme", "3 tez",
              f"{M}1.9 … +2.3", "Hedefsiz kontrol D24'ten farklı değil"],
             ["Bağımsız doğrulama (G3 D22)", "İlişkisel soyutlama", "3 tez", "+0.4", "Fallback grubu ile aynı (0.0)"]],
            widths=[3.4, 4.0, 1.6, 2.2, 4.0], font=9)
    b.p("Karşılaştırmada üç örüntü öne çıkmaktadır. Birincisi, pilot modellerde görülen büyük kayıplar (" + M + "5 ile " + M +
        "14 puan) güçlü tez modellerinde ±2 puana inmiştir; güçlü modeller eklenen bloğu büyük ölçüde görmezden gelmekte ve "
        "cevapların %84–95'ini değiştirmemektedir. İkincisi, yöntemlerin B00'dan farklı cevap verme oranı, aynı istemin kendi "
        "tekrarındaki değişim oranıyla aynı büyüklüktedir (G2'de %12–16 ve %16.3; G3'te yaklaşık %5 ve %3.8). Üçüncüsü, hedefli "
        "yöntemler hedefsiz yapı kontrolünden (D24) ve NLP içermeyen istem değişikliğinden (C01) ayrışmamıştır.")

    b.h("Neden Hiçbir Yöntem B00'ı Geçemedi?", 2)
    b.bullets([
        ("Eklenen bilgi modelin zaten çıkardığı bilgidir. ", "Varlık, sözcük türü, bağımlılık, eş anlamlılık, bağlaç ve olay sırası; "
         "güçlü modellerin metni okurken içsel olarak temsil ettiği katmanlardır. Kullanılan spaCy küçük modeli ve elle yazılmış "
         "sözlükler bu modellerden zayıf çözümleyicilerdir. Ekleyebildikleri en iyi bilgi gereksiz, en kötüsü hatalı bilgidir. "
         "D22'nin gönderdiği ilişkilerin %42'sinin (65/154) yanlış bulunması bunu doğrudan göstermektedir."),
        ("Hatalar dil yüzeyinde değil, yorum düzeyindedir. ", "Yanlışlar aynı çeldiricide toplanmakta (0.87–0.90), sözcük "
         "benzerliği ve 14 anlatı özniteliğiyle açıklanamamaktadır. Düşünce zinciri bile cevapların %78'ini değiştirmemiştir. "
         "Model, doğru yapıyı gördüğü hâlde aynı seçeneği seçmektedir (S4)."),
        ("Bilgi vermek akıl yürütmeyi değiştirmez. ", "Bilgi bloğu, modelin kararını belirleyen öncülü (hangi dersin \"doğru\" "
         "sayılacağı) değiştirmemektedir. Analojinin zor kısmı ilişkiyi görmek değil, hangi ilişkinin merkezi olduğuna karar "
         "vermektir. D22 bütün ilişkileri eşit ağırlıkla vermiştir."),
        ("Etiket belirsizliği. ", "Zor 35'in 19'unda LLM kodlayıcıya göre modelin seçimi en az altın cevap kadar savunulabilirdir. "
         "Etiket tartışmalıysa hiçbir yöntem \"doğru\" cevaba götüremez. Bu iddia insan denetimiyle henüz doğrulanmamıştır."),
        ("İstatistiksel güç. ", "Tasarımların saptayabildiği en küçük etki 3.5–8.4 puandır. Gerçek etki 1–2 puan düzeyindeyse bu "
         "ölçeklerde görünmez; G3 bu nedenle büyük örneklemle tasarlanmıştır."),
    ])

    b.h("Literatürle Karşılaştırma", 2)
    b.p("Bulgular literatürdeki birkaç gözlemle uyumludur. Düşünce zinciriyle istem vermenin çok adımlı akıl yürütme "
        "görevlerinde başarımı artırdığı bildirilmiştir " + c("wei2022b", "suzgun2023") + ". Bu çalışmada yapılandırılmış "
        "düşünce zinciri zor sorularda +5.2 puan vermiş, ancak güven aralığı sıfıra dayanmış ve cevapların %78'i özgün istemdeki "
        "çoğunluk yanlışıyla aynı kalmıştır. Soyut anlatı görevlerinde hatanın akıl yürütme adımlarının eksikliğinden çok, "
        "seçeneklerden hangisinin \"ders\" sayılacağına ilişkin yorumdan kaynaklandığı görülmektedir.")
    b.p("İstemin anlamı değiştirmeyen biçim özelliklerine bile duyarlı olduğu gösterilmiştir " + c("sclar2024") + ". Bu "
        "çalışmada DDİ çıktısı içermeyen rehber cümle kontrolü (C01), DDİ yöntemleriyle aynı büyüklükte ve aynı yönde değişim "
        "üretmiştir; G2'de yöntemlerin B00'dan farklı cevap verme oranı da aynı istemin kendi tekrarındaki değişimle aynı "
        "düzeydedir. Bu durum, bilgi bloğunun etkisinin biçim etkisinden ayrıştırılamadığını göstermektedir.")
    b.p("MORABLES'ı tanıtan çalışmada, büyük modellerin dersi gerçek ahlaki çıkarımdan çok hikâye olaylarıyla tema eşleştirmesine "
        "dayanarak bulabildiği ileri sürülmüştür " + c("marcuzzo2025") + ". Bu çalışmada MORABLES yanlışlarının %79'unun hikâyenin "
        "bir alt olayından çıkan ders ve sıfatlara dayanan ders çeldiricilerine gitmesi bu yorumla tutarlıdır; ancak yüzeysel "
        "sözcük benzerliği yanlışları açıklamamaktadır. AnaloBench'te uzun hikâyelerin modeller için daha zor olduğu bildirilmiştir "
        + c("ye2024") + "; bu çalışmada da en düşük özgün doğruluk AnaloBench'te (%71.1) ölçülmüştür. BIG-bench görevinde ise "
        "ortalama doğruluk %89.5 ve modeller arası uyuşma 0.88'dir. Bu, yaşlanan veri setlerinin üst sıradaki modelleri "
        "ayırt edemez hâle geldiği gözlemiyle " + c("akhtar2026") + " uyumludur ve iyileştirme için sınırlı bir pay bırakmaktadır.")
    b.p("Küçük alt gruplarda görülen büyük etkilerin bağımsız tekrarda kaybolması (G2'de MORABLES +10.0, G3'te 0.0), düşük güçlü "
        "çalışmalarda anlamlı bulunan etkilerin şişirilmiş olmasına ilişkin uyarılarla " + c("ioannidis2005", "button2013") +
        ", zor sorularda ortaya çıkan kendiliğinden artış ise ortalamaya dönüşle " + c("barnett2005") + " örtüşmektedir. Bu "
        "nedenle çalışmada ön kayıt ve bağımsız doğrulama kümesi kullanılmıştır " + c("nosek2018") + ".")

    b.h("Sınırlılıklar", 2)
    b.bullets([
        "Faz G'de üç model (GPT-5.2, Llama-4-Scout, DeepSeek-R1) kullanılmış; Opus-4.5, Gemini-2.5-Pro ve Grok bu aşamada yer almamıştır.",
        "DDİ yöntemleri spaCy küçük modeli ve elle yazılmış sözlüklerle uygulanmıştır. Sonuçlar kural tabanlı DDİ için bir alt sınır niteliğindedir.",
        "Zor 35 küme birçok fazda yeniden kullanılmıştır. G3'te BIG-bench sorusu yer almamış, AnaloBench'ten yalnız 12 bağımsız soru bulunabilmiştir.",
        "Etiket şüphesi ve ilişki denetimi LLM kodlayıcılara dayanmaktadır; insan denetimi tamamlanmamıştır.",
        "Model sürümleri sağlayıcı tarafında sabitlenememiştir; sıcaklık 0 istenmesine karşın aynı istemin tekrarında cevaplar değişmiştir.",
        "Çalışma İngilizce, çoktan seçmeli görevlerle sınırlıdır; açık uçlu yorum ve Türkçe anlatılar incelenmemiştir.",
    ])

    b.h("Sonuç ve Öneriler", 2)
    b.p("Bu çalışmada, kural tabanlı DDİ yöntemleriyle isteme eklenen dilbilimsel ve anlatısal yapı bilgisinin güçlü BDM'lerin "
        "soyut anlatı anlama doğruluğuna etkisi sınanmıştır. Araştırma sorularına verilen cevaplar şunlardır. AS1: Genel amaçlı "
        "zenginleştirme doğruluğu artırmamış; pilot modellerde " + M + "5 ile " + M + "14 puan, tez modellerinde NER ve NER+W2V "
        "için " + M + "4 ile +0.3 puan arasında fark gözlenmiştir. AS2: Hedefli anlatı yöntemleri temel istemden ayrışmamış; "
        "en umut verici yöntem (ilişkisel soyutlama) önceden kayıtlı bağımsız testte +0.4 [" + M + "1.5, 2.4] puan vermiştir. "
        "AS3: Hatalar sistematiktir, aynı yanlış seçenekte birleşmekte ve yüzeysel sözcük benzerliğiyle ya da anlatı "
        "öznitelikleriyle açıklanamamaktadır; zor soruların bir kısmında etiketin kendisi tartışmalıdır. AS4: Gözlenen kazanımlar "
        "gürültü tabanından ayırt edilememiştir; aynı istemin tekrarında cevapların %3.8–%22.5'i değişmiştir.")
    b.p("Bu bulgular, soyut anlatı anlamada güçlü BDM'lerin hatasının dil yüzeyindeki bilgi eksikliğinden değil, yorum "
        "düzeyindeki seçimden kaynaklandığını ve kural tabanlı yapı bilgisinin bu seçimi değiştirmediğini göstermektedir. "
        "Ayrıca istem müdahalelerinin değerlendirilmesinde gürültü tabanının ölçülmesi, kontrol koşullarının kullanılması ve "
        "bağımsız doğrulamanın gerekli olduğu ortaya konmuştur.")
    b.p("Gelecek çalışmalar için şunlar önerilmektedir: (i) etiket şüphesi taşıyan soruların insan tarafından denetlenmesi; "
        "(ii) bilgi etkisini biçim etkisinden ayırmak için önceden kaydı hazırlanan B00 / F01 (nötr biçim kontrolü) / D27 "
        "deneyinin yürütülmesi; (iii) öğrenilmiş anlamsal çözümleyicilerin, açık uçlu görevlerin ve Türkçe anlatıların "
        "denenmesi; (iv) istem değerlendirmelerinde gürültü tabanının standart olarak raporlanması.")

    # ---------------- KAYNAKLAR
    kp = next(p for p in b.doc.paragraphs if p.style.style_id == "NumaraszBlmBalSolaYasl" and p.text.strip() == "KAYNAKLAR")
    el = kp._p.getnext()
    while el is not None:
        sty = el.find(qn("w:pPr") + "/" + qn("w:pStyle")) if el.tag == qn("w:p") else None
        if sty is not None and sty.get(qn("w:val")) in ("NumaraszBlmBalSolaYasl", "NumaraszBlmBal"):
            break
        if el.tag == qn("w:p") and el.find(qn("w:pPr")) is not None and el.find(qn("w:pPr")).find(qn("w:sectPr")) is not None:
            break
        nxt = el.getnext()
        b.body().remove(el)
        el = nxt
    b.anchor = el
    keys = sorted(T.CITED, key=lambda k: ([s.casefold() for _, s in T.REFS[k]["yazarlar"]], T.REFS[k]["yil"]))
    print("kaynak sayısı:", len(keys))
    for r in (T.ref_text(k) for k in keys):
        par = b.p(r, style="TezMetin15")
        par.paragraph_format.first_line_indent = Cm(-1)
        par.paragraph_format.left_indent = Cm(1)

    T.ekler_simgeler(b)
    b.update_fields_on_open()
    b.doc.save(out)
    print("yazıldı:", out)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
