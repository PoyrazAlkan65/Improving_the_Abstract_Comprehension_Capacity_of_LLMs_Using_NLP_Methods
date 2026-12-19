# Faz G6 — NLP çıkarım kalitesi ve önizleme (ücretsiz)

Kaynak: `python -m lab.phaseg.quality` (API yok, DB'ye yazma yok). Nicel ölçümler 400 sorunun tamamında yalnız metinden hesaplandı. **Nitel örnekler yalnız geliştirme havuzundan** (daha önce lab'da kullanılmış 74 soru) seçildi; G2/G3 adayları yöntem geliştirmede gözle incelenmedi. İnsan doğrulaması olmayan çıkarımlara 'doğru' etiketi verilmedi. Aşağıdaki tablo yalnız otomatik denetlenebilen özellikleri gösteriyor. **Kapsam tek başına kalite göstergesi değildir.**

## Kalite tablosu

| Yöntem | Kapsam (400) | Zor 35 | Fallback | Ort. öğe | Ort. ek token (maks) | Süre (ms) | Determinizm | Kaynakta bulunmayan alıntı | Olumsuzluk korunumu | Gözlenen hatalar / not | Öneri |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D17 | %30,8 | 7/35 | %69,2 (no_person_name 234, no_reliable_person_name 26) | 1,40 | -0,1 (0) | 40,66 | %100,0 | 0/0 | — | atlanan güvenilmez ad 11, tutarlılık hatası 0 | Kapsam düşük (%31; zor 35'te 7). MORABLES'ta karakterler hayvan / unvan olduğu için neredeyse hiç uygulanmıyor. Tek başına pilot için önerilmez; D25 içinde kalabilir. |
| D17-sup | %30,8 | 7/35 | %69,2 (no_person_name 234, no_reliable_person_name 26) | 1,40 | 194,3 (533) | 0,31 | %100,0 | 3/37 | — | atlanan güvenilmez ad 11, tutarlılık hatası 0 | D17 ile aynı kapsam; anlatının tamamını tekrarladığı için ek token çok yüksek (ort. ≈ 194). Pilot için önerilmez. |
| D18 | %50,8 | 18/35 | %49,2 (no_goal 197) | 1,38 | 53,6 (81) | 4,00 | %100,0 | 1/565 | 15/17 | — | Kapsam %51 (zor 35'te 18). Gerçekleşme durumu çoğunlukla UNKNOWN (muhafazakâr). Olumsuzluk %87. Aday (S1). |
| D19 | %50,8 | 18/35 | %49,2 (no_pivot 197) | 1,00 | 61,6 (79) | 0,70 | %100,0 | 5/428 | 119/121 | — | Kapsam %51 (zor 18/35). Tek kırılma noktası, olumsuzluk %98. D11 ile benzer bilgi veriyor ve D11 işe yaramadı. Düşük öncelik. |
| D20 | %16,0 | 6/35 | %84,0 (no_temporal_relation 256, no_temporal_inversion 80) | 1,00 | 49,8 (79) | 0,12 | %100,0 | 0/173 | 6/6 | ters çevrilme 73, çelişki 0 | Kapsam %16 (zor 6/35). Yalnız ters çevrilmede devreye giriyor ve çelişki 0. Zor kümede etkisi istatistiksel olarak ölçülemez; S4 için ayrı, zaman ağırlıklı örneklem gerekir. |
| D21 | %54,8 | 17/35 | %45,2 (no_state_transition 181) | 1,57 | 37,7 (79) | 0,11 | %100,0 | 1/359 | 2/2 | — | Kapsam %55 (zor 17/35). İki durumlu (başlangıç + sonuç) geçiş nadir; çoğu satır yalnız eylem + boyut. Aday (D26 bileşeni). |
| D22 | %51,2 | 16/35 | %48,8 (no_relation 195) | 1,71 | 26,3 (77) | 0,11 | %100,0 | 0/63 | 54/54 | — | Kapsam %75 (zor 27/35), ek token düşük (ort. 33), olumsuzluk %99. Mevcut yöntemlerden en farklı bilgi (ilişkisel soyutlama). **Güçlü aday.** |
| D23 | %1,0 | 1/35 | %99,0 (no_explicit_counter_expectation 396) | 1,00 | 43,2 (53) | 0,08 | %100,0 | 0/8 | 1/1 | — | Kapsam %1 (zor 1/35): açık beklenti cümlesi çok nadir. Pilot için anlamsız; D18 içinde 'NOT_ACHIEVED' olarak zaten var. |
| D24 | %99,8 | 35/35 | %0,2 (too_few_events 1) | 12,15 | 80,5 (96) | 0,86 | %100,0 | 0/0 | 295/298 | — | Kapsam %100, ek token yüksek (ort. 80,5). Yoğun annotation, Faz 1'de (D09/D10) zarar vermişti. Kontrol koşulu olarak değerli, ana aday değil. |
| D25 | %69,8 | 26/35 | %30,2 (no_rule_fired 121) | 1,00 | 54,2 (81) | 1,30 | %100,0 | 2/614 | — | — | Kapsam %77 (zor 28/35, 7'si B00'a dönüyor), soru başına tek yöntem, kural izi kayıtlı. Tezin özgün katkı adayı. **Güçlü aday.** |
| D26 | %83,0 | 29/35 | %17,0 (all_components_empty 68) | 1,89 | 69,2 (121) | 0,74 | %100,0 | 2/893 | — | — | Pilotta kapalı. Kapsam %90, ek token ort. 73. Bireysel pilotlardan sonra ablation (x18/x21/x22) ile değerlendirilmeli. |
| D26-x18 | %71,8 | 24/35 | %28,2 (all_components_empty 113) | 1,48 | 50,9 (118) | 0,47 | %100,0 | 1/420 | — | — | — |
| D26-x21 | %72,0 | 24/35 | %28,0 (all_components_empty 112) | 1,42 | 57,5 (121) | 0,53 | %100,0 | 1/605 | — | — | — |
| D26-x22 | %78,2 | 27/35 | %21,8 (all_components_empty 87) | 1,35 | 60,5 (121) | 0,54 | %100,0 | 2/871 | — | — | — |

Notlar:
- 'Kaynakta bulunmayan alıntı': bloktaki tırnaklı metnin kelimeleri kaynakta aynı sırayla geçmiyor. 1–5 vaka, spaCy cümle bölme / tırnak içi konuşma sınırı kaynaklı. Uydurma bilgi değil, birleştirme kusuru.
- 'Olumsuzluk korunumu': çıkarılan bir aralık olumsuzlanmış bir olay fiilini içeriyorsa, aynı aralıkta olumsuzluk işaretinin bulunma oranı. D22'de olumsuz olaydan üretilen ilişkinin 'NOT' ile yazılma oranı.
- Geliştirme sırasında bulunup düzeltilen hatalar: spaCy Token kimlik karşılaştırması (sonsuz döngü); NER kapsam taşması ('John apologized' → PERSON); 'She suspected that X' içeriğinin gerçek olay sayılması (→ 'reported' kipliği); 'only to X' kalıbının amaç sayılması; 'didn't want to X' kalıbının amaç sayılması; xcomp zinciri üzerinden yanlış özne devralma; 'in/at/from + Ad' yer adlarının kişi gibi anonimleştirilmesi. Hepsi için birim test eklendi.

## D25 yönlendirme dağılımı

| Seçilen | 400 soru | zor 35 |
|---|---|---|
| D19 | 131 | 12 |
| B00 | 121 | 9 |
| D20 | 64 | 6 |
| D18 | 30 | 4 |
| D21 | 21 | 0 |
| D22 | 20 | 2 |
| D17 | 13 | 2 |

Kural sırası (yapılandırılabilir, henüz DONDURULMADI): zaman ters çevrilmesi → D20; açık amaç + bilinen durum → D18; iki durumlu geçiş → D21; güvenilir kırılma → D19; ≥ 2 kişi adı → D17; ≥ 2 ilişki → D22; aksi B00. Karar girdisi yalnız `narrative_core.features(text)` ve aday yöntemin fallback durumu.

Zor 35 soruda yönlendirme izi (karar girdileri):

| Soru | Seçilen | Kural | ters çevrilme | durumlu amaç | iki durumlu geçiş | kişi | ilişki |
|---|---|---|---|---|---|---|---|
| BB-064 | D17 | high_entity_density | 0 | 0 | 0 | 2 | 1 |
| ARN-0089 | D18 | explicit_goal_and_outcome | 0 | 1 | 0 | 0 | 2 |
| MOR-0057 | B00 | — | 0 | 0 | 0 | 1 | 0 |
| ANB-0035 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 0 |
| BB-085 | D18 | explicit_goal_and_outcome | 0 | 1 | 0 | 0 | 0 |
| ARN-0319 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 2 |
| MOR-0159 | B00 | — | 0 | 0 | 0 | 0 | 0 |
| ANB-0047 | D20 | reliable_temporal_inversion | 1 | 0 | 0 | 1 | 0 |
| BB-087 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 0 |
| ARN-0351 | D20 | reliable_temporal_inversion | 1 | 0 | 0 | 0 | 1 |
| MOR-0166 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 3 |
| ANB-0063 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 3 |
| ARN-0690 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 2 |
| MOR-0224 | B00 | — | 0 | 0 | 0 | 0 | 0 |
| ANB-0080 | D20 | reliable_temporal_inversion | 1 | 1 | 1 | 1 | 2 |
| ARN-1095 | B00 | — | 0 | 0 | 0 | 0 | 0 |
| MOR-0459 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 3 |
| ANB-0107 | B00 | — | 0 | 0 | 0 | 1 | 0 |
| MOR-0464 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 0 |
| ANB-0111 | B00 | — | 0 | 0 | 0 | 0 | 0 |
| MOR-0470 | B00 | — | 0 | 0 | 0 | 0 | 1 |
| ANB-0114 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 3 | 1 |
| MOR-0473 | D22 | reliable_relational_structure | 0 | 0 | 0 | 0 | 3 |
| ANB-0186 | D22 | reliable_relational_structure | 0 | 0 | 0 | 0 | 2 |
| MOR-0558 | D18 | explicit_goal_and_outcome | 0 | 1 | 0 | 0 | 0 |
| ANB-0205 | B00 | — | 0 | 0 | 0 | 0 | 1 |
| MOR-0580 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 0 |
| ANB-0258 | D17 | high_entity_density | 0 | 0 | 0 | 2 | 0 |
| MOR-0623 | D18 | explicit_goal_and_outcome | 0 | 1 | 0 | 0 | 0 |
| ANB-0274 | D20 | reliable_temporal_inversion | 1 | 0 | 0 | 0 | 0 |
| MOR-0695 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 0 |
| ANB-0279 | D19 | reliable_narrative_pivot | 0 | 0 | 0 | 0 | 1 |
| ANB-0282 | B00 | — | 0 | 0 | 0 | 1 | 0 |
| ANB-0318 | D20 | reliable_temporal_inversion | 1 | 0 | 0 | 0 | 0 |
| ANB-0335 | D20 | reliable_temporal_inversion | 2 | 0 | 0 | 1 | 1 |

## Önizlemeler (yöntem başına ≤ 10, geliştirme havuzundan, benchmarklar sırayla)

### D17

**BB-005 (BB)** — metin (ilk 400 karakter): _Ruth couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. Ruth soon becomes easily burned out and does not know what to do._

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> PERSON_1 couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. PERSON_1 soon becomes easily burned out and does not know what to do.

**ARN-0164 (ARN)** — metin (ilk 400 karakter): _Tony was cleaning out his pantry, and noticed that he had several boxes of cookies that he wasn't going to eat. He knew his neighbor Joe liked those cookies, so he brought them over to his house and asked if he'd like them. Joe was so excited, and accepted the cookies. The next day, Tony was working in his yard, and was having a great deal of trouble pulling some weeds out of his garden. Joe was o…_

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> PERSON_1 was cleaning out his pantry, and noticed that he had several boxes of cookies that he wasn't going to eat. He knew his neighbor PERSON_2 liked those cookies, so he brought them over to his house and asked if he'd like them. PERSON_2 was so excited, and accepted the cookies. The next day, PERSON_1 was working in his yard, and was having a great deal of trouble pulling some weeds out of his…

**ANB-0080 (ANB)** — metin (ilk 400 karakter): _James had been smoking for the last fifteen years, ever since he was a young, rebellious teenager. He tried numerous times to quit smoking, but each attempt ended with him lighting another cigarette. But this time was different; James was determined. The process of quitting smoking starts with a desire to quit smoking, and James's desire was stronger than ever before.  One day, he looked at his …_

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> PERSON_1 had been smoking for the last fifteen years, ever since he was a young, rebellious teenager. He tried numerous times to quit smoking, but each attempt ended with him lighting another cigarette. But this time was different; PERSON_1 was determined. The process of quitting smoking starts with a desire to quit smoking, and PERSON_1's desire was stronger than ever before.  One day, he looke…

**BB-011 (BB)** — metin (ilk 400 karakter): _My friend Amir told me that he went to the casino again last week, he lost everything he had and came back with an empty pocket. This weekend he told me that he's going to go to the casino again. I'm willing to bet that he wouldn't be able to afford groceries by next week._

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> My friend PERSON_1 told me that he went to the casino again last week, he lost everything he had and came back with an empty pocket. This weekend he told me that he's going to go to the casino again. I'm willing to bet that he wouldn't be able to afford groceries by next week.

**ARN-0570 (ARN)** — metin (ilk 400 karakter): _Since moving to Florida, Mary missed her grandchildren. To make matters worse, her daughter-in-law made it difficult to speak to them on a weekly basis.  She felt lonely and out of touch with the her  grandchildren whom  she had spent the past seven years seeing at least three times a week.  Mary decided to volunteer at an after-school program in her neighborhood.  She continued to miss her grandc…_

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> Since moving to Florida, PERSON_1 missed her grandchildren. To make matters worse, her daughter-in-law made it difficult to speak to them on a weekly basis.  She felt lonely and out of touch with the her  grandchildren whom  she had spent the past seven years seeing at least three times a week.  PERSON_1 decided to volunteer at an after-school program in her neighborhood.  She continued to miss he…

**ANB-0107 (ANB)** — metin (ilk 400 karakter): _The much-anticipated Friday afternoon had finally arrived, and to my pleasant surprise, I had no homework assigned for the weekend. I could feel a strange sense of freedom as I stepped off the school bus and took the familiar path to our house. Suddenly, the thought of having nothing to do turned into an exciting idea - I decided I'd devote the whole weekend to annoying my older brother, Jacob. Ja…_

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> The much-anticipated Friday afternoon had finally arrived, and to my pleasant surprise, I had no homework assigned for the weekend. I could feel a strange sense of freedom as I stepped off the school bus and took the familiar path to our house. Suddenly, the thought of having nothing to do turned into an exciting idea - I decided I'd devote the whole weekend to annoying my older brother, PERSON_1.…

**BB-034 (BB)** — metin (ilk 400 karakter): _Gary would tell his children to eat their vegetables.  He was strict about what they ate.  Nevermind that Gary himself wouldn't eat right.  He was unhealthy and overweight.  He soon became sickly because of his diet.  If he had joined in with his children eating their veggies he would have been in perfect health._

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> PERSON_1 would tell his children to eat their vegetables.  He was strict about what they ate.  Nevermind that PERSON_1 himself wouldn't eat right.  He was unhealthy and overweight.  He soon became sickly because of his diet.  If he had joined in with his children eating their veggies he would have been in perfect health.

**ANB-0114 (ANB)** — metin (ilk 400 karakter): _John and Sarah had been married for five years. The initial honeymoon phase faded away, and they started noticing each other's flaws and quirks. Small issues like not putting the toilet seat down or forgetting to pick up groceries on the way home, which used to go unnoticed, were now turning into a cause of frequent squabbles.  One day, their mutual friend Mike noticed the tension between them. …_

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> PERSON_1 and PERSON_2 had been married for five years. The initial honeymoon phase faded away, and they started noticing each other's flaws and quirks. Small issues like not putting the toilet seat down or forgetting to pick up groceries on the way home, which used to go unnoticed, were now turning into a cause of frequent squabbles.  One day, their mutual friend PERSON_3 noticed the tension bet…

**BB-064 (BB)** — metin (ilk 400 karakter): _Melissa and Joe work together in an office, and they recently got a new boss. The boss asked for their suggestions about what needed to change. Melissa eagerly shared her ideas, while Joe hesitated, wanting to wait to see if the boss's interest was a trap. Since Melissa was the only one to share ideas, the boss implemented several, and those changes were not what Joe would have suggested._

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> PERSON_2 and PERSON_1 work together in an office, and they recently got a new boss. The boss asked for their suggestions about what needed to change. PERSON_2 eagerly shared her ideas, while PERSON_1 hesitated, wanting to wait to see if the boss's interest was a trap. Since PERSON_2 was the only one to share ideas, the boss implemented several, and those changes were not what PERSON_1 would have s…

**ANB-0214 (ANB)** — metin (ilk 400 karakter): _John had always had a habit of arguing on the silliest topics. From the best way to fold socks to the correct angle to cut a sandwich, he always had a contrary opinion. It was as if he simply could not resist engaging in trivial disputes, the pettier the better. One day, his colleagues decided to test just how dedicated he was to his habit, so they began a debate over the color of the paperclips t…_

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> PERSON_1 had always had a habit of arguing on the silliest topics. From the best way to fold socks to the correct angle to cut a sandwich, he always had a contrary opinion. It was as if he simply could not resist engaging in trivial disputes, the pettier the better. One day, his colleagues decided to test just how dedicated he was to his habit, so they began a debate over the color of the papercli…

### D17-sup

**BB-005 (BB)** — metin (ilk 400 karakter): _Ruth couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. Ruth soon becomes easily burned out and does not know what to do._

```
Narrative with person names replaced by consistent placeholders:
PERSON_1 couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. PERSON_1 soon becomes easily burned out and does not know what to do.
```

**ARN-0164 (ARN)** — metin (ilk 400 karakter): _Tony was cleaning out his pantry, and noticed that he had several boxes of cookies that he wasn't going to eat. He knew his neighbor Joe liked those cookies, so he brought them over to his house and asked if he'd like them. Joe was so excited, and accepted the cookies. The next day, Tony was working in his yard, and was having a great deal of trouble pulling some weeds out of his garden. Joe was o…_

```
Narrative with person names replaced by consistent placeholders:
PERSON_1 was cleaning out his pantry, and noticed that he had several boxes of cookies that he wasn't going to eat. He knew his neighbor PERSON_2 liked those cookies, so he brought them over to his house and asked if he'd like them. PERSON_2 was so excited, and accepted the cookies. The next day, PERSON_1 was working in his yard, and was having a great deal of trouble pulling some weeds out of his garden. PERSON_2 was outside, and asked PERSON_2 if he'd help. PERSON_2 felt he was obligated to help, since PERSON_1 was nice enough to give him cookies the day before.
```

**ANB-0080 (ANB)** — metin (ilk 400 karakter): _James had been smoking for the last fifteen years, ever since he was a young, rebellious teenager. He tried numerous times to quit smoking, but each attempt ended with him lighting another cigarette. But this time was different; James was determined. The process of quitting smoking starts with a desire to quit smoking, and James's desire was stronger than ever before.  One day, he looked at his …_

```
Narrative with person names replaced by consistent placeholders:
PERSON_1 had been smoking for the last fifteen years, ever since he was a young, rebellious teenager. He tried numerous times to quit smoking, but each attempt ended with him lighting another cigarette. But this time was different; PERSON_1 was determined. The process of quitting smoking starts with a desire to quit smoking, and PERSON_1's desire was stronger than ever before.

One day, he looked at his reflection in the mirror and felt a deep distaste for the man he had become; his teeth were yellowing, his breath was constantly foul and his skin was aging prematurely. He saw himself slowly succumbing to the harmful effects of the cigarettes he was so addicted to. It was then he knew he had to make a change. He didn't want his life to be controlled by an addiction anymore.

PERSON_1 tossed his pack of cigarettes in the trash and promised himself that it would be his last. It was the first day of a tough journey, filled with withdrawal symptoms and endless cravings, but PERSON_1 was ready. The desire to quit was his driving force, and he was convinced that he would succeed this time. He had started the process and was ready to see it through to the end.
```

**BB-011 (BB)** — metin (ilk 400 karakter): _My friend Amir told me that he went to the casino again last week, he lost everything he had and came back with an empty pocket. This weekend he told me that he's going to go to the casino again. I'm willing to bet that he wouldn't be able to afford groceries by next week._

```
Narrative with person names replaced by consistent placeholders:
My friend PERSON_1 told me that he went to the casino again last week, he lost everything he had and came back with an empty pocket. This weekend he told me that he's going to go to the casino again. I'm willing to bet that he wouldn't be able to afford groceries by next week.
```

**ARN-0570 (ARN)** — metin (ilk 400 karakter): _Since moving to Florida, Mary missed her grandchildren. To make matters worse, her daughter-in-law made it difficult to speak to them on a weekly basis.  She felt lonely and out of touch with the her  grandchildren whom  she had spent the past seven years seeing at least three times a week.  Mary decided to volunteer at an after-school program in her neighborhood.  She continued to miss her grandc…_

```
Narrative with person names replaced by consistent placeholders:
Since moving to Florida, PERSON_1 missed her grandchildren. To make matters worse, her daughter-in-law made it difficult to speak to them on a weekly basis.  She felt lonely and out of touch with the her  grandchildren whom  she had spent the past seven years seeing at least three times a week.  PERSON_1 decided to volunteer at an after-school program in her neighborhood.  She continued to miss her grandchildren but helping little ones gave her a renewed look on her future.
```

**ANB-0107 (ANB)** — metin (ilk 400 karakter): _The much-anticipated Friday afternoon had finally arrived, and to my pleasant surprise, I had no homework assigned for the weekend. I could feel a strange sense of freedom as I stepped off the school bus and took the familiar path to our house. Suddenly, the thought of having nothing to do turned into an exciting idea - I decided I'd devote the whole weekend to annoying my older brother, Jacob. Ja…_

```
Narrative with person names replaced by consistent placeholders:
The much-anticipated Friday afternoon had finally arrived, and to my pleasant surprise, I had no homework assigned for the weekend. I could feel a strange sense of freedom as I stepped off the school bus and took the familiar path to our house. Suddenly, the thought of having nothing to do turned into an exciting idea - I decided I'd devote the whole weekend to annoying my older brother, PERSON_1. PERSON_1 was the typical older sibling, always bossy and never missing a chance to tease me.

I began crafting a meticulous plan, fueled by previous unsuccessful attempts to get back at him. My mind began to bubble with ideas - switching his toothpaste with mayonnaise, short-sheeting his bed, pretending to sneak up on him with a plastic spider. I carefully spent the entire Saturday preparing everything, secretly grinning to myself.

Sunday morning arrived, and I was all set to implement my genius plan. First, I woke up early and switched his toothpaste, trying my best to suppress my laughter as I imagined his reaction. As the day progressed, I was enjoying each of his bewildered reactions. By the end of the weekend, I had successfully pulled off all my tricks and enjoyed an entire weekend of hilarity at my brother's expense.
```

**BB-034 (BB)** — metin (ilk 400 karakter): _Gary would tell his children to eat their vegetables.  He was strict about what they ate.  Nevermind that Gary himself wouldn't eat right.  He was unhealthy and overweight.  He soon became sickly because of his diet.  If he had joined in with his children eating their veggies he would have been in perfect health._

```
Narrative with person names replaced by consistent placeholders:
PERSON_1 would tell his children to eat their vegetables.  He was strict about what they ate.  Nevermind that PERSON_1 himself wouldn't eat right.  He was unhealthy and overweight.  He soon became sickly because of his diet.  If he had joined in with his children eating their veggies he would have been in perfect health.
```

**ANB-0114 (ANB)** — metin (ilk 400 karakter): _John and Sarah had been married for five years. The initial honeymoon phase faded away, and they started noticing each other's flaws and quirks. Small issues like not putting the toilet seat down or forgetting to pick up groceries on the way home, which used to go unnoticed, were now turning into a cause of frequent squabbles.  One day, their mutual friend Mike noticed the tension between them. …_

```
Narrative with person names replaced by consistent placeholders:
PERSON_1 and PERSON_2 had been married for five years. The initial honeymoon phase faded away, and they started noticing each other's flaws and quirks. Small issues like not putting the toilet seat down or forgetting to pick up groceries on the way home, which used to go unnoticed, were now turning into a cause of frequent squabbles.

One day, their mutual friend PERSON_3 noticed the tension between them. He advised them to address and resolve these small issues before they grow into bigger problems. PERSON_3 reminded them of the love they shared and suggested focusing on open communication to understand each other's perspective.

Taking PERSON_3's advice to heart, PERSON_1 and PERSON_2 started resolving each small issue immediately instead of letting it fester. They openly discussed their expectations, frustrations, and found ways to compromise. Over time, they noticed a dramatic improvement in their relationship. This made them realize that resolving small issues immediately indeed prevented bigger troubles down the road.
```

**BB-064 (BB)** — metin (ilk 400 karakter): _Melissa and Joe work together in an office, and they recently got a new boss. The boss asked for their suggestions about what needed to change. Melissa eagerly shared her ideas, while Joe hesitated, wanting to wait to see if the boss's interest was a trap. Since Melissa was the only one to share ideas, the boss implemented several, and those changes were not what Joe would have suggested._

```
Narrative with person names replaced by consistent placeholders:
PERSON_2 and PERSON_1 work together in an office, and they recently got a new boss. The boss asked for their suggestions about what needed to change. PERSON_2 eagerly shared her ideas, while PERSON_1 hesitated, wanting to wait to see if the boss's interest was a trap. Since PERSON_2 was the only one to share ideas, the boss implemented several, and those changes were not what PERSON_1 would have suggested.
```

**ANB-0214 (ANB)** — metin (ilk 400 karakter): _John had always had a habit of arguing on the silliest topics. From the best way to fold socks to the correct angle to cut a sandwich, he always had a contrary opinion. It was as if he simply could not resist engaging in trivial disputes, the pettier the better. One day, his colleagues decided to test just how dedicated he was to his habit, so they began a debate over the color of the paperclips t…_

```
Narrative with person names replaced by consistent placeholders:
PERSON_1 had always had a habit of arguing on the silliest topics. From the best way to fold socks to the correct angle to cut a sandwich, he always had a contrary opinion. It was as if he simply could not resist engaging in trivial disputes, the pettier the better. One day, his colleagues decided to test just how dedicated he was to his habit, so they began a debate over the color of the paperclips they used in the office.

PERSON_1 immediately entered into a fierce argument, insisting that red paperclips were superior in every way. His colleagues watched in bemusement as he railed on about the psychology of color and how red represented power and determination. Meanwhile, an important deadline was looming and work was piling up around them. They tried to refocus PERSON_1's attention on the mounting tasks but to no avail. 

It was like he couldn't see the wood for the trees. In his fixation with arguing over insignificant matters, PERSON_1 was losing sight of the bigger picture and the real issues that needed his attention.
```

### D18

**BB-047 (BB)** — metin (ilk 400 karakter): _Everyone in the local book club met once a month to discuss what novel they should read next.  On this occasion, there were three novels suggested and nobody could seem to agree on which would be the best for the group to read.  Unable to come to an agreement, the book club decided to split into three separate groups._

```
Goal (Everyone in the local book club): "to discuss"
Action: "Everyone in the local book club met"
Outcome: (not stated)
Goal status: UNKNOWN
Goal (the book club): "to split into three separate groups"
Outcome: (not stated)
Goal status: UNKNOWN
```

**ARN-0089 (ARN)** — metin (ilk 400 karakter): _A man wanted to start his job at a company where his friends used to work as well. They were telling him about all the bad thing about the company and the not so condusive environment they were working in, but he wasn't believing them since he thought they are only trying to take over his job. When he started the job, he saw all the descriptions with his own eyes and it was actually real._

```
Goal (A man): "to start his job"
Action: "They were telling him"
Outcome: "he started the job"
Goal status: ACHIEVED (evidence: goal predicate realized)
Goal (they): "to take over his job"
Outcome: (not stated)
Goal status: UNKNOWN
```

**MOR-0166 (MOR)** — metin (ilk 400 karakter): _There was a jackdaw who was bigger than the other jackdaws. Scorning his fellows, he joined the company of the ravens, having decided to spend his life as a member of their flock. The ravens, however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away. Rejected by the ravens, he went back again to the jackdaws. But the jackdaws were angry about his …_

```
Goal: "to spend his life as a member of their flock"
Outcome: "they attacked him"
Goal status: UNKNOWN
```

**ANB-0013 (ANB)** — metin (ilk 400 karakter): _Once, there was an accomplished lawyer named Robert. He was highly respected in his field, winning cases with an uncanny ease and expertise. However, he grew tired of the endless lawsuits, the constant debating, and the late-night preparation for trials. He yearned for a drastic change, something that could offer him a chance at a different lifestyle.  One day, Robert made a decision that shocke…_

```
Goal (He): "to obtain an MBA degree"
Action: "to return to university"
Outcome: (not stated)
Goal status: UNKNOWN
Goal: "to find a place"
Outcome: "finding contentment in what one already has"
Goal status: ACHIEVED (evidence: goal predicate realized)
```

**BB-059 (BB)** — metin (ilk 400 karakter): _The crowdsourced micro worker had written the e-book "One Is A Crowd" that told the dirty lies behind the crowdsourced micro work industry.  He was sure this would cause the crowdsourced micro work requesters to realize they were wrong and start paying at least a subsistence wage.  But his book did not sell and nothing changed.  He sighed and opened his laptop to resume working on one cent micro w…_

```
Goal (He): "to resume working"
Action: "He opened his laptop"
Outcome: (not stated)
Goal status: UNKNOWN
```

**ARN-0143 (ARN)** — metin (ilk 400 karakter): _She had a ton of schoolwork to do, and she hadn't taken any time to relax in weeks. She was getting so stressed and tired that it was hard for her to concentrate and she was working slowly. She decided to take a day off to sleep and watch her favorite shows. The next day she returned to her schoolwork with renewed vigor and concentration._

```
Goal (She): "to take a day off"
Action: "she returned to her schoolwork with renewed vigor and concentration"
Outcome: (not stated)
Goal status: UNKNOWN
Goal (She): "to sleep"
Outcome: (not stated)
Goal status: UNKNOWN
```

**MOR-0203 (MOR)** — metin (ilk 400 karakter): _A bird catcher laid out his net, tying some tame doves to the net as decoys. He then stood off at a distance, waiting to see what would happen. Some wild doves flew up to the tame doves and became entangled in the knots of the net. When the bird catcher ran up and began to grab them, the wild doves got angry at the tame doves, since the tame doves had not warned them about the trap even though the…_

```
Goal (it): "us to protect the interests of our masters"
Action: "it is better"
Outcome: (not stated)
Goal status: UNKNOWN
Goal (us): "to please our relations"
Outcome: (not stated)
Goal status: UNKNOWN
```

**ANB-0051 (ANB)** — metin (ilk 400 karakter): _As October turned into November, I could feel an excitement and slight nervousness bubbling up within me. This year was going to be different because for the first time, I was determined to cook the Thanksgiving dinner from scratch. Always intimidated by the thought of preparing such a large and traditional meal, I had always opted to order from the local deli or have the family gathering at a res…_

```
Goal (I): "to bring a personal touch to our family gathering"
Action: "I was ready for the challenge"
Outcome: (not stated)
Goal status: UNKNOWN
```

**BB-064 (BB)** — metin (ilk 400 karakter): _Melissa and Joe work together in an office, and they recently got a new boss. The boss asked for their suggestions about what needed to change. Melissa eagerly shared her ideas, while Joe hesitated, wanting to wait to see if the boss's interest was a trap. Since Melissa was the only one to share ideas, the boss implemented several, and those changes were not what Joe would have suggested._

```
Goal: "to wait"
Outcome: (not stated)
Goal status: UNKNOWN
Goal: "to see"
Action: "to wait"
Outcome: (not stated)
Goal status: UNKNOWN
```

**ARN-0147 (ARN)** — metin (ilk 400 karakter): _One day a homeowner was performing regular maintenance of his property. He paid attention to every aspect of the place - from the garden to the facade of the house. He maintained it as a sense of pride and personal fastidiousness. On one fine day, he looked up to gaze upon his house wherein the distance he spotted a neighbour's house. He saw with some envy that his neighbour's house appeared more …_

```
Goal (he): "to gaze upon his house"
Action: "On one fine day he looked up"
Outcome: (not stated)
Goal status: UNKNOWN
Goal (he): "to attain with his"
Outcome: (not stated)
Goal status: UNKNOWN
```

### D19

**BB-005 (BB)** — metin (ilk 400 karakter): _Ruth couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. Ruth soon becomes easily burned out and does not know what to do._

```
Prior event: "Ruth couldn't wait to start taking classes again at her community college"
Potential turning point (sentence 2/4): "Though she soon realized it may not be as easy as she once thought"
```

Debug (en yüksek skorlu aday): cümle 2, skor 2,83, bileşenler {'adversative_clause': 1.0, 'position': 0.333, 'state_change': 1.0, 'temporal_transition': 0.5}

**ARN-0089 (ARN)** — metin (ilk 400 karakter): _A man wanted to start his job at a company where his friends used to work as well. They were telling him about all the bad thing about the company and the not so condusive environment they were working in, but he wasn't believing them since he thought they are only trying to take over his job. When he started the job, he saw all the descriptions with his own eyes and it was actually real._

```
Prior event: "They were telling him about all the bad thing about the company and the not so condusive environment they were working in"
Potential turning point (sentence 2/3): "he wasn't believing them since he thought they are only trying to take over his job"
```

Debug (en yüksek skorlu aday): cümle 2, skor 2,50, bileşenler {'contrast_marker': 2.0, 'position': 0.5}

**MOR-0166 (MOR)** — metin (ilk 400 karakter): _There was a jackdaw who was bigger than the other jackdaws. Scorning his fellows, he joined the company of the ravens, having decided to spend his life as a member of their flock. The ravens, however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away. Rejected by the ravens, he went back again to the jackdaws. But the jackdaws were angry about his …_

```
Prior event: "The ravens"
Potential turning point (sentence 3/6): "however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away"
Subsequent outcome: "Rejected by the ravens, he went back again to the jackdaws"
```

Debug (en yüksek skorlu aday): cümle 3, skor 3,40, bileşenler {'contrast_marker': 2.0, 'position': 0.4, 'resultative': 1.0}

**ANB-0013 (ANB)** — metin (ilk 400 karakter): _Once, there was an accomplished lawyer named Robert. He was highly respected in his field, winning cases with an uncanny ease and expertise. However, he grew tired of the endless lawsuits, the constant debating, and the late-night preparation for trials. He yearned for a drastic change, something that could offer him a chance at a different lifestyle.  One day, Robert made a decision that shocke…_

```
Prior event: "He began to realize that every career had its challenges, and it wasn't about chasing what seemed to be better"
Potential turning point (sentence 11/12): "rather, finding contentment in what one already has"
```

Debug (en yüksek skorlu aday): cümle 11, skor 3,91, bileşenler {'contrast_marker': 2.0, 'position': 0.909, 'state_change': 1.0}

**BB-059 (BB)** — metin (ilk 400 karakter): _The crowdsourced micro worker had written the e-book "One Is A Crowd" that told the dirty lies behind the crowdsourced micro work industry.  He was sure this would cause the crowdsourced micro work requesters to realize they were wrong and start paying at least a subsistence wage.  But his book did not sell and nothing changed.  He sighed and opened his laptop to resume working on one cent micro w…_

```
Prior event: "He was sure this would cause the crowdsourced micro work requesters to realize they were wrong and start paying at least a subsistence wage"
Potential turning point (sentence 3/4): "his book did not sell and nothing changed"
```

Debug (en yüksek skorlu aday): cümle 3, skor 3,67, bileşenler {'contrast_marker': 2.0, 'position': 0.667, 'negation_change': 1.0}

**ARN-0319 (ARN)** — metin (ilk 400 karakter): _Many countries refused to believe the earth was getting warmer.  They didn't want to dampen their industrial output by reducing greenhouse gas emissions.  But the sea levels kept rising year after year due to melting polar ice caps.  Finally all countries signed an agreement all try to reduce their greenhouse gas emissions to reduce the global warming._

```
Prior event: "They didn't want to dampen their industrial output by reducing greenhouse gas emissions"
Potential turning point (sentence 3/4): "the sea levels kept rising year after year due to melting polar ice caps"
```

Debug (en yüksek skorlu aday): cümle 3, skor 3,67, bileşenler {'contrast_marker': 2.0, 'position': 0.667, 'negation_change': 1.0}

**MOR-0203 (MOR)** — metin (ilk 400 karakter): _A bird catcher laid out his net, tying some tame doves to the net as decoys. He then stood off at a distance, waiting to see what would happen. Some wild doves flew up to the tame doves and became entangled in the knots of the net. When the bird catcher ran up and began to grab them, the wild doves got angry at the tame doves, since the tame doves had not warned them about the trap even though the…_

```
Prior event: "The tame doves replied"
Potential turning point (sentence 5/5): "Nevertheless, it is better for us to protect the interests of our masters than to please our relations"
```

Debug (en yüksek skorlu aday): cümle 5, skor 3,00, bileşenler {'contrast_marker': 2.0, 'position': 1.0}

**ANB-0035 (ANB)** — metin (ilk 400 karakter): _I've been cooking for the majority of my life, and over the years, I've accumulated an impressive array of cooking utensils. Some of them are shiny and new, flaunting an array of fancy features. Lately, there's been a new utensil in the market that's been getting quite a buzz; it's sleek, multifunctional, and apparently worth the hefty price tag. Even so, I'm not tempted.  To me, nothing can rep…_

```
Prior event: "Yes, my pan may be old, it may not be the shiniest, or have the latest features"
Potential turning point (sentence 9/10): "it's dependable"
```

Debug (en yüksek skorlu aday): cümle 9, skor 2,89, bileşenler {'contrast_marker': 2.0, 'position': 0.889}

**BB-066 (BB)** — metin (ilk 400 karakter): _Bob and Allan were often competing for the same girlfriend. Although there were many other girls they could have dated, they always went after the same girl to date. Their friends encouraged them both to widen their circle, but they both refused to do so._

```
Prior event: "Their friends encouraged them both to widen their circle"
Potential turning point (sentence 3/3): "they both refused to do so"
```

Debug (en yüksek skorlu aday): cümle 3, skor 4,00, bileşenler {'contrast_marker': 2.0, 'position': 1.0, 'resultative': 1.0}

**ARN-0351 (ARN)** — metin (ilk 400 karakter): _Two old friends decided to invest their savings in the stock market. One wanted to get rich quick and chose a risky stock; while the other was prudent. The one who picked the risky stock lost his savings. Many years ago, both friends had came across the same situation. Like this time, the impetuous one had repeated the same action and picked a risky stock to the same effect. Now that they were doi…_

```
Prior event: "Now that they were doing the same thing, the prudent one was wondering and asking the other one if he wants to change his mind"
Potential turning point (sentence 6/6): "he was so old to changee any of his traits"
```

Debug (en yüksek skorlu aday): cümle 6, skor 3,00, bileşenler {'contrast_marker': 2.0, 'position': 1.0}

### D20

**BB-034 (BB)** — metin (ilk 400 karakter): _Gary would tell his children to eat their vegetables.  He was strict about what they ate.  Nevermind that Gary himself wouldn't eat right.  He was unhealthy and overweight.  He soon became sickly because of his diet.  If he had joined in with his children eating their veggies he would have been in perfect health._

```
Text order: 1. "He became sickly because of his diet"; 2. "he had joined in"
Temporal order: 2 → 1
```

**ARN-0199 (ARN)** — metin (ilk 400 karakter): _She was applying for a new part-time job with a company culture that was about being a tight-knit family. She loved the ping pong tables in the offices, and all of the other extensive amenities that the opportunity provided. Her boss had really dug into her private life, too, asking about her dog, her roommates, and her family. Part-time turned to full-time, she realized, as the company invested l…_

```
Text order: 1. "She loved the ping pong tables in the offices"; 2. "Her boss had dug into her private life"
Temporal order: 2 → 1
```

**ANB-0047 (ANB)** — metin (ilk 400 karakter): _Derek, the seasoned poker player, stared intently at the hand he was dealt. His cool, calm, collected exterior masked the thrill rushing through his veins. After hours of mediocre hands, this was the one he'd been waiting for - a straight flush in spades. The corners of his lips tilted upwards in a barely visible smile.   Across the table, his opponents, a tough group of poker regulars, continue…_

```
Text order: 1. "he kept calling his pile of chips dwindling steadily"; 2. "Derek pushed his remaining chips into the center"; 3. "He had staked all his money"
Temporal order (partial): 1 before 2; 3 before 2
```

**BB-077 (BB)** — metin (ilk 400 karakter): _He started out as a struggling crowdsourced micro worker.  Soon he found some dubious package delivery jobs on the dark web that paid a lot more.  Within a year he started taking on drug-related gang hits and soon became a well-paid experienced assasin.  But still he was very sad.  His wife and children had disowned him due to his chosen career._

```
Text order: 1. "He started out as a struggling crowdsourced micro worker"; 2. "he found some dubious jobs"; 3. "he was very sad"; 4. "His wife and children had disowned him due to his chosen career"
```

**ARN-0351 (ARN)** — metin (ilk 400 karakter): _Two old friends decided to invest their savings in the stock market. One wanted to get rich quick and chose a risky stock; while the other was prudent. The one who picked the risky stock lost his savings. Many years ago, both friends had came across the same situation. Like this time, the impetuous one had repeated the same action and picked a risky stock to the same effect. Now that they were doi…_

```
Text order: 1. "both friends had came across the same situation"; 2. "Like this time the impetuous one had repeated the same action"
Temporal order: 2 → 1
```

**ANB-0080 (ANB)** — metin (ilk 400 karakter): _James had been smoking for the last fifteen years, ever since he was a young, rebellious teenager. He tried numerous times to quit smoking, but each attempt ended with him lighting another cigarette. But this time was different; James was determined. The process of quitting smoking starts with a desire to quit smoking, and James's desire was stronger than ever before.  One day, he looked at his …_

```
Text order: 1. "The desire to quit was his driving force"; 2. "He had started the process"
Temporal order: 2 → 1
```

**BB-081 (BB)** — metin (ilk 400 karakter): _The man was arrested for killing his neighbor. He was innocent but was convicted and sent to prison. In the prison, the man kept his head down and stayed out of trouble. He spent a lot of effort controlling his mood and reading. The man got out of prison after being exonerated and collected a large settlement._

```
Text order: 1. "The man got"; 2. "being exonerated"
Temporal order: 2 → 1
```

**ANB-0110 (ANB)** — metin (ilk 400 karakter): _John was in the middle of the semester break, with time stretched out before him like an endless highway. The TV series he'd followed had ended, the books he'd wanted to read were read, and all his friends were out of town. Alone and bored, he began to stray into the territory of the past. His thoughts kept returning to Emily, his ex-girlfriend.  Emily was his first love, a blond-haired, blue-ey…_

```
Text order: 1. "he pondered"; 2. "His break had turned"
Temporal order: 2 → 1
```

**ANB-0274 (ANB)** — metin (ilk 400 karakter): _We moved gingerly through the open field under the caress of the mid-summer sun. The park, normally a lush green carpet, had turned into a dry, bristling field. Each blade of grass was a bayonet pointed firmly at our bare feet. Every step we took, it felt as though we were walking over a bed of stiff needles.   The painful pricking only intensified our resolve to reach the patch of lilies at the…_

```
Text order: 1. "We moved through the open field"; 2. "park had turned into a dry, bristling field"; 3. "determination was stronger"; 4. "we were rewarded"
Temporal order (partial): 2 before 1; 3 before 4
```

**ANB-0318 (ANB)** — metin (ilk 400 karakter): _After months of grueling hard work, countless rallies, speeches, and debates, a sense of relief enveloped the politician. He had all but secured the election. The numbers were on his side and the public had warmed up to him.   He started his campaign as a dark horse. His opponents were well-known figures in politics. They underestimated his power, seeing him as little more than a nuisance. But, …_

```
Text order: 1. "After months of grueling hard work rallies enveloped the politician"; 2. "He had secured the election"
Temporal order: 2 → 1
```

### D21

**BB-005 (BB)** — metin (ilk 400 karakter): _Ruth couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. Ruth soon becomes easily burned out and does not know what to do._

```
Entity: she | KNOWLEDGE: GAIN | action: "she realized"
```

**ARN-0147 (ARN)** — metin (ilk 400 karakter): _One day a homeowner was performing regular maintenance of his property. He paid attention to every aspect of the place - from the garden to the facade of the house. He maintained it as a sense of pride and personal fastidiousness. On one fine day, he looked up to gaze upon his house wherein the distance he spotted a neighbour's house. He saw with some envy that his neighbour's house appeared more …_

```
Entity: his neighbour's house | AVAILABILITY: GAIN | action: "his neighbour's house appeared pristine"
```

**MOR-0166 (MOR)** — metin (ilk 400 karakter): _There was a jackdaw who was bigger than the other jackdaws. Scorning his fellows, he joined the company of the ravens, having decided to spend his life as a member of their flock. The ravens, however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away. Rejected by the ravens, he went back again to the jackdaws. But the jackdaws were angry about his …_

```
Entity: he | SOCIAL_RELATIONSHIP: BOND | action: "he joined the company of the ravens"
```

**ANB-0013 (ANB)** — metin (ilk 400 karakter): _Once, there was an accomplished lawyer named Robert. He was highly respected in his field, winning cases with an uncanny ease and expertise. However, he grew tired of the endless lawsuits, the constant debating, and the late-night preparation for trials. He yearned for a drastic change, something that could offer him a chance at a different lifestyle.  One day, Robert made a decision that shocke…_

```
Entity: He | CONDITION: RESPECTED→TIRED | initial: "He was highly respected in his field" | final: "he grew tired of the endless lawsuits"
Entity: himself | POSSESSION: LOSS | action: "himself lost in an oversaturated job market"
```

**BB-011 (BB)** — metin (ilk 400 karakter): _My friend Amir told me that he went to the casino again last week, he lost everything he had and came back with an empty pocket. This weekend he told me that he's going to go to the casino again. I'm willing to bet that he wouldn't be able to afford groceries by next week._

```
Entity: he | POSSESSION: LOSS | action: "he lost everything he had"
```

**ARN-0164 (ARN)** — metin (ilk 400 karakter): _Tony was cleaning out his pantry, and noticed that he had several boxes of cookies that he wasn't going to eat. He knew his neighbor Joe liked those cookies, so he brought them over to his house and asked if he'd like them. Joe was so excited, and accepted the cookies. The next day, Tony was working in his yard, and was having a great deal of trouble pulling some weeds out of his garden. Joe was o…_

```
Entity: Tony | KNOWLEDGE: GAIN | action: "Tony noticed"
```

**MOR-0296 (MOR)** — metin (ilk 400 karakter): _The wolves wanted to make friends with the dogs, so they said, 'Since we have so much in common, why don't you treat us as your brothers and friends? It is merely our attitude that divides us. We wolves all live a life of freedom, while you dogs are the slaves of people who make you wear collars around your necks and who beat you with sticks whenever it pleases them. And that is not your only hard…_

```
Entity: the dogs | PHYSICAL_CONDITION: DECLINE | action: "the wolves killed the dogs"
```

**ANB-0047 (ANB)** — metin (ilk 400 karakter): _Derek, the seasoned poker player, stared intently at the hand he was dealt. His cool, calm, collected exterior masked the thrill rushing through his veins. After hours of mediocre hands, this was the one he'd been waiting for - a straight flush in spades. The corners of his lips tilted upwards in a barely visible smile.   Across the table, his opponents, a tough group of poker regulars, continue…_

```
Entity: the last round | AVAILABILITY: GAIN | action: "the last round arrived with a deep breath"
```

**BB-023 (BB)** — metin (ilk 400 karakter): _A spy needed to smuggle a code book into a foreign country without being caught by the country's custom agents. He interviewed four convicted drug traffickers to find out the techniques they had successfully used to smuggle into the country packages of drugs that were the same size as the code book._

```
Entity: He | POSSESSION: GAIN | action: "to find out the techniques"
```

**ARN-0199 (ARN)** — metin (ilk 400 karakter): _She was applying for a new part-time job with a company culture that was about being a tight-knit family. She loved the ping pong tables in the offices, and all of the other extensive amenities that the opportunity provided. Her boss had really dug into her private life, too, asking about her dog, her roommates, and her family. Part-time turned to full-time, she realized, as the company invested l…_

```
Entity: she | KNOWLEDGE: GAIN | action: "she realized"
```

### D22

**BB-011 (BB)** — metin (ilk 400 karakter): _My friend Amir told me that he went to the casino again last week, he lost everything he had and came back with an empty pocket. This weekend he told me that he's going to go to the casino again. I'm willing to bet that he wouldn't be able to afford groceries by next week._

```
LOSE(he, everything)
```

**ARN-0089 (ARN)** — metin (ilk 400 karakter): _A man wanted to start his job at a company where his friends used to work as well. They were telling him about all the bad thing about the company and the not so condusive environment they were working in, but he wasn't believing them since he thought they are only trying to take over his job. When he started the job, he saw all the descriptions with his own eyes and it was actually real._

```
NOT TRUST(he, them)
ATTEMPT(they, "to take over his job") [intended, not stated as done]
```

**MOR-0166 (MOR)** — metin (ilk 400 karakter): _There was a jackdaw who was bigger than the other jackdaws. Scorning his fellows, he joined the company of the ravens, having decided to spend his life as a member of their flock. The ravens, however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away. Rejected by the ravens, he went back again to the jackdaws. But the jackdaws were angry about his …_

```
HARM(they, him)
REFUSE(ANIMAL_1, "to accept him")
RECEIVE(ANIMAL_1, him)
Arguments: ANIMAL_1 = jackdaw
```

**ANB-0013 (ANB)** — metin (ilk 400 karakter): _Once, there was an accomplished lawyer named Robert. He was highly respected in his field, winning cases with an uncanny ease and expertise. However, he grew tired of the endless lawsuits, the constant debating, and the late-night preparation for trials. He yearned for a drastic change, something that could offer him a chance at a different lifestyle.  One day, Robert made a decision that shocke…_

```
RECEIVE(he, ENTITY_1) [intended, not stated as done]
GIVE(ENTITY_1, him, ENTITY_2) [intended, not stated as done]
Arguments: ENTITY_1 = degree; ENTITY_2 = opportunity
```

**BB-064 (BB)** — metin (ilk 400 karakter): _Melissa and Joe work together in an office, and they recently got a new boss. The boss asked for their suggestions about what needed to change. Melissa eagerly shared her ideas, while Joe hesitated, wanting to wait to see if the boss's interest was a trap. Since Melissa was the only one to share ideas, the boss implemented several, and those changes were not what Joe would have suggested._

```
GIVE(PERSON_2, ENTITY_1)
Arguments: ENTITY_1 = idea; PERSON_2 = Melissa
```

**ARN-0164 (ARN)** — metin (ilk 400 karakter): _Tony was cleaning out his pantry, and noticed that he had several boxes of cookies that he wasn't going to eat. He knew his neighbor Joe liked those cookies, so he brought them over to his house and asked if he'd like them. Joe was so excited, and accepted the cookies. The next day, Tony was working in his yard, and was having a great deal of trouble pulling some weeds out of his garden. Joe was o…_

```
RECEIVE(PERSON_2, RESOURCE_1)
HELP(he) [conditional]
HELP(he)
Arguments: PERSON_2 = Joe; RESOURCE_1 = cookie
```

**MOR-0203 (MOR)** — metin (ilk 400 karakter): _A bird catcher laid out his net, tying some tame doves to the net as decoys. He then stood off at a distance, waiting to see what would happen. Some wild doves flew up to the tame doves and became entangled in the knots of the net. When the bird catcher ran up and began to grab them, the wild doves got angry at the tame doves, since the tame doves had not warned them about the trap even though the…_

```
NOT PROTECT(ANIMAL_1, them)
PROTECT(us, ENTITY_1) [intended, not stated as done]
Arguments: ANIMAL_1 = dove; ENTITY_1 = interest
```

**ANB-0063 (ANB)** — metin (ilk 400 karakter): _I had been invited to a last-minute gala event by my wealthy cousin, who loved to flaunt her opulence and status in high society. My heart sank when I received the invitation; I knew I couldn't afford a gala-worthy dress on my current salary. One day, while I was complaining about my predicament to my neighbor, she disappeared into her house and came back out holding a vintage burgundy gown that s…_

```
RECEIVE(I, ENTITY_1)
SUCCEED(I, "to make")
NOT HELP(I) [modal]
Arguments: ENTITY_1 = invitation
```

**BB-066 (BB)** — metin (ilk 400 karakter): _Bob and Allan were often competing for the same girlfriend. Although there were many other girls they could have dated, they always went after the same girl to date. Their friends encouraged them both to widen their circle, but they both refused to do so._

```
REFUSE(they, "to do")
```

**ARN-0319 (ARN)** — metin (ilk 400 karakter): _Many countries refused to believe the earth was getting warmer.  They didn't want to dampen their industrial output by reducing greenhouse gas emissions.  But the sea levels kept rising year after year due to melting polar ice caps.  Finally all countries signed an agreement all try to reduce their greenhouse gas emissions to reduce the global warming._

```
REFUSE(GROUP_1, "to believe the earth was getting warmer")
ATTEMPT(all, "to reduce their greenhouse gas emissions")
Arguments: GROUP_1 = country
```

### D23

**ANB-0063 (ANB)** — metin (ilk 400 karakter): _I had been invited to a last-minute gala event by my wealthy cousin, who loved to flaunt her opulence and status in high society. My heart sank when I received the invitation; I knew I couldn't afford a gala-worthy dress on my current salary. One day, while I was complaining about my predicament to my neighbor, she disappeared into her house and came back out holding a vintage burgundy gown that s…_

```
Expected (sentence 10): "I was being"
Actual (sentence 12): "that style is not dependent"
Mismatch evidence: negated expected predicate; contrast marker
```

### D24

**BB-005 (BB)** — metin (ilk 400 karakter): _Ruth couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. Ruth soon becomes easily burned out and does not know what to do._

```
Event 1: Ruth couldn't wait to start [modal]
Event 2: she realized
Event 3: it may not be as easy as she once thought [modal]
Event 4: she thought
Event 5: She leaves work
Event 6: She heads to her night classes
Event 7: She does not get until midnight
Event 8: Ruth becomes burned out
```

**ARN-0089 (ARN)** — metin (ilk 400 karakter): _A man wanted to start his job at a company where his friends used to work as well. They were telling him about all the bad thing about the company and the not so condusive environment they were working in, but he wasn't believing them since he thought they are only trying to take over his job. When he started the job, he saw all the descriptions with his own eyes and it was actually real._

```
Event 1: A man wanted to start his job
Event 2: They were telling him
Event 3: he wasn't believing them
Event 4: he thought
Event 5: he started the job
Event 6: he saw all the descriptions with his own eyes
Event 7: it was real
```

**MOR-0057 (MOR)** — metin (ilk 400 karakter): _A Heifer saw an Ox hard at work harnessed to a plow, and tormented him with reflections on his unhappy fate in being compelled to labor. Shortly afterwards, at the harvest festival, the owner released the Ox from his yoke, but bound the Heifer with cords and led him away to the altar to be slain in honor of the occasion. The Ox saw what was being done, and said with a smile to the Heifer: For this…_

```
Event 1: A Heifer saw an Ox hard at work
Event 2: A Heifer tormented him
Event 3: at the harvest festival the owner released the Ox from his yoke
Event 4: the owner bound the Heifer with cords
Event 5: led him to slain
Event 6: The Ox saw
Event 7: The Ox said with a smile to the Heifer
```

**ANB-0013 (ANB)** — metin (ilk 400 karakter): _Once, there was an accomplished lawyer named Robert. He was highly respected in his field, winning cases with an uncanny ease and expertise. However, he grew tired of the endless lawsuits, the constant debating, and the late-night preparation for trials. He yearned for a drastic change, something that could offer him a chance at a different lifestyle.  One day, Robert made a decision that shocke…_

```
Event 1: there was an accomplished lawyer named Robert
Event 2: He was highly respected in his field
Event 3: he grew tired of the endless lawsuits
Event 4: He yearned for a drastic change
Event 5: Robert made a decision that shocked his colleagues
Event 6: He quit his prestigious job as a lawyer
Event 7: He decided to return
```

**BB-010 (BB)** — metin (ilk 400 karakter): _He worked for an advertising agency and came up with a great slogan for a new toothpaste brand. His boss pitched the slogan to the toothpaste company executives and they loved it. They praised the boss for the idea, and the boss told them that her employee was the one deserved the praise._

```
Event 1: He worked for an advertising agency
Event 2: He came up
Event 3: His boss pitched the slogan to the toothpaste company executives
Event 4: they loved it
Event 5: They praised the boss for the idea
Event 6: the boss told them
Event 7: the one deserved the praise
```

**ARN-0143 (ARN)** — metin (ilk 400 karakter): _She had a ton of schoolwork to do, and she hadn't taken any time to relax in weeks. She was getting so stressed and tired that it was hard for her to concentrate and she was working slowly. She decided to take a day off to sleep and watch her favorite shows. The next day she returned to her schoolwork with renewed vigor and concentration._

```
Event 1: She had a ton of schoolwork to do
Event 2: she hadn't taken any time to relax in weeks
Event 3: She was getting stressed
Event 4: it was hard
Event 5: she was working
Event 6: She decided to take a day off
Event 7: she returned to her schoolwork with renewed vigor and concentration
```

**MOR-0081 (MOR)** — metin (ilk 400 karakter): _A Mule, frolicsome from lack of work and from too much corn, galloped about in a very extravagant manner, and said to himself: My father surely was a high-mettled racer, and I am his own child in speed and spirit. On the next day, being driven a long journey, and feeling very wearied, he exclaimed in a disconsolate tone: I must have made a mistake; my father, after all, could have been only an ass…_

```
Event 1: A Mule, frolicsome
Event 2: galloped in a very extravagant manner
Event 3: A Mule, said to himself
Event 4: My father was a high-mettled racer
Event 5: I am his own child in speed and spirit
Event 6: feeling very wearied
Event 7: my father could have been only an ass [modal]
```

**ANB-0035 (ANB)** — metin (ilk 400 karakter): _I've been cooking for the majority of my life, and over the years, I've accumulated an impressive array of cooking utensils. Some of them are shiny and new, flaunting an array of fancy features. Lately, there's been a new utensil in the market that's been getting quite a buzz; it's sleek, multifunctional, and apparently worth the hefty price tag. Even so, I'm not tempted.  To me, nothing can rep…_

```
Event 1: I've been cooking for the majority of my life
Event 2: over the years I've accumulated an impressive array of cooking utensils
Event 3: Some of them are shiny and new
Event 4: that's been getting quite a buzz
Event 5: it's sleek the hefty tag
```

**BB-011 (BB)** — metin (ilk 400 karakter): _My friend Amir told me that he went to the casino again last week, he lost everything he had and came back with an empty pocket. This weekend he told me that he's going to go to the casino again. I'm willing to bet that he wouldn't be able to afford groceries by next week._

```
Event 1: My friend Amir told me
Event 2: he went to the casino
Event 3: he lost everything he had
Event 4: he came with an empty pocket
Event 5: he told me
Event 6: he's going to go
Event 7: I'm willing
```

**ARN-0147 (ARN)** — metin (ilk 400 karakter): _One day a homeowner was performing regular maintenance of his property. He paid attention to every aspect of the place - from the garden to the facade of the house. He maintained it as a sense of pride and personal fastidiousness. On one fine day, he looked up to gaze upon his house wherein the distance he spotted a neighbour's house. He saw with some envy that his neighbour's house appeared more …_

```
Event 1: a homeowner was performing regular maintenance of his property
Event 2: He paid attention to every aspect of the place from the garden to the…
Event 3: He maintained it
Event 4: On one fine day he looked up
Event 5: He saw with some envy
Event 6: his neighbour's house appeared pristine
```

### D25

**BB-005 (BB)** — metin (ilk 400 karakter): _Ruth couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. Ruth soon becomes easily burned out and does not know what to do._

Yönlendirme: `reliable_narrative_pivot → D19`

```
Prior event: "Ruth couldn't wait to start taking classes again at her community college"
Potential turning point (sentence 2/4): "Though she soon realized it may not be as easy as she once thought"
```

**ARN-0089 (ARN)** — metin (ilk 400 karakter): _A man wanted to start his job at a company where his friends used to work as well. They were telling him about all the bad thing about the company and the not so condusive environment they were working in, but he wasn't believing them since he thought they are only trying to take over his job. When he started the job, he saw all the descriptions with his own eyes and it was actually real._

Yönlendirme: `explicit_goal_and_outcome → D18`

```
Goal (A man): "to start his job"
Action: "They were telling him"
Outcome: "he started the job"
Goal status: ACHIEVED (evidence: goal predicate realized)
Goal (they): "to take over his job"
Outcome: (not stated)
Goal status: UNKNOWN
```

**MOR-0166 (MOR)** — metin (ilk 400 karakter): _There was a jackdaw who was bigger than the other jackdaws. Scorning his fellows, he joined the company of the ravens, having decided to spend his life as a member of their flock. The ravens, however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away. Rejected by the ravens, he went back again to the jackdaws. But the jackdaws were angry about his …_

Yönlendirme: `reliable_narrative_pivot → D19`

```
Prior event: "The ravens"
Potential turning point (sentence 3/6): "however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away"
Subsequent outcome: "Rejected by the ravens, he went back again to the jackdaws"
```

**ANB-0013 (ANB)** — metin (ilk 400 karakter): _Once, there was an accomplished lawyer named Robert. He was highly respected in his field, winning cases with an uncanny ease and expertise. However, he grew tired of the endless lawsuits, the constant debating, and the late-night preparation for trials. He yearned for a drastic change, something that could offer him a chance at a different lifestyle.  One day, Robert made a decision that shocke…_

Yönlendirme: `explicit_goal_and_outcome → D18`

```
Goal (He): "to obtain an MBA degree"
Action: "to return to university"
Outcome: (not stated)
Goal status: UNKNOWN
Goal: "to find a place"
Outcome: "finding contentment in what one already has"
Goal status: ACHIEVED (evidence: goal predicate realized)
```

**BB-034 (BB)** — metin (ilk 400 karakter): _Gary would tell his children to eat their vegetables.  He was strict about what they ate.  Nevermind that Gary himself wouldn't eat right.  He was unhealthy and overweight.  He soon became sickly because of his diet.  If he had joined in with his children eating their veggies he would have been in perfect health._

Yönlendirme: `reliable_temporal_inversion → D20`

```
Text order: 1. "He became sickly because of his diet"; 2. "he had joined in"
Temporal order: 2 → 1
```

**ARN-0164 (ARN)** — metin (ilk 400 karakter): _Tony was cleaning out his pantry, and noticed that he had several boxes of cookies that he wasn't going to eat. He knew his neighbor Joe liked those cookies, so he brought them over to his house and asked if he'd like them. Joe was so excited, and accepted the cookies. The next day, Tony was working in his yard, and was having a great deal of trouble pulling some weeds out of his garden. Joe was o…_

Yönlendirme: `high_entity_density → D17`

Prompt'taki anlatı (yer değiştirmiş, ilk 400 karakter):

> PERSON_1 was cleaning out his pantry, and noticed that he had several boxes of cookies that he wasn't going to eat. He knew his neighbor PERSON_2 liked those cookies, so he brought them over to his house and asked if he'd like them. PERSON_2 was so excited, and accepted the cookies. The next day, PERSON_1 was working in his yard, and was having a great deal of trouble pulling some weeds out of his…

**MOR-0203 (MOR)** — metin (ilk 400 karakter): _A bird catcher laid out his net, tying some tame doves to the net as decoys. He then stood off at a distance, waiting to see what would happen. Some wild doves flew up to the tame doves and became entangled in the knots of the net. When the bird catcher ran up and began to grab them, the wild doves got angry at the tame doves, since the tame doves had not warned them about the trap even though the…_

Yönlendirme: `reliable_narrative_pivot → D19`

```
Prior event: "The tame doves replied"
Potential turning point (sentence 5/5): "Nevertheless, it is better for us to protect the interests of our masters than to please our relations"
```

**ANB-0035 (ANB)** — metin (ilk 400 karakter): _I've been cooking for the majority of my life, and over the years, I've accumulated an impressive array of cooking utensils. Some of them are shiny and new, flaunting an array of fancy features. Lately, there's been a new utensil in the market that's been getting quite a buzz; it's sleek, multifunctional, and apparently worth the hefty price tag. Even so, I'm not tempted.  To me, nothing can rep…_

Yönlendirme: `reliable_narrative_pivot → D19`

```
Prior event: "Yes, my pan may be old, it may not be the shiniest, or have the latest features"
Potential turning point (sentence 9/10): "it's dependable"
```

**BB-059 (BB)** — metin (ilk 400 karakter): _The crowdsourced micro worker had written the e-book "One Is A Crowd" that told the dirty lies behind the crowdsourced micro work industry.  He was sure this would cause the crowdsourced micro work requesters to realize they were wrong and start paying at least a subsistence wage.  But his book did not sell and nothing changed.  He sighed and opened his laptop to resume working on one cent micro w…_

Yönlendirme: `reliable_narrative_pivot → D19`

```
Prior event: "He was sure this would cause the crowdsourced micro work requesters to realize they were wrong and start paying at least a subsistence wage"
Potential turning point (sentence 3/4): "his book did not sell and nothing changed"
```

**ARN-0199 (ARN)** — metin (ilk 400 karakter): _She was applying for a new part-time job with a company culture that was about being a tight-knit family. She loved the ping pong tables in the offices, and all of the other extensive amenities that the opportunity provided. Her boss had really dug into her private life, too, asking about her dog, her roommates, and her family. Part-time turned to full-time, she realized, as the company invested l…_

Yönlendirme: `reliable_temporal_inversion → D20`

```
Text order: 1. "She loved the ping pong tables in the offices"; 2. "Her boss had dug into her private life"
Temporal order: 2 → 1
```

### D26

**BB-005 (BB)** — metin (ilk 400 karakter): _Ruth couldn't wait to start taking classes again at her community college. Though she soon realized it may not be as easy as she once thought. She leaves work every day and heads to her night classes, and does not get home until midnight, only to get back up at five in the morning the next day. Ruth soon becomes easily burned out and does not know what to do._

```
State transition:
Entity: she | KNOWLEDGE: GAIN | action: "she realized"
```

**ARN-0089 (ARN)** — metin (ilk 400 karakter): _A man wanted to start his job at a company where his friends used to work as well. They were telling him about all the bad thing about the company and the not so condusive environment they were working in, but he wasn't believing them since he thought they are only trying to take over his job. When he started the job, he saw all the descriptions with his own eyes and it was actually real._

```
Goal and outcome:
Goal (A man): "to start his job"
Action: "They were telling him"
Outcome: "he started the job"
Goal status: ACHIEVED (evidence: goal predicate realized)
Goal (they): "to take over his job"
Outcome: (not stated)
Goal status: UNKNOWN
Relational structure:
NOT TRUST(he, them)
```

**MOR-0166 (MOR)** — metin (ilk 400 karakter): _There was a jackdaw who was bigger than the other jackdaws. Scorning his fellows, he joined the company of the ravens, having decided to spend his life as a member of their flock. The ravens, however, did not recognize the voice of this bird or his appearance, so they attacked him and drove him away. Rejected by the ravens, he went back again to the jackdaws. But the jackdaws were angry about his …_

```
Goal and outcome:
Goal: "to spend his life as a member of their flock"
Outcome: "they attacked him"
Goal status: UNKNOWN
State transition:
Entity: he | SOCIAL_RELATIONSHIP: BOND | action: "he joined the company of the ravens"
Relational structure:
HARM(they, him)
REFUSE(ANIMAL_1, "to accept him")
RECEIVE(ANIMAL_1, him)
Arguments: ANIMAL_1 = jackdaw
```

**ANB-0013 (ANB)** — metin (ilk 400 karakter): _Once, there was an accomplished lawyer named Robert. He was highly respected in his field, winning cases with an uncanny ease and expertise. However, he grew tired of the endless lawsuits, the constant debating, and the late-night preparation for trials. He yearned for a drastic change, something that could offer him a chance at a different lifestyle.  One day, Robert made a decision that shocke…_

```
Goal and outcome:
Goal (He): "to obtain an MBA degree"
Action: "to return to university"
Outcome: (not stated)
Goal status: UNKNOWN
Goal: "to find a place"
Outcome: "finding contentment in what one already has"
Goal status: ACHIEVED (evidence: goal predicate realized)
```

**BB-011 (BB)** — metin (ilk 400 karakter): _My friend Amir told me that he went to the casino again last week, he lost everything he had and came back with an empty pocket. This weekend he told me that he's going to go to the casino again. I'm willing to bet that he wouldn't be able to afford groceries by next week._

```
State transition:
Entity: he | POSSESSION: LOSS | action: "he lost everything he had"
Relational structure:
LOSE(he, everything)
```

**ARN-0143 (ARN)** — metin (ilk 400 karakter): _She had a ton of schoolwork to do, and she hadn't taken any time to relax in weeks. She was getting so stressed and tired that it was hard for her to concentrate and she was working slowly. She decided to take a day off to sleep and watch her favorite shows. The next day she returned to her schoolwork with renewed vigor and concentration._

```
Goal and outcome:
Goal (She): "to take a day off"
Action: "she returned to her schoolwork with renewed vigor and concentration"
Outcome: (not stated)
Goal status: UNKNOWN
Goal (She): "to sleep"
```

**MOR-0203 (MOR)** — metin (ilk 400 karakter): _A bird catcher laid out his net, tying some tame doves to the net as decoys. He then stood off at a distance, waiting to see what would happen. Some wild doves flew up to the tame doves and became entangled in the knots of the net. When the bird catcher ran up and began to grab them, the wild doves got angry at the tame doves, since the tame doves had not warned them about the trap even though the…_

```
Goal and outcome:
Goal (it): "us to protect the interests of our masters"
Action: "it is better"
Outcome: (not stated)
Goal status: UNKNOWN
Goal (us): "to please our relations"
Relational structure:
NOT PROTECT(ANIMAL_1, them)
PROTECT(us, ENTITY_1) [intended, not stated as done]
Arguments: ANIMAL_1 = dove; ENTITY_1 = interest
```

**ANB-0047 (ANB)** — metin (ilk 400 karakter): _Derek, the seasoned poker player, stared intently at the hand he was dealt. His cool, calm, collected exterior masked the thrill rushing through his veins. After hours of mediocre hands, this was the one he'd been waiting for - a straight flush in spades. The corners of his lips tilted upwards in a barely visible smile.   Across the table, his opponents, a tough group of poker regulars, continue…_

```
State transition:
Entity: the last round | AVAILABILITY: GAIN | action: "the last round arrived with a deep breath"
```

**BB-023 (BB)** — metin (ilk 400 karakter): _A spy needed to smuggle a code book into a foreign country without being caught by the country's custom agents. He interviewed four convicted drug traffickers to find out the techniques they had successfully used to smuggle into the country packages of drugs that were the same size as the code book._

```
State transition:
Entity: He | POSSESSION: GAIN | action: "to find out the techniques"
```

**ARN-0147 (ARN)** — metin (ilk 400 karakter): _One day a homeowner was performing regular maintenance of his property. He paid attention to every aspect of the place - from the garden to the facade of the house. He maintained it as a sense of pride and personal fastidiousness. On one fine day, he looked up to gaze upon his house wherein the distance he spotted a neighbour's house. He saw with some envy that his neighbour's house appeared more …_

```
Goal and outcome:
Goal (he): "to gaze upon his house"
Action: "On one fine day he looked up"
Outcome: (not stated)
Goal status: UNKNOWN
Goal (he): "to attain with his"
State transition:
Entity: his neighbour's house | AVAILABILITY: GAIN | action: "his neighbour's house appeared pristine"
```
