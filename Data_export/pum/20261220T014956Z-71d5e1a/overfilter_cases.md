# D27-OVERFILTER — doğru ve merkezi ilişkilerin elenmesi (`20261220T014956Z-71d5e1a`)

Kaynak: PUM 01 kör denetim **ön etiketleri** (LLM alt ajanı, tek denetçi; insan doğrulaması YOK). Kapsam: D22'nin G3'te gönderdiği ilişkiler. G3, D27 için geliştirme verisidir: buradaki iyileşme bağımsız kanıt DEĞİLDİR. Düzeltilen satırların eski etiketi aktarılmaz (`pending_review`).

- D27 1.0.0'ın elediği doğru+merkezi ilişki: **23** (hepsi aşağıda kart olarak).
- Diğer doğru (merkezi olmayan) kayıplar: **16** — ilk eleme nedeni: {'sense': 4, 'salience': 7, 'role': 5}.

## Kurtarma maliyeti (D27 1.0.0'a göre)

| Varyant | Kurtarılan doğru+merkezi | Yeni tutulan yanlış | Yeni tutulan belirsiz | Yeni kaybedilen doğru | Yanlış / kurtarılan |
|---|---|---|---|---|---|
| D27v11-sal | 12 | 6 | 3 | 0 | 0.5 |
| D27v11-sr | 5 | 1 | 0 | 0 | 0.2 |
| D27v11 | 18 | 7 | 4 | 0 | 0.39 |
| D27v11[order] | 18 | 9 | 4 | 0 | 0.5 |

Kapsama artışı tek başına başarı sayılmaz: yeni tutulan yanlış ilişkiler modele gönderilen bloğa girer.

| # | İlişki | D22 satırı | İlk eleme (1.0.0) | D27v11 sonucu |
|---|---|---|---|---|
| 1 | [G3-100203-R00](#g3-100203-r00) | `FAIL(ENTITY_1)` | salience:peripheral(score 0) | olduğu gibi tutuldu |
| 2 | [G3-100347-R00](#g3-100347-r00) | `GIVE(PERSON_1, him, ENTITY_1)` | role:ambiguous_pronoun:him(2 candidates) | olduğu gibi tutuldu |
| 3 | [G3-100460-R00](#g3-100460-r00) | `REFUSE(everyone, "lending me money")` | salience:peripheral(score 0) | olduğu gibi tutuldu |
| 4 | [G3-100485-R01](#g3-100485-r01) | `GIVE(she, them, RESOURCE_1)` | role:ambiguous_pronoun:she(3 candidates) | olduğu gibi tutuldu |
| 5 | [G3-100838-R00](#g3-100838-r00) | `ATTEMPT(GROUP_1, "to save money")` | sense:lesk:lexname verb.consumption ∉ ATTEMPT | olduğu gibi tutuldu |
| 6 | [G3-200016-R00](#g3-200016-r00) | `REFUSE(PERSON_1, ENTITY_1)` | salience:peripheral(score 0) | olduğu gibi tutuldu |
| 7 | [G3-200041-R00](#g3-200041-r00) | `NOT HARM(ENTITY_1) [modal]` | role:missing_object | silindi (eleme) |
| 8 | [G3-200083-R00](#g3-200083-r00) | `HARM(you)` | role:passive: 'you' is the patient; agent not stated | silindi (eleme) |
| 9 | [G3-200090-R01](#g3-200090-r01) | `NOT HARM(he, her) [intended, not stated as done]` | role:ambiguous_pronoun:he(2 candidates) | olduğu gibi tutuldu |
| 10 | [G3-200157-R00](#g3-200157-r00) | `HARM(you, ENTITY_1) [conditional]` | salience:peripheral(score 0) | olduğu gibi tutuldu |
| 11 | [G3-200186-R00](#g3-200186-r00) | `ATTEMPT(he, "to swat the fly")` | role:ambiguous_pronoun:he(2 candidates) | olduğu gibi tutuldu |
| 12 | [G3-200251-R00](#g3-200251-r00) | `DECEIVE(he, ANIMAL_1)` | role:ambiguous_pronoun:he(4 candidates) | olduğu gibi tutuldu |
| 13 | [G3-200251-R03](#g3-200251-r03) | `HARM(ANIMAL_2, him) [modal]` | role:ambiguous_pronoun:him(5 candidates) | olduğu gibi tutuldu |
| 14 | [G3-200261-R07](#g3-200261-r07) | `GIVE(PERSON_3, him, ENTITY_1)` | role:ambiguous_pronoun:him(6 candidates) | silindi (eleme) |
| 15 | [G3-200266-R01](#g3-200266-r01) | `HARM(ANIMAL_2, him)` | role:ambiguous_pronoun:him(6 candidates) | silindi (eleme) |
| 16 | [G3-200308-R01](#g3-200308-r01) | `HARM(ANIMAL_1, him)` | role:reported/quoted → tagged [reported, not asserted] | silindi (eleme) |
| 17 | [G3-200341-R02](#g3-200341-r02) | `SUCCEED(I, "to capture an ostrich in my talons") [reported, not asserted]` | salience:peripheral(score 0) | olduğu gibi tutuldu |
| 18 | [G3-200447-R00](#g3-200447-r00) | `HARM(PERSON_1, them)` | role:ambiguous_pronoun:them(3 candidates) | olduğu gibi tutuldu |
| 19 | [G3-200447-R03](#g3-200447-r03) | `NOT LOSE(I)` | salience:peripheral(score 0) | olduğu gibi tutuldu |
| 20 | [G3-200454-R00](#g3-200454-r00) | `HARM(some, her)` | role:ambiguous_pronoun:her(2 candidates) | olduğu gibi tutuldu |
| 21 | [G3-200454-R02](#g3-200454-r02) | `HARM(who, me) [intended, not stated as done]` | salience:peripheral(score 0) | olduğu gibi tutuldu |
| 22 | [G3-200554-R00](#g3-200554-r00) | `REFUSE(he, "to touch it")` | sense:lesk:lexname verb.possession ∉ REFUSE | olduğu gibi tutuldu |
| 23 | [G3-300180-R00](#g3-300180-r00) | `HARM(he, me)` | salience:peripheral(score 0) | düzeltildi → pending_review (eski etiket aktarılmaz) |

## G3-100203-R00

- **Kaynak cümle** (karakter [326, 475]): "After the project failed, I found out that his background was actually all in data processing and he had no experience with embedded software at all."
- **Kaynak ifade** (karakter [332, 350]): "the project failed" · fiil `failed` [344, 350]
- **Gönderilen D22 satırı:** `FAIL(ENTITY_1)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `salience:peripheral(score 0)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları [] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `FAIL(ENTITY_1)` | — | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `FAIL(ENTITY_1)` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `FAIL(ENTITY_1)` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-100347-R00

- **Kaynak cümle** (karakter [195, 302]): "His boss noticed how hard he was working and offered him a raise, as well as his choice in future projects."
- **Kaynak ifade** (karakter [195, 259]): "His boss offered him a raise" · fiil `offered` [240, 247]
- **Gönderilen D22 satırı:** `GIVE(PERSON_1, him, ENTITY_1)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:him(2 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:him(2 candidates)`, `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['ambiguous_pronoun:him(2 candidates)'] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `GIVE(PERSON_1, him, ENTITY_1)` | role:ambiguous_pronoun:him(2 candidates) | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `GIVE(PERSON_1, him, ENTITY_1)` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `GIVE(PERSON_1, him, ENTITY_1)` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-100460-R00

- **Kaynak cümle** (karakter [152, 275]): "When everyone started to deny lending me money, I picked up odd jobs like selling magazines, selling food near schools etc."
- **Kaynak ifade** (karakter [174, 198]): "to deny lending money" · fiil `deny` [177, 181]
- **Gönderilen D22 satırı:** `REFUSE(everyone, "lending me money")` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `salience:peripheral(score 0)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `lesk_compatible` (lesk) · rol notları [] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `REFUSE(everyone, "lending me money")` | — | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `REFUSE(everyone, "lending me money")` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `REFUSE(everyone, "lending me money")` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-100485-R01

- **Kaynak cümle** (karakter [313, 384]): "All the other kids came in slowly, so she gave them vegetables instead."
- **Kaynak ifade** (karakter [351, 375]): "she gave them vegetables" · fiil `gave` [355, 359]
- **Gönderilen D22 satırı:** `GIVE(she, them, RESOURCE_1)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:she(3 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:she(3 candidates)`, `role:ambiguous_pronoun:them(3 candidates)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['ambiguous_pronoun:she(3 candidates)', 'ambiguous_pronoun:them(3 candidates)'] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 0, 'recurring_actor': 1, 'outcome_link': 2, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:ambiguous_pronoun:she(3 candidates); role:ambiguous_pronoun:them(3 candidates); reliability:low<medium | rejected |
| D27v11-sr | olduğu gibi tutuldu | `GIVE(she, them, RESOURCE_1)` | — | sent |
| D27v11 | olduğu gibi tutuldu | `GIVE(she, them, RESOURCE_1)` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `GIVE(she, them, RESOURCE_1)` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-100838-R00

- **Kaynak cümle** (karakter [0, 93]): "The company tried to save money by avoiding hiring a lawyer to interpret the new legislation."
- **Kaynak ifade** (karakter [0, 31]): "The company tried to save money" · fiil `tried` [12, 17]
- **Gönderilen D22 satırı:** `ATTEMPT(GROUP_1, "to save money")` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `sense:lesk:lexname verb.consumption ∉ ATTEMPT`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `sense:lesk:lexname verb.consumption ∉ ATTEMPT`
- **Ayrı izler:** anlam `mismatch` (lesk:lexname verb.consumption ∉ ATTEMPT) · rol notları [] · güvenilirlik `low` · önem (diğer adaylar sağken) `secondary` {'event_link': 1, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 1} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | sense:lesk:lexname verb.consumption ∉ ATTEMPT; reliability:low<medium | rejected |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `ATTEMPT(GROUP_1, "to save money")` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `ATTEMPT(GROUP_1, "to save money")` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200016-R00

- **Kaynak cümle** (karakter [224, 304]): "The Members carried out their resolve and refused their assistance to the Belly."
- **Kaynak ifade** (karakter [224, 303]): "The Members refused their assistance to the Belly" · fiil `refused` [266, 273]
- **Gönderilen D22 satırı:** `REFUSE(PERSON_1, ENTITY_1)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `salience:peripheral(score 0)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları [] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `REFUSE(PERSON_1, ENTITY_1)` | — | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `REFUSE(PERSON_1, ENTITY_1)` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `REFUSE(PERSON_1, ENTITY_1)` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200041-R00

- **Kaynak cümle** (karakter [224, 314]): "No beast may hurt a bird henceforth, but all shall dwell together in brotherly friendship."
- **Kaynak ifade** (karakter [224, 241]): "No beast may hurt" · fiil `hurt` [237, 241]
- **Gönderilen D22 satırı:** `NOT HARM(ENTITY_1) [modal]` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:missing_object`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:missing_object`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['missing_object'] · güvenilirlik `low` · önem (diğer adaylar sağken) `secondary` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 2, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:missing_object; reliability:low<medium | rejected |
| D27v11-sr | silindi (eleme) | `None` | role:missing_object; reliability:low<medium | rejected |
| D27v11 | silindi (eleme) | `None` | role:missing_object; reliability:low<medium | rejected |
| D27v11[order] | silindi (eleme) | `None` | role:missing_object; reliability:low<medium | rejected |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200083-R00

- **Kaynak cümle** (karakter [214, 405]): "They replied, You fight and contend with the wind, and consequently you are destroyed; while we on the contrary bend before the least breath of air, and therefore remain unbroken, and escape."
- **Kaynak ifade** (karakter [282, 299]): "you are destroyed" · fiil `destroyed` [290, 299]
- **Gönderilen D22 satırı:** `HARM(you)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:passive: 'you' is the patient; agent not stated`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:passive: 'you' is the patient; agent not stated`, `role:reported/quoted → tagged [reported, not asserted]`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ["passive: 'you' is the patient; agent not stated", 'reported/quoted → tagged [reported, not asserted]'] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 2, 'final_sentence_with_link': 1, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:passive: 'you' is the patient; agent not stated; role:reported/quoted → tagged [reported, not asserted]; reliability:low<medium | rejected |
| D27v11-sr | silindi (eleme) | `None` | role:passive: 'you' is the patient; agent not stated; role:reported/quoted → tagged [reported, not asserted]; reliability:low<medium | rejected |
| D27v11 | silindi (eleme) | `None` | role:passive: 'you' is the patient; agent not stated; role:reported/quoted → tagged [reported, not asserted]; reliability:low<medium | rejected |
| D27v11[order] | silindi (eleme) | `None` | role:passive: 'you' is the patient; agent not stated; role:reported/quoted → tagged [reported, not asserted]; reliability:low<medium | rejected |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200090-R01

- **Kaynak cümle** (karakter [215, 280]): "He had come to care for her and promised he would never harm her."
- **Kaynak ifade** (karakter [256, 279]): "he would never harm her" · fiil `harm` [271, 275]
- **Gönderilen D22 satırı:** `NOT HARM(he, her) [intended, not stated as done]` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:he(2 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:he(2 candidates)`, `role:ambiguous_pronoun:her(2 candidates)`, `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `lesk_compatible` (lesk) · rol notları ['ambiguous_pronoun:he(2 candidates)', 'ambiguous_pronoun:her(2 candidates)'] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `NOT HARM(he, her) [intended, not stated as done]` | role:ambiguous_pronoun:he(2 candidates); role:ambiguous_pronoun:her(2 candidates) | sent |
| D27v11-sr | silindi (eleme) | `None` | role:ambiguous_pronoun:he(2 candidates); role:ambiguous_pronoun:her(2 candidates); salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `NOT HARM(he, her) [intended, not stated as done]` | role:ambiguous_pronoun:he(2 candidates); role:ambiguous_pronoun:her(2 candidates) | sent |
| D27v11[order] | olduğu gibi tutuldu | `NOT HARM(he, her) [intended, not stated as done]` | role:ambiguous_pronoun:he(2 candidates); role:ambiguous_pronoun:her(2 candidates) | sent |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200157-R00

- **Kaynak cümle** (karakter [110, 267]): "Apollo immediately explained to the snake, 'If you had simply killed the first person who stepped on you, no one would ever have dared to step on you again!'"
- **Kaynak ifade** (karakter [157, 214]): "you had killed the first person who stepped on you" · fiil `killed` [172, 178]
- **Gönderilen D22 satırı:** `HARM(you, ENTITY_1) [conditional]` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `salience:peripheral(score 0)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları [] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `HARM(you, ENTITY_1) [conditional]` | — | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `HARM(you, ENTITY_1) [conditional]` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `HARM(you, ENTITY_1) [conditional]` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200186-R00

- **Kaynak cümle** (karakter [0, 120]): "A bald man was bitten on the head by a fly and when he tried to swat the fly he gave himself a serious slap on the head."
- **Kaynak ifade** (karakter [52, 76]): "he tried to swat fly" · fiil `tried` [55, 60]
- **Gönderilen D22 satırı:** `ATTEMPT(he, "to swat the fly")` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:he(2 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:he(2 candidates)`, `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['ambiguous_pronoun:he(2 candidates)'] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `ATTEMPT(he, "to swat the fly")` | role:ambiguous_pronoun:he(2 candidates) | sent |
| D27v11-sr | silindi (eleme) | `None` | role:ambiguous_pronoun:he(2 candidates); salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `ATTEMPT(he, "to swat the fly")` | role:ambiguous_pronoun:he(2 candidates) | sent |
| D27v11[order] | olduğu gibi tutuldu | `ATTEMPT(he, "to swat the fly")` | role:ambiguous_pronoun:he(2 candidates) | sent |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200251-R00

- **Kaynak cümle** (karakter [885, 1033]): "The lion was ashamed to slaughter someone who said such nice things, so he changed his tactics and fooled the monkey with a newly devised stratagem."
- **Kaynak ifade** (karakter [957, 1032]): "he fooled the monkey with a newly devised stratagem" · fiil `fooled` [984, 990]
- **Gönderilen D22 satırı:** `DECEIVE(he, ANIMAL_1)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:he(4 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:he(4 candidates)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['ambiguous_pronoun:he(4 candidates)'] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 1, 'recurring_actor': 1, 'outcome_link': 2, 'final_sentence_with_link': 0, 'protagonist': 1} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:ambiguous_pronoun:he(4 candidates); reliability:low<medium | rejected |
| D27v11-sr | olduğu gibi tutuldu | `DECEIVE(he, ANIMAL_1)` | role:ambiguous_pronoun:he(2 candidates) | sent |
| D27v11 | olduğu gibi tutuldu | `DECEIVE(he, ANIMAL_1)` | role:ambiguous_pronoun:he(2 candidates) | sent |
| D27v11[order] | olduğu gibi tutuldu | `DECEIVE(he, ANIMAL_1)` | role:ambiguous_pronoun:he(2 candidates) | sent |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200251-R03

- **Kaynak cümle** (karakter [1413, 1523]): "No sooner said than done: the obsequious monkey was quickly killed so that the lion could eat him immediately."
- **Kaynak ifade** (karakter [1488, 1510]): "the lion could eat him" · fiil `eat` [1503, 1506]
- **Gönderilen D22 satırı:** `HARM(ANIMAL_2, him) [modal]` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:him(5 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:him(5 candidates)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['ambiguous_pronoun:him(5 candidates)'] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 0, 'recurring_actor': 1, 'outcome_link': 2, 'final_sentence_with_link': 1, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:ambiguous_pronoun:him(5 candidates); reliability:low<medium | rejected |
| D27v11-sr | olduğu gibi tutuldu | `HARM(ANIMAL_2, him) [modal]` | — | sent |
| D27v11 | olduğu gibi tutuldu | `HARM(ANIMAL_2, him) [modal]` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `HARM(ANIMAL_2, him) [modal]` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200261-R07

- **Kaynak cümle** (karakter [823, 926]): "The farmer then went to the field and told the boy to give him some bread, so the boy gave him a stone."
- **Kaynak ifade** (karakter [901, 925]): "the boy gave him a stone" · fiil `gave` [909, 913]
- **Gönderilen D22 satırı:** `GIVE(PERSON_3, him, ENTITY_1)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:him(6 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:him(6 candidates)`
- **Ayrı izler:** anlam `lesk_compatible` (lesk) · rol notları ['ambiguous_pronoun:him(6 candidates)'] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 2, 'recurring_actor': 2, 'outcome_link': 2, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:ambiguous_pronoun:him(6 candidates); reliability:low<medium | rejected |
| D27v11-sr | silindi (eleme) | `None` | role:ambiguous_pronoun:him(4 candidates); reliability:low<medium | rejected |
| D27v11 | silindi (eleme) | `None` | role:ambiguous_pronoun:him(4 candidates); reliability:low<medium | rejected |
| D27v11[order] | silindi (eleme) | `None` | role:ambiguous_pronoun:him(4 candidates); reliability:low<medium | rejected |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200266-R01

- **Kaynak cümle** (karakter [78, 305]): "He reached the river Nile and when he found a lion there, he was afraid and climbed up a tree; in the tree, he saw a snake and was practically scared to death, so he threw himself into the river, where a crocodile devoured him."
- **Kaynak ifade** (karakter [280, 304]): "a crocodile devoured him" · fiil `devoured` [292, 300]
- **Gönderilen D22 satırı:** `HARM(ANIMAL_2, him)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:him(6 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:him(6 candidates)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['ambiguous_pronoun:him(6 candidates)'] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 2, 'final_sentence_with_link': 1, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:ambiguous_pronoun:him(6 candidates); reliability:low<medium | rejected |
| D27v11-sr | silindi (eleme) | `None` | role:ambiguous_pronoun:him(4 candidates); reliability:low<medium | rejected |
| D27v11 | silindi (eleme) | `None` | role:ambiguous_pronoun:him(4 candidates); reliability:low<medium | rejected |
| D27v11[order] | silindi (eleme) | `None` | role:ambiguous_pronoun:him(4 candidates); reliability:low<medium | rejected |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200308-R01

- **Kaynak cümle** (karakter [235, 393]): "After the dog had bitten him, the gardener said, 'It serves me right for making such an effort to pull you out of the well, when all you can do is attack me.'"
- **Kaynak ifade** (karakter [241, 263]): "the dog had bitten him" · fiil `bitten` [253, 259]
- **Gönderilen D22 satırı:** `HARM(ANIMAL_1, him)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:reported/quoted → tagged [reported, not asserted]`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:him(3 candidates)`, `role:reported/quoted → tagged [reported, not asserted]`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['ambiguous_pronoun:him(3 candidates)', 'reported/quoted → tagged [reported, not asserted]'] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 1, 'recurring_actor': 1, 'outcome_link': 2, 'final_sentence_with_link': 1, 'protagonist': 1} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:reported/quoted → tagged [reported, not asserted]; role:ambiguous_pronoun:him(3 candidates); reliability:low<medium | rejected |
| D27v11-sr | silindi (eleme) | `None` | role:reported/quoted → tagged [reported, not asserted]; role:ambiguous_pronoun:him(3 candidates); reliability:low<medium | rejected |
| D27v11 | silindi (eleme) | `None` | role:reported/quoted → tagged [reported, not asserted]; role:ambiguous_pronoun:him(3 candidates); reliability:low<medium | rejected |
| D27v11[order] | silindi (eleme) | `None` | role:reported/quoted → tagged [reported, not asserted]; role:ambiguous_pronoun:him(3 candidates); reliability:low<medium | rejected |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200341-R02

- **Kaynak cümle** (karakter [455, 560]): "The kite said, 'Well, on several occasions I have managed to capture an ostrich in my talons and eat it.'"
- **Kaynak ifade** (karakter [477, 534]): "on several occasions I have managed to capture an ostrich" · fiil `managed` [505, 512]
- **Gönderilen D22 satırı:** `SUCCEED(I, "to capture an ostrich in my talons") [reported, not asserted]` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `salience:peripheral(score 0)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `confirmed` (manage:+to(xcomp)) · rol notları [] · güvenilirlik `high` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `SUCCEED(I, "to capture an ostrich in my talons") [reported, not asserted]` | — | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `SUCCEED(I, "to capture an ostrich in my talons") [reported, not asserted]` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `SUCCEED(I, "to capture an ostrich in my talons") [reported, not asserted]` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200447-R00

- **Kaynak cümle** (karakter [351, 436]): "All of a sudden, the mules were set upon by robbers who attacked them from an ambush."
- **Kaynak ifade** (karakter [403, 435]): "who attacked them from an ambush" · fiil `attacked` [407, 415]
- **Gönderilen D22 satırı:** `HARM(PERSON_1, them)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:them(3 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:them(3 candidates)`
- **Ayrı izler:** anlam `lesk_compatible` (lesk) · rol notları ['ambiguous_pronoun:them(3 candidates)'] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 1, 'recurring_actor': 1, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 1} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | role:ambiguous_pronoun:them(3 candidates); reliability:low<medium | rejected |
| D27v11-sr | olduğu gibi tutuldu | `HARM(PERSON_1, them)` | role:ambiguous_pronoun:them(2 candidates) | sent |
| D27v11 | olduğu gibi tutuldu | `HARM(PERSON_1, them)` | role:ambiguous_pronoun:them(2 candidates) | sent |
| D27v11[order] | olduğu gibi tutuldu | `HARM(PERSON_1, them)` | role:ambiguous_pronoun:them(2 candidates) | sent |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200447-R03

- **Kaynak cümle** (karakter [593, 814]): "When the mule who had lost all his riches began to complain, the other mule declared, 'As for me, I am quite content to have been treated with contempt: it means that I suffered no injury and lost none of my possessions!'"
- **Kaynak ifade** (karakter [760, 812]): "I lost none of my possessions" · fiil `lost` [785, 789]
- **Gönderilen D22 satırı:** `NOT LOSE(I)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `salience:peripheral(score 0)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları [] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `NOT LOSE(I)` | — | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `NOT LOSE(I)` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `NOT LOSE(I)` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200454-R00

- **Kaynak cümle** (karakter [56, 158]): "The local villagers saw her there and some of them attacked her with sticks or pelted her with stones."
- **Kaynak ifade** (karakter [94, 131]): "some of them attacked her with sticks" · fiil `attacked` [107, 115]
- **Gönderilen D22 satırı:** `HARM(some, her)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `role:ambiguous_pronoun:her(2 candidates)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `role:ambiguous_pronoun:her(2 candidates)`, `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları ['ambiguous_pronoun:her(2 candidates)'] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `HARM(some, her)` | role:ambiguous_pronoun:her(2 candidates) | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `HARM(some, her)` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `HARM(some, her)` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200454-R02

- **Kaynak cümle** (karakter [1107, 1172]): "I have returned as an enemy only to those who wanted to hurt me.'"
- **Kaynak ifade** (karakter [1160, 1170]): "to hurt me" · fiil `hurt` [1163, 1167]
- **Gönderilen D22 satırı:** `HARM(who, me) [intended, not stated as done]` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `salience:peripheral(score 0)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `unknown` (lesk:abstain) · rol notları [] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `HARM(who, me) [intended, not stated as done]` | — | sent |
| D27v11-sr | silindi (eleme) | `None` | salience:peripheral(score 0) | rejected |
| D27v11 | olduğu gibi tutuldu | `HARM(who, me) [intended, not stated as done]` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `HARM(who, me) [intended, not stated as done]` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-200554-R00

- **Kaynak cümle** (karakter [193, 331]): "But he refused to touch it, and said: 'I would most willingly accept your food, if he who had been fed upon it had not had his throat cut."
- **Kaynak ifade** (karakter [197, 219]): "he refused to touch it" · fiil `refused` [200, 207]
- **Gönderilen D22 satırı:** `REFUSE(he, "to touch it")` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `sense:lesk:lexname verb.possession ∉ REFUSE`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `sense:lesk:lexname verb.possession ∉ REFUSE`
- **Ayrı izler:** anlam `mismatch` (lesk:lexname verb.possession ∉ REFUSE) · rol notları [] · güvenilirlik `low` · önem (diğer adaylar sağken) `central` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 2, 'final_sentence_with_link': 1, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | silindi (eleme) | `None` | sense:lesk:lexname verb.possession ∉ REFUSE; reliability:low<medium | rejected |
| D27v11-sr | olduğu gibi tutuldu | `REFUSE(he, "to touch it")` | — | sent |
| D27v11 | olduğu gibi tutuldu | `REFUSE(he, "to touch it")` | — | sent |
| D27v11[order] | olduğu gibi tutuldu | `REFUSE(he, "to touch it")` | — | sent |

- **Kod yolu:** lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`

## G3-300180-R00

- **Kaynak cümle** (karakter [934, 1055]): "I vowed then and there, that as much as it pained me, I cannot forgive Nick for how he insulted me that day at the party."
- **Kaynak ifade** (karakter [1018, 1054]): "he insulted me at the party" · fiil `insulted` [1021, 1029]
- **Gönderilen D22 satırı:** `HARM(he, me)` · ön etiket: anlam **doğru**, önem **merkezi** (insan: yok)
- **1.0.0 kararı:** reject · ilk neden `salience:peripheral(score 0)`
- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** `salience:peripheral(score 0)`
- **Ayrı izler:** anlam `lesk_compatible` (lesk) · rol notları [] · güvenilirlik `medium` · önem (diğer adaylar sağken) `peripheral` {'event_link': 0, 'recurring_actor': 0, 'outcome_link': 0, 'final_sentence_with_link': 0, 'protagonist': 0} · tekilleştirme/bütçe: `rejected`

| Varyant | Karar | Satır | Nedenler | Son durum |
|---|---|---|---|---|
| D27v11-sal | olduğu gibi tutuldu | `HARM(he, me)` | — | sent |
| D27v11-sr | silindi (eleme) | `None` | role:commitment('vowed') → tagged [intended, not stated as done]; salience:peripheral(score 0) | rejected |
| D27v11 | düzeltildi → pending_review (eski etiket aktarılmaz) | `HARM(he, me) [intended, not stated as done]` | role:commitment('vowed') → tagged [intended, not stated as done] | sent |
| D27v11[order] | düzeltildi → pending_review (eski etiket aktarılmaz) | `HARM(he, me) [intended, not stated as done]` | role:commitment('vowed') → tagged [intended, not stated as done] | sent |

- **Kod yolu:** lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)
- **Regresyon testi:** `tests/test_pum02.py::test_overfilter_cards_regression` (karar tablosu) · `tests/test_pum02.py::test_salience_soft_keeps_reliable_single_relation`
