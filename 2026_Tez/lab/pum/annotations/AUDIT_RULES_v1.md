# D22 ilişki denetimi — kurallar ve kayıt (v1, 2026-12-20)

Bu dosya, denetim etiketleri **G3 sonuçlarıyla (doğru şık, model cevabı, değişim yönü) birleştirilmeden ÖNCE**
commit edildi. Birleştirme `lab.pum.cli run` ile ve bu dosyanın commit'inden sonra yapıldı. Hash'ler aşağıda.

## Kapsam
- PG3-20261219-012853 deneyinde D22 bloğu gönderilen **82 sorunun 160 ilişki adayı**: 154'ü gönderildi,
  5'i `max_relations` sınırı, 1'i tekrar nedeniyle gönderilmedi. Gönderilmeyenler de denetlendi ama ayrı
  gösterilir.
- Kimlik: `relation_id = G3-<soru>-R<sıra>`. D22 1.0.0 deterministik aday sırasıdır.

## Üç ayrı katman (sütunlar karışmaz)
| Katman | Sütunlar | Kim | Kaynak |
|---|---|---|---|
| Otomatik kural işaretleri | `auto_flags` | `lab.pum.d22_audit.auto_flags` (kod) | yalnız bağımlılık ağacı, WordNet, Lesk |
| Araştırma amaçlı nitel yorum | `qual_*` | 3 bağımsız Claude alt ajanı (kör) | `d22_g3_relation_audit_v1.csv` |
| İnsan doğrulaması | `human_*` | tez yazarı / danışman | `Data_export/pum/human_decisions/d22_g3_relations.csv`. Boş bırakıldı; sonraki koşularda korunur. |

## Körlük
- Nitel denetçilere yalnız `d22_g3_annotator_packet_v1.json` verildi: anlatı, kaynak cümle, kaynak yan cümle,
  fiil, ilişki satırı, argüman anlamları ve gönderildi mi bilgisi.
- **Verilmeyenler:** seçenekler, doğru şık, model cevapları, değişim yönü, otomatik işaretler. Denetçilerin
  depodaki başka dosyaları okuması ve web kullanması yasaklandı.
- 160 ilişki, aynı anlatı tek denetçide kalacak şekilde 3 pakete bölündü: 53 / 44 / 63 ilişki.
- **Tam körlük iddia edilmez:**
  - Ana oturum (Claude), G3'ün toplu sonuçlarını önceden biliyordu: +0,4 puan, 10/8.
  - `pum_prompt/01_D22_D27.md` bazı vakaları adıyla anıyor: 300007, 100373, 200118, 200266, 200311, 200447, 200422.
  - Kod yazarı lie/manage/find/lose örneklerini biliyordu.
  - Alt ajanlar bunları görmedi. Ama denetim yönergesindeki örnekler ("lying on the grass", "managed the shop",
    "found a lion", "lost his footing") bu bilgiden türetildi.

## Kod kitabı
- **qual_semantic** ∈ {doğru, yanlış, belirsiz}. Satır, anlatının o noktada söylediğini sadakatle temsil
  ediyor mu? Bakılan beş nokta:
  1. bağlamda fiil anlamı,
  2. rol ve yön (edilgen dahil),
  3. zamirin göndergesi,
  4. olumsuzluk ve kapsamı,
  5. kip ve inanç: umut, plan, inanç, alıntı ya da gerçekleşmemiş niyet etiketsiz olgu gibi sunulmamalı.

  Eksik ama yanıltmayan ilişki "doğru" sayılır; eksiklik gerekçeye yazılır. **Belirsiz başarı sayılmaz.**
- **qual_error_code:** yanlış ya da belirsizde zorunlu, doğruda boş. Tek birincil kod seçilir:
  `çok_anlamlı_fiil`, `rol_yön`, `zamir`, `kapsam_olumsuzluk`, `kip_inanç`, `deyim`, `eksik_argüman`, `diğer`.
- **qual_importance** ∈ {merkezi, ikincil, ilgisiz, belirsiz}. Doğruluktan bağımsız olarak, ilişkinin işaret
  ettiği olayın anlatının ana noktası ya da sonucu için önemi.
- **qual_rationale:** Türkçe, metinden alıntıyla iki kararın dayanağı.

## Kayıt
| Dosya | SHA-256 |
|---|---|
| `d22_g3_annotator_packet_v1.json` | `67547bfee0131117e0cf23843b5b9d0013c2eda63d921023d3a957d56aeda575` |
| `d22_g3_relation_audit_v1.csv` | `3d184050eeeeb1c290cb0da0d74ec5d56061e4d49a82bdb651263cfd627da69d` |

Dağılım (yalnız betimsel, sonuçlarla birleştirilmeden önce):
- **qual_semantic:** doğru 80 · yanlış 66 · belirsiz 14.
- **qual_error_code:** çok_anlamlı_fiil 30 · rol_yön 19 · kip_inanç 14 · kapsam_olumsuzluk 7 · deyim 6 · eksik_argüman 4.
- **qual_importance:** merkezi 78 · ikincil 78 · ilgisiz 4.

## Bilinen sınırlılıklar
- Her ilişkiyi tek denetçi etiketledi; denetçiler arası uyum (κ) ölçülmedi.
- Denetçiler aynı model ailesinden. İnsan doğrulaması yapılmadı; `human_*` sütunları boş.
- Etiketler LLM yargısıdır, tez kanıtı olarak kullanılmadan önce insan denetimi gerekir.
