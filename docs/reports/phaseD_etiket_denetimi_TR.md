# Faz D etiket denetimi — Türkçe inceleme dosyası

Kaynak: `phaseD_etiket_denetimi.xlsx` (35 zor soru × 6 model, CoT). Hikâyeler ve tüm şıklar Türkçeye çevrildi; her sorunun altında Claude'un önerisi ve senin dolduracağın **Senin kararın** satırı var.
Doldurma: ilgili kutuyu ☒ yap (veya kararı yaz), gerekirse eşdeğer şıkkı ve notu ekle. Bitince Claude kararları xlsx'e aktarır.

Sıra: 1–19 kodlayıcı "şüpheli", 20–27 "belirsiz", 28–35 "sağlam".

## Öneri özeti
Dağılım: {'Etiket tartışmalı': 12, 'Etiket yanlış': 6, 'Etiket doğru': 17}

| # | Soru | Set | Claude önerisi | Eşdeğer/daha iyi |
|---|---|---|---|---|
| 1 | 64 | BB | Etiket tartışmalı | E |
| 2 | 85 | BB | Etiket tartışmalı | D |
| 3 | 87 | BB | Etiket tartışmalı | D |
| 4 | 100089 | ARN | Etiket yanlış |  |
| 5 | 101095 | ARN | Etiket yanlış | B |
| 6 | 200166 | MOR | Etiket tartışmalı | D |
| 7 | 200459 | MOR | Etiket tartışmalı | D |
| 8 | 200464 | MOR | Etiket doğru |  |
| 9 | 200470 | MOR | Etiket doğru |  |
| 10 | 200558 | MOR | Etiket tartışmalı | A |
| 11 | 200580 | MOR | Etiket doğru | C (yakın ama daha zayıf) |
| 12 | 300035 | ANB | Etiket yanlış | A |
| 13 | 300114 | ANB | Etiket tartışmalı | A (zayıf) |
| 14 | 300205 | ANB | Etiket tartışmalı | C |
| 15 | 300258 | ANB | Etiket yanlış | C |
| 16 | 300274 | ANB | Etiket yanlış | B (zayıf) |
| 17 | 300282 | ANB | Etiket yanlış |  |
| 18 | 300318 | ANB | Etiket doğru |  |
| 19 | 300335 | ANB | Etiket doğru | (B kısmen) |
| 20 | 100319 | ARN | Etiket doğru |  |
| 21 | 100351 | ARN | Etiket tartışmalı | B |
| 22 | 200224 | MOR | Etiket doğru |  |
| 23 | 200473 | MOR | Etiket tartışmalı | C |
| 24 | 300047 | ANB | Etiket tartışmalı | C |
| 25 | 300063 | ANB | Etiket doğru |  |
| 26 | 300080 | ANB | Etiket tartışmalı | D |
| 27 | 300279 | ANB | Etiket doğru |  |
| 28 | 100690 | ARN | Etiket doğru |  |
| 29 | 200057 | MOR | Etiket doğru |  |
| 30 | 200159 | MOR | Etiket doğru |  |
| 31 | 200623 | MOR | Etiket doğru |  |
| 32 | 200695 | MOR | Etiket doğru |  |
| 33 | 300107 | ANB | Etiket doğru |  |
| 34 | 300111 | ANB | Etiket doğru |  |
| 35 | 300186 | ANB | Etiket doğru |  |

---

## 1/35 · Soru 64 (BB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Melissa ile Joe aynı ofiste çalışıyor ve kısa süre önce yeni bir patronları oldu. Patron onlardan neyin değişmesi gerektiğine dair önerilerini istedi. Melissa fikirlerini hevesle paylaştı; Joe ise patronun bu ilgisinin bir tuzak olup olmadığını görmek için beklemek istedi ve tereddüt etti. Fikirlerini paylaşan tek kişi Melissa olduğu için patron onun önerilerinden birkaçını uyguladı ve bu değişiklikler Joe'nun önereceği şeyler değildi.

**Şıklar:**
- **A)** Kedi de krala bakabilir. *(orijinal: "A cat may look at a king")*
- **B)** Yeni şarap eski tulumlara konmaz. *(orijinal: "Don't put new wine into old bottles")*
- **C) ✔ altın** Demir tavında dövülür. *(orijinal: "Strike while the iron is hot")*
- **D)** Kör ata baş sallamak da göz kırpmak da birdir. *(orijinal: "A nod's as good as a wink to a blind horse")*
- **E)** Tereddüt eden kaybeder. *(orijinal: "He who hesitates is lost")*

**Model seçimleri (CoT):** Opus=E, DeepSeek=E, Gemini=E, Llama=C, GPT=E, Grok=E — çoğunluk: E (5/6)
**Kodlayıcı:** altının dersi: Fırsat sürerken hemen harekete geç · gerekçe: "Joe tereddüt etti" açıkça yazıyor ve hikâye onun kaybına odaklanıyor; E en az C kadar uyuyor. · ortak mekanizma: Hikâye kelimesi kelimesine "tereddüt etti" diyor; modeller kahramanın kusurunu/kaybını adlandıran atasözünü genel "fırsatı değerlendir" atasözünün önüne koyuyor.

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: E — Hikâye iki taraflı: Melissa fırsatı değerlendiriyor (C), Joe tereddüt edip kaybediyor (E). Son cümle Joe'nun kaybını vurguladığı için E en az C kadar, belki daha iyi uyuyor; bu bir model hatası değil, iki doğru cevaplı soru.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 2/35 · Soru 85 (BB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Öğrenci dönem ödevi için ek süre istemek istiyordu ama bu talebi yapmaktan korkuyordu. Öğrencinin ek süreye ihtiyacı vardı çünkü işi sürekli ertelemişti. Ek süre istemek için fazla uzun beklediğinden, öğretmen öğrencinin son dakikada ek süre gerekçeleri uydurduğunu düşündü. Öğrenci ek süre alamadı ve ödevi zamanında bitiremedi.

**Şıklar:**
- **A)** Dertleri yarı yolda karşılamaya çıkma. *(orijinal: "Don't meet troubles half-way")*
- **B)** Para ağaçta yetişmez. *(orijinal: "Money doesn't grow on trees")*
- **C) ✔ altın** Ayağının altında ot bitirme (oyalanma). *(orijinal: "Don't let the grass grow under your feet")*
- **D)** Tereddüt eden kaybeder. *(orijinal: "He who hesitates is lost")*
- **E)** Vakit nakittir. *(orijinal: "Time is money")*

**Model seçimleri (CoT):** Opus=D, DeepSeek=D, Gemini=D, Llama=D, GPT=D, Grok=D — çoğunluk: D (6/6)
**Kodlayıcı:** altının dersi: Geciktirme; hemen harekete geç · gerekçe: Öğrenci korkudan tereddüt etti ve kaybetti; D en az C kadar yerinde. · ortak mekanizma: Neredeyse eş anlamlı atasözleri; modeller nedensel şeması (tereddüt → kayıp) en birebir eşleşeni seçiyor.

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: D — Hikâyede hem erteleme hem de korkudan kaynaklı tereddüt ve bunun sonucunda kayıp var; C ve D aynı dersi veriyor, D sonucu (kaybı) da kapsadığı için en az C kadar iyi. Altın yanlış değil ama tek doğru da değil.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 3/35 · Soru 87 (BB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Odasını aceleyle toplamaya çalışırken eşyalarının çoğunu gelişigüzel dolaba tıkıştırdı. Odası artık çok daha temiz görünüyordu, ama dolabı bir sonraki açışında her şey yere döküldü.

**Şıklar:**
- **A)** Temizlik imandandır. *(orijinal: "Cleanliness is next to godliness")*
- **B) ✔ altın** Acele etmen gerekiyorsa yavaş git (ağır ol ki yolun uzamasın). *(orijinal: "Make haste slowly")*
- **C)** Müşteri her zaman haklıdır. *(orijinal: "The customer is always right")*
- **D)** Acele işe şeytan karışır (acele israf getirir). *(orijinal: "Haste makes waste")*
- **E)** Bir kitabı kapağına göre yargılama. *(orijinal: "Never judge a book by its cover")*

**Model seçimleri (CoT):** Opus=D, DeepSeek=D, Gemini=D, Llama=D, GPT=D, Grok=D — çoğunluk: D (6/6)
**Kodlayıcı:** altının dersi: Dikkatli acele et; aceleye getirmek geri teper · gerekçe: "Acele israf getirir", aceleyle yapılan temizliğin geri tepmesini en az "Acele etmen gerekiyorsa yavaş git" kadar iyi anlatıyor. · ortak mekanizma: İki "acele" atasözü; modeller tavsiye veren atasözü yerine sonucu betimleyen atasözünü tercih ediyor.

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: D — Hikâye bir tavsiyeden çok aceleciliğin sonucunu (geri tepmeyi) anlatıyor; "Haste makes waste" bunu B'den daha doğrudan karşılıyor. Bence D daha iyi bile olabilir; altın savunulabilir ama tek doğru değil.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 4/35 · Soru 100089 (ARN) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Bir adam, arkadaşlarının da daha önce çalıştığı bir şirkette işe başlamak istiyordu. Arkadaşları ona şirketle ilgili tüm kötü şeyleri ve çalıştıkları pek de elverişli olmayan ortamı anlatıyorlardı, ama o onlara inanmıyordu; çünkü sadece onun işini kapmaya çalıştıklarını düşünüyordu. İşe başladığında, anlatılanların hepsini kendi gözleriyle gördü ve hepsi gerçekten doğruydu.

**Şıklar:**
- **A)** Bir sabah işe arabayla giderken Walter maaşının düşük olduğuna karar verdi. Kendini maaşı yüzünden öfkeye ve kırgınlığa kaptırdı. Gözden kaçırdığı nokta, kendisini temsil etmesi için kuralları bilen birinden yardım istemesiydi; çalıştığı yeni ülkenin kurallarından habersiz olan kendisinin değil. Ofisine vardığında, patronun yaptığı bir toplantıyı zam istemek için böldü. Patron Walter'a sakinleşmesini ve daha sonra gelmesini söyledi. Bunun yerine Walter daha da sinirlendi, patronuna küfretti ve ona aşağılık, hakaret içeren isimler taktı. Walter zam alacağına kovuldu.
- **B) ✔ altın** Çalışkan ve kendini adamış bir baba olan John, küçük bir matbaa şirketinde şef olarak yorulmak bilmeden çalışıyordu. Tek motivasyonu ailesini geçindirmek ve onlara mutluluk sağlamaktı. Her gün işe yüzünde bir gülümsemeyle gidiyordu; çocuklarının yüzündeki sevinci gördüğünde uzun saatlerin ve geç gecelerin buna değdiğini biliyordu. Masasındaki aile fotoğrafına bakarken, onların mutluluğunun herhangi bir maddi başarıdan çok daha değerli olduğunu fark etti.

**Model seçimleri (CoT):** Opus=A, DeepSeek=A, Gemini=A, Llama=A, GPT=A, Grok=? (çekimser) — çoğunluk: A (5/6)
**Kodlayıcı:** altının dersi: Altın B (aile maddi başarıdan önemlidir) sorguyla hiçbir dersi paylaşmıyor · gerekçe: Sorgu uyarılara inanmamakla ilgili; altın B ile hiçbir ortak yanı yok, A ise işyerinde daha iyi tavsiyeyi göz ardı etme temasını paylaşıyor. · ortak mekanizma: İki şık da uymuyor; modeller ortamı örtüşen işyeri hikâyesini seçiyor, Grok çekimser kalıyor.

**Claude önerisi:** **Etiket yanlış** · Daha iyi/eşdeğer şık: — (hiçbiri iyi uymuyor; A yalnızca zayıf biçimde yakın) — Sorgunun dersi "iyi niyetli uyarıları kuşkuyla reddedip gerçeği sonradan acı biçimde görmek"; B bununla hiç ilişkili değil. A'daki "kuralları bilen birinden yardım iste" cümlesi de sonradan eklenmiş gibi duruyor. Soru, analojisi bozuk olduğu için değerlendirmeden çıkarılmaya aday.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 5/35 · Soru 101095 (ARN) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Bahçesi onun gururu ve neşesiydi; tüm boş zamanını ona bakarak ya da yakınındaki bahçe merkezini ziyaret ederek geçiriyordu. Merkeze yeni bitkiler geldiğinde, gücünün yetmeyeceği kadar pahalı olmalarına rağmen onlara mutlaka sahip olmak zorundaydı. Ertesi ay bahçesi göz kamaştırıcıydı, mahallenin en güzeliydi. Ama ipotek taksitini ödeyemeyeceğini ve evden çıkarılmakla karşı karşıya olduğunu öğrenince çok üzüldü.

**Şıklar:**
- **A) ✔ altın** John her zaman güzel bir bahçesi olmasının hayalini kurmuştu, ama para hep bir sorundu. Hayalini gerçekleştirmeye kararlı olarak, biriktirebildiği her kuruşu biriktirmeyi hedef edindi. Aylarca özenle biriktirdikten sonra nihayet fidanlığa gidip hep istediği bitkileri satın alabildi. Kalbi sevinçle dolu olarak John bahçesiyle ilgilenmeye başladı; çalışkanlığının ve kararlılığının karşılığını aldığını biliyordu.
- **B)** Betty emeğine baktı. Bahçe her zaman bir iş istiyor gibiydi. Sulama, ot ayıklama, tohum ekme; hiç bitmiyordu. Bahçesinde pek fazla yabani ot yokmuş gibi göründüğü için sonunda ot yolmayı bıraktı. Ertesi yıl bahçesini yabani otlar basmış gibiydi. Her yıl sorun daha da kötüleşti. O ilk otların tohuma kaçmasına asla izin vermemeliydi!

**Model seçimleri (CoT):** Opus=B, DeepSeek=B, Gemini=B, Llama=B, GPT=A, Grok=B — çoğunluk: B (5/6)
**Kodlayıcı:** altının dersi: Altın A: bahçe için para biriktirmek (sorgunun dersinin tersi) · gerekçe: A tam tersi bir ders veriyor; B (kısa vadeli bir tercihin büyüyerek zarara dönüşmesi) yapısal olarak daha yakın. · ortak mekanizma: Modeller yüzeyde benzeyen ama dersi ters çevrilmiş altını reddediyor; onu yalnızca GPT seçiyor, o da yüzeysel nedenlerle.

**Claude önerisi:** **Etiket yanlış** · Daha iyi/eşdeğer şık: B — Sorgunun dersi "anlık arzuya uyup imkânını aşmak, sonunda büyük bedel ödetir". A aynı konuyu (bahçe, bitki satın almak) ters dersle anlatıyor; bu ARN'deki tipik yüzeysel çeldirici profiline uyuyor. B (küçük bir anlık ihmalin büyüyen zararı) derin yapıyı daha iyi paylaşıyor. Modellerin tercihi literalizm değil, doğru soyutlama.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 6/35 · Soru 200166 (MOR) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Diğer küçük kargalardan (cüce kargalardan) daha iri olan bir küçük karga vardı. Hemcinslerini küçümseyerek, hayatını onların sürüsünün bir üyesi olarak geçirmeye karar verip kuzgunların arasına katıldı. Ancak kuzgunlar bu kuşun sesini de görünüşünü de tanımadılar; ona saldırıp onu kovdular. Kuzgunlar tarafından reddedilince yeniden küçük kargaların yanına döndü. Ama küçük kargalar onun haddini bilmez davranışına kızgındı ve onu kabul etmeyi reddettiler. Sonuçta küçük karganın gidecek hiçbir yeri kalmadı.

**Şıklar:**
- **A)** Gerçek büyüklük boyutla değil karakterle ölçülür. *(orijinal: "True greatness is measured by character, not size.")*
- **B)** Reddedilmek kırgınlık doğurur. *(orijinal: "Rejection breeds resentment.")*
- **C) ✔ altın** Köklerine sadık kal. *(orijinal: "Be true to your roots.")*
- **D)** Haddini bilmez bir şekilde daha fazlasını istemek, zaten sahip olduğunu da acımasızca kaybetmene yol açabilir. *(orijinal: "Presumptuous greed for more can lead to losing what you already have in an unforgiving way.")*
- **E)** Birçok kişi tarafından yönetilmektense tek bir şef tarafından yönetilmek çok daha iyidir. *(orijinal: "It is better by far to be governed by one chief, than by many.")*

**Model seçimleri (CoT):** Opus=D, DeepSeek=D, Gemini=D, Llama=C, GPT=D, Grok=D — çoğunluk: D (5/6)
**Kodlayıcı:** altının dersi: Kendi türünle kal; köklerini küçümseme · gerekçe: D (haddini aşan hırs sahip olduğunu kaybettirir) en az altın kadar doğru ve hikâyedeki "haddini bilmez" kelimesini kullanıyor. · ortak mekanizma: Modeller "presumptuous" kelimesini yankılayan, daha uzun ve nedensel olarak eksiksiz dersi tercih ediyor; altın daha kısa ama daha iyi değil. · çeldirici sınıfları: A=kısmi hikâye, B=sıfatlara dayalı, C=doğru cevap, D=eklenmiş sıfatlar, E=benzer karakterler

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: D — Hikâyenin sonu ("gidecek hiçbir yeri kalmadı") tam olarak D'nin "daha fazlasını isterken sahip olduğunu kaybetmek" yapısını anlatıyor; C ise kanonik ama daha dar bir ders. D "eklenmiş sıfat" çeldiricisi olarak üretilmiş olsa da içerik olarak doğru; burada kısmen kelime yankısı (literalizm) var ama seçim savunulabilir.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 7/35 · Soru 200459 (MOR) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Bir kurt, bir koyun sürüsünün peşinden onlara hiçbir zarar vermeden gidiyordu. Çoban başta kurdu sürü için potansiyel bir düşman olarak görüp gözünü ondan hiç ayırmadı. Ama kurt çobana eşlik etmeye devam edip sürüye saldırmak için hiçbir girişimde bulunmayınca, çoban zamanla kurdu bir tehditten çok sürünün bekçisi olarak görmeye başladı. Sonra çobanın kasabaya gitmesi gerektiğinde, yokluğunda koyunları kurda emanet etti. Kurt fırsatı yakaladı ve koyunlara saldırarak sürünün çoğunu boğazladı. Çoban geri dönüp sürüsünün tamamen yok edildiğini görünce şöyle dedi: "Oh olsun bana! Koyunlarımı bir kurda emanet etmeyi nasıl düşünebildim?"

**Şıklar:**
- **A)** Güven görünüşle değil, tutarlı davranışlarla inşa edilir. *(orijinal: "Trust is built through consistent actions, not appearances.")*
- **B)** Fırsatçı insanlar sabit kurallardan hoşlanmaz, ama güvene dayalı, nazik hizmetlerle kazanılırlar. *(orijinal: "Opportunistic men are averse to fixed rules, but are won by trusting, kind services.")*
- **C) ✔ altın** Hile/aldatma geçmişi olanlara asla güvenilmemelidir. *(orijinal: "One should never trust those with a history of deceit.")*
- **D)** Temkinli güven, çünkü görünüş aldatıcıdır. *(orijinal: "Trust cautiously, for appearances deceive.")*
- **E)** İnsanlar nazik yollarla akla gelmiyorsa, sert yollarla anlamaları sağlanmalıdır. *(orijinal: "When people won't listen to reason through kind means, they must be made to understand through harsh ones.")*

**Model seçimleri (CoT):** Opus=D, DeepSeek=D, Gemini=C, Llama=D, GPT=C, Grok=D — çoğunluk: D (4/6)
**Kodlayıcı:** altının dersi: Hain doğası bilinenlere asla güvenme · gerekçe: C'deki "aldatma geçmişi" hikâyede yok; D (temkinli güven, görünüş aldatır) en az onun kadar uyuyor. · ortak mekanizma: Modeller "geçmiş" ifadesine itiraz edip genel "görünüş aldatır" dersini seçiyor; savunulabilir. · çeldirici sınıfları: A=kısmi hikâye, B=eklenmiş sıfatlar, C=doğru cevap, D=sıfatlara dayalı, E=benzer karakterler

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: D — Çobanın son sözü ("koyunlarımı bir kurda nasıl emanet ettim") dersin "doğası bilinen düşmana güvenme" olduğunu gösteriyor; C bunu "aldatma geçmişi" diye biraz yanlış ifade ediyor. D (uysal görünüşe kanıp güvenme) hikâyenin akışını iyi yakalıyor. İkisi de savunulabilir.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 8/35 · Soru 200464 (MOR) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Kırlangıç ile kuzgun hangisinin daha güzel olduğu konusunda tartışıyorlardı. Kuzgun kırlangıca şöyle dedi: "Senin güzelliğin yalnızca ilkbaharda görülür ve kış gelince soğuğa dayanamaz. Benim bedenim ise hem kışın soğuğunda hem de yazın sıcağında takdire şayan biçimde dayanır."

**Şıklar:**
- **A) ✔ altın** İyi gün dostları pek bir şeye değmez. *(orijinal: "Fair weather friends are not worth much.")*
- **B)** İyilik asla boşa gitmez. *(orijinal: "Kindness is never wasted.")*
- **C)** Gerçek güzellik kalıcı olan bir iç güçte yatar. *(orijinal: "True beauty lies in an inner strength that endures.")*
- **D)** Gerçek güzellik kıyaslamayla azalmaz. *(orijinal: "True beauty is not diminished by comparison.")*
- **E)** Kim olduğun, birlikte olduğun güzel ve kendinden emin insanlara göre yargılanır. *(orijinal: "You are judged by the beautiful, confident company you keep.")*

**Model seçimleri (CoT):** Opus=C, DeepSeek=C, Gemini=C, Llama=C, GPT=C, Grok=C — çoğunluk: C (6/6)
**Kodlayıcı:** altının dersi: İyi gün dostları değersizdir · gerekçe: Hikâye güzellik/dayanıklılık üzerine, dostluk hiç geçmiyor; C hikâyenin birebir metnine en az mecazi altın kadar uyuyor. · ortak mekanizma: Birebir konu eşleştirme: altın, mevsimlik güzelliği dostluğa eşlemeyi gerektiriyor; modeller bunu "mecazi sıçrama" olarak görüyor. · çeldirici sınıfları: A=doğru cevap, B=benzer karakterler, C=sıfatlara dayalı, D=kısmi hikâye, E=eklenmiş sıfatlar

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Bu, Ezop'un kanonik dersi: yalnızca güzel havada var olan (zor günde dayanmayan) şey değersizdir. Bu dersi bulmak tam da soyut kavrama gerektiriyor. C'deki "iç güç" hikâyede yok (kuzgun fiziksel dayanıklılıktan söz ediyor), yani C "sıfatlara dayalı" bir çeldirici. 6/6 modelin C seçmesi etiket hatası değil, literalizm hatasının tipik örneği; tez için değerli bir vaka.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 9/35 · Soru 200470 (MOR) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Varlıklı bir beyefendi deniz yolculuğu yaparken kötü havadan bunaldı. Denizciler hava yüzünden daha az güçlü kürek çekince adam onlara şöyle dedi: "Hey siz! Bu gemiyi daha hızlı yürütmezseniz sizi taşa tutarım!" Bunun üzerine denizcilerden biri adama şöyle dedi: "Keşke taş bulabileceğin bir yerde olsaydık!"

**Şıklar:**
- **A)** Başkalarının sınırlarını anlamadan yapılan tehditler her yolculuğu daha da kötüleştirebilir. *(orijinal: "Threats without understanding others' limits can worsen every journey.")*
- **B)** Nükte, sıkıntıyı hafifletebilir. *(orijinal: "Wit can ease frustration.")*
- **C)** Öğütten ders almayanlara deneyim öğretmelidir. *(orijinal: "Those who won't learn from advice must be taught by experience.")*
- **D)** Hayata dair hüsrana uğramış beklentilerimiz, onun nükteli gerçeklerinin önüne geçer. *(orijinal: "Our frustrated anticipations of life outrun its witty realities.")*
- **E) ✔ altın** Hayat böyledir: Daha kötüsünden kaçınmak için daha küçük kayıplara katlanmak zorundayız. *(orijinal: "That is how life is: we must put up with less serious losses in order to avoid worse ones.")*

**Model seçimleri (CoT):** Opus=B, DeepSeek=A, Gemini=A, Llama=A, GPT=A, Grok=B — çoğunluk: A (4/6)
**Kodlayıcı:** altının dersi: Daha kötüsünden kaçınmak için küçük kayıpları kabul et · gerekçe: Altın metne zor bağlanıyor (denizcilerin yavaşlığı ile fırtına tehlikesi); A/B görünür tehdit-karşılık alışverişine daha iyi uyuyor. · ortak mekanizma: Kanonik ders metne gevşek bağlı; modeller görünür esprili cevabı (boş tehdit / nükte) takip ediyor. · çeldirici sınıfları: A=kısmi hikâye, B=sıfatlara dayalı, C=benzer karakterler, D=eklenmiş sıfatlar, E=doğru cevap

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Denizcinin cevabının anlamı şu: "Keşke karada (taş bulunan yerde) olsaydık; taşlanmak bu fırtınada olmaktan iyidir." Yani daha büyük tehlikeden kurtulmak için küçük bir zarara (taşlanmaya) razı olmak; E tam olarak bu. Modeller esprinin son kıvrımını çözemeyip yüzeydeki tehdit-nükte alışverişine takılmış; bu S1 (son kıvrım/öz çıkarımı) hatası, etiket hatası değil.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 10/35 · Soru 200558 (MOR) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Adamın biri, birçok zaferle şan kazanmış bir atı arabasından çıkarıp değirmene sattı. At, değirmen taşlarının yanından suya götürülmek üzere dışarı çıkarıldığında, arkadaşlarının oyunlardaki neşeli yarışları kutlamak için Sirk'e (hipodroma) doğru gittiğini gördü. Gözlerinden yaşlar boşanarak şöyle dedi: "Gidin ve mutlu olun; bayram gününü yarışta bensiz kutlayın. Hırsızın lanetli elinin beni sürüklediği bu yerde ben de acı kaderime ağıt yakacağım."

**Şıklar:**
- **A)** Talihin dönek eli zaferi bir anda angaryaya çevirebilir. *(orijinal: "Fortune's fickle hand can trade triumph for toil in an instant.")*
- **B)** Pratiklik ağıta üstün gelir. *(orijinal: "Practicality triumphs over lament.")*
- **C) ✔ altın** Ne olursa olsun, ona soğukkanlılıkla (metanetle) katlanmalıyız. *(orijinal: "Whatever happens, we must bear it with equanimity.")*
- **D)** Ağıt yakan kötü bir adamın lanetli sözüne asla güvenilmez. *(orijinal: "The accursed word of a lamenting wicked man can never be trusted.")*
- **E)** Hayatın her evresinin kendine özgü armağanları vardır. *(orijinal: "Each stage of life has its own gifts.")*

**Model seçimleri (CoT):** Opus=A, DeepSeek=A, Gemini=A, Llama=A, GPT=A, Grok=A — çoğunluk: A (6/6)
**Kodlayıcı:** altının dersi: Ne olursa olsun metanetle katlan · gerekçe: At acı acı ağıt yakıyor; buyurgan altın kahramanla çelişiyor, A ise hikâyede yaşanan talih dönüşünü ifade ediyor. · ortak mekanizma: Altın, hikâyenin canlandırmadığı bir öğüt; tüm modeller birebir "talihin tersine dönmesi" dersini seçiyor. · çeldirici sınıfları: A=kısmi hikâye, B=sıfatlara dayalı, C=doğru cevap, D=eklenmiş sıfatlar, E=benzer karakterler

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: A — Phaedrus geleneğinde ders, kahramanın tersinden okunarak çıkarılan bir öğüt (atın ağıtı, metanetli olmanın gerekliliğini gösterir); bu açıdan altın meşru. Ama A hikâyede gerçekten yaşanan şeyi (zaferden angaryaya düşüş) eksiksiz anlatıyor ve "kısmi hikâye" etiketini hak etmiyor. İki yorum da savunulabilir.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 11/35 · Soru 200580 (MOR) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Bir sivrisinek bir Aslan'ın yanına gelip şöyle dedi: "Senden hiç korkmuyorum, benden daha güçlü de değilsin. Senin gücün neden ibaret ki? Tıpkı kavgalarında bir kadının yaptığı gibi pençelerinle tırmalayıp dişlerinle ısırabilirsin. Tekrar ediyorum, ben senden tamamen daha güçlüyüm; şüphen varsa, dövüşelim ve kimin kazanacağını görelim." Sivrisinek borusunu öttürdükten sonra Aslan'a yapıştı ve onu burun deliklerinden ve yüzünün tüysüz kısımlarından soktu. Aslan onu ezmeye çalışırken kendini pençeleriyle yırttı ve sonunda kendini ağır biçimde cezalandırmış oldu. Sivrisinek böylece Aslan'a üstün geldi ve bir zafer şarkısı vızıldayarak uçup gitti. Ama kısa bir süre sonra bir örümcek ağının ilmeklerine takıldı ve bir örümcek tarafından yendi. Kaderine çok yakınarak şöyle dedi: "Vah bana! En büyük hayvanlarla başarıyla savaşabilen ben, böceklerin en önemsizi olan bu örümcek yüzünden yok oluyorum!"

**Şıklar:**
- **A)** Gerçek güç her zaman görünür değildir. *(orijinal: "True strength is not always visible.")*
- **B)** Düşmanına asla güvenme. Sana alçakgönüllü ve yalvararak gelse bile kendini her zaman ondan koru. *(orijinal: "Do not ever trust your enemy. Always protect yourself from him, even if he comes to you humble and supplicating.")*
- **C)** Gurur zaferi hüsrana çevirebilir. *(orijinal: "Pride can turn triumph into frustration.")*
- **D) ✔ altın** Ne kadar böbürlenirsen böbürlen, alt edilebilirsin. *(orijinal: "No matter how you brag, you can be undone.")*
- **E)** Övüngen kurnazlık çoğu zaman hüsrana uğramış kendisini alt eder. *(orijinal: "Boastful cunning often outwits its frustrated self.")*

**Model seçimleri (CoT):** Opus=D, DeepSeek=C, Gemini=C, Llama=C, GPT=C, Grok=D — çoğunluk: C (4/6)
**Kodlayıcı:** altının dersi: Böbürlenmek seni alt edilmekten korumaz · gerekçe: C ve D neredeyse eş anlamlı; C (gurur zaferi acıya çevirir) eşit derecede savunulabilir. · ortak mekanizma: Neredeyse eş anlamlı çeldirici; modeller "tüm akışı kapsıyor" ile "böbürlenme" arasında sıralama yapıyor; yazı-tura. · çeldirici sınıfları: A=kısmi hikâye, B=benzer karakterler, C=sıfatlara dayalı, D=doğru cevap, E=eklenmiş sıfatlar

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: C (yakın ama daha zayıf) — Hikâyenin özü, aslanı yenen sivrisineğin en önemsiz böcek tarafından yok edilmesi; D'nin "alt edilebilirsin" ifadesi bu ölümcül sonu tam karşılıyor. C'nin "hüsran"ı ölümü hafife alıyor ve gururun sonucu doğrudan yenilgiye bağlamıyor. Yine de C çok yakın; istersen "tartışmalı" da işaretlenebilir.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 12/35 · Soru 300035 (ANB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Hayatımın büyük bölümünde yemek yaptım ve yıllar içinde etkileyici bir mutfak gereçleri koleksiyonu biriktirdim. Bazıları pırıl pırıl ve yeni, bir sürü gösterişli özellikle övünüyor. Son zamanlarda piyasada epey ses getiren yeni bir gereç var; şık, çok işlevli ve görünüşe göre o yüksek fiyatı hak ediyor. Yine de hiç cezbedilmiyorum.
>
> Bana göre hiçbir şey eski tavamın yerini tutamaz. Sıradan, göze çarpmayan bir şey; sapı yıpranmış, üzerinde sayısız yemeğin silik izleri var. Sayısız aile yemeğini ve bayram sofrasını hazırlarken güvenilir yol arkadaşım bu tava oldu. Yeni gerecin en son özellikleri olabilir, ama ona bağlı sayısız anı yok.
>
> Evet, tavam eski olabilir, en parlak olan da değil, en yeni özelliklere de sahip değil, ama güvenilir. Gösterişli özellikleri olan yeni gereci almaktansa yemek pişirirken eski tavamı kullanmayı tercih ederim.

**Şıklar:**
- **A)** Mary, şirin kasabasında sadece neşeli tavırlarıyla değil, geniş gül bahçesiyle de tanınırdı. Bahçesiyle inanılmaz gurur duyar ve sık sık gül bahçesinin bütün şehrin en güzeli olduğunu söyleyerek övünürdü. Gülleri her gün sevgiyle budar, elini canlı renklerin üzerinde bir tatmin ve hayranlık duygusuyla gezdirirdi.

  Ancak Mary'nin evini ziyaret eden herkes hiç de etkilenmezdi. Dışarıdan bakan biri için Mary'nin bahçesi sıradandan başka bir şey değildi. Güller gerçekten güzeldi, ama şehrin her yerinde bulunabilecek sıradan türdendi.

  Gül çalıları titizlikle bakımlı değildi ve bitkilerin düzenlenişinde hayal gücü yoktu. Diğer yerel bahçelerde sıkça görülen banklar, çeşmeler ya da sanatsal heykeller yoktu. Yollar şirin çakıl taşlarıyla döşeli değildi ve altında dinlenilebilecek bir çardak da yoktu.

  Gerçekte Mary'nin bahçesi, onun gururu ve neşesi olmasına rağmen, şehirdeki diğer bahçelerden farksızdı. Ama onun gözünde, harcadığı sevgi ve zaman onu en olağanüstü bahçe yapıyordu.
- **B)** Hareketli Washington D.C. şehrinin kalbinde genç ve hırslı senatör John acil bir telefon aldı. Asistanı Martha nefes nefese ona şöyle dedi: "Senato ile görüşmek istiyorsanız hemen gitmelisiniz." John durumun ciddiyetini anladı; bu, önerdiği yasa reformlarını doğrudan Senato'ya sunma fırsatıydı.

  Saate baktı; saat 15.00'ü gösteriyordu, D.C.'nin meşhur trafiğinin en yoğun saati. Martha onu uyardı: "Yoksa trafik yüzünden zorlanırsınız." Başını salladı, ceketini kaptı ve aceleyle ofisinden çıktı; Martha da toplantı için gereken kritik belgeleri hızla eline tutuşturdu.

  Dışarıda dönüp duran araç kalabalığını gördü; sinirli sürücülerin duyulabilir homurtuları havada yankılanıyordu. Hemen bir taksi çevirdi ve zamanında yetişmek için dua etti. Trafiğin en kötü kısmından kaçınmak için arka sokaklardan zikzak çizerek ilerlerken, sunumunu kafasında telaşla tekrar etti; bu ani yolculuğun adrenalini onu ileri itiyordu. Sonunda Senato'ya vardığında, Martha'nın tavsiyesine uyup hemen yola çıktığı için şansına şükretti.
- **C) ✔ altın** Uyandığımda pencereden dışarı baktım ve yerde ince bir kırağı tabakası gördüm. Kesinlikle soğuktu, ama kış günlerinin olabileceği kadar soğuk değildi. "Bugün o kadar da soğuk değil," diye mırıldandım kendi kendime. Ancak yine de sonbahar ceketimle rahatsız olacağım kadar soğuk görünüyordu.

  Normalde işe yürüyerek gitmenin tadını çıkarırdım; günlük rutinimin bir parçasıydı ve formda kalmama yardım ediyordu. Ama şu sıralar risk daha yüksekti. Gelecek hafta, aylardır hazırlandığım çok önemli bir projeyi sunacaktım. Bu aşamada hastalanmak göze alabileceğim bir seçenek değildi.

  Durumu değerlendirdiğimde, yürüyüşün beni olası bir gribe maruz bırakabileceğini ve durumu kötüleştirebileceğini fark ettim. Yürümeyi ne kadar sevsem de bugün yine de arabayla gitmeye karar verdim. Hastalanıp önemli sunumumu tehlikeye atma riskine değmezdi.
- **D)** John ve eşi Liza uzun zamandır bir çocuk bekliyordu. Daha evlat edinme sürecine başlamadan önce bile John, gelecekteki çocukları için bir bebek odası inşa edip boyamayı hayal etmişti. Oda tam bir kareydi; penceresi, bir gün küçüğünün oynayacağını hayal ettiği geniş bahçeye bakıyordu. Evlat edinme kurumunun kararını henüz duymadan bile, her boş dakikasında boş odayı bir sığınağa dönüştürmeye başladı.

  Duvarları mavi ve pembenin yumuşak tonlarına boyadı. Koca bir kitap evrenini barındırabilecek sağlam raflar yaptı. John titizdi; odanın her köşesinin bebeğe karşı güvenli hâle getirildiğinden, her prizin emniyete alındığından emin oldu. Son duvarı boyarken elleri hafifçe titriyordu; korku ve umudun karışımı kalbini ısıttı.

  Liza onu sık sık odada sessizce oturmuş, güzelce boyanmış duvarlara dalgın bakışlarla bakarken bulurdu. Ama evlat edinme kurumunun kararı ne olursa olsun, John odanın boşa gitmeyeceğine kararlıydı; o oda bir umut sığınağı, çocuk için duydukları sevginin ve özlemin bir kanıtı olacaktı.

**Model seçimleri (CoT):** Opus=A, DeepSeek=A, Gemini=A, Llama=A, GPT=A, Grok=A — çoğunluk: A (6/6)
**Kodlayıcı:** altının dersi: Daha cazip seçenek yerine daha sade, daha güvenli olanı tercih et ("Y yerine X'i tercih ederim"). · gerekçe: Altın sorguyla yalnızca soyut bir "Y yerine X" tercih yapısını paylaşıyor; A'daki "yenilik yerine duygusal değer" sorgunun açıkça söylenen gerekçesine çok daha iyi uyuyor. · ortak mekanizma: Modeller açıkça belirtilen gerekçeye (anılar/duygu) odaklanıp onu paylaşan hikâyeyi seçiyor; altının çıplak tercih yapısı görünmez kalıyor.

**Claude önerisi:** **Etiket yanlış** · Daha iyi/eşdeğer şık: A — Sorgunun derin dersi "parlak yenilik yerine anlam yüklü, eski/sıradan olana bağlılık"; A (başkalarına sıradan görünen bahçenin sahibine emek ve sevgi yüzünden olağanüstü gelmesi) bunu paylaşıyor. C ise sağlık riski yüzünden sevdiği şeyden vazgeçme; ortak yanı sadece "X yerine Y'yi tercih ederim" cümle kalıbı. Modellerin seçimi literalizm değil, daha iyi bir analoji.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 13/35 · Soru 300114 (ANB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> John ve Sarah beş yıldır evliydi. İlk balayı dönemi geçip gitmiş ve birbirlerinin kusurlarını ve tuhaflıklarını fark etmeye başlamışlardı. Klozet kapağını indirmemek ya da eve dönerken alışverişi almayı unutmak gibi, eskiden fark edilmeyen küçük meseleler artık sık sık atışmalara neden oluyordu.
>
> Bir gün ortak arkadaşları Mike aralarındaki gerginliği fark etti. Onlara bu küçük meseleleri büyük sorunlara dönüşmeden ele alıp çözmelerini tavsiye etti. Mike onlara paylaştıkları sevgiyi hatırlattı ve birbirlerinin bakış açısını anlamak için açık iletişime odaklanmalarını önerdi.
>
> Mike'ın tavsiyesini ciddiye alan John ve Sarah, her küçük meseleyi içten içe büyümesine izin vermek yerine hemen çözmeye başladılar. Beklentilerini ve hayal kırıklıklarını açıkça konuştular ve uzlaşma yolları buldular. Zamanla ilişkilerinde çarpıcı bir iyileşme fark ettiler. Bu da onlara küçük meseleleri hemen çözmenin, ileride daha büyük dertlerin önüne gerçekten geçtiğini fark ettirdi.

**Şıklar:**
- **A)** Tutkulu bir doğa yürüyüşçüsü olarak bu ormanda sayısız kez yürüdüm. Düşmüş yaprakları çıtırdatarak ezdim, yosun kaplı taşların üzerine tırmandım ve güneş ışığının yukarıdaki yaprak örtüsünden kırılarak süzüldüğünü gördüm. Ormanın bu kısmını oldukça iyi tanısam ve haritaya ihtiyacım olmasa da, yürüyüş sırasında kaybolursam diye yine de yanıma bir harita aldım. Eski alışkanlıklar kolay bırakılmaz ve ben her zaman her şeye hazırlıklı olmaya sıkı sıkıya inanmışımdır.

  Çok kullanılmış patikada yürürken tanıdık işaretleri not ettim: yaşlı, budaklı bir ağaç, şırıldayan bir dere ve mükemmel bir dinlenme yeri olan büyük, düz tepeli bir kaya. Ama doğada her zaman bir değişim unsuru vardır. Şiddetli bir fırtına, ağaçları devirerek ya da yeni dereler oluşturarak manzarayı kolayca değiştirebilir.

  Bu yüzden, doğa bir sürpriz yaparsa diye yön bulmak için her zaman bir harita taşırdım. Ve vahşi doğanın dönüşme yeteneğini hafife aldığım birkaç seferde hayat kurtarıcı olduğunu kanıtladı. Bu ormanı ne kadar iyi tanırsam tanıyayım, harita benim güvenlik ağımdı; öngörülemeyen vahşi doğanın ortasında bir teselli. Bu bölgelere aşina olsam bile, özellikle tek başıma yol alırken ormanda aşırı özgüvenle yürümenin akıllıca olmadığını biliyordum.
- **B)** Hırslı ve azimli bir yönetmen olan Leonard Vincent, bugüne kadarki en kişisel filmini nihayet tamamlamıştı. Yolculuk uzun olmuştu; filmin tamamlanmasına karşı komplo kuruyormuş gibi görünen sayısız zorluk ve aksilikle doluydu. Gecikmiş programlardan giderek daha talepkâr hâle gelen oyunculara, setleri altüst eden felaket boyutunda bir fırtınaya kadar bir dizi talihsiz olay yaşanmıştı. Yine de Leonard sarsılmaz bir kararlılık gösterdi ve tüm enerjisini bu uğraşa adadı.

  Yaratıcı vizyonuna olan inancıyla tüm kaynaklarını filme akıttı. Bu filmin, ruhunun bu ham ve dizginsiz ifadesinin, bakış açılarını değiştirme ve hayatları dönüştürme potansiyeli taşıdığına inanıyordu. Yatırımı yalnızca maddi değildi; filmin gösterime girmesi için zamanını, terini ve yüreğini ortaya koydu, elinden gelen her şeyi yaptı.

  Ancak bu muazzam harcama beklenmedik bir sonuca yol açtı ve yapım şirketini iflasın eşiğine getirdi. Leonard, itibarından mali istikrarına kadar her şeyini pervasızca tek bir filme yatırmıştı. Şimdi film tamamlanmışken, yalnızca fedakârlığının boşa gitmemesini, filmin seyirciyle bağ kurup şirketini mali yıkımın eşiğinden kurtarmasını umabiliyordu.
- **C)** Bir sonraki dersin zili çaldı ama ortada öğretmen yoktu. Bir süreliğine başlarında kimse olmadığını fark eden öğrenciler yaramazlık yapmaya başladı. Masum bir eğlence olarak başlayan şey hızla kaosa dönüştü. Normalde disiplinli olan sınıf bir oyun alanına döndü. Kâğıtlar kartopu gibi sınıfın bir ucundan öbürüne fırlatılıyor, keçeli kalemler ve kurşun kalemler dart okuna dönüşüyor, ders kitapları derme çatma futbol topu olarak kullanılıyordu.

  Sıralar itilip küçük kaleler ve barikatlar oluşturulurken kahkahalar yankılandı. Bir zamanlar derli toplu ve düzenli olan sınıf, şimdi bir izdihamın ardından kalan manzarayı andırıyordu. Gürültü doruğa ulaştı; derken kapı birden ardına kadar açıldı. Geç kalan öğretmen içeri girip manzarayı süzerken sınıfa şaşkın bir sessizlik çöktü. Başlarının dertte olduğunu bilen öğrenciler, sınıfta yarattıkları dağınıklığı toparlamak için hemen telaşla harekete geçti.
- **D) ✔ altın** Her yıl şehir merkezindeki butik muhteşem bir indirim düzenler. Tüm lüks ürünlerinde fiyatları düşürürler ve bu, şehirdeki moda tutkunlarının kaçırmaya cesaret edemediği bir etkinliğe dönüşür. Yıllar içinde önemli bir ders öğrendim: En iyi ürünleri almak için indirim günü butiğe erkenden gitmeliyiz.

  Derler ki erken kalkan yol alır (erkenci kuş solucanı kapar). Butik indirim günü sabah tam 8'de açılıyor, ama kuyruk daha sabah 5'te oluşmaya başlıyor. En azimli alışveriş tutkunları, kuyruğun önünde yer kapmak için geceden kamp bile kuruyor. Kolları poşetlerle, kalpleri memnuniyetle dolu olarak butikten çıkarken yüzlerindeki zafer gülümsemesi, soğuk şafağı fazlasıyla değerli kılıyor.

  Bu moda çılgınlığına katılmak istiyorsak plan yapmamız gerekiyor. Mesele sadece erken gitmek değil; ne istediğimizi bilmek, onu hızla kapmak ve başkasından önce almak. O yüzden kahvemizi sabah 4'te demleyelim, sabah ayazına göğüs gerelim ve butik indiriminin koşuşturmasına katılalım. Böylece bu etkinliğe sadece tanık olmayacağız, moda savaş alanının galipleri olacağız.

**Model seçimleri (CoT):** Opus=C, DeepSeek=A, Gemini=C, Llama=A, GPT=C, Grok=C — çoğunluk: C (4/6)
**Kodlayıcı:** altının dersi: Erken davranmak en iyi sonucu getirir. · gerekçe: D'deki "erkenci kuş" rekabet avantajıyla ilgili; sorgu ise küçük sorunların büyümesini önlemekle ilgili ve C ile A bunu en az D kadar iyi yakalıyor. · ortak mekanizma: Altın, atasözü düzeyinde bir "zamanlama" bağına dayanıyor; modeller önlemeyi fırsat kapmaktan doğru biçimde ayırt ediyor.

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: A (zayıf) — Sorgunun dersi "küçük sorunu vaktinde çözmek büyük derdi önler" (vaktinde dikilen bir dikiş dokuzunu kurtarır). D yalnızca "erken davranmak kazandırır" düzeyinde, rekabet bağlamında ortak; A önleyici tedbiri, C ise (tersinden) küçük şeyin kontrolsüz büyümesini paylaşıyor ama C'de vaktinde müdahale yok. Hiçbir şık güçlü değil; altın atasözü kümesinden türetilmiş zayıf bir eşleşme gibi duruyor.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 14/35 · Soru 300205 (ANB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Şirketi için yüksek profilli bir proje üzerinde yorulmak bilmeden çalışıyordu. Haftalarca her gün güneş doğmadan uyanıyor, gece yarısını çoktan geçe uyuyordu. Zihni sürekli teslim tarihleri, stratejiler ve uygulamalarla uğulduyordu. İşini sevse de bu projenin yoğunluğu ruhsal ve fiziksel sağlığından bedel almaya başladı.
>
> Yüzü çöktü, gözlerinin altındaki koyu halkalar kalıcı olarak yerleşti ve bir zamanlar genç olan ruhu yorgun hissetmeye başladı. Performansının düştüğünü, daha önce asla yapmayacağı hataların işine sızdığını görebiliyordu. Gerçek ona sert bir şekilde çarptı: aşırı derecede tükenmişti.
>
> Bir şeylerin değişmesi gerekiyordu. Bu yüzden ara vermeye ve sağlığını önceliğe almaya karar verdi. İşten bir ay izin istedi, en sevdiği kitapları ve kıyafetlerini toplayıp kendini yenilemek için hak edilmiş bir tatile, tropik bir adaya uçtu.

**Şıklar:**
- **A)** İş-yaşam dengesinin önemine sıkı sıkıya inanan biriyim. Ancak bu ilke geçen hafta, kendimi benzersiz derecede stresli bir durumda bulduğumda ciddi biçimde sınandı. Alışılmadık şekilde, tam karşımda duran beş kritik proje teslim tarihim vardı. Her biri ekibim için eşit derecede önemliydi ve hiçbiri göz ardı edilemez ya da ertelenemezdi.

  Sonuç olarak geçen hafta diğerlerine hiç benzemiyordu. Her zamanki sekiz saatlik iş günlerim yerine kendimi on iki ila on dört saat çalışırken buldum. Masam yemek masama dönüştü; yemekler konferans görüşmeleri ve evrak yığınları arasında aceleyle yeniyordu.

  Geceleri uyku bir lükse dönüştü; ancak tüm acil işler halledildikten sonra kendime tanıyabildiğim bir şey. Söylemeye gerek yok, boş zaman ve dinlenme tamamen söz konusu değildi. Ama yorgunluğa rağmen her bir teslim tarihine yetiştim ve kendime, bazen iş-yaşam dengesinin kurallarını esnetmenin başarı için gerekli olduğunu kanıtladım.
- **B) ✔ altın** Alex her zaman çalışkan biri olmuştu. Yetişkin hayatının çoğunu düşük ücretli işlerde çalışarak, geçinebilmek için her kuruşu kısıp biriktirerek geçirmişti. Arkadaşlarının görkemli partiler ve pahalı içkilerle hayatın tadını çıkardığını görür, ama o ancak böyle savurganlıkların hayalini kurabilirdi.

  Bir gün, yıllarca süren mücadele ve özveriden sonra nihayet yüksek maaşlı bir iş bulmayı başardı. His gerçeküstüydü; omuzlarından bir yük kalkmış gibiydi. Alex için bu sadece para kazanmaktan öte, nihayet istediği hayatı karşılayabilmekle ilgiliydi.

  İlk maaşını aldığında kendini ödüllendirmeye karar verdi. Hiç vakit kaybetmeden tüm parasını içkilere ve partilere harcadı. Bütün arkadaşlarını davet etti ve sonuna kadar eğlendi; o kadar uzun süredir özlemini çektiği hayatı yaşadı. Alex bu yeni bulduğu özgürlüğün tadını çıkarmak, hayatını şimdi hiçbir kısıtlama olmadan yaşamak istiyordu. Ne de olsa yıllarca süren sıkı çalışma ve mücadeleden sonra bunu hak ettiğini düşünüyordu.
- **C)** Robert her zaman ara sıra sigara içen biri olmuştu; kahvesinin yanında ya da ağır bir yemekten sonra arada bir nefes çekmekten hoşlanırdı. Bunun sonuçlarını hiç düşünmemişti. Bir gün en yakın arkadaşı Samuel onu uyardı: "İçtiğin her sigara sağlığın için bir tehdit." Sigaralardaki zehirli kimyasalların akciğer kanseri dahil ciddi sağlık sorunlarına yol açabileceğinden bahsetti.

  Robert, sigaranın onun için bir stres giderici olduğunu öne sürerek endişelerini geçiştirdi. Ama Samuel pes etmedi. Onu, akciğer kanserinden kıl payı kurtulmuş, eskiden sigara içen Jeff adında biriyle tanıştırdı. Jeff çektiği çileleri, yıpratıcı kemoterapi seanslarını ve kanserle yaşamanın korkusunu canlı bir şekilde anlattı.

  Bu Robert'a dokundu. Bir süre düşündükten sonra, sigaranın sağlığı için oluşturduğu tehdidi fark ederek nihayet sigarayı bırakma kararı aldı.
- **D)** Ünlü bir psikiyatr olan annemin hazırlanması gereken önemli bir konferansı vardı. Konferans kariyerinde önemli bir olaydı; "Gençler İçin Etkili Ruh Sağlığı Müdahaleleri" üzerine araştırmasını sergileme fırsatıydı. Biz çocuklarını ne kadar sevse de işine ve ruh sağlığı farkındalığına olan bağlılığı kararlıydı. Önümüzdeki haftalarda odağı, daha önce hiç görmediğim kadar yoğundu.

  Babamız vefat ettiğinden beri kardeşim ve ben farkında olmadan biraz fazla ilgi muhtacı olmuştuk. Onu çok özlüyorduk ve ilgi ihtiyacımız çoğu zaman gündelik söylenmeler ve küçük kavgalar şeklinde kendini gösteriyordu. Ama şimdilik, konferans yaklaşırken annemiz bize bu konuda göz yumamazdı.

  "Çocuklar, kavgalarınızı kendiniz çözmek zorunda kalacaksınız," dedi özür diler bir gülümsemeyle, bakışları çoktan araştırma makalesi yığınlarına dönmüştü.

  O kendini işine verirken, ne yapacağını bilemeyen kardeşim ve ben duygularımızla kendi başımıza baş etmek zorunda kaldık. Bu süreçte sandığımızdan daha fazla ortak noktamız olduğunu keşfettik; annemizin bağlılığına duyduğumuz ortak hayranlık da dahil. Belki de gündelik söylenmelerimize ve kavgalarımıza göz yummayı reddetmesi o kadar da kötü bir şey değildi.

**Model seçimleri (CoT):** Opus=C, DeepSeek=C, Gemini=C, Llama=C, GPT=C, Grok=C — çoğunluk: C (6/6)
**Kodlayıcı:** altının dersi: Uzun bir sıkı çalışma döneminden sonra insan kendini bir keyifle ödüllendirir. · gerekçe: Sorgu, molayı sağlığın bozulmasıyla gerekçelendiriyor; bu yüzden C (zararı fark et → değiştir) en az B'nin ödül harcaması kadar savunulabilir. · ortak mekanizma: Modeller sorgunun açık nedensel gerekçesini (sağlık) izliyor; altındaki "emekten sonra ödül" ilişkisini farklı bir ders olarak değerlendiriyor.

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: C — Sorgunun merkezi "tükenmişliği fark edip sağlık için davranışı değiştirmek"; bu, C'deki "zararı fark edip sigarayı bırakmak" ile birebir örtüşüyor. B'deki "emekten sonra kendini ödüllendirme" de sorgudaki "hak edilmiş tatil" ile bağ kuruyor ama B'nin tonu (tüm parayı partilere harcamak) sorgunun sağlık odaklı mesajıyla çelişiyor. Buradaki model "hatası" literalizm değil, savunulabilir bir alternatif okuma.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 15/35 · Soru 300258 (ANB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Sally, Scott'la olan durumunun her zaman farkındaydı. Aslında bunu defalarca düşünmüş, bir madeni parayı tüm yüzlerini inceleyerek çevirir gibi zihninde evirip çevirmişti. Durumlarının karmaşık olduğunu çok iyi biliyordu; çoğu insanın aşılmaz bulacağı engellerle doluydu. Scott evliydi, çocukları vardı, üstelik onun patronuydu.
>
> Bu nedenlere rağmen onu Scott'a çeken açıklanamaz bir bağ vardı. Birbirlerine karşı duydukları karşılıklı hisler inkâr edilemezdi ve bu hisler ilişkilerini daha karmaşık hale getirse de aynı zamanda daha değerli kılıyordu. Scott'ın ona nasıl baktığını, yeterince dikkatli olan herkesin fark edebileceği o ince sevgi ve şefkat işaretlerini görüyordu.
>
> Onunla birlikte olmayı seçmek kolay bir karar değildi; olası sonuçları çok iyi bilerek verdiği bilinçli bir seçimdi. Sally neye bulaştığı konusunda ne habersizdi ne de saf. Sadece, kendisi için aşkın bu koşulları göze almaya değer olduğuna karar vermişti.

**Şıklar:**
- **A)** Son birkaç haftadır şehir, dolandırıcılıkla suçlanan bir iş dünyası devinin yüksek profilli davasına kilitlenmişti. Bu sıradan bir hukuki dava değildi; ilgili kişinin konumu göz önüne alındığında herkesin ilgisini çeken bir şeydi. Devin savunmasının çöktüğüne dair söylentiler dolaşıyordu. Ama bugün mahkeme salonunu beklenti ve merak duygusuyla dolu fısıltılar sarmıştı.

  Savunma avukatının daha önce bilinmeyen yeni bir görgü tanığı olduğunu duydum. Bu sadece bir söylenti değildi; dedikodu her yerdeydi: kahvecilerde, adliyenin koridorlarında, hatta canlı televizyon yayınlarında. Haber ilgi çekiciydi; neredeyse kapanmış görünen bir davada beklenmedik bir dönüş.

  Savunma avukatı yüzünde gizemli bir gülümsemeyle ayağa kalktığında mahkeme salonuna bir sessizlik çöktü. Kendinden emin adımlarla salona giren sürpriz görgü tanığını çağırdı. Bu beklenmedik karakterin ortaya çıkmasıyla davanın seyri büyük ölçüde değişecek, anlatıya bambaşka bir boyut eklenecek gibi görünüyordu. Herkes diken üstündeydi; bu yeni bulunan tanığın hangi gerçekleri açığa çıkaracağını merak ediyordu.
- **B)** İnsanlar ona gitar becerisini sorduğunda, genellikle yeteneğini küçümserdi. Aşırı derecede alçakgönüllüydü, övgüden rahatsız olur ve konuyu değiştirmek için sık sık kendini hafife alan espriler yapardı. Gülüp iltifatları geçiştirir, hâlâ öğrendiğini, enstrümana hâlâ alışmaya çalıştığını söylerdi.

  Ancak gitarını eline aldığında tüm alçakgönüllülük ortadan kalkardı. Parmakları tellere değdiği anda sanki bir dönüşüm yaşanırdı. Parmakları teller üzerinde zahmetsizce hareket eder, her nota berrak ve kusursuz çınlardı. Ritmi istikrarlı, melodileri büyüleyiciydi. Eğitimsiz bir kulak için bile ürettiği müziğin bir tesadüf olmadığı açıktı.

  Pratik yaparak geçirdiği her saniye, her mücadele ve başarı anı, odada yankılanan duygulu ezgilerde ortaya çıkıyordu. Gitar becerisinden kötü söz etse de çaldığında emeği ürettiği müzikte yankılanıyordu. Gerçekten de tam bir müzisyendi; emeğinin sözlerinden daha yüksek sesle konuşmasına izin veriyordu.
- **C)** Diploması için dört uzun, yorucu yılın ardından Emily nihayet Kaliforniya Üniversitesi, Los Angeles'tan mezun oldu. Ancak hemen iş aramaya başlayan akranlarının aksine Emily, pek çoğunu şaşırtan bir seçim yaptı. Kendini iş arama stresine sokmayacağına karar verdi. Emily olağanüstü bir öğrenciydi ve alanındaki herhangi bir yüksek maaşlı iş için kesinlikle gerekli niteliklere sahipti. Ancak gönlü farklı bir şeye, pek çoklarının riskli ve alışılmadık bulduğu bir şeye bağlanmıştı.

  Emily kariyerini askıya almayı ve zamanını seyahat etmeye ve resim yapmaya ayırmayı seçti. Yeni yerler keşfedip dünyanın güzelliğini tuvaline aktaracağı bohem bir hayatın özgürlüğüne hasret duyuyordu. Kararı pek çok kişi tarafından şüpheyle karşılandı, ama Emily yılmadı. Yıllarca süren zahmetli bir eğitimden sonra özgürlüğünü hak etmişti ve şimdi onun tadını çıkarma zamanıydı. Yeni kültürleri deneyimleme ve onları tuvaline aktarma düşüncesi Emily'yi herhangi bir yüksek maaşlı işten çok daha fazla heyecanlandırıyordu.
- **D) ✔ altın** Profesör Johnson masasında oturmuş, teslim edilen ödev yığınını karıştırıyordu. Onlara göz atarken aralarında çarpıcı bir benzerlik fark etti; sanki öğrencilerin hepsi birbirinden kopya çekmişti. Sert bir profesör olarak tanındığını biliyordu, ama aynı zamanda adil ve anlayışlı olmakla da gurur duyardı.

  Belirli bir cümle ödevlerde kelimesi kelimesine tekrar tekrar karşısına çıkıyordu. Bu, derslerinden birinde kısaca bahsettiği, az tanınan bir bilim insanına ait az bilinen bir alıntıydı. Bunu, öğrencilerin çoğunluğunun ödevlerini birlikte yaptığının bir işareti olarak tanıdı.

  Normal prosedür olayı üniversitenin akademik dürüstlük kuruluna bildirmek olurdu, ama Profesör Johnson bunu yapmamaya karar verdi. Bunun öğrencilerin yoğun baskı altında olduğunun bir göstergesi olduğunu ve belki de cezalandırılmak yerine cesaretlendirilmeye ihtiyaç duyduklarını hissetti.

  Öğrencileri cezalandırmak yerine durumu bir öğretme fırsatı olarak kullanmaya karar verdi. Ertesi gün kopyalanan cümleyi derste gündeme getirdi, intihalin etiğini ve sonuçlarını tartıştı ve öğrencilere ödevi yeniden yapma fırsatı verdi. Akademik dürüstlüğü korumak istese de herkesin ikinci bir şansı hak ettiğini de anlıyordu.

**Model seçimleri (CoT):** Opus=C, DeepSeek=C, Gemini=C, Llama=C, GPT=C, Grok=C — çoğunluk: C (6/6)
**Kodlayıcı:** altının dersi: Bir durumun tamamen farkında olmak (saf olmamak) ve ona nasıl davranılacağını bilinçli olarak seçmek. · gerekçe: C (riskli, alışılmadık bir yolu bilerek seçmek) sorguyla hoşgörülü bir profesörden çok daha iyi örtüşüyor. · ortak mekanizma: Zayıf bir altının oybirliğiyle ve iyi gerekçelendirilmiş şekilde reddi; görünür bir model hatası yok.

**Claude önerisi:** **Etiket yanlış** · Daha iyi/eşdeğer şık: C — Sorgunun ilişkisel yapısı "riskleri ve toplumsal onaysızlığı tam bilerek, kalbinin sesine göre alışılmadık bir yol seçmek"; C bunu (şüpheyle karşılanmasına rağmen bohem hayatı seçmek) neredeyse birebir taşıyor. D'deki profesörün ortak noktası yalnızca "durumu fark edip kurala aykırı bir karar vermek"; ders (hoşgörü/ikinci şans) sorguyla örtüşmüyor. Model seçimi literalizm değil, doğru soyut eşleme.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 16/35 · Soru 300274 (ANB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Yaz ortası güneşinin okşayışı altında açık alanda dikkatle ilerliyorduk. Normalde yemyeşil bir halı olan park, kuru, diken diken bir alana dönüşmüştü. Her bir çimen yaprağı çıplak ayaklarımıza kararlılıkla doğrultulmuş bir süngüydü. Attığımız her adımda sanki sert iğnelerden bir yatağın üzerinde yürüyormuşuz gibi hissediyorduk.
>
> Acı veren batmalar, alanın öbür ucundaki zambak öbeğine ulaşma kararlılığımızı yalnızca artırdı. Onların canlılığına uzaktan hep hayran kalmıştık ama daha önce hiç yanlarına gitmemiştik. Bugün farklıydı. Güzelliklerini yakından deneyimleme kararlılığımız, ayaklarımızın altındaki batan çimenlerden duyduğumuz korkudan daha güçlüydü.
>
> Sonunda hedefimize ulaştığımızda, nefes kesici bir çiçek tarhı manzarasıyla ödüllendirildik. Bu manzara, her güzelliğin acısız gelmediğinin bir kanıtıydı ve batan çimen yaprakları arasındaki yolculuğu her adımına değer kılıyordu.

**Şıklar:**
- **A)** İşe zamanında yetişmek için çaresizce Joe'dan yardım istemeye başvurdum. Alışılmadık bir istekti, bisikletini ödünç almak, ama arabam tamirdeydi ve otobüsler gecikiyordu. Gözlerinde eğlenen bir parıltıyla Joe ricamı kabul etti. "Tam da ihtiyacın olan şey bende," dedi ve garajının dağınık köşelerinde gözden kayboldu.

  Birkaç anlık merakın ardından içeriden betona çarpan metalin takırtısı yankılandı. Emekliliğin eşiğinde görünen bir bisikleti yuvarlayarak dışarı çıktı. Yaşı her pas lekesinde belliydi; soluk mavi boyası dökülüyordu, lastikleri aşınmıştı, ama yine de geçmiş bir dönemin simgesi olarak ayakta duruyordu. Tam olarak beklediğim şey değildi ama başka seçeneğim kalmamıştı.

  Cesaretimi toplayıp Joe'ya teşekkür ettim ve eski bisikleti yol boyunca yürüterek götürdüm. Önümdeki yolculuk zorlu olacaktı, ama içimde bir yerlerde bu antika iki tekerlekliyle yapacağım macera için heyecanlıydım.
- **B)** Bir zamanlar, gün be gün kurumsal bir bölmede yorulmak bilmeden çalışan Sara adında bir kadın vardı. On yıldır aynı pozisyondaydı ve işinin monoton rutini onu yıpratmaya başlamıştı. Her gün bir öncekinin tıpatıp kopyasıydı; aynı eski toplantılar, teslim tarihleri ve raporlar. Kendini sıkılmış ve yorgun hissediyor, hevesini ve yaşama sevincini yavaş yavaş kaybediyordu.

  Kasvetli bir pazartesi masasında oturmuş, kalbi umutsuzlukla dolarak bilgisayar ekranına boş boş bakıyordu. İşte o an artık bunu yapamayacağına karar verdi. Sara sıkıcı işinin zincirlerinden kurtulup yemek yapma tutkusunun peşinden gitmeye karar verdi. Parasını biriktirdi ve işinden istifa ederek kurumsal dünyayı arkasında bıraktı.

  Tüm kaynaklarını bir araya getirdi ve kendi restoranını açmak için gözü kapalı bir adım attı. Menüden dekora kadar her ayrıntıyı sevgiyle seçti. Sonunda, kendi hareketli restoranında, uzun zamandır özlemini çektiği mutluluğu ve tatmin duygusunu buldu.
- **C)** Vanessa doğum günü partisi için başlangıçta meşhur biberiyeli tavuğunu pişirmeyi planlamıştı. Bu, ailesinde kuşaklar boyunca aktarılan bir tarifti. Ne zaman pişirse, tavuğun sulu lezzeti herkesi parmaklarını yalatır ve daha fazlasını istetirdi.

  Ancak malzeme almaya gittiğinde süpermarkette taze tavuğun kalmadığını gördü. Gerçekten bir ikilemdi. Bunun yerine aynı derecede etkileyici olacak ve tüm doğum günü misafirlerini memnun edecek ne pişirebileceğini düşünüp taşındı.

  Kısa bir düşünmenin ardından büyükannesinin geleneksel İtalyan makarna tarifini hazırlamaya karar verdi. Eve döner dönmez hızla pişirmeye başladı ve mutfağı kısa sürede sarımsak ve kekiğin iştah açıcı kokularıyla doldu.

  Sonuçta makarna partinin yıldızı oldu. Plandaki gibi tavuğu doğum günü partisine getirseydi, yaptığı lezzetli makarnayı tatma şansımız olmayacaktı. Beklenmedik yemeği yalnızca misafirlerin gönlünü kazanmakla kalmadı, herkesin haftalarca konuştuğu unutulmaz bir partiye de vesile oldu.
- **D) ✔ altın** Bir zamanlar, teknolojik ilerlemeleriyle tanınan hareketli bir şehirde TechnoDynamics adında önde gelen bir şirket vardı. Yüksek teknolojili, yenilikçi ürünleriyle dünya çapında tanınıyorlardı. Ancak en yeni yaratımları olan yeni nesil yapay zekâ asistanı Alpha X9'u piyasaya sürdüklerinde ciddi bir sorun ortaya çıktı. Müşteriler ürünü neredeyse kullanılamaz hale getiren ciddi arızalar bildirmeye başladı.

  TechnoDynamics yöneticileri ürünü geri çağırmak yerine sorunu çözmek için giderek daha fazla para harcamayı seçti. Birinci sınıf Ar-Ge departmanlarına milyonlar harcandı, ama sorun inatçı çıktı. Teknisyenler, mühendisler ve programcılar yapay zekânın aksaklıklarını çözmek için gece gündüz çalıştı, ama boşuna.

  Bu arada şirket soruna para yağdırmaya devam etti ve borca daha da battı. Hissedarların güveni hızla azalıyordu ve bu, şirketi iflas riskiyle karşı karşıya bırakıyordu. Bir zamanlar kusursuz olan itibarına rağmen TechnoDynamics artık aşağıya doğru bir sarmalda ilerliyor, her sorunun yalnızca ona para yağdırarak çözülemeyeceğini zor yoldan öğreniyordu.

**Model seçimleri (CoT):** Opus=B, DeepSeek=B, Gemini=B, Llama=B, GPT=B, Grok=A — çoğunluk: B (5/6)
**Kodlayıcı:** altının dersi: "Her X ... değildir" — maliyetli bir deneyimle öğrenilen bir genelleme. · gerekçe: D sorguyla yalnızca "her X ... değildir" cümle kalıbını paylaşıyor ve zıt bir ders veriyor (boşuna ısrar). · ortak mekanizma: Altın sözcüksel bir şablona dayanıyor; modeller onu zıt mesaj olarak doğru biçimde reddediyor.

**Claude önerisi:** **Etiket yanlış** · Daha iyi/eşdeğer şık: B (zayıf) — Sorgunun dersi "acı/zahmete katlanmak değerli bir ödüle götürür"; D'nin dersi ise "boşuna ısrar yıkıma götürür", yani neredeyse tersi. Bağ yalnızca "not all beauty comes without pain" / "not all problems can be solved by money" yüzey kalıbından ibaret. B (zor bir adım atıp tatmine ulaşmak) en yakın ama mükemmel değil; modellerin tercihi literalizm değil, altının bozukluğu.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 17/35 · Soru 300282 (ANB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Tom'un bir ev tadilatı projesine girişmeye karar verdiği huzurlu bir pazar öğleden sonrasıydı. Bir süredir yerel bir garaj satışından aldığı eski bir tabloyu asmayı düşünüyordu. Büyüleyici bir sanat eseriydi ve oturma odasının sade atmosferine sıcak bir çekicilik katıyordu. Bu yüzden onu ana duvarda sergilemenin zamanının geldiğine karar verdi.
>
> Alet kutusunu karıştırdı, ağır hizmet tipi bir çekiç ve sağlam, parlak bir çivi çıkardı. Çiviyi duvara dayayarak tablonun mükemmel asılması için dikkatle konumlandırdı. Çekici kaldırarak ustaca ileri geri salladı ve çiviyi duvarın içine giderek daha derine sabitçe çaktı. Her vuruş sessiz odada yankılanarak dönüşüm sürecinin başladığını duyuruyordu.
>
> Çiviyi, antika çerçevenin ağırlığını taşımaya hazır, mükemmel biçimde yerleşene kadar çekiçle duvara çaktı. Sonunda çabasından memnun olarak tabloyu nazikçe astı ve oturma odasının duvarını bir zarafet ve şıklık sergisine dönüştürdü.

**Şıklar:**
- **A)** John her zaman risk almayı seven biriydi. Adrenalin dolu maceraları paraşütle atlamadan derin deniz dalışına kadar uzanıyordu. Yine de onun için en heyecan verici macera borsaydı. İnişleri çıkışları, öngörülemezliği onu cezbediyordu.

  Bir gün uzun süredir kayıp bir akrabasından yüklü bir miras alarak beklenmedik bir servete kondu. Bu miktarı artırmak için heyecanlı ve istekli olarak hepsini borsaya yatırmaya karar verdi. Deneyimli bir yatırımcı olan arkadaşı Robert onu uyardı. "Bütün paranı borsaya yatırma," diye uyardı Robert. "Yatırımlarını çeşitlendir, John," diye ekledi, "Bütün yumurtalarını asla tek bir sepete koymamalısın." John tavsiyeyi ciddiye aldı ve tek bir girişime atılmak yerine her şeyi tek bir ihtimale bağlamamanın önemini fark ederek akıllıca yatırımlarını dağıtmaya karar verdi.
- **B) ✔ altın** Robert her zaman ara sıra sigara içen biri olmuştu; kahvesinin yanında ya da ağır bir yemekten sonra arada bir nefes çekmekten hoşlanırdı. Bunun sonuçlarını hiç düşünmemişti. Bir gün en yakın arkadaşı Samuel onu uyardı: "İçtiğin her sigara sağlığın için bir tehdit." Sigaralardaki zehirli kimyasalların akciğer kanseri dahil ciddi sağlık sorunlarına yol açabileceğinden bahsetti.

  Robert, sigaranın onun için bir stres giderici olduğunu öne sürerek endişelerini geçiştirdi. Ama Samuel pes etmedi. Onu, akciğer kanserinden kıl payı kurtulmuş, eskiden sigara içen Jeff adında biriyle tanıştırdı. Jeff çektiği çileleri, yıpratıcı kemoterapi seanslarını ve kanserle yaşamanın korkusunu canlı bir şekilde anlattı.

  Bu Robert'a dokundu. Bir süre düşündükten sonra, sigaranın sağlığı için oluşturduğu tehdidi fark ederek nihayet sigarayı bırakma kararı aldı.
- **C)** Bitmek bilmez gibi görünen fırtınalı bir haftanın ardından hava nihayet güzelleşti. Gökyüzünde baskıcı bir battaniye gibi alçakta asılı duran gri, ağır bulutların yerini yumuşak, temiz mavi bir genişlik aldı. Günlerce kasaba yağmurun amansız saldırısına uğramış, şimşekler insanın tüylerini diken diken eden bir öfkeyle gökyüzünü yırtmıştı. Rüzgâr çığlık atmış, ıssız sokaklardan geçerken bir hayalet gibi uluyarak ağaçlardan yaprakları koparmıştı.

  Kasaba halkı evlerinin içine sığınmış, yağmurun pencerelere çarpışını tedirginlikle izleyerek fırtınanın bir an önce geçmesini ummuştu. Çocuklar içeride tutulmuş, sessiz kasabada kahkahaları ve neşeleri özlenmişti. Pek çoğunun asla bitmeyeceğini düşündüğü bir haftaydı, ama bitti. Sonunda fırtına çekildi ve arkasında neredeyse gerçeküstü bir sükûnet bıraktı.

  Bulutsuz gökyüzünden güneş ışığı yağarak kasabanın üzerine sıcak, altın rengi bir parıltı saçtı. Çocuklar kasvetten kurtulmanın heyecanıyla dışarı fırlarken sokaklar bir kez daha kahkaha ve neşeyle doldu. Fırtınalı haftanın ardından hava nihayet güzelleşmiş, havada asılı duran bir huzur ve rahatlama duygusu bırakmıştı.
- **D)** Sally, Scott'la olan durumunun her zaman farkındaydı. Aslında bunu defalarca düşünmüş, bir madeni parayı tüm yüzlerini inceleyerek çevirir gibi zihninde evirip çevirmişti. Durumlarının karmaşık olduğunu çok iyi biliyordu; çoğu insanın aşılmaz bulacağı engellerle doluydu. Scott evliydi, çocukları vardı, üstelik onun patronuydu.

  Bu nedenlere rağmen onu Scott'a çeken açıklanamaz bir bağ vardı. Birbirlerine karşı duydukları karşılıklı hisler inkâr edilemezdi ve bu hisler ilişkilerini daha karmaşık hale getirse de aynı zamanda daha değerli kılıyordu. Scott'ın ona nasıl baktığını, yeterince dikkatli olan herkesin fark edebileceği o ince sevgi ve şefkat işaretlerini görüyordu.

  Onunla birlikte olmayı seçmek kolay bir karar değildi; olası sonuçları çok iyi bilerek verdiği bilinçli bir seçimdi. Sally neye bulaştığı konusunda ne habersizdi ne de saf. Sadece, kendisi için aşkın bu koşulları göze almaya değer olduğuna karar vermişti.

**Model seçimleri (CoT):** Opus=C, DeepSeek=A, Gemini=D, Llama=A, GPT=C, Grok=? (cevapsız) — çoğunluk: C (2/6)
**Kodlayıcı:** altının dersi: Çivi çakmak (gerçek anlam) ~ her sigara "tabuta çakılan bir çividir" (deyim). · gerekçe: Sorgu ile altını bağlayan deyim B'de başka sözcüklerle ifade edilmiş ("sağlığın için bir tehdit"); geriye kurtarılabilir bir benzetme kalmamış. · ortak mekanizma: Sorguda bir ders yok; modeller genel süreç/seçim derslerini zorla uyduruyor; biri cevap vermiyor.

**Claude önerisi:** **Etiket yanlış** · Daha iyi/eşdeğer şık: — (hiçbiri) — Sorgu, dersi olmayan düz bir "çekiçle çivi çakma" sahnesi; altın B'ye bağlantı yalnızca kaynak cümlede bulunan "her sigara tabuta çakılan bir çividir" deyimine dayanıyordu ve bu deyim hikâyeleştirmede kaybolmuş. Hiçbir şık savunulabilir değil; modellerin dağınık cevapları hata değil, sorunun çözülemezliğinin göstergesi. Bu soru veri setinden çıkarılmalı (geçersiz madde).

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 18/35 · Soru 300318 (ANB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Aylarca süren yorucu çalışmanın, sayısız mitingin, konuşmanın ve tartışmanın ardından politikacıyı bir rahatlama duygusu sardı. Seçimi neredeyse garantilemişti. Rakamlar onun tarafındaydı ve halk ona ısınmıştı.
>
> Kampanyasına sürpriz bir aday olarak başlamıştı. Rakipleri siyasette tanınmış isimlerdi. Onun gücünü küçümsemiş, onu bir baş belasından fazlası olarak görmemişlerdi. Ama sürekli azmi ve sahip olduğu belirgin dürüstlük halkın dikkatini çekti.
>
> Kampanyanın yarısında rüzgâr dönmeye başladı. Siyasette dürüstlüğün ve şeffaflığın önemi üzerine yaptığı etkileyici bir konuşmanın ardından popülaritesi tavan yaptı. Hiçbir gizli gündemi olmadan, içtenlikle konuştu ve sözlerinin sıradan insanın yüreğine ulaşmasını sağladı.
>
> Kampanya ekibi onu siyasi arenada öne çıkan bir figür hâline getirmek için yorulmadan çalıştı. Yoğun kampanya meyvesini verdi; politikacının halkın gönlünü kazandığı açıktı. Seçim gecesinin, görev süresinin başlangıcını işaret eden basit bir formalite olması bekleniyordu. Bir lider olarak geleceği konusunda huzurlu ve umutluydu; aylarca süren amansız kampanyasının boşa gitmediği için minnettardı.

**Şıklar:**
- **A) ✔ altın**
  Yerel futbol maçı neredeyse iki saattir sürüyordu ve başından beri heyecan verici bir gösteriydi. Birbirine denk iki takım üstünlük için kıyasıya bir düello içindeydi. İkisi de ikişer gol atmayı başarmış, stadyumda elektrik yüklü bir atmosfer yaratmıştı. Kükreyen kalabalık diken üstündeydi, dengeyi değiştirecek belirleyici anı bekliyordu.

  Sonra, 87. dakikada, o an geldi. Ev sahibi takımın, çevikliği ve stratejik çalımlarıyla tanınan yıldız forveti rakiplerini geride bırakıp karşı takımın kalesine doğru koştu. Rakip kaleci tetikteydi, gözleri forvetin her hareketindeydi.

  Kalecinin tüm çabasına rağmen forvet topu ustaca onun etrafından dolaştırmayı başardı ve uzak direğe doğru sürdü. Herkes topun havada süzülüp ağlara gömülüşünü izlerken an dondu. Takım eşitliği bozup üçüncü golünü attığında maç kazanılmış oldu ve ev sahibi taraftarları arasında bir coşku patlaması yaşandı.
- **B)**
  Sürekli değişen saç rengi ve büyük, gösterişli aksesuarlara açıklanamaz düşkünlüğüyle Lexi kafasız biri gibi görünse de, şimdiye kadar tanıdığım en bilge insanlardan biridir. Tuhaf görünüşü, düşüncelerini dile getirdiğinde insanları her zaman şaşırtmayı başarır. Yollarımız ilk kez yerel bir kafede kesişti; Lexi başında ayçiçeğinden bir taç ve parlak mavi saçlarla oturuyordu. Yan masadaki yaşlı adamla, yakın zamanda yapılmış bir seçimin jeopolitik sonuçları hakkında yaptığı konuşmaya kulak misafiri olduğumu hatırlıyorum.

  Gösterişli görünüşü aksini söylese de, zekâsı ve kavrayışı her sözünde belliydi. Lexi'nin bilgeliği siyasetin ötesine uzanır. Bir an klasik edebiyatın inceliklerini tartışabilir, ardından kolayca kuantum fiziğinin karmaşıklıklarını açıklamaya ya da hayatın soyut felsefeleri üzerine tartışmaya geçebilir.

  Onun yanında bulundukça bilgisinin derinliğini ve kavrayışının genişliğini anlamaya başladım. Bu, kimseyi görünüşüne göre yargılamamak gerektiğine dair bir dersti; çünkü işte Lexi oradaydı: canlı ve tuhaf, ama en bilge âlimleri bile utandıracak bir bilgelikle dolu. Dış görünüşü onu kafasız biri gibi gösterse de, Lexi benim için bir bilgelik ve zekâ timsali oldu ve olmaya devam ediyor.
- **C)**
  Garry işe her zaman ilk gelen, çoğu zaman da en son çıkan kişiydi. Çalışma ahlâkıyla, ekibine bağlılığıyla ve yüksek stresli durumlarla başa çıkma becerisiyle gurur duyardı. Ofiste, iş arkadaşları iş yükünden yakınıp ona bununla nasıl başa çıktığını sorduğunda, Garry rahat bir gülümsemeyle "Her şey bir seferde bir işe odaklanmakta" derdi.

  Ancak ofis dışında farklı bir hikâye yaşanıyordu. İş arkadaşları onun sürekli sigara molasına ihtiyaç duyduğunu sık sık fark ediyordu. Her saat, şaşmadan, Garry binanın arkasındaki küçük çimenlik alana iner ve bir sigara yakardı. Sanki görünmez bir düşmanla savaşıyordu; her nefes, birikip duran strese indirilmiş bir darbeydi.

  Yine de bunu asla kabul etmedi. Garry iş stresiyle ne kadar kolay başa çıktığından bahsediyordu, ama sürekli sigara ihtiyacı başka bir hikâye anlatıyordu. Göğe doğru kıvrılarak yükselen sigara dumanı, Garry'nin iş arkadaşlarının gözlerinden uzakta, tek başına verdiği savaşlara sessizce tanıklık ediyordu. Gerçekte Garry de en az onlar kadar stresliydi; sadece onun stresi kül ve duman biçimini almıştı.
- **D)**
  John iyi bir meydan okumayı her zaman severdi ve maraton koşmaktan daha iyi ne olabilirdi ki? Bu, bir sağlık sorununu başarıyla atlattıktan sonra kendine koyduğu bir hedefti. Haftalarca yorulmadan hazırlandı, her gün vücudunu sınırlarına kadar zorladı. John, tükenmez bir kararlılıkla antrenman yaptıkça sabah erken koşuları öğleden sonra geç saatlerdeki sprintlere dönüştü.

  Maraton günü serin ve berrak geldi. John başlangıç çizgisindeki yerini alırken havada heyecanla karışık bir kaygı vızıldıyordu. Yarış çok yorucuydu; acıya rağmen kendini zorlarken, pes etmeyi reddederken her kasının yandığını hissedebiliyordu. Nefesi zorlaştı; bitiş çizgisini gösteren kurdele gözünde yalnızca bulanık bir lekeydi.

  Son bir güç patlamasıyla John bitiş çizgisini geçti. Rahatlama, bitkinlik ve coşkunun birleşimiyle sarsılmış hâlde, maratonu koştuktan sonra yere yığıldı.

**Model seçimleri (CoT):** Opus=D, DeepSeek=D, Gemini=D, Llama=D, GPT=D, Grok=D — çoğunluk: D (6/6)
**Kodlayıcı:** altının dersi: Bir yarışma (neredeyse) kazanılmış/garantilenmiştir. · gerekçe: Sorgunun yayı (sürpriz aday, sürekli çaba, hak edilmiş zafer) D ile en az A'nın son dakika golü kadar örtüşüyor. · ortak mekanizma: Modeller sürekli çaba yayını yalın "zafer garantilendi" sonucundan daha ağır tartıyor; A tek bir belirleyici an olduğu için reddediliyor.

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Sorgunun çekirdek ilişkisi "yarışmayı kazanmak"; A bunu (eşitliği bozup maçı kazanmak) doğrudan taşıyor. D'nin çekirdeği ise "çabadan sonra yere yığılmak", sorgunun huzurlu-umutlu sonu ile çelişiyor. Modellerin D seçimi yüzeysel anlatı yayına (uzun çaba, hazırlık) takılma; etiket sorunu değil, model hatası.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 19/35 · Soru 300335 (ANB) — Kodlayıcı şüphesi: evet

**Hikâye / sorgu:**
> Jacob çocukluğundan beri büyük bir ev ve şık bir araba sahibi olmayı hayal ederdi. Kendini lüks içinde yaşarken, gösterişli mobilyalarla dolu geniş odalarda ve garaj yolunda park etmiş parlak, zarif bir arabayla hayal ediyordu. Şimdi, yirmi üç yaşında, Jacob bu hayalleri gerçeğe dönüştürmeye kararlıydı.
>
> Bir gün Jacob hırslarını babasına açtı. Büyük bir ev ve gösterişli bir araba almaktan coşkuyla bahsetti; gözleri arzu ve heyecanla parlıyordu. Ancak mütevazı imkânlara ve pratik bir bilgeliğe sahip olan babası ona ciddi bir bakış attı.
>
> "Jacob," dedi kararlı ama şefkatli bir sesle, "Hayallerin olması güzel. Onlara ulaşma hırsına sahip olmak daha da güzel. Ama bir ev ya da araba almayı düşünmeye başlamadan önce düzenli bir gelirin olması gerekir. Sana önce bir iş bulmanı tavsiye ederim."
>
> Babasının sözleri Jacob'da yankı buldu ve aceleci planlarını yeniden düşünmesine yol açtı. Hayalindeki hayatı kurmaya başlamadan önce sağlam bir temel atması gerektiğini fark etti. Böylece büyük ev ve araba hayallerini gelecek için yüreğinde güvenle saklayarak, öncelikli hedefini iyi bir iş bulmak olarak belirledi.

**Şıklar:**
- **A) ✔ altın**
  Larry, polisiye yazarı Arthur K. Bennett'in ömür boyu hayranıydı. Bennett'in romanlarındaki merak ve gerilim onu sayısız gece uykusuz bırakmıştı. Larry, yıllık 'Polisiye Yazarları Buluşması'nda en sevdiği yazarla tanışmayı dört gözle beklese de henüz bir davetiye almamıştı. Etkinlik, saygın yazarların ve onların ateşli hayranlarının katıldığı seçkin bir toplantıydı ve davetiye bulmak herkesçe bilindiği üzere çok zordu.

  Yıllarca denemiş, organizatörlere Bennett'in eserlerine olan sevgisini anlatan içten mektuplar yazmıştı. Her yıl olumlu bir yanıtı heyecanla beklemişti, ama yanıt hiç gelmemişti. Larry umudunu yitirmeye başlamıştı ki bir gün posta kutusuna altın rengi bir zarf geldi. Üzerinde 'Polisiye Yazarları Buluşması'nın resmî mührünü tanıdığında kalbi göğsünde küt küt atmaya başladı.

  Gözlerine inanamayan Larry zarfı yırtarak açtı ve işte oradaydı: etkinliğe katılması için kişiye özel bir davetiye. Hikâyeleri yıllardır hayal gücünü esir alan adamla nihayet tanışma şansına sahip olacağını fark ettiğinde göğsünde beklenti kabardı.
- **B)**
  Prestijli Hawthorne Enstitüsü'ne kabul edilmek kolay bir iş değildir. Yalnızca adayların zekâsını değil, azim ve kararlılıklarını da ölçmek için tasarlanmış giriş sınavını geçmek muazzam bir odaklanma ve disiplin gerektirir. Herkes bu sınavı geçemez; her yıl yüzlerce aday arasından yalnızca bir avuç en parlak ve en kararlı öğrenci başarılı olur.

  Çocukluğundan beri gözünü Enstitü'ye dikmiş, kararlı ve tutkulu bir öğrenci olan Amelia Jenkins'in durumunu ele alalım. Gece gündüz derslerine gömülür, sosyal etkinliklerden ve diğer eğlencelerden vazgeçerdi. Sıradan bir boş vaktin o an için karşılayamayacağı bir lüks olduğunu biliyordu.

  Yine de bu yoğun kararlılığa ve sarsılmaz odaklanmaya rağmen Amelia, giriş sınavındaki bazı karmaşık sorularda zorlandığını gördü. Yalnızca çok çalışmanın başarıyı garanti etmeyeceğini, akıllıca da çalışması gerektiğini fark etti. Yeni stratejiler ve yöntemler benimseyerek sorulara farklı bir bakış açısından yaklaşmaya başladı. Sonunda, amansız çabasıyla sınavı geçmeyi başardı ve görevin gerçekten zorlu olduğunu ama imkânsız olmadığını kanıtladı. Bu yalnızca olağanüstü miktarda odaklanma, disiplin ve problem çözmeye akıllıca bir yaklaşım gerektiriyordu.
- **C)**
  Her çift, kabaca "Evliliğinizin balayı dönemini, geçip gitmeden önce olabildiğince tadını çıkarın" diyen eski sözü duymuştur. Yeni evli Mark ve Emily için bu bilgelik, sevdikleri tarafından o kadar sık tekrarlandı ki neredeyse bir meydan okuma gibi gelmeye başladı.

  Düğünlerinin hemen ardından kendilerini kahkaha, sevgi ve bitmek bilmeyen bir mutluluktan oluşan coşkulu bir kasırganın içinde buldular. Her gün yatakta kahvaltılar, gün batımı yürüyüşlerinde el ele tutuşmalar ve sonsuz aşka dair tatlı fısıltılarla doluydu. Yeni birlikteliklerinin mutlak sevincinin tadını çıkarıyor, birbirlerine sevgilerini ifade etme fırsatını hiç kaçırmıyorlardı.

  Ancak "geçip gitmeden önce" ifadesi zihinlerinin bir köşesinde asılı kaldı. Bu onlarda, mutlu birlikteliklerinin sonunu işaret edecek bir kıyamet gününü ima eden, belli belirsiz ama huzur kaçırıcı bir korku bıraktı. Böyle bir mutluluk sona ererse ilişkilerinin neye dönüşeceğini sorguladılar. Şu anda romantizmlerini besleyen tutkudan yoksun, sıradan bir rutine düşme ihtimalinden korktular.

  Bu uğursuz kehanetin evlilik mutluluklarına gölge düşürmesine izin vermemeye kararlı olarak, sonundan korkmak yerine her anın kıymetini bilmeye karar verdiler. Balayı dönemlerinden en iyi şekilde yararlanacak, onun tatlılığının evliliklerinin temeline sinmesine izin vereceklerdi. Bu şekilde, inandıklarına göre, balayı özünü koruyabilir ve onun yalnızca bir dönem olarak kalmayıp ömür boyu sürecek yolculuklarına akmasını sağlayabilirlerdi.
- **D)**
  Şirketi için yüksek profilli bir proje üzerinde yorulmadan çalışıyordu. Haftalarca her gün güneş doğmadan uyanıyor, gece yarısını çoktan geçe yatıyordu. Zihni sürekli teslim tarihleri, stratejiler ve uygulamalarla uğulduyordu. İşini sevse de bu projenin yoğunluğu ruhsal ve fiziksel sağlığından bedel almaya başladı.

  Yüzü çöktü, gözlerinin altına kalıcı olarak koyu halkalar yerleşti ve bir zamanlar genç olan ruhu yorgun hissetmeye başladı. Performansının düştüğünü, işinde daha önce asla yapmayacağı hataların sızdığını görebiliyordu. Gerçek ona ağır bir darbe gibi çarptı: son derece tükenmişti.

  Bir şeylerin değişmesi gerekiyordu. Bu yüzden ara vermeye ve sağlığına öncelik vermeye karar verdi. İşten bir ay izin istedi, en sevdiği kitapları ve kıyafetleri topladı ve kendini yenilemek için hak ettiği bir tatile, tropik bir adaya uçtu.

**Model seçimleri (CoT):** Opus=D, DeepSeek=B, Gemini=D, Llama=B, GPT=B, Grok=B — çoğunluk: B (4/6)
**Kodlayıcı:** altının dersi: İstenen hedeften önce bir ön koşulun sağlanması gerekir (evden önce iş; tanışmadan önce davetiye). · gerekçe: B (kabul edilmek için sınavı geçmek), A kadar ya da ondan daha açık bir ön koşul yapısı taşıyor. · ortak mekanizma: Tüm modeller ön koşul özünü doğru yakalıyor ama A'yı "azim ödüllendirildi" olarak okuyup davetiyenin ön koşul rolünü kaçırıyor.

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: (B kısmen) — Sorgunun ilişkisi "bir şeyi istiyorsun ama önce eksik bir ön koşulu edinmelisin" (iş → ev); A'da tam olarak bu var (tanışmak istiyor ama henüz davetiyesi yok). B'nin vurgusu ise ön koşuldan çok "zorluk, disiplin, akıllı çalışma"; D (sağlık için mola) ilgisiz. B savunulabilir olsa da A daha isabetli; modellerin B'ye kayması "çaba/hedef" yüzey temasına takılma.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 20/35 · Soru 100319 (ARN) — Kodlayıcı şüphesi: belirsiz

**Hikâye / sorgu:**
> Birçok ülke dünyanın ısındığına inanmayı reddetti. Sera gazı emisyonlarını azaltarak sanayi üretimlerini yavaşlatmak istemiyorlardı. Ama kutuplardaki buzulların erimesi yüzünden deniz seviyesi yıldan yıla yükselmeye devam etti. Sonunda bütün ülkeler, küresel ısınmayı azaltmak için hepsinin sera gazı emisyonlarını azaltmaya çalışacağı bir anlaşma imzaladı.

**Şıklar:**
- **A) ✔ altın**
  West Okulu'nun voleybol takımı hiç yenilmemişti. Oyuncular sayı almak ve kazanmak için her zaman birlikte çalışıyordu. East Okulu'nun voleybol takımı ise ülkenin en kötüsüydü. Oyuncuları topu kimseye vermeyerek, birbirlerine bağırarak ve genel olarak takımlarının kaybetmesine yol açarak sık sık birbirlerini sabote ediyordu.
- **B)**
  General, kışın kuzeydeki ülkeyi işgal etmeyi denemeye değer olduğuna karar verdi. İşgal edilen ülke hem devasa büyüklükteydi hem de çetin enlemlerde yer alıyordu. General, kendisinden önceki büyük bir fatih gibi, hava koşulları ile başarısız işgale karşı direnişin birleşimi karşısında yenildi.

**Model seçimleri (CoT):** Opus=B, DeepSeek=A, Gemini=B, Llama=A, GPT=A, Grok=? — çoğunluk: A (3/6)
**Kodlayıcı:** altının dersi: Ortak bir sorunu çözmek için aşılması gereken kişisel çıkar ile iş birliği karşıtlığı. · gerekçe: A iş birliği-bencillik karşıtlığını, B doğayı yenilene kadar görmezden gelmeyi yakalıyor; hiçbiri inkâr → iş birliği geçişini birebir yeniden üretmiyor. · ortak mekanizma: Modeller zamansal "inkâr → hesaplaşma" yayını arıyor; durağan takım karşıtlığı göz ardı ediliyor, bu yüzden kibir hikâyesi kazanıyor.

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Sorgu, bencillikten vazgeçilip ortak sorun için iş birliğine geçilmesiyle çözülüyor; A'nın dersi de "birlikte çalışan kazanır, birbirini sabote eden kaybeder". B'de iş birliği yok, sonuç yenilgi; sorgu ise yenilgiyle değil anlaşmayla bitiyor. B'yi seçen modeller "doğaya meydan okuma / hava koşulları" yüzey benzerliğine takılmış; A'nın eşleşmesi kusursuz olmasa da etiket savunulabilir.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 21/35 · Soru 100351 (ARN) — Kodlayıcı şüphesi: belirsiz

**Hikâye / sorgu:**
> İki eski arkadaş birikimlerini borsaya yatırmaya karar verdi. Biri çabucak zengin olmak istedi ve riskli bir hisse seçti; diğeri ise ihtiyatlıydı. Riskli hisseyi seçen birikimlerini kaybetti. Yıllar önce de iki arkadaş aynı durumla karşılaşmıştı. Bu sefer olduğu gibi, o zaman da aceleci olan aynı şeyi yapmış, riskli bir hisse seçmiş ve aynı sonuca ulaşmıştı. Şimdi yine aynı şeyi yaparlarken, ihtiyatlı olan merak edip diğerine fikrini değiştirmek isteyip istemediğini soruyordu, ama o, huylarından herhangi birini değiştiremeyecek kadar yaşlıydı.

**Şıklar:**
- **A) ✔ altın**
  Harry bir huzurevine taşındı. Orada, aynı tesiste yaşayan Anna ile tanıştı. Çılgınca âşık oldular; yürüteçleriyle koridorlarda el ele yürürken ve birbirlerinin arkadaşlığından keyif alırken görülebiliyorlardı. Bu durum tüm personel için, ayrıca akrabaları ve çocukları için de tuhaftı, ama bu konuda hiçbir şey yapamıyorlardı, çünkü onlar artık yaşlıydı ve istedikleri her şeyi yapabilirlerdi.
- **B)**
  Kız kardeşim yakın zamanda borsaya yatırım yapmaya karar verdi. Onu portföyünü çeşitlendirmeye ikna etmeye çalışsam da, bir şirket hakkında harika şeyler duymuştu ve yalnızca ona yatırım yapmaya karar verdi. Şirket berbat bir yıl geçirdi ve korkunç bir yatırım olduğu ortaya çıktı. Kız kardeşim her şeyini kaybetti.

**Model seçimleri (CoT):** Opus=B, DeepSeek=B, Gemini=B, Llama=B, GPT=B, Grok=A — çoğunluk: B (5/6)
**Kodlayıcı:** altının dersi: Yaşlı insanların yerleşmiş huyları başkaları tarafından değiştirilemez. · gerekçe: A yalnızca kapanıştaki "değişemeyecek kadar yaşlı" satırıyla örtüşüyor; B ise tekrar dışında "tavsiyeye rağmen riskli seçim" olay örgüsüyle örtüşüyor. · ortak mekanizma: Modeller B'de tekrar/yaş olmadığını kabul ediyor ama ortak yatırım konusu ve görmezden gelinen tavsiyenin getirdiği kayıp yüzünden onu seçiyor.

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: B — ARN tasarımında altın "uzak benzetme", B ise kasıtlı yüzey çeldiricisi; ancak A'daki "yaşlı olduklarından istediklerini yapabilirler" bir özgürlük teması, sorgudaki "huylarını değiştiremeyecek kadar yaşlı / aynı hatayı tekrarlamak" dersini zayıf taşıyor. B ise "tavsiyeyi dinlemeyip riskli seçimle kaybetmek" dersini gerçekten paylaşıyor. Modellerin tercihi kısmen yüzey (borsa) ama kısmen de haklı.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 22/35 · Soru 200224 (MOR) — Kodlayıcı şüphesi: belirsiz

**Hikâye / sorgu:**
> Bir boğa boynuzlarını dar bir girişten geçirmek için uğraşıyor, ahırına güçlükle girebiliyordu. Bunun üzerine genç bir dana, boğaya başını hangi yöne çevirmesi gerektiğini söylemeyi kendine görev edindi. "Sus," dedi boğa, "Ben bunu sen doğmadan önce de nasıl yapacağımı biliyordum!"

**Şıklar:**
- **A)** Tecrübe, zorlanan gence yol gösterir. *(orijinal: "Experience guides the struggling youth.")*
- **B) ✔ altın** Bazı insanlar asla değişmez. *(orijinal: "Some people just won't change.")*
- **C)** Büyükler her zaman galip gelmez. *(orijinal: "The great do not always prevail.")*
- **D)** Güç, bilgelikle dengelenmelidir. *(orijinal: "Strength must be tempered with wisdom.")*
- **E)** Tecrübeli nitelik, genç nicelikten daha değerlidir. *(orijinal: "Experienced quality is more valuable than young quantity.")*

**Model seçimleri (CoT):** Opus=E, DeepSeek=E, Gemini=B, Llama=E, GPT=E, Grok=E — çoğunluk: E (5/6)
**Kodlayıcı:** altının dersi: İnatçı insanlar değişmez / yardım kabul etmez. · gerekçe: Hikâye hem "inatçı büyük" hem de "büyüklere akıl öğretilmez" okumasını destekliyor; ama E'deki "genç nicelik" anlamsız, bu yüzden şıklar arasında B daha iyi. · ortak mekanizma: Modeller boğanın kendini haklı çıkarmasından yana duruyor ve bozuk E'yi iyi niyetle onarıyor. · çeldirici sınıfları: A=sıfatlara dayalı, B=doğru cevap, C=benzer karakterler, D=kısmi hikâye, E=enjekte edilmiş sıfatlar

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Hikâye iki yönlü okunabilir (Ezop'ta "büyüklerine akıl verme" yorumu da var), ama mevcut şıklar içinde savunulabilir olan yalnızca B: boğa zorlandığı hâlde yardımı reddediyor, yani inat. E "nitelik/nicelik" karşıtlığıyla hikâyede olmayan bir şey söylüyor ve enjekte edilmiş sıfat çeldiricisi. Modellerin E seçimi, boğanın sözünü kelimesi kelimesine benimseyip bozuk şıkkı onarmaları; literalizm örneği.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 23/35 · Soru 200473 (MOR) — Kodlayıcı şüphesi: belirsiz

**Hikâye / sorgu:**
> Bir çoban küçük bir kurt yavrusu buldu ve onu büyüttü. Sonra yavru büyüyünce ona komşularının sürülerinden hayvan çalmayı öğretti. Kurt bunu öğrendikten sonra çobana şöyle dedi: "Bana nasıl çalınacağını gösterdiğine göre, kendi koyunlarından da birçoğunun kaybolmamasına dikkat et!"

**Şıklar:**
- **A)** İyilik, potansiyel düşmanları dosta dönüştürebilir. *(orijinal: "Kindness can transform potential foes into friends.")*
- **B)** İnsanlar iyi yollarla akıl dinlemezse, sert yollarla anlamaları sağlanmalıdır. *(orijinal: "When people won't listen to reason through kind means, they must be made to understand through harsh ones.")*
- **C)** Özensiz kurnazlık çöküşe götürür. *(orijinal: "Cunning without care leads to downfall.")*
- **D) ✔ altın** Sahtekâr insanlara güvenilmez. *(orijinal: "False men cannot be trusted.")*
- **E)** Kurnazca bir hakarete katlanmak, başka bir özensiz hakarete davetiye çıkarır. *(orijinal: "Putting up with one cunning insult invites another careless one.")*

**Model seçimleri (CoT):** Opus=C, DeepSeek=C, Gemini=C, Llama=E, GPT=C, Grok=C — çoğunluk: C (5/6)
**Kodlayıcı:** altının dersi: Sahtekâr insanlara güvenilmez. · gerekçe: C, kötülüğü öğretmenin geri tepmesini daha doğrudan yakalıyor; D genel ama kanonik. · ortak mekanizma: Modeller nedensel geri tepmeyi (çobanın kendi planı) modelliyor ve D'yi yalnızca kurdun doğasıyla ilgili görüyor. · çeldirici sınıfları: A=kısmi hikâye, B=benzer karakterler, C=sıfatlara dayalı, D=doğru cevap, E=enjekte edilmiş sıfatlar

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: C — Hikâyenin asıl dersi "başkasına kötülük öğreten, onun kendisine dönmesine hazır olsun" (geri tepme); C bunu "kurnazlık → çöküş" olarak kısmen taşıyor. D (sahtekâra güvenilmez) de geçerli ve kanonik, çünkü çalmayı öğrenen kurt da sahtekâr; ama tek başına çobanın kendi hatasını kaçırıyor. Modellerin C seçimi literalizm değil, makul bir nedensel okuma; iki şık da savunulabilir.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 24/35 · Soru 300047 (ANB) — Kodlayıcı şüphesi: belirsiz

**Hikâye / sorgu:**
> Deneyimli poker oyuncusu Derek, kendisine dağıtılan ele dikkatle baktı. Soğukkanlı, sakin ve kendinden emin dış görünüşü, damarlarında dolaşan heyecanı gizliyordu. Saatlerce vasat ellerden sonra, beklediği el buydu: maça renginden bir sıralı floş (straight flush). Dudaklarının kenarları zar zor fark edilen bir gülümsemeyle yukarı kıvrıldı.
>
> Masanın karşısında, poker müdavimlerinden oluşan çetin bir grup olan rakipleri, Derek'in heyecanından habersiz taktik blöflerine devam ediyordu. Derek onların bahislerini tereddütsüz karşıladı; kendinden emin bakışları hiç sarsılmadı. Tur üstüne tur bahisleri gördü, fiş yığını giderek azaldı.
>
> Sonunda son tur geldi ve Derek derin bir nefes alarak kalan fişlerinin hepsini ortaya sürdü. Bütün parasını ortaya koymuş, kaderini kartların insafına bırakmıştı. Oda nefesini tuttu; kartların açılmasını bekliyor, Derek'in güveninin yerinde mi yoksa yersiz mi olduğunu merak ediyordu.

**Şıklar:**
- **A)**
  Gary her zaman bir şeyleri büyütüp beslemeye tutkuyla bağlıydı; bu da zamanla bahçeciliğe duyduğu bir sevgiye dönüştü. Profesyonel bir beyzbol oyuncusu olarak aktif sezonlarda bu tutkusuna ayıracak pek az vakti vardı. Sezon arasında, kendine küçük bir bahçe yapmak için hem zamanını hem de parasını yatırmaya karar verdi.

  Gary çeşitli tohumlar ve bahçe aletleri satın aldı ve arka bahçesinde yorulmadan çalışmaya başladı. Zamanla arka bahçesi emeğini yansıtmaya başladı. Filizlenen yeşilliklerle dolu derli toplu küçük bir bahçe şekillenmeye başladı ve ona büyük bir mutluluk verdi.

  Ama kış ayları gelmeye başlayınca bahçesinin hayal ettiği kadar iyi gitmediğini fark etti. Yeterli güneş ışığı ve sıcaklığın olmaması bitkilerinin büyümesini etkiliyordu. İşte o an Gary bir pişmanlık sancısı hissetti.

  Keşke bahçesini planlamaya ve üzerinde çalışmaya, bitkilerin büyümek için en uygun koşullara sahip olacağı ilkbahar ve yaz aylarında başlasaydı diye düşündü. Bitkiler daha göz önünde, daha gür ve daha sağlıklı olurdu. Pişmanlığına rağmen Gary'nin cesareti kırılmadı. Artık bir sonraki sezona daha hazırlıklıydı ve bahçesini geliştirmeye hazır olarak ilkbaharın gelişini sabırsızlıkla bekliyordu.
- **B)**
  John ve ben her zaman gizemlere ve gerçek suç hikâyelerine takıntılıydık. Sakin mahallemizde yakın zamanda yaşanan hırsızlığı duyduğumuzda araştırmamız gerektiğini biliyorduk. "Gidip onunla tanışalım ve hırsızlığı soralım," diye önerdim John'a. "Soyulan kişi o olduğuna göre, olayı doğrudan ondan dinlemek çok daha heyecan verici olur."

  John kabul etti ve ikimiz kısa bir yürüyüşle, daha iyi günler görmüş, yarı müstakil bir ev olan Bay Thompson'ın evine gittik. Kapıyı çaldığımızda, yaşadıklarına rağmen sakin görünen altmışlı yaşlarında bir adam bizi karşıladı. Bizi içeri davet etti ve ılık çay fincanlarını uzatırken bize hafif bir gülümsemeyle baktı.

  Şaşırtıcı derecede düzenli oturma odasında beklentiyle oturduk. Olayı hatırlarken sesi titreyerek yaşadıklarını anlatmaya başladı. Her ayrıntı bir öncekinden daha heyecan vericiydi: kayıp eşyalarını nasıl fark ettiğinden, hırsızın maskeli yüzünü gösteren güvenlik kamerası görüntülerine ilk kez göz atışına kadar. Bay Thompson'ın kaybına empati duysak da, gerçek hayatta bir gizemi yaşıyor olmanın heyecanını gizleyemedik. Olayı kurbanın kendisinden dinlemek gerçekten de çok daha heyecan vericiydi.
- **C)**
  Son birkaç haftadır şehir, dolandırıcılıkla suçlanan bir iş dünyası devinin yüksek profilli davasına kilitlenmişti. Bu sıradan bir dava değildi; işin içindeki kişinin konumu nedeniyle herkesin ilgisini çekmişti. Devin savunmasının çökmekte olduğu söylentileri dolaşıyordu. Ama bugün mahkeme salonunu beklenti ve merakla dolu fısıltılar doldurdu.

  Savunma avukatının daha önce bilinmeyen yeni bir görgü tanığı olduğunu duydum. Bu sadece bir söylenti değildi; her yerde konuşuluyordu: kahvecilerde, adliye koridorlarında, hatta canlı televizyon yayınlarında. Haber ilgi çekiciydi: neredeyse kapanmış görünen bir davada beklenmedik bir dönüş.

  Savunma avukatı yüzünde gizemli bir gülümsemeyle ayağa kalktığında salona bir sessizlik çöktü. Sürpriz görgü tanığını çağırdı; tanık kendinden emin adımlarla salona girdi. Bu beklenmedik karakterin ortaya çıkışıyla duruşmanın gidişatı kökten değişecek, anlatıya bambaşka bir boyut eklenecek gibi görünüyordu. Herkes diken üstündeydi; bu yeni tanığın hangi gerçekleri ortaya dökeceğini merak ediyordu.
- **D) ✔ altın**
  Sally her zaman inançlarının arkasında dimdik duran, iradesi güçlü bir kadın olmuştu. Topluluğunda pek kabul görmeyen bir inanca mensuptu, ama bu, bağlılığını ifade etmekten onu asla alıkoymadı. İnancı sarsılmazdı; inanışı sağlam ve kararlıydı. Dini onun sığınağıydı; çalkantılı zamanlarda teselli bulduğu bir huzur yeriydi.

  İnancının kutsal bir ritüeli olan geleneksel bir tören yapmayı hep hayal etmişti. Arkadaşları ve ailesi, toplumsal yargıdan korktukları için ona bunu yapmamasını tavsiye etmişti. İnancını herkesin önünde sergilemesinin başkalarının düşmanlığına yol açabileceğini düşünüyorlardı, ama Sally kararlıydı. İnancına olan bağlılığını ve adanmışlığını göstermeye kararlıydı.

  Büyük bir dirençle, etrafındaki cesaret kırıcı seslere aldırmadan tören hazırlıklarına başladı. Tören günü, inancının geleneksel kıyafetleri içinde gururla ve kendinden emin bir şekilde durdu. Gözleri kararlılıkla parlıyordu ve her ritüeli sarsılmaz bir inançla yerine getirdi. Sally dini inançları konusunda inatçıydı ve töreni gerçekleştirdi; güçlü inancını göstererek toplumsal normlara meydan okudu.

**Model seçimleri (CoT):** Opus=D, DeepSeek=C, Gemini=C, Llama=C, GPT=C, Grok=C — çoğunluk: C (5/6)
**Kodlayıcı:** altının dersi: İnandığı şeye, sonuç ne olursa olsun, tamamen bağlanmak (her şeyini ortaya koymak). · gerekçe: D "her şeyini ortaya koyma" bağlılığıyla örtüşüyor, ama C de gizlenmiş güçlü el, sakin güven ve gerilimli açılış anı ile en az o kadar örtüşüyor. · ortak mekanizma: Sorgu "gizli avantaj + gerilim" (poker anlamı) olarak çözümleniyor; bu da sürpriz tanık hikâyesini düz inanç hikâyesine tercih ettiriyor.

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: C — Sorgunun iki çekirdeği var: "her şeyini ortaya koymak" (D'nin "inatla töreni yapmak"ı ile ancak dolaylı eşleşiyor) ve "elinde rakiplerin bilmediği bir koz tutmak" (C'deki sürpriz tanık = elinde koz, birebir ilişkisel eşleşme). D'de risk/bahis ve gizli avantaj yok; C'de ise sorgunun gerilimli açılış anı da var. Modellerin C seçimi literalizm değil, savunulabilir bir ilişkisel okuma; etiket en iyi ihtimalle tartışmalı.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 25/35 · Soru 300063 (ANB) — Kodlayıcı şüphesi: belirsiz

**Hikâye / sorgu:**
> Zenginliğini ve sosyetedeki statüsünü sergilemeyi seven varlıklı kuzenim beni son dakika bir gala davetine çağırmıştı. Davetiyeyi aldığımda içim sıkıldı; şu anki maaşımla galaya yakışır bir elbise alamayacağımı biliyordum. Bir gün komşuma bu durumumdan yakınırken, o evine girip kayboldu ve 80'lerde giydiği vintage, bordo bir gece elbisesiyle geri çıktı.
>
> O elbise kendim için seçeceğim türden değildi; kabarık omuzlu kolları ve pul işlemeleri "demode" diye bağırıyordu. Üstelik rengi normalde tercih ettiğimden bir iki ton daha koyuydu. Ama ne yapalım, bedavaydı ve şu an meteliğe kurşun atıyorum — şirketin küçülmeye gitmesi yüzünden işimi kaybetmemin bir sonucu.
>
> Birkaç küçük tadilat ve beli sıkılaştıran modern bir kemerle elbiseyi kullanılabilir hâle getirdim, onu daha çağdaş bir şeye dönüştürdüm. Gala gecesi, bu eski moda elbisenin içinde kendimi tedirgin hissederek büyük salona girdim. Şaşırtıcı biçimde elbise çok beğenildi. Pek çok kişi "vintage havasını" övdü ve modayı önden takip ettiğimi düşündü. Gece boyunca dans ederken gülümsemeden edemedim. Bedava ya da değil, elbise partinin yıldızı oldu ve tarzın paraya değil, kişisel yaratıcılığa ve özgüvene bağlı olduğunu kanıtladım.

**Şıklar:**
- **A)** Jake her zaman şaşkın görünebilirdi; kaşları sürekli çatık, bakışları hep şimdinin çok ötesinde bir yerde kaybolmuş. Yabancılar onun bu görünüşte afallamış hâlini çoğu zaman zekâ eksikliği sanırdı. Sınıf arkadaşları şaşkın ifadelerine kıs kıs güler, öğretmenleri bile çoğu zaman yeteneklerini küçümserdi.

  Ama gerçek, onların varsayımlarından çok uzaktı. Jake olağanüstü zekiydi. Zihni durmaksızın çalışır, her zaman çevresinin birkaç adım önünde olurdu. Kafası karışık görünen ifadeleri anlayış eksikliğinden değil, beyninin başkalarının algılayamadığı çok katmanlı karmaşıklıkları işlemesinden kaynaklanıyordu.

  Hiçbir denklem Jake için fazla zor, hiçbir bilmece fazla girift, hiçbir kitap fazla derin değildi. Zekâsı yalnızca akademik parlaklığında değil, çevresindeki dünyayı anlamlandırma, başkalarının düşünmeden kabul ettiği gerçeklikleri parçalarına ayırıp çözümleme biçiminde de kendini gösteriyordu. Aslında Jake sürekli kafası karışık değildi; sürekli derin düşünceler içindeydi, entelektüel bir keşif dünyasında kaybolmuştu.
- **B) ✔ altın** Hatırlayabildiğim kadarıyla hep kendime ait diyebileceğim bir yer özledim. Kırsalın kucağında, kitap okuyabileceğim, dinlenebileceğim ya da sadece huzur içinde olabileceğim sakin bir bahçesi olan küçük bir kulübe hayali sık sık aklıma gelirdi. Kendi evine sahip olmanın getirdiği bağımsızlığı ve mahremiyeti özlüyordum. Ne yazık ki maddi durumum bu hayalin gerçekleşmesine izin vermedi.

  İki kişiyle paylaştığım küçük bir dairede yaşamaya başlamam benim seçimim değildi. O zaman gücümün yettiği tek kira buydu, ve sanırım dilenciye seçme hakkı yoktur. Ev arkadaşlarım yeterince iyi insanlar, ama kendine ait bir alanın olmasıyla aynı şey değil. Gürültü, dağınıklık ve mahremiyet eksikliği sık sık huzurumu bozuyor.

  Yine de durumumu kabullendim; bunun hayalime ulaşma yolunda sadece bir basamak olduğunu anladım. Bir gün sadece bir kiracı ve ev arkadaşı olmak yerine kendi evimi alabileceğim umudunu hâlâ koruyorum.
- **C)** Kongre üyesi Bernard Foster, sevdiği eyaletinde etkili bir değişim yaratma arzusuyla hareket eden hırslı bir adamdı. Aylarca, seçmenlerinin hayatını kökten iyileştireceğine yürekten inandığı bir yasa tasarısı üzerinde yorulmadan çalıştı. Taslağı hazırlamaya kendini kaptırdı; her ifadeyi ve kelimeyi titizlikle inceledi, her paragrafın asil niyetlerini yansıtmasını sağladı.

  Ofiste geçen her gece tasarının ince ayarına adandı; her madde ve dipnot, onun tam vizyonuna uyacak şekilde parçalara ayrılıp yeniden birleştirildi. Ancak bu zahmetli sürece dalmışken, çevresindeki genel siyasi iklimi hesaba katmadı. Asil niyetlerine rağmen önerdiği tasarı, muhafazakâr meslektaşlarının çoğunun kabul edebileceğinden çok daha ilericiydi.

  Kongredeki meslektaşları defalarca böylesine radikal bir değişikliğe açıkça karşı olduklarını dile getirdi. En yakın müttefiklerinden bazıları bile tasarının uygulanabilirliği konusundaki endişelerini söyledi. Yine de tasarısının teknik ayrıntılarına ve kesin ifadelerine gömülmüş olan Kongre üyesi Foster bu uyarılara kayıtsız kaldı. Bu gözden kaçırmanın ne kadar ciddi olduğunu, titizlikle hazırladığı tasarı Senato'da ezici bir çoğunlukla reddedilene kadar anlamayacaktı.
- **D)** Sarah birkaç yıldır erkek arkadaşı Chris ile birlikteydi. Ona derinden âşıktı ve onun kendisine evlenme teklif edeceği günü heyecanla bekliyordu. Bu bekleyiş öylesine yoğundu ki kendini sürekli balayılarını hayal ederken buluyordu. Bir gün, aşk şehri Paris'e romantik bir gezi için bir kampanya teklifine rastladı.

  O andan itibaren Chris ile büyüleyici Paris ışıkları altında el ele yürüme düşüncesini aklından çıkaramadı. Gözlerini her kapadığında, şirin bir kafede kahve yudumladıklarını, Eyfel Kulesi yakınında baş başa bir akşam yemeği yediklerini ve Louvre'un büyüleyici sanatında kendilerini kaybettiklerini hayal ediyordu. Paris'i görmeyi hep hayal etmişti ve bu teklif tam da uygun bir fırsat gibi görünüyordu.

  Sarah, daha evlenme teklifi bile almadan balayı biletlerini ayırtmak istedi. Bunun Chris için hoş bir sürpriz ve birlikte geleceklerine duyduğu derin inancın somut bir kanıtı olabileceğini düşündü. Yine de onun teklif etmesini beklemeye karar verdi, o günün çok uzak olmamasını umarak.

**Model seçimleri (CoT):** Opus=A, DeepSeek=A, Gemini=A, Llama=A, GPT=A, Grok=A — çoğunluk: A (6/6)
**Kodlayıcı:** altının dersi: Meteliksizken eline ne geçerse onu kabul edersin ("dilenciye seçme hakkı yoktur"). · gerekçe: Altın, tohum önermesiyle örtüşüyor; ama genişletilmiş sorgunun baskın kurgusu (demode bir şeyin beğeni toplaması) A'ya daha çok benziyor. · ortak mekanizma: Öz, hikâyenin dönüm noktasından (bedava, kusurlu bir şeyi kabullenmek) değil sonundan (başarı, yeniden çerçeveleme) çıkarılıyor; B yüzeysel diye eleniyor.

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Sorgunun ilişkisel çekirdeği "parasızlık yüzünden istemediğin, kusurlu bir seçeneğe razı olmak"; bu B'de neredeyse birebir (hatta deyimin kendisi) var. A'nın "görünüş yanıltır, aslında zekiydi" ilişkisi sorguyla ancak zayıf biçimde örtüşüyor (elbise kötü görünmüyordu, sadece eskiydi). Sorgu genişletilirken mutlu sona kaydığı için gürültülü; modellerin hatası hikâyenin sonunu öz sayan tipik bir "son kıvrım" hatası (S1), etiket hatası değil.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 26/35 · Soru 300080 (ANB) — Kodlayıcı şüphesi: belirsiz

**Hikâye / sorgu:**
> James, asi bir genç olduğu zamandan beri, son on beş yıldır sigara içiyordu. Defalarca bırakmayı denemişti, ama her deneme yeni bir sigara yakmasıyla bitmişti. Ama bu sefer farklıydı; James kararlıydı. Sigarayı bırakma süreci, sigarayı bırakma arzusuyla başlar ve James'in arzusu hiç olmadığı kadar güçlüydü.
>
> Bir gün aynadaki yansımasına baktı ve dönüştüğü adamdan derin bir tiksinti duydu; dişleri sararıyordu, nefesi sürekli kötü kokuyordu ve cildi vaktinden önce yaşlanıyordu. Bu kadar bağımlı olduğu sigaraların zararlı etkilerine yavaş yavaş yenik düştüğünü gördü. İşte o an bir değişiklik yapması gerektiğini anladı. Hayatının artık bir bağımlılık tarafından yönetilmesini istemiyordu.
>
> James sigara paketini çöpe attı ve kendine bunun son olacağına dair söz verdi. Yoksunluk belirtileri ve bitmeyen isteklerle dolu zorlu bir yolculuğun ilk günüydü bu, ama James hazırdı. Bırakma arzusu onun itici gücüydü ve bu sefer başaracağına inanıyordu. Süreci başlatmıştı ve sonuna kadar götürmeye hazırdı.

**Şıklar:**
- **A) ✔ altın** Onun atletizm kariyeri, henüz on üç yaşındayken spor salonuna yaptığı ilk ziyaretle oldukça masum bir şekilde başladı. Ufak tefek yapılı, yanaklarına çiller serpiştirilmiş, gösterişsiz bir genç kız olan Hannah, annesinin ısrarıyla mahallesindeki spor salonuna yazılmaya karar verdi. Çelimsiz bir çocuktu ve ailesi, fiziksel egzersizin ona ihtiyaç duyduğu gücü kazandırabileceğini düşünmüştü. Spor salonunun Hannah'nın atletizm dünyasına açılan kapı olacağından haberleri yoktu.

  Çok geçmeden Hannah'nın spora olan hevesi parlamaya başladı. Her antrenmana, her egzersize, koşu bandında koştuğu her mile kalbini ve ruhunu kattı. Kaldırdığı her ağırlıkla, döktüğü her damla terle, zayıf ve çelimsiz bir kızdan gücün ve kararlılığın vücut bulmuş hâline dönüştü. Olağanüstü bağlılığı gözden kaçmadı; beden eğitimi öğretmeni, böyle bir adanmışlığı nadiren gördüğünü söyleyerek ona atletizmde kariyer yapmayı düşünmesini önerdi.

  Bağlılığı karşılığını verdi ve atletizm kariyeri büyük sıçramalarla yükseldi. Hannah asla geriye bakmadı; bağlılığı sarsılmaz, ruhu boyun eğmezdi. Şimdi, yıllar sonra, yanaklarına çiller serpiştirilmiş o aynı ufak tefek kız, adı güç, azim ve adanmışlıkla eş anlamlı hâle gelmiş dünya çapında bir atlet. Bir zamanlar ona kapı olan spor salonu şimdi onun sığınağı, zafer dolu bir atletizm kariyerinin temeli.
- **B)** John hırslı ve iyimser bir girişimciydi; kariyerinde hep en büyük atılımı yapmayı arzuluyordu. Tüm enerjisini, zamanını ve kaynaklarını yeni teknoloji girişimini kurmaya yatırmıştı. Ona göre bu girişim, büyük başarıya ve bitmeyen bir rahatlık içinde geçecek bir hayata giden altın biletiydi. Projeye inancı mutlaktı, şüpheye yer bırakmıyordu; oyunun kurallarını değiştirecekti, diye düşünüyordu.

  Girişiminin başarısına büyük ölçüde güveniyordu, onu tek kurtuluşu olarak görüyordu. John, hayat birikiminden önemli kişisel ilişkilerine kadar her şeyi riske atmıştı. O kadar emindi ki hiçbir yedek plan düşünmemişti. Ancak iş batınca hayali yerle bir oldu. Bir zamanlar umut ve potansiyelle dolu olan girişimi artık pişmanlık ve hayal kırıklığının gölgesinden ibaretti.

  Bu yıkıcı kayıp John'u mali iflasa sürükledi. Elinde pişmanlıktan ve ödenmesi gereken büyük bir borçtan başka bir şey kalmadı. Geriye dönüp baktığında aceleci ve aşırı özgüvenli davrandığını fark etti. Yedek planları olmalıydı ve yalnızca tek bir girişime güvenmemeliydi. Bu acı gerçek, işte riski çeşitlendirme konusunda acı ama çok gerekli bir ders oldu. O günden sonra daha hesaplı kararlar vereceğine ve bir daha asla bütün yumurtalarını aynı sepete koymayacağına söz verdi.
- **C)** Son birkaç on yılda, Hillside Heights adı verilen büyük bir banliyö yerleşimi şehir merkezinin dışında yavaş yavaş gelişti. Bir zamanlar uçsuz bucaksız, boş bir tarım arazisi olan yer, şimdi yüzlerce aileye ev sahipliği yapan hareketli bir merkez. Dönüşüm dikkat çekiciydi; resim gibi manzaraları ve sofistike cazibesiyle insanları kendine çekiyor.

  İlk değişiklik 80'lerin sonunda, ana yolun bu bölgeye kadar uzatılmasıyla oldu. İnşaatçılar bu açık arazinin potansiyelini ve değerini gördü ve mahalleler tasarlamaya başladı. Kısa süre sonra okullar, marketler ve diğer yerel işletmeler filizlendi ve topluluk içinde küçük bir ekonomi oluştu.

  Basit tuğla çiftlik evlerinden görkemli Viktorya tarzı konaklara kadar Hillside Heights'ın mimarisi çeşitli ve çekici. Parklar, tenis kortları ve bir topluluk havuzu gibi olanaklar buradaki yaşam kalitesine büyük katkı sağlıyor. Huzurlu ortamı ve önemli ölçüde kendine yetebilmesiyle topluluk, yakındaki şehir merkezinin koşuşturmasıyla keskin bir tezat oluşturuyor. Hillside Heights yalnızca şehrin sınırlarının genişlemesinin bir kanıtı değil, aynı zamanda yıllar içinde değişen yaşam tarzı tercihlerinin de bir yansıması.
- **D)** Arkadaşım Joseph yıllarca başarılı bir borsacıydı; hayatı lüks bir yüksek katlı daire, şık arabalar ve pahalı tatillerle geçiyordu. Ancak ekonominin oynak seyri sonunda işine yıkıcı bir darbe vurdu. Borsa çöktü, yatırımlarının çoğunu eritti ve onu ağır borç altında bıraktı.

  O zamana kadar arkadaşım meteliksiz kalmıştı, bu yüzden evini satmak zorunda kaldı. Lüks yaşam tarzı elinden alındı; bir zamanlar yaşadığı varlıklı hayatla keskin bir tezat. Çatı katı dairesinden görünen görkemli, panoramik şehir manzarası, bir zamanlar başarısının simgesiyken artık düşüşünü hatırlatıyordu. Gösterişli spor arabalarının yerini toplu taşıma ve taksiler aldı; geceleri şatafatlı partiler yerine sessiz mücadelelerle doluydu.

  Şehrin kenarında küçük, mütevazı bir daireye taşınmak zorunda kaldı. Bu zor koşullara rağmen Joseph, durumu geçici bir aksilik olarak görerek gücünü ve dayanıklılığını gösterdi. Kaybettiği serveti geri kazanma kararlılığıyla gece gündüz çalıştı ve evinin satışını geri dönüşünün ilk adımı olarak gördü.

**Model seçimleri (CoT):** Opus=D, DeepSeek=A, Gemini=D, Llama=A, GPT=D, Grok=D — çoğunluk: D (4/6)
**Kodlayıcı:** altının dersi: Uzun bir süreç tek bir ilk adım/arzuyla başlar ("X, Y ile başlar"). · gerekçe: A "kariyer ilk spor salonu ziyaretiyle başladı" ilişkisini paylaşıyor; ama D'de bir dip noktasından sonra kelimesi kelimesine "geri dönüşünün ilk adımı" geçiyor ve anlatı kurgusuna uyuyor. · ortak mekanizma: Anlatı kurgusu eşleştirmesi (dip nokta → kararlılık → ilk adım), soyut "başlangıç" ilişkisini yeniyor; D'de ayrıca birebir "ilk adım" ifadesi var.

**Claude önerisi:** **Etiket tartışmalı** · Daha iyi/eşdeğer şık: D — Tohum önermesi ("süreç X ile başlar") A'da açıkça var, ama sorgu hikâyesi "kendinden tiksinme dibi → karar → zor yolculuğun ilk adımı" kurgusuyla anlatılmış ve bu kurgu D'de (iflas → kararlılık → evi satmak ilk adım) A'dan daha iyi karşılanıyor. A'da "dip nokta" yok, hikâye başarıyla bitiyor. Burada modellerin D seçimi sadece literalizm ("first step" kelimesi) değil, savunulabilir bir yapısal eşleştirme; iki şık da makul.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 27/35 · Soru 300279 (ANB) — Kodlayıcı şüphesi: belirsiz

**Hikâye / sorgu:**
> Yerel tiyatronun en yeni oyunu "Malikânede Cinayet"in merakla beklenen galası yaklaşıyordu. Karmaşık dekor tasarımlarından özenle dikilmiş kostümlere kadar her şey titizlikle planlanmıştı. Ancak bir dizi talihsiz olay oyunun prodüksiyonunun başına bela olmuş, nihai başarısını tehdit ediyordu.
>
> Önce, kötü adamı melodramatik canlandırmasıyla tanınan başrol oyuncusu larenjite yakalandı. Kendine özgü sesi performanslarının alameti farikasıydı ve o ses olmadan oyun sarsıntılı bir başlangıç yaptı. Ardından, doruk noktasındaki cinayet sahnesi için kritik bir aksesuar olan süslü hançer gizemli bir şekilde kayboldu. Ekip her yeri aradı ama nafile.
>
> Sanki işler daha kötü olamazmış gibi, kostüm odasında bir yangın çıktı ve birkaç önemli parçaya zarar verdi. Sonra dekorun hayati bir parçası olan ağır, antika avize bir prova sırasında sahneye düştü ve yedek oyunculara az kalsın çarpıyordu. Bunun da ötesinde, durmak bilmeyen yağmurlar tiyatronun çatısında bir sızıntıya yol açtı ve orkestra çukurunu su bastı.
>
> Bu aksiliklere rağmen kararlı oyuncu kadrosu ve ekip, emeklerinin boşa gitmesine izin vermeyerek yola devam etti. Zorluklar karşısındaki dayanıklılıkları tiyatroya olan tutkularının bir kanıtıydı. Ne de olsa gösteri devam etmeliydi.

**Şıklar:**
- **A)** İnsanlar ona gitar yeteneğini sorduğunda, genellikle becerisini küçümserdi. Aşırı derecede alçakgönüllüydü, övgüden rahatsız olurdu ve konuyu değiştirmek için sık sık kendisiyle dalga geçen esprilere başvururdu. Gülüp iltifatları geçiştirir, hâlâ öğrendiğini, enstrümana hâlâ alışmaya çalıştığını söylerdi.

  Ancak gitarını eline aldığında tüm alçakgönüllülük kayboluyordu. Parmakları tellere değer değmez sanki bir dönüşüm yaşanıyordu. Parmakları teller üzerinde zahmetsizce hareket ediyor, her nota berrak ve kusursuz çınlıyordu. Ritmi sabit, melodileri büyüleyiciydi. Müzikten anlamayan biri için bile ürettiği müziğin tesadüf olmadığı belliydi.

  Pratik yaparak geçirdiği her saniye, her mücadele ve başarı anı, odada yankılanan ruhlu ezgilerde kendini gösteriyordu. Gitar becerisinden kötü söz etse de, çaldığında emeği ürettiği müzikte yankılanıyordu. O gerçekten de işinin sözlerinden daha yüksek sesle konuşmasına izin veren gerçek bir müzisyendi.
- **B) ✔ altın** Üniversite münazara yarışmasında, olağanüstü münazara becerileriyle tanınan John'la karşı karşıyaydım. Karşılaştığı her rakibin kaderi talihsiz olmuştu ve bugün sıra bendeydi. Jüri konuyu açıkladığında özgüvenim arttı. Neler olacağından habersizdim.

  Argümanımı büyük bir tutku ve ayrıntıyla, olası her yönü kapsamaya çalışarak sundum. Ancak bitirirken John'a baktım; yüzü kendinden emin, gözleri özgüvenle doluydu. Konuşmak için ayağa kalktığında odanın havasında ani bir değişiklik sezdim. Ağzını açtı ve belagatle argümanımı eleştirmeye başladı.

  Neredeyse acımasız bir kesinlikle argümanımın her noktasına saldırdı. Alıntıladığım örneklerden atıfta bulunduğum teorilere kadar hiçbir şey hasarsız kalmadı. Sözleri akıcı bir şekilde akarken mantığımı, yorumumu ve hatta olgularımı sorguladı. Karşı tarafta olmama rağmen becerileri karşısında hayranlık duydum.

  Bitirdiğinde odaya ölüm sessizliği çöktü. Orada durup az önce ne olduğunu kavramaya çalışırken, argümanımı parça parça yerle bir ettiğini fark ettim. Kurtarabileceğim hiçbir şey kalmamıştı; argümanım enkaz hâlindeydi. Ancak kalbimde John'a karşı yeni bir saygı vardı. O gün münazarayı kaybetmiş olabilirdim, ama tartışma sanatında paha biçilmez bir ders kazanmıştım.
- **C)** John her zaman çalışkan biri olmuştu. Ofise herkesten önce gelir, en son çıkardı; tüm görevlerinin zamanında ve doğru yapılmasını sağlardı. Bağlılığı sarsılmazdı ve bu gözden kaçmadı.

  Kısa süre önce yönetim, şirket süreçlerindeki çeşitli iyileştirmeleri tartışmak için bir toplantı yapmıştı. John'un adı sık sık anıldı; pek çok kişi onun titizliğini ve işine bağlılığını övdü. Yöneticiler onun başarılarından ve meslektaşlarına ilham verme yeteneğinden etkilenmişti. Ardından karar verildi; John'un emeğini takdir etme yönünde oybirliğiyle bir oylama yapıldı.

  Duyuru geldiğinde John şaşırdı. Amirleri onu tebrik etti, yorulmak bilmeyen çalışması ve ekip üzerindeki olumlu etkisi için teşekkür etti. Çalışkanlığı nedeniyle yönetimden takdir gören John terfi aldı; bu, amansız kararlılığının ve şirkete bağlılığının hak edilmiş bir ödülüydü.
- **D)** Garry her zaman işe ilk gelen, çoğu zaman da en son çıkan kişiydi. İş ahlâkıyla, ekibine bağlılığıyla ve yüksek stresli durumlarla başa çıkma yeteneğiyle gurur duyardı. Ofiste meslektaşları iş yükünden yakınıp ona nasıl başa çıktığını sorduğunda, Garry onlara rahat bir gülümsemeyle "Her şey işleri tek tek ele almakla ilgili," derdi.

  Ancak ofisin dışında farklı bir hikâye yaşanıyordu. Meslektaşları onun sürekli sigara molasına ihtiyaç duyduğunu fark ediyordu. Her saat başı, hiç aksatmadan, Garry binanın arkasındaki küçük çimenlik alana iner ve bir sigara yakardı. Sanki görünmez bir düşmanla savaşıyordu; her nefes, gittikçe birikmekte olan strese indirilen bir darbeydi.

  Yine de bunu hiç kabul etmedi. Garry iş stresini ne kadar kolay yönettiğinden söz ediyordu, ama sürekli sigara ihtiyacı başka bir hikâye anlatıyordu. Gökyüzüne doğru kıvrılan sigara dumanı, Garry'nin meslektaşlarının gözlerinden uzakta tek başına verdiği savaşlara sessizce tanıklık ediyordu. Gerçekte Garry de en az onlar kadar stresliydi — sadece onun stresi kül ve duman biçimini almıştı.

**Model seçimleri (CoT):** Opus=C, DeepSeek=A, Gemini=A, Llama=C, GPT=C, Grok=C — çoğunluk: C (4/6)
**Kodlayıcı:** altının dersi: Bir şey art arda gelen darbelerle parça parça dağıtılır. · gerekçe: B, art arda gelen hasar yapısına uyuyor ama "gösteri devam etmeli" çözümüne uymuyor; hiçbir şık azim/sebat dersini yakalamıyor. · ortak mekanizma: Öz, kapanıştaki dersten (sebat) alınıyor; hiçbir şey uymayınca tematik "sıkı çalışma" hikâyelerine kaçılıyor.

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Seçenekler arasında sorgunun ilişkisel çekirdeğini ("bir girişim art arda gelen darbelerle parça parça hırpalanıyor") paylaşan tek şık B; C (çalışkanlık ödüllendirilir) ve A (söz değil iş konuşur) sorguda hiç yok. Ancak sorgu kötü kurulmuş: sondaki "gösteri devam etmeli" sebat mesajı hiçbir şıkta yok ve B'nin sonu (yenilgi + ders) sorgunun sonuna ters. Modellerin hatası "son kıvrımı öz sayma" (S1) + tematik kaçış; soru, etiket hatasından çok zayıf sorgu örneği olarak not edilmeli.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 28/35 · Soru 100690 (ARN) — Kodlayıcı şüphesi: hayır (sağlam)

**Hikâye / sorgu:**
> Pek çok ülke dünyanın ısındığına inanmayı reddetti. Sera gazı emisyonlarını azaltarak sanayi üretimlerini düşürmek istemiyorlardı. Ama kutuplardaki buzulların erimesi yüzünden deniz seviyesi yıldan yıla yükselmeye devam etti. Sonunda tüm ülkeler, küresel ısınmayı azaltmak için sera gazı emisyonlarını azaltmaya çalışacaklarına dair bir anlaşma imzaladı.

**Şıklar:**
- **A) ✔ altın** West Okulu'nun voleybol takımı yenilmezdi. Oyuncular sayı kazanmak ve maç almak için her zaman birlikte çalışırdı. East Okulu'nun voleybol takımı ise ülkenin en kötüsüydü. Oyuncuları topu kimseye vermeyerek, birbirlerine bağırarak ve genel olarak takımlarının kaybetmesine yol açarak sık sık birbirlerini baltalarlardı.
- **B)** Kuzey rüzgârı fazlasıyla soğuktu. İlkbahar resmî olarak 19 gün sonra başlıyordu, ama evsiz, kitle kaynaklı mikro işler yapan adam o zamana kadar hayatta kalamayacağından emindi. Günler birer birer, insanı uyuşturacak kadar yavaş geçti. Birkaç kuruşluk ödeme yapan mikro işleri yaparak kendini meşgul etti. Sonra bir gün, ilkbaharın ilk gününden beri havanın ılık olduğunu fark etti. İnsanlar yeniden tişörtlerle dolaşıyordu.

**Model seçimleri (CoT):** Opus=B, DeepSeek=B, Gemini=A, Llama=B, GPT=A, Grok=A — çoğunluk: B (3/6)
**Kodlayıcı:** altının dersi: Bireysel çıkar ve iş birliği. · gerekçe: B'de (kışı atlatmak) karşılaştırılabilir bir ders yok; savunulabilir tek seçim A. · ortak mekanizma: Altın, zaman kurgusu olmadığı için eleniyor; zayıf modeller hava durumu temalı şıkka kayıyor.

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Sorgunun çekirdeği "kısa vadeli bireysel çıkar yerine ortak hedef için iş birliği"; A bunu (birlikte çalışan takım kazanır, birbirini baltalayan kaybeder) açıkça içeriyor. B'nin ortak noktası yalnızca hava/sıcaklık ve zamanın geçmesi; bu yüzeysel tema eşleşmesi. Hata gerçek bir model hatası (yüzeysel/tematik çekim), etiket sağlam.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 29/35 · Soru 200057 (MOR) — Kodlayıcı şüphesi: hayır (sağlam)

**Hikâye / sorgu:**
> Bir Düve, sabana koşulmuş, ağır işte çalışan bir Öküz gördü ve çalışmaya mecbur olmasının mutsuz kaderi üzerine söyledikleriyle ona eziyet etti. Kısa süre sonra, hasat bayramında, sahibi Öküz'ü boyunduruğundan kurtardı, ama Düve'yi iplerle bağlayıp bu vesileyle kurban edilmek üzere sunağa götürdü. Öküz neler olduğunu gördü ve Düve'ye gülümseyerek şöyle dedi: "İşte bu yüzden aylaklık içinde yaşamana izin verildi, çünkü yakında kurban edilecektin."

**Şıklar:**
- **A)** Sıkı çalışma, aylak eziyeti serbest bırakır. *(orijinal: "Hard work releases idle torment.")*
- **B)** gibbs_382_357. *(orijinal: "gibbs_382_357." — anlamsız, veri setinden kalma bozuk bir şık)*
- **C)** Boş, yanlış zamanda yapılan her şey eziyet ve alay konusu olmaya mahkûmdur. *(orijinal: "Anything which is done at the idle, wrong time is liable to be tormented and ridiculed.")*
- **D) ✔ altın** Son gülen iyi güler. *(orijinal: "He laughs best that laughs last.")*
- **E)** Başkalarının yükleriyle alay etmek, seni kendi ayrıcalıklarına karşı kör edebilir. *(orijinal: "Mocking others' burdens may blind you to your own privileges.")*

**Model seçimleri (CoT):** Opus=E, DeepSeek=E, Gemini=E, Llama=E, GPT=E, Grok=D — çoğunluk: E (5/6)
**Kodlayıcı:** altının dersi: Son gülen iyi güler (alay eden, sonunda alt edilir). · gerekçe: E'deki "kendi ayrıcalıklarına kör" ifadesi hikâyeyi tersine çeviriyor (aylaklık ayrıcalık değil, ölüm demekti); D uyuyor. · ortak mekanizma: partial_story türündeki ders "yüklerle alay etmek" kısmını paylaşıyor; modeller yanlış yan cümleyi görmezden gelip onu atasözünden "daha derin" sayıyor. · Çeldirici sınıfları: A=based_on_adjectives, B=similar_characters, C=injected_adjectives, D=ground_truth, E=partial_story

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Hikâyenin dönüm noktası alay edenin sonunda kaybedip alay edilenin gülmesi; D bunu tam karşılıyor. E'nin ilk yarısı (yüklerle alay) doğru ama "kendi ayrıcalıklarına kör" kısmı hikâyeyle çelişiyor: Düve'nin aylaklığı ayrıcalık değil, kurbanlık olmasının işaretiydi. Bu, kısmi-hikâye çeldiricisine kapılan gerçek bir model hatası (literal örtüşme). Not: B şıkkı ("gibbs_382_357.") veri setinde bozuk bir kayıt; ayrıca raporlanmalı.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 30/35 · Soru 200159 (MOR) — Kodlayıcı şüphesi: hayır

**Hikâye / sorgu:**
> Nar ağacı ile elma ağacı hangisinin daha güzel olduğunu tartışıyordu. İkisi de uzun uzun karşılıklı atışmışlardı ki yakındaki bir çitte bulunan bir böğürtlen çalısı onları duydu ve şöyle dedi: "Sevgili dostlarım, şu kavgamıza bir son verelim."

**Şıklar:**
- **A)** Tartışma anlayışı keskinleştirir ve gizli gerçekleri ortaya çıkarır. *(orijinal: "Debate sharpens understanding and reveals hidden truths.")*
- **B)** Tasasız ve huzurlu bir yoksulluk, kavgalı bir zenginlikten çok daha iyidir. *(orijinal: "Better peaceful poverty without care, than argumentative riches with.")*
- **C)** Barışçıl araya girme tartışmaları yatıştırır. *(orijinal: "Peaceful intervention quells arguments.")*
- **D) ✔ altın** Herkes kendini en iyi sanır. *(orijinal: "Everyone thinks themselves the best.")*
- **E)** Böbürlenmek ve doğa seni alaşağı edebilir. *(orijinal: "Brag and nature may bring you down.")*

**Model seçimleri (CoT):** Opus=C, DeepSeek=C, Gemini=C, Llama=C, GPT=B, Grok=D — çoğunluk: C (4/6)
**Kodlayıcı:** altının dersi: Herkes (böğürtlen çalısı bile) kendini en iyi sanır · gerekçe: Böğürtlenin "kavgamız" demesi kendini beğenmişliğe işaret ediyor, bu da kanonik ana fikir; C yalnızca olay örgüsünü yeniden anlatıyor · ortak mekanizma: Modeller böğürtleni arabulucu olarak okuyor ve olay örgüsünün çözümünü ders sanıyor; kendini ironik biçimde tartışmaya dahil etmesini kaçırıyor · çeldirici sınıfları: A=partial_story, B=injected_adjectives, C=based_on_adjectives, D=ground_truth, E=similar_characters

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Fablın espri noktası, değersiz böğürtlenin "bizim kavgamız" diyerek kendini güzellik yarışmasına dahil etmesi; D bunu yakalıyor. C hikâyeyi yüzeysel (arabuluculuk) okuyor, yani bu tipik bir literalizm hatası, etiket hatası değil.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 31/35 · Soru 200623 (MOR) — Kodlayıcı şüphesi: hayır

**Hikâye / sorgu:**
> Bir nehri geçmesi gereken bir köylü, en uygun geçiş yerini bulmak için nehri bir aşağı bir yukarı derinliğini yoklayarak denedi. Bu denemeler sırasında şunu fark etti: Suyun sakin aktığı yerler en derin yerlerdi; buna karşılık sığ olan yerler, suyun en çok ses çıkardığı yerlerdi.

**Şıklar:**
- **A)** Gözü açık dostlarına hileyle davranan temkinli insanlar, sonunda kendilerine zarar verirler. *(orijinal: "Cautious people who treat their observant friends deceitfully end up hurting themselves instead.")*
- **B)** Temkinli gözlem gizli derinlikleri ortaya çıkarır. *(orijinal: "Cautious observation reveals hidden depths.")*
- **C)** Bir iyiliği kendine mal eden, yararlandığı tüm iyiliklerin kaynağından çalmış olur. *(orijinal: "He who claims any good for himself takes away from the source of all the good he enjoys.")*
- **D)** Hazırlık, güvenli geçişin yolunu açar. *(orijinal: "Preparation paves the way for safe passage.")*
- **E) ✔ altın** Sessiz düşmanda tehlike vardır. *(orijinal: "There is danger in the silent enemy.")*

**Model seçimleri (CoT):** Opus=E, DeepSeek=B, Gemini=B, Llama=B, GPT=E, Grok=E — çoğunluk: E (3/6)
**Kodlayıcı:** altının dersi: Durgun sular derin akar; tehlikeli olan sessiz düşmandır · gerekçe: E sessiz-derin ile gürültülü-sığ karşıtlığını yakalıyor; B yalnızca yoklama eylemini yeniden anlatıyor · ortak mekanizma: B'deki "gizli derinlikler" kelime oyunu ve kelimesi kelimesine "temkinli gözlem" modelleri çekiyor; E'deki "düşman" fazla harfiyen okunuyor · çeldirici sınıfları: A=injected_adjectives, B=based_on_adjectives, C=similar_characters, D=partial_story, E=ground_truth

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Hikâye, "durgun su derin olur, ses çıkaran sığdır" benzetmesiyle sessiz olanın tehlikeli olduğunu anlatan klasik Ezop fablı; E bunun genelleştirilmiş hâli. B hikâyedeki eylemi ve "derinlik" kelimesini yüzeyden eşliyor, yani hata literalizmden kaynaklanıyor.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 32/35 · Soru 200695 (MOR) — Kodlayıcı şüphesi: hayır

**Hikâye / sorgu:**
> Bir köpek bir tilkiyi yakından kovalarken birden bir tavşan ortaya çıktı. Tilki, "Bir dakika dur," dedi, "elindeyken şu tavşanı yakala. Hayatında böyle bir lezzet tatmamışsındır. Bense baştan aşağı bozulmuş ve çürümüşüm, etimden bir ısırık seni zehirler." Köpek hemen tilkiyi bırakıp tavşanın peşine düştü, ama tavşan onun için fazla hızlıydı. Köpek onu yakalayamayacağını anlayınca akıllıca davranıp peşini bıraktı. Tavşan olanları duymuştu ve birkaç gün sonra tilkiyle karşılaştığında, ona ne kadar kötü davrandığını söyledi. Tilki, "Peki," dedi, "senin hakkında iyi konuştum diye üzülüyorsan, kötü konuşsaydım ne yapardın?"

**Şıklar:**
- **A) ✔ altın** Sahte dost, düşmanın en kötüsüdür. *(orijinal: "A false friend is the worst kind of enemy.")*
- **B)** Fırsatçılık, dikkati asıl hedeften saptırabilir. *(orijinal: "Opportunism can divert focus from the original goal.")*
- **C)** Tek bir sebatlı beceri, bir torba kurnaz numaradan daha değerlidir. *(orijinal: "A single persistent skill is worth more than a bag of cunning tricks.")*
- **D)** Akıl, güçten çok daha üstündür. *(orijinal: "Wisdom is far superior to strength.")*
- **E)** Kurnazlık saf olanı alt eder. *(orijinal: "Cunning outwits the gullible.")*

**Model seçimleri (CoT):** Opus=E, DeepSeek=E, Gemini=E, Llama=E, GPT=B, Grok=E — çoğunluk: E (5/6)
**Kodlayıcı:** altının dersi: Sahte dost (zarar veren övgü) düşmanın en kötüsüdür · gerekçe: Hikâyenin vurucu noktası tilkinin tavşanı zarar verecek şekilde "övmesi"; A buna uyuyor, E yalnızca hikâyenin ilk yarısına · ortak mekanizma: Modeller tilki-köpek kovalamacasına takılıp dersi taşıyan tavşan-tilki kapanışını görmezden geliyor · çeldirici sınıfları: A=ground_truth, B=partial_story, C=injected_adjectives, D=similar_characters, E=based_on_adjectives

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Fablın son sahnesi (tavşanın sitemi ve tilkinin "iyi konuştum" cevabı) dersin taşıyıcısı: Övgü kılığındaki ihanet, yani sahte dostluk. E hikâyenin ilk yarısını doğru özetliyor ama son kıvrımı kaçırıyor; bu, Faz D'deki "son kıvrım" (S1) hatasının tipik bir örneği, etiket sorunu değil.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 33/35 · Soru 300107 (ANB) — Kodlayıcı şüphesi: hayır

**Hikâye / sorgu:**
> Merakla beklenen cuma öğleden sonrası nihayet gelmişti ve hoş bir sürprizle hafta sonu için hiç ödevim olmadığını öğrendim. Okul servisinden inip evimize giden tanıdık yolu tutarken tuhaf bir özgürlük duygusu hissediyordum. Birden, yapacak hiçbir şeyimin olmaması heyecan verici bir fikre dönüştü: Bütün hafta sonunu ağabeyim Jacob'ı sinir etmeye ayırmaya karar verdim. Jacob tipik bir ağabeydi; her zaman patronluk taslayan ve bana takılma fırsatını asla kaçırmayan biri.
>
> Ondan intikam almaya yönelik önceki başarısız girişimlerimden aldığım hırsla titiz bir plan hazırlamaya başladım. Aklımda fikirler kaynamaya başladı: diş macununu mayonezle değiştirmek, yatak çarşafını tuzaklamak, plastik bir örümcekle ona gizlice yaklaşıyormuş gibi yapmak. Bütün cumartesiyi her şeyi özenle hazırlayarak, kendi kendime sinsice sırıtarak geçirdim.
>
> Pazar sabahı geldi ve dâhiyane planımı uygulamaya hazırdım. Önce erkenden kalkıp diş macununu değiştirdim; onun tepkisini hayal ederken gülmemi bastırmak için elimden geleni yapıyordum. Gün ilerledikçe şaşkın tepkilerinin her birinden keyif alıyordum. Hafta sonunun sonunda bütün numaralarımı başarıyla uygulamış ve ağabeyimin pahasına baştan sona kahkahalarla dolu bir hafta sonu geçirmiştim.

**Şıklar:**
- **A) ✔ altın**
  John dönem arasının ortasındaydı; zaman önünde sonu gelmeyen bir otoyol gibi uzanıyordu. Takip ettiği dizi bitmiş, okumak istediği kitaplar okunmuş, bütün arkadaşları şehir dışına gitmişti. Yalnız ve sıkılmış hâlde geçmişin topraklarına dalmaya başladı. Düşünceleri hep eski kız arkadaşı Emily'ye dönüyordu.

  Emily onun ilk aşkıydı; ikinci sınıftayken hayatına fırtına gibi giren sarı saçlı, mavi gözlü büyüleyici bir kızdı. Onunla ilgili her şey büyüleyiciydi: Empresyonist sanata olan tutkusundan tuhaf bir şekilde çorapları uyumsuz giyme alışkanlığına kadar. Ne yazık ki romantik bir ilişkiyi sürdürmek, tuhaf alışkanlıklara duyulan ortak sevgiden daha zor çıktı ve sonunda ayrıldılar.

  Bir yıl önce yollarını ayırmış olmalarına rağmen, onun gözlerindeki ışıltıyı ve bulaşıcı kahkahasını unutamıyordu. Boş saatlerini eski fotoğrafları ve ortak anıları karıştırarak, mutlu anlarını yeniden yaşayarak geçiriyordu. Ona hâlâ âşık mıydı, diye düşünüyordu, yoksa sadece nostaljinin esiri mi olmuştu?

  Tatili, eski kız arkadaşına yönelik bir saplantıya dönüşmüştü. Günler geçtikçe geçmişten kurtulması gerektiğini fark etti ve dikkatini dağıtacak yeni hobiler ve etkinlikler aramaya başladı. Yoluna devam etmenin zaman alacağını biliyordu, ama geçmişin hayaletine takılmadan şimdinin tadını çıkarmaya kararlıydı.

- **B)**
  Ünlü bir beyin cerrahı olan Dr. Stevenson'ın ertesi gün önemli bir ameliyatı vardı: tüm konsantrasyonunu ve becerisini gerektiren karmaşık bir beyin operasyonu. Ameliyatın ciddiyetinin farkında olarak, önceki günün tamamını hem zihinsel hem fiziksel hazırlığa ayırmaya karar verdi. Bunun için, ne kadar önemsiz görünürse görünsün, her türlü dikkat dağıtıcıdan arınmış bir ortama ihtiyacı vardı.

  Özverili hemşireler, hevesli genç stajyerler ve deneyimli asistanlardan oluşan ekibiyle kısa bir toplantı yaptı. Doktor, hastasının hayatını önemli ölçüde değiştirebilecek titiz bir işlem olan ameliyatın niteliğini anlattı. Hazırlığı için sessizliğe ve kesintisiz odaklanmaya ihtiyacı olduğunu belirtti.

  "Yarınki ameliyat zorlu bir ameliyat," dedi Dr. Stevenson ekibine, sesi sakin ve saygı uyandırıcıydı. "Bugün kritik bir sorun olmadıkça beni küçük işlerle rahatsız etmemenizi rica ediyorum."

  Ekip onu dikkatle dinledi ve isteğinin ciddiyetini anladı. Doktorun yaklaşan ameliyata tamamen odaklanabilmesi için görevlerini verimli bir şekilde yerine getireceklerine söz verdiler. Dr. Stevenson ekibinin bağlılığından memnun olarak başını salladı ve kritik ameliyat için kapsamlı hazırlığına başlamak üzere odasına çekildi.

- **C)**
  John üniversiteden mezun olduğundan beri tek bir şirkete, Skyline Technologies'e takılıp kalmıştı. Arkadaşları ve ailesi, yalnızca birine değil birkaç şirkete başvurmasının daha iyi olacağını söylemişti. Ancak John her zaman kararlı, biraz da inatçı biri olarak tanınırdı ve iş ararken bütün yumurtalarını aynı sepete koymaya inanırdı.

  Skyline Technologies'e gönderdiği sayısız başvuru, ön yazı ve düzeltilmiş özgeçmişten sonra nihayet bir ret e-postası aldı. Büyük bir hayal kırıklığı hissetti ama sevdiklerinin haklı olduğunu anladı. Yalnızca tek bir şirkete odaklanarak pek çok fırsatı kaçırmıştı.

  Ufkunu genişletmeye başladı; farklı teknoloji şirketlerine başvurular gönderdi ve eskisinden daha fazla geri dönüş aldı. Bir dizi mülakata girdi ve en az o kadar, hatta daha çok ilgisini çeken başka şirketler olduğunu gördü. Sonunda üç iş teklifi aldı; bunlardan biri Skyline Technologies'ten bile daha iyi olanaklar sunuyordu. John değerli bir ders öğrendi: Sandığımızdan daha fazla fırsat vardır ve odağımızı çok daralttığımızda kendimizi sınırlarız.

- **D)**
  Jennifer her sabah uyandığında penceresinden bakar ve komşusunun evine hayranlıkla bakardı. Ne zaman dönüp baksa onu kendi evinden daha çekici bulurdu. Bolca üçgen çatı alınlığı olan, bütün ön cepheyi saran bir verandası ve garaj yolunu çevreleyen kusursuz, bakımlı çitleri olan görkemli bir Viktorya dönemi konağıydı. Bahçenin her yerine ustalıkla yerleştirilmiş rengârenk çiçekler vardı ve beyaz çit, kendi evinde eksikliğini hissettiği bir sevimlilik katıyordu.

  Jennifer'ın evi, mütevazı bir tek katlı bungalov, hiç de çirkin değildi ama komşusunun saray gibi konağının yanında sönük kalıyordu. Saatlerce mütevazı bahçesiyle uğraşıyor, evini karşıdakine benzetmek için kendin-yap projelerine girişiyordu. Yine de çabaları her seferinde yetersiz kalıyordu.

  Bir gün Jennifer komşusu Bayan Hawthorne ile sohbete başladı. Yaşlı kadın, gösterişli evinin bakımının oldukça zahmetli olduğunu; her gün bakım, ciddi masraf ve ayrıntılara sürekli dikkat gerektirdiğini anlattı. O anda Jennifer, komşusunun evi daha çekici olsa da bakımının kesinlikle çok daha zor olduğunu fark etti. Kendi evinin cazibesini takdir etmeyi öğrendi; az bakım gerektirmesinin aslında kılık değiştirmiş bir nimet olduğunu anladı.

**Model seçimleri (CoT):** Opus=A, DeepSeek=B, Gemini=B, Llama=A, GPT=A, Grok=B — çoğunluk: A (3/6)
**Kodlayıcı:** altının dersi: Beklenmedik boş zaman, kişinin kendi seçtiği tek bir saplantıyla dolar · gerekçe: A boş zaman → saplantı yapısını paylaşıyor; B'de hiç boş zaman yok, yalnızca hazırlık var · ortak mekanizma: Öz "titiz planlama → başarı" şeklinde soyutlanıyor; anlatıdaki bir ayrıntı öne çıkarılıp boş zaman tetikleyicisi atlanıyor

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — İlişkisel yapı "beklenmedik boş zaman + sıkıntı → tüm zamanı tek bir takıntıya adamak" ve bunu yalnızca A paylaşıyor. A'nın sonundaki "kurtulma" kısmı eşleşmeyi zayıflatıyor ama B'de boş zaman tetikleyicisi hiç yok. Modellerin B seçimi, "titiz hazırlık" gibi yüzeysel bir anlatı ayrıntısına takılmaktan kaynaklanıyor.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 34/35 · Soru 300111 (ANB) — Kodlayıcı şüphesi: hayır

**Hikâye / sorgu:**
> Bir sonraki dersin zili çaldı ama ortada öğretmen yoktu. Bir süreliğine gözetimsiz kaldıklarını fark eden öğrenciler yaramazlık yapmaya başladı. Masum bir eğlence olarak başlayan şey hızla kaosa dönüştü. Normalde disiplinli olan sınıf bir oyun alanına döndü. Kâğıtlar kartopu gibi sınıfın bir ucundan öbür ucuna fırlatıldı, keçeli kalemler ve kurşun kalemler dart okuna dönüştü, ders kitapları derme çatma futbol topu olarak kullanıldı.
>
> Sıralar itilip kakılarak küçük kaleler ve barikatlar kurulurken kahkahalar yankılandı. Bir zamanlar derli toplu olan sınıf şimdi bir izdiham sonrasını andırıyordu. Gürültü doruğa ulaşmıştı ki kapı birden ardına kadar açıldı. Geç kalan öğretmen içeri girip manzarayı süzerken sınıfa şaşkın bir sessizlik çöktü. Başlarının dertte olduğunu bilen öğrenciler, sınıfta yarattıkları dağınıklığı toparlamak için hemen telaşla harekete geçtiler.

**Şıklar:**
- **A) ✔ altın**
  Ron ailesinde her zaman özgür ruhlu olan kişiydi; endişelenecek büyük sorumlulukları ya da yükümlülükleri yoktu. İşler, eğitim ve aile yükümlülükleriyle boğuşan ağabey ve ablalarının aksine Ron'un yaşam tarzı tasasız görünüyordu. Ailesi ve arkadaşları onu kendi sorumluluklarından eğlenceli bir kaçış olarak görüyordu ve hiçbir gerçek yükümlülüğünün olmaması bir tür sürekli şakaya dönüşmüştü.

  Kahkahalar ve takılmalar arasında Ron, kendisine ailenin palyaçosu rolünün biçildiğini fark etti: Başkalarını güldürüyor ama aksini kanıtlama fırsatı hiç verilmiyordu. Karmaşık durumlarla başa çıkma yeteneğinin göz ardı edildiğini, hatta takdir edilmediğini hissediyordu. Bu yüzden yeteneğini oldukça alışılmadık bir yolla kanıtlamaya karar verdi: şakalarla, eşek şakalarıyla.

  Ron çok fazla planlama ve uygulama gerektiren ayrıntılı ve karmaşık şakalar tasarlamaya başladı. Bu şakaların yaratıcılığını ve stratejik düşüncesini yansıtmasını, kendisine gerçek sorumluluklar verilse neler yapabileceğini göstermesini istiyordu. Titizlikle planlanmış ve iyi uygulanmış her şaka, arkadaşları ve ailesi arasında ona ün kazandırmaya başladı.

  Sonunda insanlar şakalarının ardındaki karmaşıklığı ve ayrıntıyı fark etmeye ve Ron'un göstermeye çalıştığı potansiyeli takdir etmeye başladı. Alışılmadık yaklaşımıyla Ron, sorumluluk eksikliğini karmaşık işleri yönetme becerisini gösterebileceği bir platforma dönüştürmeyi başarmıştı.

- **B)**
  Jeremy, Rick'i yıllardır, mahalle sokaklarında futbol oynayan küçük çocuklar oldukları zamandan beri tanıyordu. Dostlukları her zaman inişli çıkışlı olmuş, rekabetçi atışmalar ve çekişmelerle dolu geçmişti. Zamanla Jeremy, Rick'in dostluğunun göründüğü kadar samimi olmadığını fark etti. Rick daha çok zenginliğin parıltısına meyilliydi ve sürekli para peşinde koşuyordu. Pastadan daha büyük bir pay almak anlamına geliyorsa dostlarına sırt çevirebilecek türden biriydi.

  Buna rağmen Jeremy, Rick'le bağlarını koparmadı. Rick'in niyetlerinin yüzeysel ve kendi çıkarı etrafında döndüğünün farkındaydı. Yine de, daha temkinli ve daha az güvenerek de olsa, Rick'le arkadaşlığını sürdürmeye karar verdi. En azından ilişkilerinin dinamikleri değişene kadar, şimdilik onunla geçinebileceğini düşündü. Kabullenmesi acı bir gerçekti ama Jeremy, Rick'in güdülerini anladığını ve ilişkilerini buna göre yönetebileceğini bilmekten teselli buluyordu.

- **C)**
  Yeni mezun bir gazetecilik öğrencisi olarak Billy, gazetecilik sanatına her zaman derin bir saygı duymuştu. Kalemin gerçekleri ortaya çıkarma, önemli tartışmaları başlatma ve değişimi teşvik etme gücüne inanıyordu. Bir gün editörü onu bir kenara çekip uyardı: "Diğer medya muhabirleri öyle yapıyor olsa bile, kalemini dedikodu ve söylentiler için kullanmamalısın."

  Billy şaşırdı; gençlik coşkusu bir anlığına söndü. Son zamanlarda giderek yaygınlaşan sansasyonel haberlerden belki de fazlasıyla etkilendiğini fark etti. Gazeteciliğe olan tutkusu, rakip medya kuruluşlarına ayak uydurma isteğinin gölgesinde kalmıştı.

  Bu konuşma onu gerçeklerle yüzleştirdi ve gazeteciliğin asıl amacını hatırlattı. Mesleğinin dürüstlüğünü korumaya karar verdi; yüksek izlenme oranlarının ve sansasyonun cazibesine kapılmak yerine somut olgulara ve gerçeğe odaklanacağına dair kendine söz verdi.

  O günden sonra Billy etik gazeteciliğe bağlı kalmaya karar verdi. Kalemi artık asılsız söylentiler ya da sansasyonel dedikodular yaymak için kullanılmayacak, düşündürücü tartışmaları başlatmanın, yolsuzluğu ortaya çıkarmanın ve gerçeği savunmanın bir aracı olacaktı. Editörünün uyarısı kariyeri boyunca ona yol gösterdi ve sorumlu gazeteciliğe olan bağlılığını sürekli hatırlattı.

- **D)**
  Samantha her zaman tutumlu bir genç kadın olmuştu. Tasarruf hesabındaki para, yıllarca dikkatli harcama ve özenli birikimin sonucuydu. Bu para onun için bir güvence, gelecekteki girişimler ve belki de acil durumlar için bir birikimdi. Ve pek çok genç gibi o da seyahat etmeyi hayal ediyordu.

  Tatil yaklaşırken egzotik yerlere pahalı uçak biletleri almak için para saçma isteğine kapıldı. Arkadaşlarının tatil fotoğraflarını paylaştığını görmek, onu tekdüze rutininden kaçmaya hevesli hâle getiriyordu. Yine de içinden bir ses beklemesini, dürtüye direnmesini ve sonuçlarını düşünmesini söylüyordu.

  Samantha sabrın bir erdem olduğunu kendine hatırlatarak seyahat planlarını ertelemeye karar verdi. Tatilci akını dinip fiyatlar düştüğünde, birkaç ay beklemenin daha iyi olacağını düşündü. O zamana kadar bilet aldıktan sonra bile tasarrufunda hatırı sayılır bir miktar kalacak, hatta seyahati için fazladan parası bile olabilecekti. Böylece Samantha yalnızca unutulmaz bir seyahati değil, mali açıdan güvenli bir geleceği de garantiliyordu.

**Model seçimleri (CoT):** Opus=C, DeepSeek=C, Gemini=C, Llama=C, GPT=C, Grok=C — çoğunluk: C (6/6)
**Kodlayıcı:** altının dersi: Gözetim/sorumluluk yokluğu insanları yaramazlığa ve şakalara yöneltir · gerekçe: A zayıf (motivasyon yetenek kanıtlamak) ama C'de gözetimsiz yaramazlık hiç yok · ortak mekanizma: Modeller A'yı açıkça belirtilen motivasyonuyla okuyor, C'yi ise otorite figürü rolü nedeniyle seçiyor; bu bir karakter-rol eşleşmesi

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Hiçbir şık güçlü bir analoji değil, ama "sorumluluk/gözetim yokluğu → şakacılık/yaramazlık" ilişkisini paylaşan tek şık A. C'de kural dışı davranış hiç yaşanmıyor; yalnızca bir otorite figürünün uyarısı var. Modellerin 6/6 C seçmesi, "öğretmen ↔ editör" gibi rol eşleşmesine dayanan yüzeysel bir benzerlik. Yine de A'nın zayıflığı nedeniyle bunu sınırda bir soru olarak not etmeye değer.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

## 35/35 · Soru 300186 (ANB) — Kodlayıcı şüphesi: hayır

**Hikâye / sorgu:**
> Dört kişilik ekip, geçen haftadan beri şirketleri için çok önemli bir proje üzerinde durmaksızın çalışıyordu. Yetenekleri veri analizinden pazarlama stratejisine uzanan çeşitli bir gruptu. Rekabet çetin olduğu için her biri sonuç verme konusunda muazzam bir baskı altındaydı. Son düzlük en zorlu kısımdı: geç saatlere kadar süren çalışmalar, hararetli tartışmalar ve sayısız fincan kahveyle doluydu.
>
> Teslim günü geldiğinde hâlâ son ayrıntıları cilalıyorlardı. En küçük bir hata bile projeyi kaybetmelerine yol açabilirdi ve bu da odadaki havayı gergin kılıyordu. Saatle yarışıyor gibiydiler; bütün verileri doğrulamak ve teklifteki her noktanın ikna edici biçimde sunulduğundan emin olmak için telaşla çalışıyorlardı.
>
> Sonunda işlerini tamamlamayı başardılar ve her biri rahat bir nefes aldı. Bulgularını grafikler, çizelgeler ve yenilikçi çözümlerle dolu kapsamlı bir rapor hâlinde özenle derlediler. Ekip projeyi tam zamanında bitirmeyi başardı ve raporu teslim süresinin dolmasına iki dakika kala gönderdi; yüzlerinde yorgunluk, kaygı ve bir parça zafer ışıltısı karışımı vardı.

**Şıklar:**
- **A) ✔ altın**
  John her zaman maceraperest bir ruhtu, sürekli yeni heyecanların peşindeydi. Bu sefer Rocky Dağları'nın sarp, kayalık arazisini fethetmeye karar vermişti. Güneşli, parlak bir gündü ve koşullar tırmanış seferi için mükemmel görünüyordu.

  Zirveye neredeyse varmıştı ki ayağı gevşek bir kaya parçasının üzerinde kaydı. Uçurumun tam kenarında, kalbi göğsüne vururken tehlikeli bir şekilde sendelediğini fark etti. Tuttuğu kayalık zeminin elinin altında ufalandığını hissederken panik onu ele geçirmek üzereydi.

  Ama hızlı bir düşünceyle kenardan dışarı çıkıntı yapan sağlam bir kayaya tutunmayı başardı. Kendini yukarı çekmeye çabalarken parmakları baskıdan sızlıyordu. Tam gücü tükenmek üzereyken güçlü bir el uzanıp onu sıkıca kavradı. Zirveye önce ulaşan arkadaşı Mike'tı ve John'u tam son anda kurtarıyordu. Kıl payı bir atlatma, ölümün kıyısından dönüştü, ama John kurtulmuştu; geriye bir adrenalin patlaması ve dağlara karşı yeni bir saygı kalmıştı.

- **B)**
  Arkadaşım Jake son beş yıldır 12. sınıfta takılıp kalmıştı. Eğitim yolculuğu sayısız engel ve başarısızlıkla dolu bir lunapark treni gibiydi. Sanki evren Jake'in liseden mezun olma hayaline ulaşmasını engellemek için komplo kuruyordu. Her yıl döneme büyük bir hevesle başlar, derslere katılır, aktif olarak derslere iştirak eder ve bütün ödevlerini zamanında teslim ederdi.

  Ancak öğretim yılı ilerledikçe hızını kaybeder, çoğu zaman sınıf arkadaşlarına yetişemez hâle gelirdi. Bu tekrar eden bir döngüye dönüştü ve ona sınıfımızın en yaşlı öğrencisi olma gibi şüpheli bir onur kazandırdı. Morali bozulmuştu ama geçme kararlılığı sarsılmazdı. Özel öğretmenler tuttu, saatlerce ders çalıştı ve önceki mezunlardan tavsiye aldı.

  Sonunda, altıncı denemesinde Jake'in ısrarlı çabaları meyvesini verdi. Yorgun ama muzaffer bir gülümsemeyle Jake lise diplomasını havaya kaldırdı; nihayet 12. sınıfı geçmeyi başarmıştı. Bu, ısrarın ve kararlılığın en zorlu engelleri bile aşabileceğinin kanıtıydı.

- **C)**
  Geçen sezon ağır ve acımasız bir yenilginin ardından Panterler'in yüreği burkulmuştu. Takım morali tüm zamanların en düşük seviyesine inmişti ve oyuncular bir şeylerin değişmesi gerektiğini biliyordu. Kader günü takım, kaderlerini değiştirmenin ilk adımı olduğuna inanarak teknik direktörlerini kovma konusunda ortak karar aldı. Karar gerçekten zordu, ama takımın ayakta kalmasını öncelikli tutmaya karar verdiler.

  Görevden almanın ardından Panterler stratejilerini yeniden yapılandırmak gibi yorucu bir işe giriştiler. Ayırabildikleri her saati, her dakikayı, her saniyeyi vererek amansızca antrenman yaptılar. Zayıf yönleri üzerinde çalışıp onları güçlü yönlere dönüştürdüler; güçlü yönlerini ise rakipsiz hâle getirene kadar geliştirdiler. Takımın her oyuncusunun gözlerinde, yılmaz kararlılıklarını yansıtan bir ışıltı yeniden belirmeye başladı.

  Yeni sezon yaklaşırken soyunma odasını yeni bir umut ve motivasyon duygusu sardı. Panterler yalnızca rekabet etmek için değil, bu sezon şampiyonluğu alıp herkese tepeden tırnağa şampiyon olduklarını kanıtlamak için her şeylerini vermeye hazırdı.

- **D)**
  John her zaman iyi bir meydan okumayı severdi ve bunun için maraton koşmaktan daha iyi ne olabilirdi ki? Bu, bir sağlık sorununu başarıyla atlattıktan sonra kendine koyduğu bir hedefti. Haftalarca yorulmak bilmeden hazırlandı, her gün vücudunu sınırlarına kadar zorladı. Tükenmek bilmeyen bir kararlılıkla antrenman yaparken sabah erken koşuları öğleden sonra geç saatlerdeki sürat koşularına dönüştü.

  Maraton günü serin ve berrak bir şekilde geldi. John başlangıç çizgisindeki yerini alırken havada heyecan ve kaygı karışımı bir uğultu vardı. Yarış yorucuydu; acıyı göğüsleyip pes etmeyi reddederken her kasının yandığını hissediyordu. Nefesi ağırlaştı, bitiş çizgisini gösteren şerit gözünde yalnızca bulanık bir görüntüydü.

  Son bir güç patlamasıyla John bitiş çizgisini geçti. Rahatlama, bitkinlik ve coşkunun birleşimiyle sarsılarak, maratonu koştuktan sonra yere yığıldı.

**Model seçimleri (CoT):** Opus=D, DeepSeek=D, Gemini=D, Llama=C, GPT=D, Grok=D — çoğunluk: D (5/6)
**Kodlayıcı:** altının dersi: Bir şey tam zamanında / son anda başarılıyor · gerekçe: "Tam zamanında" / "son anda" açık ve ortak anahtar cümle; D'de zaman baskısı yok · ortak mekanizma: Modeller A'daki "son anda" ifadesini görüyor ama onu fail rolüne (kendi başına başaran ↔ kurtarılan) ve ortak yorgunluk-rahatlama duygusal yayına göre geride sıralıyor

**Claude önerisi:** **Etiket doğru** · Daha iyi/eşdeğer şık: — — Ortak ilişkisel çekirdek "felaket/başarısızlık son anda, tam zamanında önleniyor" ve bunu yalnızca A taşıyor. D'de kararlılık ve bitkinlik var ama zamana karşı yarış ya da son an kurtuluşu yok. Modellerin D seçimi, "yoğun çaba → yorgun ama zaferle biten" yüzeysel duygu yayı ile kendi başına başarma rolüne takılmaktan kaynaklanıyor; etiket sağlam.

**Senin kararın:** ☐ Etiket doğru ☐ Etiket tartışmalı ☐ Etiket yanlış ☐ Emin değilim · Daha iyi/eşdeğer şık: ____ · Not: ____

---

