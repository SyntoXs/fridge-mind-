# FridgeMind 2.0 — Akıllı mutfak asistanı

Buzdolabı fotoğrafından malzemeleri tanıyan, envanteri tutan, eldeki malzemelere göre tarif öneren ve tüketim/israf analizi yapan bir Python uygulaması. Arayüz Streamlit ile yazılmıştır.

| Modül | Sorumlu | Belge |
|---|---|---|
| Görüntü tanıma (`fridgemind/image_recognition.py`) | 1. kişi | `README_CV.md` |
| Envanter ve veritabanı (`fridgemind/inventory.py`) | 2. kişi | `README_ENVANTER.md` |
| Tarif motoru (`fridgemind/recipe_engine.py`) | 3. kişi | `RECIPE_ENGINE.md` |
| Arayüz ve analiz (`app.py`, `fridgemind/analytics.py`) | 4. kişi | `docs/rapor_notlari.md` |
| Pişirme geçmişi, tercihler ve filtreler (`fridgemind/history.py`, `fridgemind/preferences.py`) | 3. kişi (4. kişiden devraldı) | Bu README, `docs/rapor_notlari.md` §69 |

`history.py` ve `preferences.py`'yi 4. kişi yazdı; Aralık 2026'dan itibaren bakımı ve geliştirilmesi 3. kişide (tarif süzme, ölçekleme ve pişirme tarif motorunun devamı olduğu için). Ekranlar (pişirme penceresi, Pişirdiklerim, Profilim, tarif filtreleri) `app.py`'de, 4. kişide kalır ve bu modüllerin fonksiyonlarını çağırır. Fonksiyon adları ve parametreleri değişecekse önce 4. kişiye haber verilir.

## Görünüm

Tema `.streamlit/config.toml` dosyasında: krem zemin, kiremit turuncusu vurgu ("Sıcak mutfak"); açık ve koyu mod birlikte tanımlı (sağ üstteki ⋮ menüsü → Settings). Logo `assets/` klasöründe. Yazı tipleri (başlıklarda Fraunces, metinde DM Sans; SIL Open Font License, lisans metinleri `static/fonts/`) projenin içinde olduğu için internet gerekmez; `[server] enableStaticServing = true` bu dosyaları sunar. Sağ üstteki geliştirici düğmeleri (Deploy) gizlidir (`[client] toolbarMode = "viewer"`). Tema değişince uygulama yeniden başlatılmalıdır.

## Profilim sayfası (tercihler)

Sol menüdeki **Profilim** sayfası tek kullanıcılık yerel uygulamanın profilidir; giriş ya da şifre yoktur, veriler yalnız bu bilgisayarda kalır.

**Her açılış:** dil seçildikten sonra "Profilini oluştur" ekranı gelir: ad, diyet ve sık alerjiler (süt ürünleri, gluten, yumurta, balık; tek dokunuşla) girilir ("Şimdilik atla" ile geçilebilir). Ad veritabanına yazılmaz, yalnız o oturumda kullanılır; diyet ve alerjiler kaydedilir ve bir sonraki açılışta ekranda hazır gelir. Kişi sayısı her yemekte değişebileceği için bu ekranda sorulmaz. Hepsi sonra Profilim sayfasından değiştirilir; başka alerjiler de orada eklenir.

- **Profil kartı:** ad (en fazla 30 karakter) ve baş harfinden avatar; kullanıcı sol menüde adıyla karşılanır. Ad yalnız oturumda tutulur.
- **Mutfak karnem:** pişirilen tarif sayısı, en çok pişirilen tarif, favori tarif sayısı ve son 30 günde israf edilen ürün sayısı; var olan geçmişten hesaplanır.

Aynı sayfanın **Tercihler** bölümünde tarif önerilerinin nasıl süzüleceği ayarlanır:

- **Diyet:** Hepsi, Vejetaryen (et ve balık yok), Pesketaryen (et yok), Vegan (hiçbir hayvansal ürün yok: süt, yumurta, peynir, bal vb.).
- **Kişi sayısı:** 1–12.
- **Alerjiler:** alerjen içeren tarifler önerilerde **her zaman** gizlenir.
- **Sevmediğim malzemeler:** bu malzemeleri içeren tarifler gizlenir. Tarif önerileri sayfasındaki "Sevmediklerimi de göster" kutusuyla yeniden gösterilebilir; bu kutu alerji filtresini etkilemez.

Tarif önerileri sayfasının üstünde kaç tarifin gizlendiği yazar. Malzeme adı Türkçe, İngilizce veya Almanca yazılabilir ("yumurta", "egg", "Ei"); büyük-küçük harf Türkçeye uygun karşılaştırılır ("IRMIK" = "ırmık") ve eşleşme kelime bazındadır ("tavuk göğsü" tavuk sayılır, "domates" et sayılmaz).

Tercihler veritabanındaki `user_preferences` ve `preference_ingredients` tablolarında saklanır; uygulama kapatılıp açıldığında yerinde durur. Mevcut bir veritabanı, uygulama açılırken (`init_db`) bu tabloları kendiliğinden alır; eski veri değişmez. Kod: `fridgemind/preferences.py`, testler: `tests/test_preferences.py`.

## Market fişi okuma

Fotoğraf sayfasında **Buzdolabı fotoğrafı** ve **Market fişi** olmak üzere iki sekme var; Market fişi sekmesinde market fişinin fotoğrafı yüklenebilir. Sekme değiştirince yüklenen dosya ve okunan sonuç kaybolmaz. **Fişi oku** butonu fişteki gıda ürünlerini okur ve fotoğraf onay formuna koyar; birim ve miktar fişten önceden doldurulur (örn. `DOMATES KG / 1,234 KG x 24,90` → domates 1,234 kg, `YUMURTA 10LU` → 10 adet, `2 x KASAR PEYNIR 200 G` → 400 g). Envantere yalnız kullanıcının onayladıkları eklenir; aynı fiş ikinci kez kaydedilmez.

- Okuma bilgisayarda yapılır (EasyOCR, Türkçe ve İngilizce); internet yalnız ilk kullanımda okuma modellerini indirmek için gerekir (~100 MB, `~/.EasyOCR/model`). Sunumdan önce bir kez fiş okutulması önerilir.
- Fotoğrafın eğimi okumadan önce otomatik düzeltilir. Toplam, KDV, ödeme ve poşet satırları atlanır; gıda dışı ürünler ve tanınmayan kısaltmalar "Tanınmayan satırlar" listesinde gösterilir.
- Sınırlar: OCR bazen bir rakamı ya da harfi yanlış okur; miktarı okunamayan satırda miktar boş gelir ve kullanıcı girer. Fişlerdeki kısaltmalar ve marka adları her zaman tanınmaz.
- `easyocr`, `opencv-python-headless` paketini ister; 1. kişinin `ultralytics`'i ise `opencv-python` kullanır. İkisi de aynı `cv2` modülünü kurduğu için `requirements.txt`'te aynı sürümde (5.0.0.93) sabitlendi.
- Kod: `fridgemind/receipt_reader.py`, testler: `tests/test_receipt_reader.py`.

## "Bunu pişirdim", favoriler ve Pişirdiklerim sayfası

Tarif önerilerindeki her kartta **Bunu pişirdim** ve **☆ Favorilere ekle** butonları var.

- **Bunu pişirdim** bir onay penceresi açar: kişi sayısı seçilir ve her malzeme için gereken, envanterde olan ve düşülecek miktar gösterilir; yetersizler kırmızıdır. **Onayla** malzemeleri envanterden düşer; yetersiz malzeme varsa **Eksiklere rağmen pişirdim** yalnız eldeki kadarını düşer. Pişirmeden sonra aynı oturumda **Geri al** ile envanter eski hâline döner.
- **Pişirdiklerim** sayfasında iki sekme var: **Favoriler** (pişir, favoriden çıkar) ve **Geçmiş** (tarih, tarif, kişi sayısı; son 7 gün / 30 gün / tümü; her satırda "Tekrar pişir").
- **Analiz** sayfasında "En çok pişirilen 5 tarif" ve "Haftalık pişirme sayısı" grafikleri var; kayıt yoksa "Henüz pişirme kaydı yok" yazar.

Kurallar (`fridgemind/history.py`):

- **Tarif kimliği:** tarif motorundaki tekil tamsayı `id` alanı kullanılır; veritabanında `recipe_id` olarak metin hâlinde saklanır (örn. `"25"`).
- **Miktarlar:** her tarifte 2 kişilik `servings` ve birimli `quantities` alanı var (`data/recipes.json`, örn. `"egg": {"amount": 2, "unit": "piece"}`). Seçilen kişi sayısına göre Tercihler'deki `scale_servings` ile orantılı ölçeklenir. Miktarlar ev mutfağı için yaklaşık değerlerdir; ekmekte `piece` bir dilimdir.
- **Hangi stok kullanılır:** yalnız süresi geçmemiş ve miktarı 0'dan büyük satırlar; önce son kullanma tarihi en yakın olan. Birimler yalnız aynı ailede çevrilir (g ↔ kg, ml ↔ l); farklı birimdeki stok (örn. tarif adet domates istiyor, envanterde kg var) "envanterde yok" sayılır.
- **Sıfıra inen ürün:** envanterin kuralına uyar: satır silinmez, miktarı 0'da tutulur ve listede görünmez. Envanter her ürün için miktar tuttuğu için ayrıca "var/yok" işaretlemesi gerekmez.
- **Ya hepsi ya hiçbiri:** düşme işlemi tek transaction'dır; yetersiz malzeme varsa (ve "eksiklere rağmen" seçilmediyse) `InsufficientIngredientsError` fırlatılır, envanter hiç değişmez.
- **Geri alma:** düşülen miktarlar `cooking_history_items` tablosunda tutulur; geri alınca envantere eklenir (satır silinmişse aynı ad, birim ve tarihle yeniden açılır), tüketim olayları ve geçmiş kaydı silinir.
- Her düşüş, Analiz sayfasındaki tüketim özetinde görünsün diye bir "tüketim" olayı olarak da kaydedilir.

Veriler `cooking_history`, `cooking_history_items` ve `favorites` tablolarında saklanır; uygulama kapatılıp açıldığında durur. Testler: `tests/test_history.py`.

## Sunum demosu

Örnek verili bir demo için (proje klasöründe, sanal ortam etkinken):

```bash
python scripts/demo.py            # demo verisini sıfırdan kurar ve uygulamayı açar
python scripts/demo.py --keep     # önceki demo verisini korur
python scripts/demo.py --port 8502
```

Demo verisi `data/demo.db` dosyasındadır (Git'e eklenmez); gerçek veritabanına (`data/fridgemind.db`) dokunulmaz. İçinde 16 ürün (yakında dolacak ve tarihi geçmiş ürünler dahil), son beş haftaya yayılmış tüketim ve israf olayları, 8 pişirme ve 3 favori tarif vardır; tarihler demo hangi gün açılırsa o güne göre hesaplanır. Demo açıkken sol menüde "Demo verisi" rozeti görünür. Fotoğraf ve fiş için örnek dosyalar `demo/` klasöründedir (`buzdolabi_ornek.jpg`, `ornek_fis.png`). Normal uygulamaya dönmek için `python -m streamlit run app.py`. Kod: `fridgemind/demo_data.py`, `scripts/demo.py`; testler: `tests/test_demo_data.py`.

## Çevrimiçi demo (Hugging Face Spaces) — kullanılmıyor

> **Not (9 Aralık 2026):** Hoca kalıcı link istemedi; Space kurulmadı ve kurulmayacak. Uygulama hocaya yerelde, yukarıdaki demoyla gösterilir (`python scripts/demo.py`). Aşağıdaki dosyalar ileride gerekirse diye depoda duruyor.

Uygulama, indirme gerektirmeden tarayıcıdan açılabilsin diye Hugging Face Spaces'te (ücretsiz, Docker) yayımlanabilir. Depo ~500 MB'dir (eğitim verisi ve eğitim çıktıları); Space'e yalnız uygulamanın çalışması için gerekenler gider (~6 MB): kod, tarifler, model ağırlığı, tema dosyaları ve örnek fotoğraflar. Gerçek veritabanı, veri setleri ve testler gitmez.

- **Link:** yok (Space kurulmadı; yukarıdaki nota bakın).
- **Veri:** Space her açılışta örnek verili demo veritabanıyla başlar (`deploy/huggingface/start.sh`); yapılan değişiklikler yeniden başlayınca silinir.
- **Örnek dosyalar:** `demo/buzdolabi_ornek.jpg` ve `demo/ornek_fis.png`, Space'in Files sekmesinden indirilip Fotoğraf sayfasına yüklenebilir.
- **Bekleme:** Space bir süre kullanılmazsa uyur; ilk açılış ve ilk tespit bir-iki dakika sürebilir.

Space dosyaları `deploy/huggingface/` klasöründe: `Dockerfile` (Python 3.13, PyTorch'un CPU sürümü, fiş okuma modelleri görüntü kurulurken indirilir), `start.sh`, Linux için `requirements.txt` ve Space açıklaması (`README.md`).

Yayımlama ya da güncelleme (Hugging Face hesabı ve yazma yetkili bir erişim anahtarı gerekir):

```bash
python scripts/build_space.py                      # build/hf_space/ klasörünü hazırlar (Git'e eklenmez)
python -m pip install huggingface_hub              # yalnız bir kez; projenin paketlerinden biri değil
hf auth login                                      # erişim anahtarı: huggingface.co/settings/tokens (Write)
hf repos create <kullanıcı>/fridgemind --type space --space-sdk docker --exist-ok   # yalnız ilk sefer
hf upload <kullanıcı>/fridgemind build/hf_space . --repo-type space
```

Yükleme bitince Space görüntüyü kendisi kurar (ilk kurulum ~10 dakika). Kod değiştiğinde son iki komut (paket hazırlama ve `hf upload`) yeniden çalıştırılır. Paket, yerelde Space'teki gibi `sh start.sh` ile denendi: fotoğraf tespiti, fiş okuma ve bütün sayfalar çalışıyor.

## Kurulum

Gereken: Python 3 (proje Python 3.12 ve 3.13 ile, Windows'ta 3.14 ile test edildi) ve Git. Komutlar proje kök klasöründe (`app.py` dosyasının olduğu yerde) çalıştırılır.

Paketler, projeye özel bir **sanal ortama (virtual environment)** kurulur. Sanal ortamın klasör adı `.venv`'dir ve Git'e eklenmez (`.gitignore`).

### macOS

```bash
# 1. Sanal ortamı oluştur (yalnız ilk seferde)
python3 -m venv .venv

# 2. Sanal ortamı etkinleştir (her yeni terminalde)
source .venv/bin/activate

# 3. Paketleri kur (yalnız ilk seferde veya requirements.txt değişince)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# 4. Uygulamayı çalıştır
python -m streamlit run app.py
```

### Windows

PowerShell:

```powershell
# 1. Sanal ortamı oluştur (yalnız ilk seferde)
py -m venv .venv

# 2. Sanal ortamı etkinleştir (her yeni terminalde)
.venv\Scripts\Activate.ps1

# 3. Paketleri kur (yalnız ilk seferde veya requirements.txt değişince)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# 4. Uygulamayı çalıştır
python -m streamlit run app.py
```

**Depoyu Windows'ta ilk kez indirirken:** `datasets/` klasöründe 200 karakterden uzun dosya yolları var; Windows'un 260 karakterlik yol sınırı yüzünden `git clone` "Filename too long" hatası verebilir. Uzun yol desteğiyle indirin:

```powershell
git clone -c core.longpaths=true <depo adresi>
```

Depo zaten indirilmiş ve hata verdiyse, proje klasöründe:

```powershell
git config --local core.longpaths true
git restore --source=HEAD --staged --worktree -- :/
```

Komut İstemi (cmd) kullanılıyorsa 2. adım `.venv\Scripts\activate.bat` olur.

PowerShell betik çalıştırmayı engellerse ("running scripts is disabled on this system") bir kez şu komut çalıştırılır, sonra 2. adım tekrarlanır:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

### Notlar

- Etkinleştirme başarılıysa terminal satırının başında `(.venv)` görünür.
- Uygulama tarayıcıda `http://localhost:8501` adresinde açılır. Durdurmak için terminalde `Ctrl+C`.
- Testleri çalıştırmak için: `python -m pytest`
- Sanal ortamdan çıkmak için: `deactivate`
- İlk kurulum, `torch` paketi büyük olduğu için birkaç dakika sürebilir ve birkaç GB disk alanı gerektirebilir.
- Görüntü tanıma modeli (`fridgemind/weights/fridgemind_best.pt`) repoda bulunur; ayrıca indirilmesi gerekmez.
- Fiş okuma testlerinde 6 uyarı (PyTorch/EasyOCR quantization ve `pin_memory` uyarıları) görünür; testleri etkilemez.

Sanal ortam ve bağımlılık yönetiminin ayrıntıları: `docs/rapor_virtual_environment.md`.

Yapay zekâ kullanım beyanı (4. kişi; diğer üyelerin bölümü de orada): `docs/yapay_zeka_kullanimi.md`.
