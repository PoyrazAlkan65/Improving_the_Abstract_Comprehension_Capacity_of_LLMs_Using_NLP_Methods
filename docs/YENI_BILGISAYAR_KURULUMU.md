# Yeni bilgisayara geçiş

Hazırlandı: 2026-12-29. Bu dosya, projeyi yeni bir bilgisayarda açan Claude Code ve kullanıcı içindir.
Repo **herkese açıktır**: şifre, API anahtarı, SSH anahtarı ve sunucu adresi bu dosyaya veya repoya yazılmaz.

## Claude için: ilk açılışta yapılacaklar
1. Aşağıdaki "Klonla gelmeyenler" listesini denetle. Yalnızca dosyaların var olup olmadığına bak, içeriklerini ekrana yazdırma.
2. Eksikleri kullanıcıya söyle. Gizli değerleri sohbete yazmasını isteme; dosyayı kendisinin kopyalamasını iste.
3. Kurulum adımlarını uygula, ardından denetim adımlarını çalıştır.
4. Çalışmaya devam etmeden önce `CLAUDE.md`, `docs/CURRENT_STATE.md` ve `docs/DEVELOPMENT_PLAN.md` dosyalarını oku.

Ücretli API çağrısı kuralı burada da geçerlidir: kullanıcı açıkça onaylamadan yapılmaz.

## Klonla gelmeyenler
Eski bilgisayardan USB veya başka güvenli bir yolla taşınır. Hiçbiri commit edilmez.

| Ne | Eski bilgisayardaki yer | Yeni bilgisayardaki yer | Gerekli mi? |
|---|---|---|---|
| API anahtarı ve veritabanı şifresi | `2026_Tez\.env` | Aynı yer (şablon: `2026_Tez/.env.example`) | Yerelde veritabanına veya API'ye bağlanmak için |
| SSH anahtarı | `C:\Users\p\.ssh\id_ed25519` | `~/.ssh/id_ed25519` | `ssh tez` için; yerine yeni anahtar üretilip sunucuya eklenebilir |
| SSH ayarı | `C:\Users\p\.ssh\config` içindeki `Host tez` bölümü | `~/.ssh/config` | `ssh tez` için; `IdentityFile` yolu yeni kullanıcı adına göre düzeltilir |
| Claude'un tez notları | `C:\Users\p\.claude\projects\C--Users-p\memory\` | `~/.claude/projects/<proje>/memory/` | Önerilir; `<proje>` adı Claude'un açıldığı klasörün yolundan türer |
| Veritabanı yedeği | `C:\Users\p\backups\tez\` | İsteğe bağlı | Hayır, sunucuda da var: `~/backups/tez/` |

Panel yerelde çalıştırılacaksa `2026_tez_fe/.env.example` dosyası `2026_tez_fe/.env` olarak kopyalanıp doldurulur (eski bilgisayarda bu dosya yoktu).

## Kurulum
```
git clone https://github.com/PoyrazAlkan65/Improving_the_Abstract_Comprehension_Capacity_of_LLMs_Using_NLP_Methods.git
cd Improving_the_Abstract_Comprehension_Capacity_of_LLMs_Using_NLP_Methods
cd 2026_tez_fe && npm ci        # yalnızca panel yerelde çalışacaksa
```
- Commit ve push için `git config user.name`, `git config user.email` ve GitHub oturumu (`gh auth login`) gerekir.
- Veritabanı sunucudadır. Yerelden erişmek için önce tünel açılır: `ssh -L 5432:127.0.0.1:5432 tez`
- Python testleri sunucudaki `lab` konteynerinde çalıştırılır; komutlar `CLAUDE.md` içindedir.

## Denetim
```
git status -sb          # main...origin/main, değişiklik yok
git log --oneline -1
ssh tez 'docker ps --format "{{.Names}} {{.Status}}"'   # tez_postgres ve tez_panel görünmeli
```

## Önemli dosyalar
- Tezin esas belgesi: `docs/tez/akademik/Tez_Akademik.docx` (`docs/tez/` altındaki `Tez_Taslak*` dosyaları eskidir)
- Savunma sunumu: `docs/tez/savunma/Tez_Savunmasi.pptx`
- Yazım kuralları ve YYÜ şablonu: `docs/tez/kurallar/`
- Panel ekran görüntüleri: `docs/tez/panel_goruntuleri/` · Excel dökümleri: `docs/tez/veri_dokumleri/`

## Repo dışında kalanlar
- Makale Google Drive'dadır: `makale-BuyukDilModelleri`.
- `tez-akademik-dil` dalında `main`'e alınmamış bir commit var (`109b99e`, 15 bölümde dil düzenlemesi). Birleştirme kararı kullanıcınındır; kendiliğinden birleştirme.
