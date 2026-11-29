# FridgeMind — Kişi 4 (UI ve Analitik) Değişiklik Notları

**Tarih:** 29 Kasım 2026
**Branch:** `feature/ui-analytics`
**Kaynak:** `docs/FridgeMind_Final_Entegrasyon_El_Kitabi_V3.pdf`, bölüm 14–20 (maddeler 4.1–4.18)
**Durum:** Kod tamamlandı ve `f0010881` commit'iyle GitHub'a gönderildi. Testler Streamlit 1.66 ile geçiyor (44/44). Dört branch'in yerel deneme birleştirmesi yapıldı; birleşmiş kodda 162/162 test geçti (bkz. §7). `main`'e gerçek birleştirme henüz yapılmadı.

---

## 1. Özet

V3 el kitabındaki 4. kişi görevlerinin hepsi sırayla uygulandı. Temel amaçlar:

- Arayüzün yalnız ortak API'yi çağırması; SQL çalıştırmaması ve diğer modüllerin iç mantığını kopyalamaması.
- Fotoğraftan gelen tespitlerin kullanıcı onayı olmadan stoğa yazılmaması.
- Farklı ölçü birimlerinin (ör. l ve ml) analizlerde asla toplanmaması.
- Hataların (veritabanı, model, tarif dosyası) boş veri gibi gizlenmemesi.
- Merge sırasında 2. ve 3. kişinin gerçek dosyalarıyla çakışma çıkmaması.

---

## 2. Değiştirilen, taşınan ve eklenen dosyalar

| Dosya | İşlem | İlgili madde |
|---|---|---|
| `app.py` | Baştan yeniden yazıldı | 4.2–4.8, 4.10, 4.13–4.16 |
| `fridgemind/analytics.py` | Baştan yeniden yazıldı | 4.9, 4.11–4.13, 4.16 |
| `fridgemind/translations.py` | Yeni anahtarlar, temizlik | 4.17 |
| `fridgemind/__init__.py` | Sadeleştirildi (ortak dosya) | V3 §02 |
| `fridgemind/inventory.py` → `tests/fakes/inventory.py` | Taşındı, sözleşmeye göre yeniden yazıldı | 4.1 |
| `fridgemind/models.py` → `tests/fakes/models.py` | Taşındı, yeniden yazıldı | 4.1 |
| `fridgemind/recipe_engine.py` → `tests/fakes/recipe_engine.py` | Taşındı, yeniden yazıldı | 4.1 |
| `data/recipes.json` → `tests/fakes/recipes.json` | Taşındı | 4.1 |
| `fridgemind/database.py` | Silindi | 4.1 |
| `tests/fakes/__init__.py` | Yeni | 4.1, 4.18 |
| `tests/fakes/image_recognition.py` | Yeni | 4.3, 4.18 |
| `tests/fakes/dev_app.py` | Yeni | Geliştirme kolaylığı |
| `tests/test_analytics.py` | Güncellendi ve genişletildi | 4.18 |
| `tests/test_app.py` | Yeni | 4.18 |

Dokunulmayan ortak dosyalar: `requirements.txt`, `.gitignore`, `README.md`.

---

## 3. Maddelere göre yapılanlar ve gerekçeleri

### 4.1 — Geçici dosyalar
- **Ne yapıldı:** 2. ve 3. kişinin modüllerinin geçici kopyaları `fridgemind/` dışına, `tests/fakes/` klasörüne taşındı. `database.py` silindi.
- **Neden:** `main` dalında `fridgemind/` klasörü yok. Bu dosyalar `fridgemind/` altında kalsaydı, 2. ve 3. kişinin branch'leri merge edilirken aynı dosya iki tarafta eklenmiş olacağı için çakışma çıkardı. Taşıma sonrasında merge'de gerçek dosyalar korunur.

### 4.2 — Import sözleşmesi
- **Ne yapıldı:** `app.py` V3 ortak API'sini doğrudan import ediyor: `init_db`, `add_ingredient`, `get_ingredients`, `update_ingredient`, `delete_ingredient`, `use_ingredient`, `record_waste`, `get_events`, `add_confirmed_ingredients`, `load_recipes`, `recommend_recipes`. Eski `get_db_connection` ve doğrudan SQL kaldırıldı.
- **Neden:** UI'ın SQL çalıştırmaması ve tek veri kaynağının 2. kişinin API'si olması V3 kararıdır.
- **Not:** `ValidationError` `fridgemind.models` içinden import ediliyor; bulunamazsa `ValueError` kullanılıyor.

### 4.3 — Gerçek CV ve fallback
- **Ne yapıldı:**
  - `st.set_page_config` dosyadaki ilk Streamlit çağrısı oldu.
  - `detect_ingredients` gerçek modülden import ediliyor. Import başarısız olursa (eksik `ultralytics`/`torch` vb.) yalnız fotoğraf sekmesinde hatanın türü ve mesajı gösteriliyor.
  - Manuel ekleme, envanter ve tarif sekmeleri her durumda çalışıyor.
- **Neden:** Model dosyası veya bağımlılık eksik olduğunda uygulamanın tamamen çökmemesi gerekiyor. Mock tespit yalnız test fixture'ı olarak kaldı ve gerçek tespit gibi sunulmuyor.

### 4.4 — Fotoğraf onay formu
- **Ne yapıldı:** `render_confirmation()` fonksiyonu eklendi. Her tespit için şunlar gösteriliyor:
  - onay kutusu,
  - düzenlenebilir isim,
  - birim seçimi,
  - miktar,
  - opsiyonel son kullanma tarihi,
  - güven değeri ve fotoğraftaki adet.
- **Kurallar:**
  - `detected_count` yalnız "piece" biriminde öneri olarak miktara yazılıyor. Diğer birimlerde öneri 0 oluyor ve kullanıcı miktarı kendisi giriyor.
  - Kaydetmeden önce boş isim ve 0 miktar kontrol ediliyor; hatalı satır varsa kaydet düğmesi kapalı.
  - Kayıt tek seferde `add_confirmed_ingredients()` ile yapılıyor.
- **Neden:** Eski kod her tespiti otomatik "1 adet, tarihsiz" olarak kaydediyordu. Bu yüzden 3 süt kutusu "3 adet" olabiliyordu; asıl risk otomatik "3 litre" gibi yanlış stoktu.

### 4.5 — Rerun ve geçici dosya
- **Ne yapıldı:** `render_photo_section()` fonksiyonu eklendi.
  - Fotoğraf içeriğinden SHA256 ile `photo_id` üretiliyor. Yeni fotoğraf gelince önceki tespitler ve hata temizleniyor.
  - Model yalnız "Tespit et" düğmesine basılınca çalışıyor; sonuç `session_state` içinde saklanıyor.
  - Geçici dosya orijinal uzantısıyla oluşturuluyor ve `finally` bloğunda siliniyor.
  - Yüklenebilir türlere WEBP eklendi.
  - Kaydedilen fotoğraflar `saved_photo_ids` kümesinde tutuluyor; aynı fotoğraf aynı oturumda tekrar kaydedilemiyor.
  - Kayıt başarısız olursa fotoğraf "kaydedildi" olarak işaretlenmiyor.
- **Neden:** Eski kod her widget değişiminde modeli yeniden çalıştırıyordu ve uzantıyı sabit `.jpg` yazıyordu. Ayrıca `det_i` anahtarları yüzünden eski fotoğrafın seçimleri yeni fotoğrafa taşınıyordu.

### 4.6 — Manuel CRUD
- **Ne yapıldı:**
  - Boş isim artık sessizce yok sayılmıyor, hata gösteriliyor.
  - Adaptör çağrıları `try/except` ile sarıldı.
  - `update_ingredient` ve `delete_ingredient` için `False` dönüşü "Malzeme bulunamadı" hatası olarak gösteriliyor.
  - Başarılı işlemden sonra mesaj `session_state["flash"]` içine yazılıyor ve sayfa `st.rerun()` ile yenileniyor.
  - Düzenleme formunun ve widget'larının anahtarı seçili malzeme ID'sine bağlandı. Formda isim alanı da düzenlenebiliyor.
- **Neden:** Güncellemeden sonra tablo eski kalabiliyordu ve hatalar kullanıcıya görünmüyordu.

### 4.7 — Tüketim ekranı
- **Ne yapıldı:** Seçili malzemenin mevcut stoğu ve birimi gösteriliyor. Tüketim miktarı 0'dan büyük ve stoktan az ya da eşit olmalı. `use_ingredient()` çağrılıyor ve bool sonucu kontrol ediliyor.
- **Neden:** Tüketim arayüzü yoktu; analitik ekranındaki "used" olayları ancak bu ekranla oluşabilir.

### 4.8 — İsraf ekranı
- **Ne yapıldı:** Miktar alanı ve neden seçimi eklendi. Neden kodları 2. kişininkiyle aynı: `expired`, `spoiled`, `over_purchase`, `leftover`, `other`. Ekranda çevrilmiş metin gösteriliyor, veritabanına kod yazılıyor. `record_waste()` başarıda `None` döndürdüğü için bool kontrolü yapılmıyor; hata istisna olarak yakalanıyor.
- **Neden:** İsraf arayüzü yoktu; V3 sözleşmesi `record_waste` için "başarısızsa istisna, başarılıysa None" diyor.

### 4.9 — Yaklaşan ve geçmiş ayrımı
- **Ne yapıldı:**
  - `get_expiring_soon()` artık yalnız `bugün <= SKT <= bugün + 3` aralığını döndürüyor ve stoğu 0 olan ürünleri dışarıda bırakıyor.
  - Yeni `get_expired()` fonksiyonu tarihi geçmiş ve stokta olan ürünleri `days_expired` alanıyla döndürüyor.
- **Neden:** Eski koşul (`SKT <= cutoff`) geçmiş ürünleri de "yaklaşan" listesine koyuyordu.

### 4.10 — Olay yokken uyarı
- **Ne yapıldı:** Tarih uyarıları `render_date_warnings()` fonksiyonuna taşındı ve tüketim/israf olaylarından bağımsız olarak envanterden hesaplanıyor.
- **Neden:** Eski kodda uyarılar `if not events / else` bloğunun içindeydi; hiç olay yokken yaklaşan süt gösterilmiyordu.

### 4.11 — Birim toplamları
- **Ne yapıldı:** `summarize_consumption()` ve `summarize_waste()` içindeki `total_by_ingredient` anahtarı `(isim, birim)` tuple'ı oldu. Yeni `summary_rows()` fonksiyonu bu sözlüğü tablo satırlarına çeviriyor. Arayüzde `st.json` yerine `st.dataframe` kullanılıyor.
- **Neden:** Eski kod 1 l ve 500 ml'yi toplayıp anlamsız "501" değeri üretiyordu. Tuple anahtarlı sözlük JSON'a doğrudan verilemediği için satır listesine çevrildi.

### 4.12 — Birim bazında top 5
- **Ne yapıldı:** `get_top_wasted_ingredients()` her birim için ayrı ayrı en fazla `limit` kadar malzeme seçiyor; dönüş tipi (`list[dict]`) korundu. Arayüz sonuçları birime göre başlıklar altında gösteriyor.
- **Neden:** 500 g ve 2 kg aynı sıralamada karşılaştırılıyordu.

### 4.13 — Dönemsel grafik
- **Ne yapıldı:** Yeni `summarize_by_period(events, period)` fonksiyonu olayları gün veya hafta, olay türü ve birim bazında miktar olarak topluyor. Haftalık modda hafta başı olarak pazartesi tarihi kullanılıyor. Yeni `plot_period()` fonksiyonu her birim için ayrı grafik çiziyor. Arayüzde Günlük/Haftalık seçimi ve her birim için tablo var.
- **Neden:** Zaman içinde tüketim/israf görünümü yoktu.

### 4.14 — Tarif ayrıntısı
- **Ne yapıldı:** Göreli `data/recipes.json` yolu kaldırıldı; 3. kişinin `load_recipes()` fonksiyonu çağrılıyor. `recipe_id` ile tarif bulunup hazırlama süresi ve numaralı adımlar gösteriliyor. Dosya/JSON hataları mesajla gösteriliyor. Eşleşme başlığındaki dil hilesi kaldırıldı ve `match` çeviri anahtarı eklendi.
- **Neden:** Göreli yol başka çalışma dizininden açılınca bozuluyordu; tarif talimatı ve süre gösterilmiyordu.

### 4.15 — SQL hatalarını gizlememe
- **Ne yapıldı:** Analiz sekmesi `get_events()` çağırıyor. Hata olursa `st.error` ile mesaj gösteriliyor ve `logger.exception` ile loglanıyor. Boş liste olursa `st.info` gösteriliyor. Envanter okuma hatası da artık boş envanter gibi görünmüyor (`inventory_failed()`).
- **Neden:** Eski `except Exception: events = []` bloğu veritabanı hatasını "henüz kayıt yok" gibi gösteriyordu.

### 4.16 — Grafik dosyaları
- **Ne yapıldı:** Grafik fonksiyonları dosya yazmıyor, `Figure` veya `None` döndürüyor. Arayüzdeki `show_figure()` yardımcısı grafiği `st.pyplot` ile gösteriyor ve `finally` içinde `plt.close` ile kapatıyor. Tüketim grafikleri birim bazında ayrıldı. Grafik başlıkları ve etiketleri arayüzden çevrilmiş olarak geliyor.
- **Neden:** Sabit `data/consumption_plot.png` yolu yüzünden iki kullanıcı oturumu birbirinin grafik dosyasının üzerine yazabiliyordu.

### 4.17 — Çoklu dil
- **Ne yapıldı:**
  - Tekrarlanan `import streamlit` satırı ve `app.py` içindeki tekrarlı import kaldırıldı.
  - Bozuk girintili sözlük blokları düzeltildi.
  - TR/EN/DE olarak yeni anahtarlar eklendi: fotoğraf onayı, tüketim, israf, neden, `detected_count`, geçmiş ürün, dönem, tarif ayrıntısı, hata ve başarı mesajları.
  - `REASON_VALUES`, `REASON_LABELS`, `translate_reason()` ve `translate_event_type()` eklendi.
  - Artık kullanılmayan dört eski anahtar silindi: `image_module_not_ready`, `recipe_module_not_ready`, `recipes_file_missing`, `inventory_module_missing`.
- **Neden:** Veri anahtarları İngilizce kalmalı ve yalnız ekranda çevrilmeli. Eksik çeviri çökme yaratmamalı; `t()` bulamadığı anahtarı aynen döndürüyor.

### 4.18 — Testler
Ayrıntısı 5. bölümde.

### Ek: `fridgemind/__init__.py`
- **Ne yapıldı:** Yalnız docstring bırakıldı.
- **Neden:** V3 §02 bu dosyanın "boş veya hafif" olmasını istiyor. Önceki hali `analytics` modülünü dolayısıyla matplotlib'i her `fridgemind` importunda yüklüyordu. Bu ortak bir dosya olduğu için değişiklik ekiple paylaşılmalı.

---

## 4. Eklenen ve değişen fonksiyonlar

### `fridgemind/analytics.py`
| Fonksiyon | Durum | Açıklama |
|---|---|---|
| `get_expiring_soon(ingredients, today, days=3)` | Değişti | Bugün..+days aralığı, stoğu 0 olanlar hariç |
| `get_expired(ingredients, today)` | Yeni | Tarihi geçmiş ve stokta olan ürünler, `days_expired` alanı |
| `summarize_consumption(events)` | Değişti | `(isim, birim)` anahtarlı toplamlar |
| `summarize_waste(events)` | Değişti | `(isim, birim)` anahtarı; nedeni olmayan kayıtlar `"unspecified"` |
| `summary_rows(summary)` | Yeni | Tuple anahtarlı özeti tablo satırlarına çevirir |
| `get_top_wasted_ingredients(events, limit=5)` | Değişti | Her birim için ayrı top N |
| `summarize_by_period(events, period="day")` | Yeni | Günlük/haftalık, tür ve birim bazında miktar |
| `plot_consumption_by_ingredient(summary, unit, ...)` | Değişti | Tek birim için grafik, `Figure` veya `None` döndürür |
| `plot_waste_by_reason(summary, ...)` | Değişti | `Figure` veya `None` döndürür, dosya yazmaz |
| `plot_period(rows, unit, ...)` | Yeni | Kronolojik used/wasted çubuk grafiği |
| `_parse_date`, `_quantity`, `_in_stock_with_expiry`, `_event_key`, `_summarize` | Yeni (iç) | Kesin tarih ayrıştırma; NaN/inf/metin miktarları 0 sayma; ortak özet mantığı |

### `fridgemind/translations.py`
| Fonksiyon / sabit | Durum | Açıklama |
|---|---|---|
| `REASON_VALUES` | Yeni | İsraf nedeni kodları (2. kişiyle aynı) |
| `REASON_LABELS` | Yeni | Neden kodlarının TR/EN/DE karşılıkları |
| `translate_reason(reason)` | Yeni | Neden kodunu ekrana çevirir; bilinmeyen kod aynen döner |
| `translate_event_type(event_type)` | Yeni | `used` / `wasted` kodlarını çevirir |

### `app.py`
| Fonksiyon | Açıklama |
|---|---|
| `flash_and_rerun(message)` | Başarı mesajını saklayıp sayfayı yeniler |
| `show_figure(fig)` | Grafiği gösterir ve her durumda kapatır |
| `fmt_qty`, `ingredient_label`, `safe_date`, `units_of` | Görüntüleme yardımcıları |
| `summary_table(summary)` | Özet satırlarını çevrilmiş tablo sütunlarına dönüştürür |
| `inventory_failed()` | Envanter okuma hatasını gösterir |
| `render_photo_section()` | Fotoğraf yükleme, hash, tespit ve geçici dosya akışı |
| `render_confirmation(detections, photo_id, already_saved)` | Onay formu ve toplu kayıt |
| `render_edit(selected)` | Düzenleme ve silme |
| `render_use_and_waste(selected)` | Tüketim ve israf ekranları |
| `render_date_warnings()` | Yaklaşan ve geçmiş ürün tabloları |
| `render_event_analytics(events)` | Özetler, top 5, grafikler ve dönemsel görünüm |

### `tests/fakes/` (yalnız test ve geliştirme için)
| Dosya | İçerik |
|---|---|
| `models.py` | `ValidationError` (`ValueError` alt sınıfı), `normalize_name`, `validate_quantity`, `validate_unit`, `validate_date` |
| `inventory.py` | V3 ortak API'sinin bellek içi taklidi; atomik `add_confirmed_ingredients`; `FAIL_GET_EVENTS` ile veritabanı hatası simülasyonu; `reset()` |
| `recipe_engine.py` | `load_recipes()` ve `recommend_recipes()`; geçmiş stok filtresi ve V3 sıralaması |
| `image_recognition.py` | Sabit örnek tespitler; `RAISE` ile hata simülasyonu; `CALLS` ile çağrı sayımı |
| `__init__.py` | `install()` / `uninstall()` / `reset()`: sahte modülleri `fridgemind.*` adlarıyla `sys.modules`'e kaydeder |
| `dev_app.py` | `python -m streamlit run tests/fakes/dev_app.py` ile arayüzü sahte modüllerle açar |

---

## 5. Testler

Sonuç: **44 test geçti** (`python -m pytest -q`). `python -m compileall -q fridgemind app.py tests` hatasız. `dev_app.py` ile Streamlit sunucusu açıldı ve sağlık kontrolü yanıt verdi; sayfa tarayıcıda açılıp kontrol edilmedi.

### `tests/test_analytics.py` — 25 test
- **Yaklaşan/geçmiş (9):** boş liste; `None` tarih; yakın ve uzak tarih; bugün ve +3 dahil, +4 ve geçmiş hariç; stoğu 0 olanlar hariç; geçersiz tarih biçimleri; yalnız geçmiş ürünler; geçmiş listede stoğu 0 olanlar hariç.
- **Özetler (7):** boş veri; yalnız `used` sayımı; 1 l + 500 ml ayrı tutulur (501 oluşmaz); `summary_rows` düzleştirmesi; boş israf; neden gruplama (`unspecified` dahil); geçersiz miktarların yok sayılması.
- **Top 5 (4):** boş veri; birim bazında sıralama; g ve kg ayrı; her birimde en fazla 5.
- **Dönemsel (3):** günlük kronolojik ve türe göre; haftalık gruplamada pazartesi; geçersiz dönem `ValueError`.
- **Grafikler (2):** boş veride `None`; dolu veride `Figure` dönüyor ve diske dosya yazılmıyor.
- **Eski testlerdeki değişiklik:** iki eski test yeni sözleşmeye göre güncellendi. Biri artık `("egg", "piece")` anahtarını bekliyor; top 5 testi birim bazında sıralamaya göre düzenlendi.

### `tests/test_app.py` — 19 test (Streamlit AppTest)
- Boş veritabanında dört sekme açılır ve uygun bilgi mesajlarını gösterir.
- TR/EN/DE dil değişimi stoktaki isimleri değiştirmez (3 parametreli test).
- CV modülü yokken hata gösterilir ve manuel ekleme çalışır.
- Boş isim hata verir.
- Güncelleme ve silmeden sonra tablo yenilenir.
- 10 yumurta → 3 tüketim → stok 7; `used` olayı oluşur.
- 0 miktarlı tüketim reddedilir.
- 2 l süt → 0.5 l `expired` israf → stok 1.5.
- Hiç olay yokken yaklaşan ve geçmiş ürün uyarıları görünür.
- Veritabanı hatası "kayıt yok" gibi gösterilmez.
- Analizde l ve ml ayrı satırlarda kalır.
- Tarif ayrıntısında hazırlama süresi ve adımlar görünür.
- **Fotoğraf:**
  - Yalnız onaylanan satırlar kaydedilir; domates 2 adet, süt 1.5 l.
  - Widget değişimi modeli tekrar çalıştırmaz.
  - Geçici dosya `.webp` uzantısıyla oluşturulup silinir.
  - Aynı fotoğraf tekrar kaydedilemez.
  - İşareti kaldırılan satır kaydedilmez.
  - Yeni fotoğraf önceki tespitleri temizler.
  - Model dosyası yokken hata gösterilir ve manuel ekleme çalışır.
  - Toplu kayıt başarısız olursa fotoğraf "kaydedildi" işaretlenmez.

### AppTest için test tarafı uyum
Testler Streamlit **1.66** sürümüne göre düzenlendi. Uyum yalnız `tests/test_app.py` içindedir; uygulama kodu bu nedenle değiştirilmedi. Ayrıntılar ve 1.32'den geçiş §7.2'de.

---

## 6. Açık kalanlar ve riskler

- Bu branch'te gerçek `fridgemind/inventory.py`, `recipe_engine.py`, `models.py` ve `image_recognition.py` yok. Bu yüzden `streamlit run app.py` merge öncesinde import hatası verir. Geliştirme için `tests/fakes/dev_app.py` kullanılmalı.
- UI testleri bu branch'te sahte modüllerle çalışıyor. Deneme birleştirmesinde gerçek modüllerle de geçtiler (§7.3). Elle yapılacak uçtan uca doğrulama (T01–T16) gerçek merge sonrasına kaldı.
- ~~Gerçek `ValidationError`'ın `fridgemind.models` içinde olduğu varsayıldı.~~ Deneme birleştirmesinde doğrulandı: `ValidationError` 2. kişinin `fridgemind/models.py` dosyasında.
- `tests/fakes/recipes.json` 5 tarif içeriyor. Gerçek 28 tarifin 3. kişinin `data/recipes.json` dosyasından yüklendiği deneme birleştirmesinde doğrulandı.
- Görüntü tanıma (`ultralytics`/`torch`) gerçek modülle henüz test edilmedi; geliştirme ortamında bu paketler kurulu değil (§7.4).
- Aynı fotoğrafın tekrar kaydedilmesi yalnız aynı oturum içinde engelleniyor. Oturumlar arası engel için veritabanında upload hash kaydı gerekir (V3 §16).
- `requirements.txt` ve `.gitignore` ortak dosyalar olduğu için değiştirilmedi. V3 §22'deki paket listesi ve gitignore önerileri ekipçe uygulanmalı.
- `fridgemind/__init__.py` ortak dosyadır; sadeleştirme ekiple paylaşılmalı.

---

## 7. Entegrasyon öncesi doğrulama (29 Kasım 2026)

Kendi kısmımız tamamlandıktan sonra, dört branch'in `main`'e birleştirildiğinde sorun çıkarıp çıkarmayacağını önceden görmek için yerel bir deneme birleştirmesi yapıldı. Deneme, çalışma klasöründen bağımsız geçici bir kopyada (`git worktree`) yapıldı; `main`'e ve diğer kişilerin branch'lerine hiçbir şey gönderilmedi.

### 7.1 Deneme birleştirmesi

Branch'ler, her biri bir öncekinin API'sine dayandığı için şu sırayla `origin/main` üzerine birleştirildi:

| Sıra | Branch | Sorumlu | Sonuç |
|---|---|---|---|
| 1 | `feature/inventory` | 2. kişi | Çakışmasız |
| 2 | `feature/recipe-engine` | 3. kişi | Çakışmasız |
| 3 | `feature/image-recognition` | 1. kişi | `.gitignore` çakışması |
| 4 | `feature/ui-analytics` | 4. kişi | `.gitignore` ve `requirements.txt` çakışması |

**Bulgular:**
- Python kaynak dosyalarının hiçbirinde çakışma çıkmadı. §4.1'de geçici modüllerin `tests/fakes/` altına taşınması amacına ulaştı: `fridgemind/inventory.py`, `models.py`, `recipe_engine.py` ve `image_recognition.py` gerçek sahiplerinin sürümüyle geldi.
- Çakışmaların ikisi de "add/add" türündeydi, yani dosyayı iki taraf ayrı ayrı oluşturmuştu. İçerikleri birbiriyle çelişmiyor; iki tarafın satırlarının birleştirilmesi yeterli.
  - `.gitignore`: her kişi kendi geçici dosyalarını eklemiş (`runs/`, `*.db`, `datasets/...`, `.DS_Store` vb.).
  - `requirements.txt`: 2. kişide yalnız açıklama satırı var (modül yalnız standart kütüphaneyi kullanıyor); 4. kişide arayüz paketleri var (`streamlit`, `pillow`, `matplotlib`, `pytest`, `watchdog`). 1. kişinin paketleri ayrı bir dosyada, `fridgemind/requirements.txt` içinde (`ultralytics`, `torch`, `opencv-python` vb.).
- `app.py`'nin import ettiği ortak API fonksiyonlarının tamamının gerçek modüllerde bulunduğu doğrulandı: `init_db`, `add_ingredient`, `get_ingredients`, `update_ingredient`, `delete_ingredient`, `use_ingredient`, `record_waste`, `get_events`, `add_confirmed_ingredients`, `ValidationError`, `load_recipes`, `recommend_recipes`, `detect_ingredients`.

### 7.2 Streamlit 1.66 uyumu

Deneme birleştirmesinde `tests/test_app.py` içindeki 11 test başarısız oldu. Aynı 11 testin `feature/ui-analytics` tek başına çalıştırıldığında da başarısız olduğu görüldü; yani sorun birleştirmeden değil, geliştirme ortamındaki Streamlit sürümünden kaynaklanıyordu. Testler Streamlit 1.32 için yazılmıştı, ortamda ise 1.66 kurulu. `requirements.txt`'te sürüm sabitlenmediği için ekibin her üyesi bu sürümü kuracaktı.

**Hata:** `TypeError: list indices must be integers or slices, not str` (Streamlit `testing/v1/element_tree.py`).

**Kök neden:**
1. 1.32 için yazılan uyum, radio/selectbox seçiminin sırasını widget'ın serializer'ından alıyordu. 1.66'da serializer sıra numarası yerine seçeneğin metnini döndürüyor; metin, liste indeksi olarak kullanılınca `TypeError` oluştu.
2. Bu uyum kaldırıldığında asıl sorun görüldü: AppTest 1.66, seçili değeri bulmak için uygulamanın `format_func` fonksiyonunu (ör. `translate_unit`) test iş parçacığında çağırıyor. Orada uygulama oturumu (`ScriptRunContext`) olmadığı için `st.session_state` boş geliyor ve `get_language()` varsayılan `"tr"` değerini döndürüyor. Ekran İngilizce olduğu halde AppTest seçenekler içinde Türkçe `"adet"` etiketini arıyor ve `ValueError: 'adet' is not in list` hatası veriyor.

Bu, uygulamanın kendi hatası değil. Gerçek Streamlit'te `format_func` her zaman oturum içinde çalışır ve doğru dili görür. Birleşmiş kodda `app.py` gerçek modüllerle hatasız açıldı.

**Yapılan düzeltme (yalnız `tests/test_app.py`):**
- Eski 1.32 uyumu (`_index_with_format_func`) kaldırıldı. Yerine `_index_in_app_language` eklendi. Radio/selectbox sırası hesaplanırken AppTest oturumundaki `language` değeri geçici olarak kullanılabilir oluyor. `translations.get_language()` ise yalnız oturum dışındayken ve yalnız bu hesaplama sırasında o değeri döndürüyor. Uygulama içindeki davranış değişmedi.
- 1.32'deki ikinci uyum (`st.rerun()` sonrası düğme tetiklerinin sıfırlanması) kaldırıldı. Streamlit 1.66'da bu davranış AppTest'in kendisinde düzeltilmiş; uyum devre dışıyken 19 testin hepsinin geçtiği doğrulandı.
- Kullanılmayan importlar (`ScriptRunnerEvent`, `LocalScriptRunner`) temizlendi.
- Testlerin senaryolarında ve beklenen sonuçlarında değişiklik yapılmadı.

### 7.3 Sonuçlar

| Ortam | Önce | Sonra |
|---|---|---|
| `feature/ui-analytics` (sahte modüllerle) | 33 geçti, 11 başarısız | **44/44 geçti** (art arda 3 çalıştırmada aynı sonuç) |
| Deneme birleştirmesi (gerçek modüllerle) | 151 geçti, 11 başarısız | **162/162 geçti** |

Birleşmiş kodda ayrıca `app.py` Streamlit AppTest ile gerçek modüllerle çalıştırıldı:
- Çalışma sırasında hiçbir istisna oluşmadı; dört sekme de (Fotoğraf, Envanter, Tarif Önerileri, Analiz) açıldı.
- `fridgemind.models` doğru dosyadan (`models.py`) yüklendi. 1. kişinin model ağırlıklarını tuttuğu `fridgemind/models/` klasörüyle isim çakışmasının sorun çıkarmadığı görüldü.
- 3. kişinin 28 tarifi yüklendi.
- `ultralytics` kurulu olmadığı için fotoğraf sekmesi beklendiği gibi yalnız o sekmede hata mesajı gösterdi; manuel ekleme çalışmaya devam etti (§4.3).

### 7.4 Gerçek birleştirme için öneriler

- Branch'ler §7.1'deki sırayla birleştirilmeli; iki "add/add" çakışması iki tarafın satırları korunarak çözülmeli.
- Paket listeleri tek bir `requirements.txt` içinde toplanmalı ve Streamlit sürümü sabitlenmeli (ör. `streamlit>=1.66,<2`). Sürüm sabit olmazsa AppTest'in iç davranışı değiştiğinde UI testleri yeniden kırılabilir.
- `fridgemind/models/` (1. kişinin model ağırlıkları) ile `fridgemind/models.py` (2. kişinin veri modelleri) aynı adı taşıyor. Şu an Python `models.py`'yi seçtiği için sorun yok. Yine de karışıklığı önlemek için klasörün adının değiştirilmesi önerilir (ör. `fridgemind/weights/`).
- `test_image_recognition.py` ve fotoğraftan gerçek tespit akışı, `ultralytics` ve `torch` kurulu bir ortamda ayrıca test edilmeli.
- Gerçek birleştirmeden sonra elle yapılacak uçtan uca doğrulama (T01–T16) `streamlit run app.py` ile yapılmalı.
