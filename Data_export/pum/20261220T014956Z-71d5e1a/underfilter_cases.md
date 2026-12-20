# D27-UNDERFILTER — yanlış ilişkilerin tutulması (`20261220T014956Z-71d5e1a`)

D27 1.0.0'ın tuttuğu ve kör denetim **ön etiketinde** 'yanlış' olan ilişkiler (G3, geliştirme verisi; insan doğrulaması YOK). Her kart: kaynak, mevcut çıktı, hata türü, kaçıran fonksiyon, önerilen genel kural, karşı örnek, test kimliği ve 1.1.0 sonucu. 'Düzeltildi' sonucu doğruluk iddiası değildir → `pending_review`.

| # | İlişki | 1.0.0 çıktısı | Hata türü (ön etiket) | D27v11-sr | D27v11 |
|---|---|---|---|---|---|
| 1 | [G3-100039-R00](#g3-100039-r00) | `GAIN(ANIMAL_1, ENTITY_1)` | deyim | silindi (eleme) | silindi (eleme) |
| 2 | [G3-100460-R01](#g3-100460-r01) | `GIVE(everyone, me, RESOURCE_1)` | kapsam_olumsuzluk | silindi (eleme) | silindi (eleme) |
| 3 | [G3-100771-R00](#g3-100771-r00) | `LOSE(ENTITY_1, OBJECT_1)` | rol_yön | silindi (eleme) | silindi (eleme) |
| 4 | [G3-100782-R01](#g3-100782-r01) | `GIVE(PERSON_2, RESOURCE_1)` | eksik_argüman | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 5 | [G3-101071-R00](#g3-101071-r00) | `GIVE(ENTITY_1, her, ENTITY_2)` | çok_anlamlı_fiil | silindi (eleme) | silindi (eleme) |
| 6 | [G3-200261-R00](#g3-200261-r00) | `PROTECT(PERSON_1, ANIMAL_1)` | kip_inanç | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 7 | [G3-200261-R01](#g3-200261-r01) | `PROTECT(ANIMAL_1, PERSON_1)` | kip_inanç | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 8 | [G3-200261-R05](#g3-200261-r05) | `GIVE(you, me, ENTITY_1) [reported, not asserted]` | kip_inanç | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 9 | [G3-200308-R00](#g3-200308-r00) | `GIVE(ANIMAL_1, PERSON_1, ENTITY_1)` | deyim | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 10 | [G3-200308-R02](#g3-200308-r02) | `HARM(all, me) [reported, not asserted]` | rol_yön | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 11 | [G3-200357-R01](#g3-200357-r01) | `HARM(PERSON_1, ANIMAL_1)` | rol_yön | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 12 | [G3-200409-R01](#g3-200409-r01) | `GIVE(he, ENTITY_1, ENTITY_2) [modal]` | eksik_argüman | silindi (eleme) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 13 | [G3-200415-R00](#g3-200415-r00) | `GAIN(ANIMAL_1, RESOURCE_1)` | çok_anlamlı_fiil | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 14 | [G3-200472-R00](#g3-200472-r00) | `GIVE(you, ENTITY_1, OBJECT_1)` | eksik_argüman | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 15 | [G3-200551-R05](#g3-200551-r05) | `DECEIVE(ENTITY_4, PERSON_1)` | çok_anlamlı_fiil | silindi (eleme) | silindi (eleme) |
| 16 | [G3-200670-R00](#g3-200670-r00) | `HELP(PERSON_1, him) [intended, not stated as done]` | rol_yön | silindi (eleme) | silindi (eleme) |
| 17 | [G3-200690-R01](#g3-200690-r01) | `GAIN(ANIMAL_1, ANIMAL_1)` | çok_anlamlı_fiil | silindi (eleme) | silindi (eleme) |
| 18 | [G3-200690-R02](#g3-200690-r02) | `HARM(ENTITY_2, some)` | rol_yön | düzeltildi → pending_review (eski etiket aktarılmaz) | düzeltildi → pending_review (eski etiket aktarılmaz) |
| 19 | [G3-300007-R00](#g3-300007-r00) | `DECEIVE(OBJECT_1, you)` | kip_inanç | silindi (eleme) | silindi (eleme) |
| 20 | [G3-300240-R00](#g3-300240-r00) | `NOT REFUSE(he, ENTITY_1) [modal]` | çok_anlamlı_fiil | silindi (eleme) | silindi (eleme) |

D27v11 sonuç dağılımı: {'silindi (eleme)': 9, 'düzeltildi → pending_review (eski etiket aktarılmaz)': 11}.

## G3-100039-R00

- **Kaynak cümle:** "The bees often pollinate the flowers in the early morning, when the dew rests upon the blades of grass and the birds are still finding their tune." · ifade "the birds are finding their tune" [107, 145]
- **Mevcut çıktı (1.0.0):** `GAIN(ANIMAL_1, ENTITY_1)` · D22: `GAIN(ANIMAL_1, ENTITY_1)`
- **Hata türü (ön etiket):** `deyim` — "the birds are still finding their tune" ezgi tutturmak anlamında bir deyim, bir kazanım (GAIN) yok. Kuşlar yalnızca sabah sahnesinin dekoru.
- **Kaçıran fonksiyon (1.0.0):** `sense_check` · lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ["sense:find:idiom(object with subject-possessive: find one's tune/way/voice)"]
- **Uygulanan genel kural:** find + öznenin iyeliği (find their tune/way/voice) deyim (ELE).
- **Karşı örnek (kural tetiklenmemeli):** 'The birds found a nest.' → deyim değil.
- **Test:** `tests/test_pum02.py::test_find_minimal_pairs`

## G3-100460-R01

- **Kaynak cümle:** "When everyone started to deny lending me money, I picked up odd jobs like selling magazines, selling food near schools etc." · ifade "lending me money" [182, 198]
- **Mevcut çıktı (1.0.0):** `GIVE(everyone, me, RESOURCE_1)` · D22: `GIVE(everyone, me, RESOURCE_1)`
- **Hata türü (ön etiket):** `kapsam_olumsuzluk` — 'deny lending me money' borç verme reddedilmiş; etiketsiz GIVE gerçekleşmiş gibi gösteriyor. Olay ret ilişkisinin parçası, destekleyici.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ["role:neg_implicative_governor('deny')"]
- **Uygulanan genel kural:** deny/refuse/avoid/fail/stop + iç olay: iç olay gerçekleşmemiş (ELE).
- **Karşı örnek (kural tetiklenmemeli):** 'Everyone lent me money.' → GIVE korunur.
- **Test:** `tests/test_pum02.py::test_neg_implicative_minimal_pair`

## G3-100771-R00

- **Kaynak cümle:** "Long story short, lost the fishing rod and reel." · ifade "Long story short lost the fishing rod and reel" [146, 193]
- **Mevcut çıktı (1.0.0):** `LOSE(ENTITY_1, OBJECT_1)` · D22: `LOSE(ENTITY_1, OBJECT_1)`
- **Hata türü (ön etiket):** `rol_yön` — 'Long story short, lost the fishing rod' kaybeden anlatıcı, 'story' deyimden yanlış özne alınmış. Oltanın kaybı hikâyenin ana olayı.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ["role:subject_in_discourse_formula('long story short')"]
- **Uygulanan genel kural:** Söylem kalıbındaki ad ('Long story short') özne olamaz (ELE).
- **Karşı örnek (kural tetiklenmemeli):** 'The story ended well.' → özne 'story' geçerli.
- **Test:** `tests/test_pum02.py::test_discourse_formula_subject`

## G3-100782-R01

- **Kaynak cümle:** "Ginny saw how hungry he looked, and inspired by her mom, shared half her sandwich with Mark." · ifade "Ginny shared half her sandwich with Mark" [261, 352]
- **Mevcut çıktı (1.0.0):** `GIVE(PERSON_2, RESOURCE_1)` · D22: `GIVE(PERSON_2, RESOURCE_1)`
- **Hata türü (ön etiket):** `eksik_argüman` — "shared half her sandwich with Mark" alıcı Mark eksik; iki argümanlı GIVE'da sandviç alıcı konumuna düşüyor. Paylaşım hikâyenin ana olayı.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `GIVE(PERSON_2, Mark, RESOURCE_1)` · nedenler ["role:recipient_completed_from_pp('Mark')"]
- **Uygulanan genel kural:** GIVE alıcısı 'to/with' tümlecinde → eklenir (DÜZELT).
- **Karşı örnek (kural tetiklenmemeli):** 'She shared the bread.' → alıcı yok, eklenmez.
- **Test:** `tests/test_pum02.py::test_give_recipient_from_pp`

## G3-101071-R00

- **Kaynak cümle:** "All her worry ended up giving her a stomachache." · ifade "giving her a stomachache" [180, 204]
- **Mevcut çıktı (1.0.0):** `GIVE(ENTITY_1, her, ENTITY_2)` · D22: `GIVE(ENTITY_1, her, ENTITY_2)`
- **Hata türü (ön etiket):** `çok_anlamlı_fiil` — 'worry ended up giving her a stomachache' nedensel kullanım, transfer değil; HARM olmalıydı. Endişenin yan etkisi, destekleyici.
- **Kaçıran fonksiyon (1.0.0):** `sense_check` · lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ['sense:give:light_verb(event/state object noun.state)']
- **Uygulanan genel kural:** give + olay/durum adı: türev fiil varsa o ilişki (bite→HARM), yoksa ELE.
- **Karşı örnek (kural tetiklenmemeli):** 'The man gave the boy a book.' → GIVE korunur.
- **Test:** `tests/test_pum02.py::test_light_verb_give_minimal_pair`

## G3-200261-R00

- **Kaynak cümle:** "A crane and a crow had made a mutual pledge of assistance, agreeing that the crane was to defend the crow from other birds, while the crow would use her powers of prophecy to warn the crane about future events." · ifade "to defend the crow from other birds" [87, 122]
- **Mevcut çıktı (1.0.0):** `PROTECT(PERSON_1, ANIMAL_1)` · D22: `PROTECT(PERSON_1, ANIMAL_1)`
- **Hata türü (ön etiket):** `kip_inanç` — 'agreeing that the crane was to defend the crow' bir söz/anlaşma; etiketsiz PROTECT gerçek olay gibi. Anlaşma masalın çerçevesi.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `PROTECT(PERSON_1, ANIMAL_1) [intended, not stated as done]` · nedenler ['role:was_to → tagged [intended, not stated as done]']
- **Uygulanan genel kural:** 'was to + mastar' yükümlülük → [intended …] (DÜZELT).
- **Karşı örnek (kural tetiklenmemeli):** 'The crane defended the crow.' → gerçek.
- **Test:** `tests/test_pum02.py::test_commitment_modality`

## G3-200261-R01

- **Kaynak cümle:** "A crane and a crow had made a mutual pledge of assistance, agreeing that the crane was to defend the crow from other birds, while the crow would use her powers of prophecy to warn the crane about future events." · ifade "to warn the crane about future events" [172, 209]
- **Mevcut çıktı (1.0.0):** `PROTECT(ANIMAL_1, PERSON_1)` · D22: `PROTECT(ANIMAL_1, PERSON_1)`
- **Hata türü (ön etiket):** `kip_inanç` — 'the crow would use her powers of prophecy to warn' gelecek yükümlülüğü; etiketsiz sunulmuş. Anlaşmanın parçası, çerçeve.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `PROTECT(ANIMAL_1, PERSON_1) [intended, not stated as done]` · nedenler ['role:modal_would → tagged [intended, not stated as done]']
- **Uygulanan genel kural:** 'would' kipi → [intended …] (DÜZELT).
- **Karşı örnek (kural tetiklenmemeli):** 'He gave half to Hermes.' → gerçek.
- **Test:** `tests/test_pum02.py::test_commitment_modality`

## G3-200261-R05

- **Kaynak cümle:** "He said to the boy, 'When I say, give me some bread, I want you to give me a stone.'" · ifade "you to give me a stone" [798, 820]
- **Mevcut çıktı (1.0.0):** `GIVE(you, me, ENTITY_1) [reported, not asserted]` · D22: `GIVE(you, me, ENTITY_1)`
- **Hata türü (ön etiket):** `kip_inanç` — 'I want you to give me a stone' bir istek/talimat; etiketsiz gerçek verme gibi. Çiftçinin hilesi masalın özü.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `GIVE(you, me, ENTITY_1) [reported, not asserted]` · nedenler ['role:reported/quoted → tagged [reported, not asserted]']
- **Önerilen genel kural (uygulanmadı — yeterli genel kanıt yok, çekimser):** söz, istek, koşul, rüya ve uyarı kapsamı kip etiketiyle gösterilmeli
- **Karşı örnek:** —
- **Test:** `tests/test_pum02.py::test_underfilter_open_cases_documented`

## G3-200308-R00

- **Kaynak cümle:** "The gardener lowered himself down into the well to pull the dog out, but the dog only gave the man a nasty bite, thinking that the man intended to plunge him even deeper into the water." · ifade "the dog gave the man a nasty bite" [122, 160]
- **Mevcut çıktı (1.0.0):** `GIVE(ANIMAL_1, PERSON_1, ENTITY_1)` · D22: `GIVE(ANIMAL_1, PERSON_1, ENTITY_1)`
- **Hata türü (ön etiket):** `deyim` — "gave the man a nasty bite" ısırmak anlamında kalıp ifade, bir şey verme (GIVE) değil. Isırık hikâyenin çekirdek olayı.
- **Kaçıran fonksiyon (1.0.0):** `sense_check` · lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `HARM(ANIMAL_1, PERSON_1)` · nedenler ['sense:give:light_verb(deverbal object → HARM)']
- **Uygulanan genel kural:** give + olay/durum adı: türev fiil varsa o ilişki (bite→HARM), yoksa ELE.
- **Karşı örnek (kural tetiklenmemeli):** 'The man gave the boy a book.' → GIVE korunur.
- **Test:** `tests/test_pum02.py::test_light_verb_give_minimal_pair`

## G3-200308-R02

- **Kaynak cümle:** "After the dog had bitten him, the gardener said, 'It serves me right for making such an effort to pull you out of the well, when all you can do is attack me.'" · ifade "attack me" [382, 391]
- **Mevcut çıktı (1.0.0):** `HARM(all, me) [reported, not asserted]` · D22: `HARM(all, me)`
- **Hata türü (ön etiket):** `rol_yön` — "all you can do is attack me" fail köpek (you) olmalı, 'all' yanlış ayrıştırılmış. Bahçıvanın yorumu, aynı olayı tekrar ediyor; ikincil.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `HARM(all, me) [reported, not asserted]` · nedenler ['role:reported/quoted → tagged [reported, not asserted]']
- **Önerilen genel kural (uygulanmadı — yeterli genel kanıt yok, çekimser):** edilgen/ilgi cümleciği/kontrol yapısında eden-etkilenen yönü
- **Karşı örnek:** —
- **Test:** `tests/test_pum02.py::test_underfilter_open_cases_documented`

## G3-200357-R01

- **Kaynak cümle:** "In a dream the father saw his son lying dead, killed by a lion." · ifade "his son killed" [144, 170]
- **Mevcut çıktı (1.0.0):** `HARM(PERSON_1, ANIMAL_1)` · D22: `HARM(PERSON_1, ANIMAL_1)`
- **Hata türü (ön etiket):** `rol_yön` — "killed by a lion" edilgen yapı ters çevrilmiş: zarar veren aslan, oğul değil; ayrıca rüyada olduğu halde etiketsiz. Rüyadaki görüntü, ikincil.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `HARM(lion, PERSON_1) [belief, not asserted]` · nedenler ["role:passive_participle: agent = by-phrase 'lion'", "role:dream('dream') → tagged [belief, not asserted]"]
- **Uygulanan genel kural:** Edilgen sıfat-fiil + by-tümleci: eden = by-tümleci (DÜZELT).
- **Karşı örnek (kural tetiklenmemeli):** 'The lion killed his son.' → yön zaten doğru.
- **Test:** `tests/test_pum02.py::test_passive_participle_direction`

## G3-200409-R01

- **Kaynak cümle:** "A traveller who needed to make a long journey vowed that if he found anything, he would give half of it to Hermes." · ifade "he would give half of it to Hermes" [79, 113]
- **Mevcut çıktı (1.0.0):** `GIVE(he, ENTITY_1, ENTITY_2) [modal]` · D22: `GIVE(he, ENTITY_1, ENTITY_2) [modal]`
- **Hata türü (ön etiket):** `eksik_argüman` — "he would give half of it to Hermes": alıcı argümanı Hermes yerine 'to' olarak çıkarılmış, ilişki anlamsızlaşıyor. Bozulan yemin hikayenin ana noktası.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `GIVE(he, Hermes, ENTITY_2) [modal]` · nedenler ["role:preposition_argument_replaced_by_pobj('Hermes')"]
- **Uygulanan genel kural:** Edat argüman → tümlecin adı (DÜZELT, pending_review).
- **Karşı örnek (kural tetiklenmemeli):** 'He gave the book to Mary.' zaten doğru.
- **Test:** `tests/test_pum02.py::test_give_recipient_from_pp`

## G3-200415-R00

- **Kaynak cümle:** "As he was crossing through a field, a wolf found some barley." · ifade "a wolf found some barley" [36, 60]
- **Mevcut çıktı (1.0.0):** `GAIN(ANIMAL_1, RESOURCE_1)` · D22: `GAIN(ANIMAL_1, RESOURCE_1)`
- **Hata türü (ön etiket):** `çok_anlamlı_fiil` — 'a wolf found some barley' rastlamak; kurt arpayı almadı ('he ignored it'), GAIN yanlış. Olayın başlangıcı, destekleyici.
- **Kaçıran fonksiyon (1.0.0):** `sense_check` · lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `FIND(ANIMAL_1, RESOURCE_1)` · nedenler ['sense:find:discover≠acquire(no acquisition verb follows)']
- **Uygulanan genel kural:** find + cansız ad = bulmak/rastlamak; ardından edinme fiili yoksa GAIN değil FIND (DÜZELT).
- **Karşı örnek (kural tetiklenmemeli):** 'He found a coin and kept it.' → GAIN korunur.
- **Test:** `tests/test_pum02.py::test_find_minimal_pairs`

## G3-200472-R00

- **Kaynak cümle:** "You give wool to other people so that they can make clothes but you take my clothes and ruin them, even though I am the one who feeds you!'" · ifade "You give wool to other people" [370, 399]
- **Mevcut çıktı (1.0.0):** `GIVE(you, ENTITY_1, OBJECT_1)` · D22: `GIVE(you, ENTITY_1, OBJECT_1)`
- **Hata türü (ön etiket):** `eksik_argüman` — "You give wool to other people" alıcı 'to' olarak yanlış ayrıştırılmış, 'other people' olmalı. Çobanın serzenişinin bir parçası, ikincil.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `GIVE(you, people, OBJECT_1)` · nedenler ["role:preposition_argument_replaced_by_pobj('people')"]
- **Uygulanan genel kural:** Edat argüman → tümlecin adı (DÜZELT, pending_review).
- **Karşı örnek (kural tetiklenmemeli):** 'He gave the book to Mary.' zaten doğru.
- **Test:** `tests/test_pum02.py::test_give_recipient_from_pp`

## G3-200551-R05

- **Kaynak cümle:** "Rumour soon betrayed the former Ambassadors." · ifade "Rumour betrayed the former Ambassadors" [874, 917]
- **Mevcut çıktı (1.0.0):** `DECEIVE(ENTITY_4, PERSON_1)` · D22: `DECEIVE(ENTITY_4, PERSON_1)`
- **Hata türü (ön etiket):** `çok_anlamlı_fiil` — 'Rumour soon betrayed the former Ambassadors' ifşa etmek anlamında, aldatma değil. Destekleyici olay.
- **Kaçıran fonksiyon (1.0.0):** `sense_check` · lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ["role:inanimate_agent('Rumour' for DECEIVE)"]
- **Uygulanan genel kural:** Aracılık gerektiren yüklemde (GIVE/DECEIVE/HELP/PROTECT/REFUSE/ATTEMPT) hiçbir anlamı canlı olmayan özne (ELE).
- **Karşı örnek (kural tetiklenmemeli):** 'The fox fooled the crow.' → DECEIVE korunur.
- **Test:** `tests/test_pum02.py::test_inanimate_agent_minimal_pair`

## G3-200670-R00

- **Kaynak cümle:** "A notorious criminal, who had committed countless crimes and been through many jails, made a friend of the Devil to help him out of all his troubles." · ifade "to help him" [113, 124]
- **Mevcut çıktı (1.0.0):** `HELP(PERSON_1, him) [intended, not stated as done]` · D22: `HELP(PERSON_1, him) [intended, not stated as done]`
- **Hata türü (ön etiket):** `rol_yön` — "made a friend of the Devil to help him" yardım eden Şeytan, suçlu değil; rol yanlış. Kurulum, ikincil.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ["role:controller_ambiguous(implicit subject; 'friend' in governing clause)", 'reliability:low<medium']
- **Uygulanan genel kural:** Mastar amaç cümleciğinde örtük özne + yönetici cümlede başka canlı katılımcı → ceza.
- **Karşı örnek (kural tetiklenmemeli):** 'He worked hard to help his mother.' → tek aday, ceza yok.
- **Test:** `tests/test_pum02.py::test_controller_ambiguous`

## G3-200690-R01

- **Kaynak cümle:** "The Rabbit then gathered all the rabbits together, told her story, and sought advice on revenge." · ifade "The Rabbit gathered all the rabbits" [319, 359]
- **Mevcut çıktı (1.0.0):** `GAIN(ANIMAL_1, ANIMAL_1)` · D22: `GAIN(ANIMAL_1, ANIMAL_1)`
- **Hata türü (ön etiket):** `çok_anlamlı_fiil` — "gathered all the rabbits together" bir araya toplamak demek, bir şey elde etmek (GAIN) değil; iki argüman da aynı. İntikam planının hazırlık ayrıntısı.
- **Kaçıran fonksiyon (1.0.0):** `sense_check` · lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ['sense:gather:assemble(animate object)']
- **Uygulanan genel kural:** gather/collect + canlı nesne = bir araya toplama, edinme değil (ELE).
- **Karşı örnek (kural tetiklenmemeli):** 'She gathered some fruit.' → GAIN korunur.
- **Test:** `tests/test_pum02.py::test_gather_minimal_pair`

## G3-200690-R02

- **Kaynak cümle:** "Some of them were killed by the fall; others were eaten by birds and beasts of prey, and the Rabbit finally had the satisfaction of destroying the Eagle's children in revenge for her own." · ifade "Some of them were killed" [767, 791]
- **Mevcut çıktı (1.0.0):** `HARM(ENTITY_2, some)` · D22: `HARM(some, ENTITY_2)`
- **Hata türü (ön etiket):** `rol_yön` — "Some of them were killed by the fall" edilgen; 'some' kurban, 'fall' neden ama roller ters çevrilmiş. Kartalların ölümü hikayenin sonucu.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr düzeltildi → pending_review (eski etiket aktarılmaz) · D27v11 düzeltildi → pending_review (eski etiket aktarılmaz) · satır `HARM(ENTITY_2, some)` · nedenler ["role:passive: swapped roles (agent = by-phrase 'fall', patient = 'Some')"]
- **Önerilen genel kural (uygulanmadı — yeterli genel kanıt yok, çekimser):** edilgen/ilgi cümleciği/kontrol yapısında eden-etkilenen yönü
- **Karşı örnek:** —
- **Test:** `tests/test_pum02.py::test_underfilter_open_cases_documented`

## G3-300007-R00

- **Kaynak cümle:** "Don't let his clothes fool you." · ifade "his clothes fool you" [10, 30]
- **Mevcut çıktı (1.0.0):** `DECEIVE(OBJECT_1, you)` · D22: `DECEIVE(OBJECT_1, you)`
- **Hata türü (ön etiket):** `kip_inanç` — 'Don't let his clothes fool you' olumsuz emir/uyarı; etiketsiz DECEIVE gerçek aldatma gibi. Görünüş-gerçek teması ana nokta.
- **Kaçıran fonksiyon (1.0.0):** `role_check` · lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ["role:negative_imperative('let')"]
- **Uygulanan genel kural:** Olumsuz emir/uyarı kapsamındaki olay gerçekleşmiş sayılmaz (ELE).
- **Karşı örnek (kural tetiklenmemeli):** 'His clothes fooled everyone.' → DECEIVE korunur.
- **Test:** `tests/test_pum02.py::test_neg_imperative_minimal_pair`

## G3-300240-R00

- **Kaynak cümle:** "Garry had always admired Hannah's skills as an analyst, but he couldn't ignore the recent change in her behavior." · ifade "he couldn't ignore the recent change in her behavior" [60, 112]
- **Mevcut çıktı (1.0.0):** `NOT REFUSE(he, ENTITY_1) [modal]` · D22: `NOT REFUSE(he, ENTITY_1) [modal]`
- **Hata türü (ön etiket):** `çok_anlamlı_fiil` — "he couldn't ignore the recent change" görmezden gelememek reddetmemek (NOT REFUSE) değil. Garry'nin fark etmesi kurulum, ikincil.
- **Kaçıran fonksiyon (1.0.0):** `sense_check` · lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **1.1.0 sonucu:** D27v11-sr silindi (eleme) · D27v11 silindi (eleme) · satır `None` · nedenler ["role:litotes('ignore')"]
- **Uygulanan genel kural:** Olumsuz kip + ignore/deny/help/resist (couldn't ignore = fark etti) ilişki değil (ELE).
- **Karşı örnek (kural tetiklenmemeli):** 'He ignored her advice.' → REFUSE korunur.
- **Test:** `tests/test_pum02.py::test_litotes_minimal_pair`
