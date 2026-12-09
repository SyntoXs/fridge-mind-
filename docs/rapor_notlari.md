# FridgeMind — Kişi 4 (UI ve Analitik) Değişiklik Notları

**Tarih:** 29 Kasım 2026
**Branch:** `feature/ui-analytics`
**Kaynak:** `docs/FridgeMind_Final_Entegrasyon_El_Kitabi_V3.pdf`, bölüm 14–20 (maddeler 4.1–4.18)
**Durum:** Dört kişinin branch'i `main`'e birleştirildi ve GitHub'a gönderildi (bkz. §8). Ardından arayüzün görünümü ve analiz grafikleri yenilendi (bkz. §9), fotoğraf akışı tarayıcıda uçtan uca denendi (bkz. §10), aynı fotoğrafın farklı oturumlarda tekrar kaydedilmesi engellendi (bkz. §11). `main`'de görüntü tanıma dahil 538/538 test geçiyor; uygulama gerçek modellerle çalışıyor. V3 final kabul testleri T01–T16 yapıldı ve geçti (bkz. §12, kanıtlar `docs/kabul_testleri/`); testlerde bulunan fotoğraf hata mesajı sorunu düzeltildi (bkz. §13). Sunum için sanal ortam ve kurulum belgeleri hazırlandı (bkz. §14); bütün feature branch'leri `main`'in güncel hâline getirildi (bkz. §15); ekip için adım adım güncelleme sayfası hazırlandı (bkz. §16). Ekip onayı alındı (bkz. §16.1). Sunum için ekip görevlerini ve yapılanları anlatan bir sayfa hazırlandı (bkz. §17). Malzeme adları, tarif adları ve tarif adımları seçilen dilde gösteriliyor (bkz. §18, §19). Tarif veri kümesi Türk, İngiliz ve Alman mutfağından tariflerle 100 tarife genişletildi (bkz. §20). Uygulama ilk açılışta dil seçimi istiyor ve sayfalar sol menüden açılıyor (bkz. §21). Eski kayıtlarda kalan Türkçe ve hatalı malzeme adları düzeltildi (bkz. §22). Tarif adımları ayrıntılandırıldı ve her adımın süresi eklendi (bkz. §23). Analiz sayfasında tarih biçimi, hafta etiketi ve grafik görünümü iyileştirildi (bkz. §24). Tarif önerilerini diyete, alerjilere ve sevilmeyen malzemelere göre süzen Tercihler sayfası eklendi (bkz. §25); sayfanın kontrolünde bulunan çoğul alerji yazımı açığı ve küçük sorunlar düzeltildi (bkz. §26). Tarif kartlarına "Bunu pişirdim" ve favori butonları, yeni bir Pişirdiklerim sayfası ve Analiz'e pişirme grafikleri eklendi; 100 tarife birimli malzeme miktarları eklendi (bkz. §27); Pişirdiklerim sayfasının kontrolünde bulunan iki sorun düzeltildi (bkz. §28). Analiz sayfası yeniden kontrol edildi: pişirme grafikleri iyileştirildi, dönemsel grafiğe malzeme seçimi eklendi ve dil değişince seçim kutularının eski dilde kalması düzeltildi (bkz. §29). Tercihler sayfası yeni özelliklerle birlikte yeniden kontrol edildi (bkz. §30). `requirements.txt`'teki watchdog sürümünün Windows ve Linux'ta Streamlit ile çakışması düzeltildi (bkz. §31). Pişirdiklerim sayfası yeniden kontrol edildi; dil değişince seçili sekmenin kaybolması düzeltildi (bkz. §32). Fotoğraf sayfasına market fişi okuma (OCR) eklendi (bkz. §33). Fotoğraf sayfası kontrol edildi: kaynak seçimi sekmeye çevrildi ve sekme tıklamalarının sıfırlanması (Pişirdiklerim'de de) düzeltildi (bkz. §34). Envanter sayfası kontrol edildi; stok mesajı, yerel ondalık ve tarih biçimi, Durum sütunu ve hata mesajlarının çevirisi eklendi (bkz. §35). 1. kişinin Windows testinde bulduğu Türkçe karakterli dosya yolu sorunu fiş okumada düzeltildi (bkz. §36). Tarif önerileri sayfasına özet, filtre, sayfalama, miktarlı malzeme listesi ve öncelik açıklaması eklendi (bkz. §37). Pişirdiklerim sayfasına favori durumu, geçmişte düşülenler ve sayfalama eklendi (bkz. §38). Analiz sayfası yeniden kontrol edildi; grafiklerde yerel ondalık düzeltildi (bkz. §39). Envanter sayfası ikinci kez kontrol edildi; yeni sorun bulunmadı (bkz. §40). Tercihler sayfasının diğer sayfalarla etkileşimi kontrol edildi; favorilerde, geçmişte ve pişirme penceresinde alerjen uyarısı eklendi (bkz. §41). Analiz sayfası dördüncü kez kontrol edildi; en çok pişirilen tarifler grafiğinde çubukların üst üste binmesi düzeltildi (bkz. §42). Fotoğraf sayfası kaydetmeye kadar uçtan uca kontrol edildi; kayıttan hemen sonra çıkan çelişen mesaj kaldırıldı ve fişte miktarın okunduğu satır gösteriliyor (bkz. §43). Tarif önerileri sayfası yeniden kontrol edildi; kartlar miktara göre eksik sayısıyla sıralanıyor ve başlıkta durum yazıyor (bkz. §44). 1. kişinin model değerlendirme raporuna göre fotoğraf onay formuna zayıf sınıf ve düşük güven uyarıları eklendi (bkz. §45). 1. kişinin Windows uyumluluk raporu kontrol edildi; Türkçe karakterli yol hatasının düzeltildiği doğrulandı, README'ye Windows uzun dosya yolu notu eklendi (bkz. §46). Pişirdiklerim sayfası yeniden kontrol edildi; eksiklere rağmen yapılan pişirmeler geçmişte işaretleniyor (bkz. §47). Tercihler sayfasına süt ürünleri ve gluten alerji grupları ile tariflerde geçmeyen ad uyarısı eklendi (bkz. §48). Envanter sayfası üçüncü kez kontrol edildi; kg ve l miktar alanları 3 ondalık gösteriyor (bkz. §49). Analiz sayfası beşinci kez kontrol edildi; dönemsel grafikte kayıtsız günler ve haftalar eksende gösteriliyor (bkz. §50). Fotoğraf sayfası üçüncü kez kontrol edildi; çoğul adlar tanınıyor, elle eklemede 0 miktar reddediliyor ve düzenlenen ad dil değişince korunuyor (bkz. §51). Tarif önerileri sayfası üçüncü kez kontrol edildi; tarihi geçmiş stok için kartta doğru neden gösteriliyor (bkz. §52). Pişirdiklerim sayfası beşinci kez kontrol edildi; kişi sayısına göre adetler tam sayıya yuvarlanıyor ve pişirme penceresinde yerel ondalık kullanılıyor (bkz. §53). Tercihler sayfası beşinci kez kontrol edildi; grup adları (et, süt ürünleri, gluten) tek anahtarla saklanıyor ve seçili dilde gösteriliyor (bkz. §54). Envanter sayfası dördüncü kez kontrol edildi; tüketim ve israftan sonra düzenleme formunun eski miktarı göstermesi ve Güncelle'nin tüketimi geri alması düzeltildi (bkz. §55). Analiz sayfası altıncı kez kontrol edildi; dönemsel grafiğin ekseni bugüne kadar gidiyor ve aynı malzemenin birim grafikleri aynı aralığı gösteriyor (bkz. §56). Fotoğraf sayfası dördüncü kez kontrol edildi; elle eklemeden sonra form boşalıyor ve tariflerde geçmeyen ad için uyarı çıkıyor (bkz. §57). Tarif önerileri sayfası dördüncü kez kontrol edildi; eşleşme ve güven yüzdeleri dile göre yazılıyor (bkz. §58). Pişirdiklerim sayfası altıncı kez kontrol edildi; yeni sorun bulunmadı (bkz. §59). Tercihler sayfası altıncı kez kontrol edildi; ad Enter ile ekleniyor, listede olan ve alerjide olan ad için bilgi mesajı çıkıyor (bkz. §60). Arayüze "Sıcak mutfak" teması, logo, büyük başlıklı sayfa kartları, sol menüde envanter özeti ve Envanter'de özet kartları eklendi (bkz. §61). Başlıklar Fraunces, metin DM Sans yazı tipine geçirildi ve büyütüldü; geliştirici düğmeleri gizlendi (bkz. §62). Dil seçim ekranı karşılama kartları ve uygulamanın özellikleriyle zenginleştirildi (bkz. §63). Tek kullanıcılık profil eklendi: dil seçiminden sonra profil oluşturma ekranı, Tercihler yerine Profilim sayfası ve adla karşılama (bkz. §64). Karşılama kartları hizalandı; profil adı artık kaydedilmiyor ve her açılışta soruluyor, profil ekranında kişi sayısı yerine sık alerjiler var (bkz. §65). Sunum için örnek verili demo veritabanı, tek komutluk başlatıcı ve 7 dakikalık demo senaryosu hazırlandı (bkz. §66). 3. kişi tarif genişletmesinden haberdar oldu, `git pull` yaptı, tarif adımlarını ve çevirilerini gözden geçirdi; sunum ve güncelleme sayfaları ekiple paylaşıldı (bkz. §67). Hocanın istediği yapay zekâ kullanım beyanı `docs/yapay_zeka_kullanimi.md` olarak eklendi (bkz. §68). Pişirme geçmişi, tercihler ve filtreler modülleri (`history.py`, `preferences.py`) 3. kişiye devredildi; dosyalar silinmedi, yalnız sorumluluk değişti (bkz. §69). Uygulamanın indirme gerektirmeden tarayıcıdan açılabilmesi için Hugging Face Spaces dosyaları ve Space klasörünü hazırlayan betik eklendi (bkz. §70). Main kontrol edildi, Space betiğinde gerçek veriyi silebilecek bir hata düzeltildi; fotoğraf ve fiş yüklemede JPG sorunu kontrol edildi ve bulunmadı; Space askıya alındı (bkz. §71). Bütün branch'ler kontrol edildi; 1. ve 2. kişinin yeni işleri `main`'le çakışmıyor; küçük fiş görsellerinde miktarların okunmaması düzeltildi (bkz. §72). 1., 2. ve 4. kişinin branch'leri `main`'e birleştirildi ve ekip bilgilendirildi (bkz. §73). 3. kişi `history.py` ve `preferences.py` devrini onayladı (bkz. §74). Hoca kalıcı link istemediği için Hugging Face Space kurulmayacak, uygulama yerelde demo olarak gösterilecek (bkz. §75).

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
- **Sonradan:** Grafikler matplotlib yerine Altair ile çiziliyor; fonksiyonlar `alt.Chart` veya `None` döndürüyor, dosya yazmama kuralı korundu (§9.3).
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

> Bu üç `plot_*` fonksiyonu sonradan `consumption_chart`, `waste_reason_chart` ve `period_chart` ile değiştirildi (§9.3).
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
| `show_figure(fig)` | Grafiği gösterir ve her durumda kapatır (sonradan `show_chart` oldu, §9.3) |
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
- **Grafikler (2):** boş veride `None`; dolu veride `Figure` dönüyor ve diske dosya yazılmıyor. (Sonradan Altair'e göre güncellendi ve 5 teste çıktı, §9.4.)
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

- `feature/ui-analytics` branch'inde gerçek `fridgemind/inventory.py`, `recipe_engine.py`, `models.py` ve `image_recognition.py` yok; bu branch tek başına `streamlit run app.py` ile açılmaz. Uygulama `main` üzerinden çalıştırılmalı; yalnız arayüz geliştirmesi için `tests/fakes/dev_app.py` kullanılabilir.
- UI testleri bu branch'te sahte modüllerle, `main`'de gerçek modüllerle de geçiyor (§12). Uçtan uca doğrulama (T01–T16) yapıldı ve geçti (§12).
- ~~Gerçek `ValidationError`'ın `fridgemind.models` içinde olduğu varsayıldı.~~ Deneme birleştirmesinde doğrulandı: `ValidationError` 2. kişinin `fridgemind/models.py` dosyasında.
- `tests/fakes/recipes.json` 5 tarif içeriyor. Gerçek 28 tarifin 3. kişinin `data/recipes.json` dosyasından yüklendiği deneme birleştirmesinde doğrulandı.
- ~~Görüntü tanıma (`ultralytics`/`torch`) gerçek modülle henüz test edilmedi.~~ Paketler kuruldu; gerçek model test fotoğrafında doğru sonuç verdi ve görüntü tanıma testleri geçti (§8.3). Arayüzden fotoğraf yükleyerek uçtan uca deneme de yapıldı (§10.1).
- ~~Aynı fotoğrafın tekrar kaydedilmesi yalnız aynı oturum içinde engelleniyor.~~ Uçtan uca denemede yeni bir oturumda aynı fotoğrafın ikinci kez kaydedilebildiği görüldü (§10.2). Veritabanında fotoğrafın parmak izi tutularak oturumlar arası engel eklendi (§11).
- `requirements.txt` ve `.gitignore` birleştirme sırasında iki tarafın satırları korunarak birleştirildi; Streamlit sürümü sabitlendi (§8.4). Paket listeleri tek kök `requirements.txt` dosyasında toplandı (§8.6). 1. kişinin branch'inde eski `fridgemind/requirements.txt` hâlâ duruyor; o dosya branch'te değiştirilip yeniden birleştirilirse çakışma çıkar, yeni paketler kök dosyaya eklenmeli.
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
- `fridgemind.models` doğru dosyadan (`models.py`) yüklendi. 1. kişinin model ağırlıklarını tuttuğu `fridgemind/models/` klasörüyle isim çakışmasının sorun çıkarmadığı görüldü. (Klasör sonradan `fridgemind/weights/` olarak yeniden adlandırıldı, §8.5.)
- 3. kişinin 28 tarifi yüklendi.
- `ultralytics` kurulu olmadığı için fotoğraf sekmesi beklendiği gibi yalnız o sekmede hata mesajı gösterdi; manuel ekleme çalışmaya devam etti (§4.3).

### 7.4 Gerçek birleştirme için öneriler

Bu önerilerin durumu §8'de işlendi.

- ✅ Branch'ler §7.1'deki sırayla birleştirilmeli; iki "add/add" çakışması iki tarafın satırları korunarak çözülmeli. → Yapıldı (§8.1).
- ✅ Streamlit sürümü sabitlenmeli (`streamlit>=1.66,<2`). → Yapıldı (§8.4). ✅ Paket listeleri tek `requirements.txt` içinde toplanmalı. → Yapıldı (§8.6).
- ✅ `fridgemind/models/` (1. kişinin model ağırlıkları) ile `fridgemind/models.py` (2. kişinin veri modelleri) aynı adı taşıyordu; klasörün adı değiştirilmeli. → Yapıldı, klasör `fridgemind/weights/` oldu (§8.5).
- ✅ `test_image_recognition.py` `ultralytics` ve `torch` kurulu ortamda çalıştırılmalı. → Yapıldı (§8.3). ✅ Arayüzden fotoğraf yükleyerek uçtan uca deneme yapıldı (§10.1).
- ✅ Uçtan uca doğrulama (T01–T16) yapılmalı. → Yapıldı, 15/15 geçti; ekip onayı da alındı (§12, §16.1).

---

## 8. `main`'e birleştirme ve sonrası düzeltmeler (29 Kasım 2026)

### 8.1 Birleştirme

§7'deki deneme başarılı olduktan sonra dört branch GitHub'daki son hâlleriyle `main`'e birleştirildi. Her branch ayrı bir merge commit'iyle eklendi; böylece kimin kodunun ne zaman geldiği geçmişte ayrı ayrı görülebiliyor.

| Sıra | Branch | Merge commit'i | Çakışma ve çözümü |
|---|---|---|---|
| 1 | `feature/inventory` (2. kişi) | `ec1dda44` | Yok |
| 2 | `feature/recipe-engine` (3. kişi) | `773c7399` | Yok |
| 3 | `feature/image-recognition` (1. kişi) | `e65a2bed` | `.gitignore`: iki tarafın satırları birleştirildi, tekrar eden satırlar atıldı |
| 4 | `feature/ui-analytics` (4. kişi) | `a0966eb4` | `.gitignore`: aynı yöntem. `requirements.txt`: 2. kişinin açıklama satırı ve 4. kişinin paket listesi alt alta yazıldı |

- 1. kişinin branch'i deneme birleştirmesinden sonra güncellenmişti (`52687853`, "Complete CV integration fixes and add 33 passing tests"); `main`'e bu son hâli birleştirildi.
- Birleştirme, çalışma klasöründen bağımsız geçici bir kopyada yapıldı. `main`'e göndermeden önce çakışma işareti kalmadığı, testlerin geçtiği ve `origin/main`'in bu sırada değişmediği kontrol edildi.
- Gönderimden önceki sonuç: 178/178 test geçti (görüntü tanıma testleri hariç; paketler henüz kurulmamıştı), `app.py` gerçek modüllerle hatasız açıldı.

### 8.2 Sonraki düzeltmelerde izlenen yol

Birleştirmeden sonraki her düzeltme, ilgili dosyanın sahibinin branch'inde tek bir commit olarak yapıldı ve ardından o branch `main`'e birleştirildi. Aynı değişiklik iki ayrı commit olarak yazılmadığı için, branch'ler ileride tekrar birleştirilirse çakışma çıkmaz ve branch'ler `main` ile tutarlı kalır.

### 8.3 Görüntü tanıma paketleri ve Pillow sürümü

**Sorun:** Geliştirme ortamında `ultralytics` kurulu olmadığı için fotoğraf sekmesi "Görüntü tanıma kullanılamıyor" uyarısı veriyordu (§4.3'teki yedek davranış).

**Kurulum:** 1. kişinin `fridgemind/requirements.txt` dosyasındaki sürümler kuruldu: `ultralytics` 8.4.197, `torch` 2.15.0, `opencv-python` 5.0.0.93, `PyYAML` 6.0.4, `pytest` 9.2.0.

**Sürüm çakışması:** Aynı dosya `Pillow==13.0.0` istiyordu; Streamlit 1.66 ise `pillow<13` şartı koyuyor. İki dosya birlikte kurulduğunda arayüz paketiyle çakışma çıkıyordu. Pillow 12.3 sürümünde tutuldu ve `pip check` ile paketler arasında uyumsuzluk kalmadığı doğrulandı.

**Düzeltme:** `fridgemind/requirements.txt` içindeki satır `Pillow>=12,<13` yapıldı. (Bu dosya sonradan kök `requirements.txt` ile birleştirildi, §8.6.)
- 1. kişinin branch'inde commit: `18d60d6f`
- `main`'e birleştirme: `eb4383cc`

**Doğrulama:**
- Gerçek model (o sırada `fridgemind/models/fridgemind_best.pt`, bugün `fridgemind/weights/fridgemind_best.pt`) veri setinin test fotoğraflarından birinde 2 yumurta ve 1 süt tespit etti.
- Görüntü tanıma testleri dahil 191/191 test geçti.
- Uygulama yeniden başlatıldığında fotoğraf sekmesindeki uyarı kalktı.

### 8.4 Streamlit uyarıları ve sürüm sabitleme

**`use_container_width` uyarısı:** Streamlit 1.66, `st.dataframe` için `use_container_width=True` parametresinin kaldırılacağını bildiren uyarılar veriyordu. `app.py`'deki 7 tablonun hepsinde önerilen karşılığı `width="stretch"` kullanıldı. Tabloların görünümü değişmedi.
- 4. kişinin branch'inde commit: `81ed3e31`
- `main`'e birleştirme: `87a104bc`

**Streamlit sürümü:** Kök `requirements.txt` içinde `streamlit` satırı `streamlit>=1.66,<2` yapıldı.
- Alt sınır 1.66: UI testlerindeki AppTest uyumu (§7.2) ve `width="stretch"` bu sürümü gerektiriyor.
- Üst sınır 2: ana sürüm değiştiğinde AppTest'in iç davranışı yeniden değişebilir ve testler kırılabilir.
- 4. kişinin branch'inde commit: `8f7b482f`
- `main`'e birleştirme: `55d98454`. Burada `main`'deki birleştirme başlıkları ile yeni satır arasında küçük bir içerik çakışması çıktı; başlıklar korunup yeni satır yazılarak çözüldü.

### 8.5 Model klasörünün yeniden adlandırılması

**Sorun:** 1. kişinin model ağırlıklarını tutan `fridgemind/models/` klasörü, 2. kişinin veri modellerini içeren `fridgemind/models.py` modülüyle aynı adı taşıyordu. Python aynı adda bir modül ve `__init__.py` içermeyen bir klasör bulduğunda modülü seçtiği için uygulama çalışıyordu. Ancak bu davranış dosya düzenine bağlıydı: klasöre ileride bir `__init__.py` eklenirse `from fridgemind.models import ValidationError` ve `normalize_name` importları kırılırdı. Ayrıca dosyaları okuyan biri için de karışıklık yaratıyordu.

**Düzeltme:** Klasör `fridgemind/weights/` olarak yeniden adlandırıldı.
- `fridgemind/models/fridgemind_best.pt` → `fridgemind/weights/fridgemind_best.pt` (git tarafından taşıma olarak kaydedildi; dosya içeriği değişmedi).
- `fridgemind/image_recognition.py` içindeki model yolu `"models"` yerine `"weights"` oldu.
- `README_CV.md` içindeki model konumu güncellendi.
- 4. kişinin `tests/test_app.py` dosyasında, model dosyası bulunamadığında gösterilen hata mesajını taklit eden testteki yol da yeni klasöre göre düzeltildi.
- 1. kişinin branch'inde commit: `6ad32fa0`
- `main`'e birleştirme: `2b632412`

**Doğrulama:**
- 1. kişinin branch'inde 33/33 test geçti. (Bu branch tek başına 2. kişinin `models.py` dosyasına ihtiyaç duyuyor; `README_CV.md`'de anlatıldığı gibi dosya yalnız test için geçici olarak getirildi ve commit'e eklenmedi.)
- `main`'de 191/191 test geçti.
- `fridgemind.models` importunun `fridgemind/models.py` dosyasından yüklendiği doğrulandı.
- Model yeni klasörden yüklendi ve test fotoğrafında önceki sonucu (2 yumurta, 1 süt) verdi.
- Uygulama, model yolu hafızada eski hâliyle kalmasın diye yeniden başlatıldı ve hatasız açıldı.

### 8.6 Paket listelerinin tek dosyada toplanması

**Sorun:** Paketler iki ayrı dosyadaydı. Kök `requirements.txt` arayüz paketlerini, 1. kişinin `fridgemind/requirements.txt` dosyası görüntü tanıma paketlerini içeriyordu. Uygulamayı kurmak için iki ayrı komut gerekiyordu ve iki dosyadaki ortak paketlerin sürümleri birbirinden habersiz değişebiliyordu. §8.3'teki Pillow çakışması bu yüzden ortaya çıkmıştı.

**Düzeltme:** İki dosya kök `requirements.txt` içinde birleştirildi ve `fridgemind/requirements.txt` silindi. Artık tüm proje tek komutla kuruluyor: `python -m pip install -r requirements.txt`.

Yeni dosyada paketler sahiplerine göre gruplandı ve her satıra ne için kullanıldığını anlatan bir açıklama eklendi:

| Grup | Paketler |
|---|---|
| Görüntü tanıma (1. kişi) | `ultralytics==8.4.197`, `torch==2.15.0`, `opencv-python==5.0.0.93`, `PyYAML==6.0.4` |
| Envanter (2. kişi) ve tarif motoru (3. kişi) | Yok; yalnız standart kütüphane |
| Arayüz ve analitik (4. kişi) | `streamlit>=1.66,<2`, `matplotlib` (sonradan `altair`, §9.3), `watchdog` |
| Ortak | `pillow>=12,<13`, `pytest==9.2.0` |

- 1. kişinin sabit sürümleri aynen korundu.
- İki dosyada da bulunan paketler tek satıra indirildi. Pillow, §8.3'teki Streamlit uyumu nedeniyle `>=12,<13` aralığında; pytest için 1. kişinin sabitlediği 9.2.0 kullanıldı.
- Kodun doğrudan kullandığı dış paketler (`PIL`, `matplotlib`, `pytest`, `streamlit`, `yaml`, `ultralytics`) ile listenin eksiksiz olduğu kontrol edildi. `torch` ve `opencv-python` doğrudan import edilmiyor ama `ultralytics` için gerekiyor.
- `README_CV.md` içindeki kurulum komutu ve durum tablosu yeni dosyaya göre güncellendi.

Bu değişiklik iki kişinin dosyasına birden dokunduğu için §8.2'deki yoldan farklı olarak doğrudan `main`'e tek commit olarak yapıldı: `480b4453`.

**Doğrulama:**
- Geliştirme ortamında yeni dosyayla yapılan deneme kurulumu (`pip install --dry-run`) hiçbir paketin eklenmesini ya da değiştirilmesini gerektirmedi.
- `pip check` uyumsuzluk bulmadı.
- `main`'de 191/191 test geçti.

### 8.7 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| `main`'deki tüm testler (görüntü tanıma dahil) | **191/191 geçti** |
| `feature/ui-analytics` testleri (sahte modüllerle) | **44/44 geçti** |
| `streamlit run app.py` | Hatasız açılıyor; dört sekme çalışıyor, fotoğraf sekmesinde uyarı yok |
| Sunucu kaydı | `use_container_width` uyarısı kalmadı |
| `pip check` | Paketler arasında uyumsuzluk yok |
| Paket listesi | Tek dosya: `requirements.txt`; tek komutla kurulum |

---

## 9. Arayüz görünümü ve analiz grafikleri (29 Kasım 2026)

El kitapçıkları uygulama ekranlarını ve kullanıcı akışını 4. kişinin sorumluluğu olarak tanımlıyor (Proje El Kitapçığı, "Kişi 4"; Detaylı Uygulama Rehberi §7; V3 "4: UI ekranları ve analitik"). Ayrı bir "görsel tasarım" maddesi yok; görünüm bu işin parçası sayılıyor. Rehber, HTML/CSS/JavaScript yazmamak için Streamlit'in seçildiğini belirttiği için bütün iyileştirmeler Streamlit'in kendi özellikleriyle yapıldı; özel CSS kullanılmadı. Arayüzün işlevi değişmedi.

Bütün değişiklikler 4. kişinin branch'inde yapıldı ve `main`'e birleştirildi (§8.2'deki yol).

### 9.1 Tema

Yeni `.streamlit/config.toml` dosyası eklendi.
- Ana renk mutfak/tazelik hissi veren yeşil: açık temada `#2E7D5B`, koyu temada `#4CB685`. Açık temadaki yeşil, beyaz düğme yazısıyla 5:1 kontrast veriyor.
- Köşeler yuvarlatıldı (`0.6rem`), tablo başlıkları ve kenar çubuğu açık yeşil tonda.
- Açık ve koyu tema ayrı ayrı tanımlandı; kullanıcı Streamlit ayarlarından ikisi arasında geçiş yapabiliyor.

### 9.2 Ekran düzeni ve metinler

- **İkonlar:** Başlık, sekmeler, bölüm başlıkları, düğmeler ve uyarılar emoji yerine Material Symbols ikonları kullanıyor (ör. buzdolabı, kamera, kitap, grafik). Dil seçicideki bayraklar korundu.
- **Düğmeler:** Ana işlemler (Tespit et, Onaylananları envantere ekle, Ekle, Güncelle) vurgulu (`type="primary"`); diğerleri (Sil, Tüketim kaydet, İsraf kaydet) ikonlu ama sade.
- **Düzen:** Tüketim ve israf alanları çerçeveli kutularda, analiz metrikleri çerçeveli, tablolarda gereksiz satır numarası gizli. Dil seçenekleri kenar çubuğuna sığmadığı için alt alta dizildi.
- **Mesajlar:** Uyarı, hata ve bilgi kutularına türlerine uygun ikonlar eklendi; "kayıt yok" gibi hafif bilgiler daha sade gösteriliyor.
- **Metinler:** Türkçe ve İngilizce başlıklar cümle düzenine getirildi ("Tespit Edilen Malzemeler" → "Tespit edilen malzemeler"). Almancada isimler büyük harfle yazıldığı için Almanca metinlere dokunulmadı. Emoji içeren çeviriler sadeleştirildi.

Commit'ler: `33bceecb`, `3f1788de` (birleştirme: `df8da33a`, `de1a5847`).

### 9.3 Grafikler: matplotlib'den Altair'e

**Neden:** matplotlib grafikleri sabit resim olarak çiziliyordu; temanın renklerini almıyor, koyu temada beyaz kutu olarak kalıyor ve değer okumak için etkileşim sunmuyordu. Altair grafikleri Streamlit ile birlikte gelen bir kütüphaneyle tarayıcıda çiziliyor: üzerine gelince değer gösteriyor, büyütülüp indirilebiliyor ve temayla uyumlu.

**Fonksiyonlar (`fridgemind/analytics.py`):**

| Eski | Yeni | Grafik |
|---|---|---|
| `plot_consumption_by_ingredient` | `consumption_chart` | Malzemeye göre tüketim, birim başına ayrı yatay çubuk; en çok tüketilen üstte |
| `plot_waste_by_reason` | `waste_reason_chart` | İsraf nedenleri; pasta yerine yatay çubuk (değerleri karşılaştırmak daha kolay) |
| `plot_period` | `period_chart` | Dönemsel tüketim/israf, tarih başına yan yana çubuk; lejant üstte |

- Fonksiyonlar `alt.Chart` veya veri yoksa `None` döndürüyor; dosya yazmıyor ve Streamlit'e bağımlı değil. Renkler ve ekran metinleri (eksen, ipucu başlıkları) arayüzden parametre olarak veriliyor; veri anahtarları İngilizce kalıyor (§1'deki kural).
- Farklı birimler yine hiçbir grafikte birbirine eklenmiyor.
- Her çubuğun üzerine gelindiğinde malzeme/neden/tarih ve miktar gösteriliyor.
- `app.py`: `show_figure` yerine `show_chart` grafiği `st.altair_chart` ile gösteriyor ve erişilebilirlik için grafiğe başlığını açıklama olarak veriyor. Grafik renkleri o anki temaya göre seçiliyor (`st.context.theme`).
- Dönem seçimi yuvarlak seçim düğmeleri (`st.radio`) yerine yan yana düğmelerle (`st.segmented_control`) yapılıyor.
- `translations.py`: "Olay sayısı" çevirisi (`col_event_count`) eklendi.
- `requirements.txt`: kod artık matplotlib kullanmadığı için onun yerine `altair>=5,<7` yazıldı. matplotlib, `ultralytics`'in bağımlılığı olarak kurulmaya devam ediyor.

**Renk seçimi:** Tek serili grafikler temanın yeşilini kullanıyor. Dönemsel grafikte tüketim yeşil, israf turuncu (açık: `#f47230`, koyu: `#e76624`).
- İkilinin normal görüşte ve üç renk körlüğü türünde (protan, deutan, tritan) ayırt edilebildiği iki temanın arka planına göre hesaplandı; hepsi eşiğin üzerinde.
- Açık temada turuncunun beyaz arka plana karşı kontrastı 2,88:1 (önerilen 3:1). Turuncu koyulaştırıldığında kırmızı-yeşil renk körlüğünde yeşile fazla yaklaştığı için ayrım tercih edildi. Değerler grafiğin hemen altındaki tabloda ve üzerine gelince çıkan kutucukta da okunabildiği için bu kabul edilebilir.
- Renk olay türünü izliyor, sırasını değil: bir dönemde yalnız israf varsa israf yine turuncu.

Commit'ler: `ca77e20a` (birleştirme: `65400ba0`); `requirements.txt` `main`'de `bb9f2977`, 4. kişinin branch'inde bu notlarla birlikte.

### 9.4 Testler ve doğrulama

- `tests/test_analytics.py`: grafik testleri Altair'e göre yeniden yazıldı ve 2 testten 5 teste çıktı:
  - veri yokken `None`,
  - dolu veride geçerli Altair grafiği ve diske dosya yazılmaması,
  - tüketim grafiğinde birimlerin ayrı kalması ve çevirinin uygulanması,
  - israf nedenlerinin doğru sayılması,
  - dönemsel grafikte rengin türü izlemesi.
- `tests/test_app.py`: değişiklik gerekmedi; 19 test geçiyor.
- Görünüm, örnek verilerle doldurulmuş geçici bir kopyada dört sekmenin açık ve koyu temada ekran görüntüleri alınarak kontrol edildi. Geliştiricinin kendi veritabanı kullanılmadı.

### 9.5 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| `main`'deki tüm testler (görüntü tanıma dahil) | **194/194 geçti** |
| `feature/ui-analytics` testleri (sahte modüllerle) | **47/47 geçti** |
| `streamlit run app.py` | Hatasız açılıyor; dört sekme ve grafikler açık/koyu temada çalışıyor |
| Özel CSS | Kullanılmadı; görünüm yalnız tema dosyası ve Streamlit özellikleriyle |

---

## 10. Fotoğraf akışının uçtan uca denenmesi (29 Kasım 2026)

### 10.1 Deneme

Fotoğraf yükleme → tespit → onay → kayıt akışı, gerçek bir kullanıcının yapacağı gibi tarayıcıda denendi.
- **Ortam:** `main`'in geçici bir kopyası, boş veritabanı, gerçek YOLO modeli (`fridgemind/weights/fridgemind_best.pt`). Geliştiricinin kendi veritabanı kullanılmadı.
- **Araç:** Playwright ile Chrome; tıklama, yazma ve seçim işlemleri arayüz üzerinden yapıldı.
- **Fotoğraf:** veri setinin test fotoğraflarından biri; içinde 2 süt ve 4 yumurta tespit edildi.

| Adım | Beklenen | Sonuç |
|---|---|---|
| Fotoğraf yükleme | Model hemen çalışmaz, yönerge görünür (4.5) | ✅ "Tespit et düğmesine basın" yönergesi çıktı |
| Tespit et | Tespitler onay formunda, adet önerisi miktarda (4.4) | ✅ Süt (güven %41, 2 adet), yumurta (güven %36, 4 adet) |
| Geçici dosya | Tespitten sonra silinir (4.5) | ✅ Kalıntı yok |
| Sütün birimini litre yapmak | Adet önerisi litreye taşınmaz (4.4) | ✅ Miktar 2'den 0'a düştü, "Satır 1: Miktar sıfırdan büyük olmalı" uyarısı çıktı, kaydet düğmesi kapandı |
| Süt için 1,5 girmek | Uyarı kalkar, kaydet açılır | ✅ |
| Kaydet | Tek seferde toplu kayıt (4.4) | ✅ "2 malzeme envantere eklendi" |
| Aynı fotoğrafı tekrar kaydetmek | Aynı oturumda engellenir (4.5) | ✅ Düğme kapalı, "Bu fotoğrafın malzemeleri zaten kaydedildi" |
| Veritabanı | Kullanıcının onayladığı değerler | ✅ süt 1,5 litre, yumurta 4 adet, kaynak `image` |
| Envanter ve tarif sekmeleri | Yeni malzemeler görünür, öneriler gelir | ✅ İki malzeme listelendi; 13 tarif önerisi, en üstte %100 eşleşme |

**Son kullanma tarihi:** Tarih tarayıcı üzerinden üç yolla (doğrudan yazma, klavyeden harf harf yazma, takvimden seçme) girilmeye çalışıldı; ekransız (headless) tarayıcıda değer alana girmedi. Bunun tarih seçici ile ekransız tarayıcı arasındaki bir uyumsuzluk olduğu düşünülüyor, ancak kesinleştirilemedi. Tarihin kaydedildiği, aynı akış Streamlit'in test aracıyla (AppTest) gerçek model ve veritabanıyla çalıştırılarak doğrulandı:
- yumurtaya verilen tarih veritabanına doğru yazıldı (`2026-12-06`),
- işareti kaldırılan süt satırı kaydedilmedi.

Tarih seçicinin gerçek bir tarayıcıda elle denenmesi kalan işlere eklendi. **Sonradan:** 4. kişi tarafından gerçek tarayıcıda elle denendi ve çalıştığı doğrulandı (29 Kasım 2026). Böylece ekransız tarayıcıdaki sorunun uygulamadan değil, test ortamından kaynaklandığı kesinleşti (§11.5).

### 10.2 Bulgular

- **Aynı fotoğraf farklı oturumda tekrar kaydedilebiliyor.** Yeni bir oturumda aynı fotoğraf yüklendiğinde yumurtalar ikinci kez eklendi. Bu, §6'da zaten bilinen bir sınırlamadır: tekrar kaydetme engeli oturuma bağlı (`saved_photo_ids`); oturumlar arası engel için veritabanında fotoğrafın parmak izi (upload hash) tutulması gerekir (V3 §16). Bu, 2. kişinin veritabanı şemasını da etkilediği için ekipçe kararlaştırılmalı.
- **Kaynak sütunu çevrilmemişti.** Envanter tablosundaki "Kaynak" sütunu Türkçe arayüzde de `image` / `manual` kodlarını gösteriyordu. Düzeltildi (§10.3).

### 10.3 Düzeltme: Kaynak sütununun çevrilmesi

- `fridgemind/translations.py`: `SOURCE_LABELS` sözlüğü ve `translate_source()` fonksiyonu eklendi. `manual` → Manuel / Manual / Manuell, `image` → Fotoğraf / Photo / Foto. Bilinmeyen kod aynen gösterilir.
- `app.py`: envanter tablosunun Kaynak sütunu `translate_source()` ile gösteriliyor.
- Veritabanında kod (`manual` / `image`) çevrilmeden kalıyor (§1'deki "veri anahtarları İngilizce kalır" kuralı).
- `tests/test_app.py`: üç dilde sütunun çevrildiğini ve veritabanındaki kodların değişmediğini kontrol eden test eklendi (3 parametreli; UI testleri 19'dan 22'ye çıktı).

### 10.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| `main`'deki tüm testler (görüntü tanıma dahil) | **197/197 geçti** |
| `feature/ui-analytics` testleri (sahte modüllerle) | **50/50 geçti** |
| Fotoğraf akışı (tarayıcıda, gerçek modelle) | Uçtan uca çalışıyor (§10.1) |
| `streamlit run app.py` | Hatasız açılıyor; dört sekme ve grafikler açık/koyu temada çalışıyor |

---

## 11. Oturumlar arası tekrar kayıt engeli (29 Kasım 2026)

### 11.1 Sorun

Aynı fotoğrafın ikinci kez kaydedilmesi yalnız aynı tarayıcı oturumunda engelleniyordu (`session_state["saved_photo_ids"]`, madde 4.5). Sayfa yenilendiğinde, başka bir sekmede ya da uygulama yeniden başlatıldıktan sonra aynı fotoğraf tekrar kaydedilebiliyordu (§10.2). Envanter aynı isim + birim + tarihli kaydı birleştirdiği için bu durumda yeni satır oluşmuyor, miktar ikiye katlanıyordu: 4 yumurta 8'e çıkıyordu.

V3 el kitabı bu durumu öngörüyor: "Oturumlar arası kesin idempotency gerekiyorsa DB'de upload hash kaydı ayrıca tasarlanmalıdır." Çözüm bu öneriye göre yapıldı.

### 11.2 Tasarım

- Fotoğrafın **parmak izi** hesaplanıyor: fotoğraf dosyasının baytlarından üretilen 64 karakterlik **SHA-256 hash** kodu (ör. `3f9a1c…e72b`). Aynı dosya her zaman aynı kodu verir; dosyada tek bir piksel değişse kod tamamen değişir. Koddan fotoğraf geri elde edilemez. Bu, fotoğrafın içeriğinin (içindeki malzemelerin) bir özeti değildir; yalnız "bu fotoğraf daha önce kaydedildi mi" sorusunu cevaplamaya yarar.
- Arayüz bu kodu zaten madde 4.5'te `photo_id` olarak üretiyordu, ama yalnız oturum hafızasında tutuyordu. Fotoğrafın kendisi saklanmıyor.
- Parmak izi, malzemelerle **aynı veritabanı işleminde (transaction)** yazılıyor. Böylece:
  - kayıt başarısız olursa parmak izi de yazılmıyor; kullanıcı hatayı düzeltip aynı fotoğrafı yeniden kaydedebiliyor,
  - iki oturum aynı anda kaydetmeye çalışırsa yalnız biri başarılı oluyor (parmak izi birincil anahtar).
- Veritabanı 2. kişinin sorumluluğunda olduğu için tablo ve API onun branch'ine, arayüz kısmı 4. kişinin branch'ine eklendi (§8.2'deki yol). Arayüz yine SQL çalıştırmıyor, yalnız ortak API'yi çağırıyor (madde 4.2).

### 11.3 Değişiklikler

**2. kişi (`feature/inventory`)**

| Dosya | Değişiklik |
|---|---|
| `database/schema.sql` | Yeni `photo_uploads` tablosu: `photo_hash` (64 karakter, birincil anahtar), `item_count`, `saved_at`. `CREATE TABLE IF NOT EXISTS` olduğu için eski veritabanları tabloyu `init_db()` ile kendiliğinden alıyor; mevcut veri değişmiyor. |
| `fridgemind/models.py` | Yeni `DuplicatePhotoError` (`ValidationError` alt sınıfı). Mevcut `except ValidationError` / `except ValueError` blokları bunu da yakalar. |
| `fridgemind/inventory.py` | `add_confirmed_ingredients(confirmed, photo_hash=None)`: parmak izi verilirse kontrol, kayıt ve parmak izinin yazılması tek işlemde; fotoğraf daha önce kaydedildiyse `DuplicatePhotoError` ve hiçbir malzeme eklenmez. Yeni `is_photo_saved(photo_hash) -> bool`. Parmak izinin biçimi doğrulanıyor (64 karakter küçük harf hex). `photo_hash` verilmezse davranış eskisiyle aynı. |
| `README_ENVANTER.md` | API tablosu ve kurallar güncellendi. |
| `tests/test_inventory.py` | 9 yeni test (aşağıda). |

**4. kişi (`feature/ui-analytics`)**

| Dosya | Değişiklik |
|---|---|
| `app.py` | Fotoğraf yüklenince `photo_already_saved()` önce oturuma, sonra `is_photo_saved()` ile veritabanına bakıyor; kaydedildiyse kaydet düğmesi kapalı ve "zaten kaydedildi" mesajı görünüyor. Kayıtta `photo_hash` gönderiliyor. Form açıkken başka bir oturum aynı fotoğrafı kaydetmişse `DuplicatePhotoError` yakalanıyor; hiçbir şey eklenmeden fotoğraf "kaydedildi" olarak işaretleniyor. Parmak izi okunamazsa uygulama çökmüyor; kontrol kayıt sırasında yine yapılıyor. |
| `tests/fakes/inventory.py`, `tests/fakes/models.py` | Sahte modüller yeni API'ye uyarlandı (`is_photo_saved`, `photo_hash`, `DuplicatePhotoError`). |
| `tests/test_app.py` | 4 yeni test (aşağıda). |

Commit'ler:
- 2. kişinin branch'inde: `b2e8fd27` (birleştirme: `aaff18e6`)
- 4. kişinin branch'inde: `3bf0e6e3` (birleştirme: `77134aff`)

### 11.4 Testler ve doğrulama

**`tests/test_inventory.py` (2. kişi), 9 yeni test:**
- parmak izi malzemelerle birlikte kaydediliyor; `is_photo_saved` doğru sonuç veriyor,
- aynı fotoğraf ikinci kez kaydedilince `DuplicatePhotoError` veriyor ve miktarlar ikiye katlanmıyor,
- `DuplicatePhotoError` hem `ValidationError` hem `ValueError` alt sınıfı,
- geçersiz bir satır yüzünden kayıt başarısız olursa parmak izi yazılmıyor; düzeltilip yeniden kaydedilebiliyor,
- kayıt ortasında veritabanı hatası olursa parmak izi yazılmıyor ve hiçbir malzeme eklenmiyor,
- parmak izi verilmezse davranış eskisiyle aynı,
- geçersiz parmak izleri reddediliyor,
- farklı bağlantılar (farklı oturumlar) arasında engel çalışıyor,
- `photo_uploads` tablosu olmayan eski bir veritabanı `init_db()` ile tabloyu alıyor ve veri korunuyor.

**`tests/test_app.py` (4. kişi), 4 yeni test:**
- kayıtta fotoğrafın parmak izi envantere gönderiliyor,
- önceki bir oturumda kaydedilmiş fotoğrafta kaydet düğmesi kapalı ve hiçbir şey eklenmiyor,
- kayıt anında `DuplicatePhotoError` gelirse hata gösterilmeden fotoğraf "kaydedildi" olarak işaretleniyor ve hiçbir şey eklenmiyor,
- parmak izi okunamazsa uygulama çökmüyor.
- Ayrıca başarısız kayıtta parmak izinin yazılmadığı mevcut teste eklendi.

**Gerçek modelle ve gerçek veritabanıyla deneme:** §10.2'deki senaryo, `main`'in geçici bir kopyasında Streamlit'in test aracıyla (AppTest) iki ayrı oturumla tekrarlandı:

| Oturum | Kaydet düğmesi | Sonuç | Veritabanı |
|---|---|---|---|
| 1 | Açık | "2 malzeme envantere eklendi" | yumurta 4 adet, süt 2 adet; parmak izi kayıtlı |
| 2 (aynı fotoğraf) | **Kapalı** | "Bu fotoğrafın malzemeleri zaten kaydedildi" | **değişmedi** (yumurta 8'e çıkmadı) |

### 11.5 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| `main`'deki tüm testler (görüntü tanıma dahil) | **210/210 geçti** |
| `feature/inventory` testleri | **47/47 geçti** (`pytest` ve `unittest` ile) |
| `feature/ui-analytics` testleri (sahte modüllerle) | **54/54 geçti** |
| Aynı fotoğraf iki oturumda (gerçek model ve veritabanı) | İkinci oturumda engellendi (§11.4) |
| Son kullanma tarihi seçicisi (gerçek tarayıcıda, elle) | Çalışıyor; 4. kişi tarafından denendi (§10.1'deki açık nokta kapandı) |
| `streamlit run app.py` | Hatasız açılıyor; mevcut veritabanı yeni tabloyu açılışta aldı |

---

## 12. Final kabul testleri T01–T16 (29 Kasım 2026)

V3 el kitabındaki 16 final kabul testi (sayfa 24–25) `main` @ `5d30252b` üzerinde yapıldı. Proje El Kitapçığı entegrasyon testlerinin koordinasyonunu 4. kişiye verdiği için testler ve kanıtlar 4. kişinin branch'inde tutuluyor.

**Sonuç:** 15 testin hepsi geçti. T16'nın kontrol edilebilir maddeleri tamam; **ekip onayı** bekleniyordu, 29 Kasım 2026'da alındı (§16.1).

| Test | Konu | Sonuç |
|---|---|---|
| T01 | Temiz kurulum | ✅ Sıfırdan sanal ortamda kurulum, `pip check`, `compileall` hatasız; 210 test geçti |
| T02 | Boş veritabanı | ✅ 4 sekme, istisna yok, boş mesajları doğru |
| T03 | Manuel CRUD | ✅ tomato ekle → güncelle → sil; ID ve tablo tutarlı |
| T04 | Geçersiz giriş | ✅ Boş isim, NaN, inf, negatif, yanlış birim ve tarih reddedildi |
| T05 | Fotoğraf | ✅ JPG/PNG/WEBP; `list[dict]`, `confidence` 0–1, `detected_count` doğru |
| T06 | Bozuk/eksik fotoğraf ve model | ✅ Açıklayıcı hata, çökme yok, manuel giriş çalışıyor |
| T07 | Fotoğraf onayı | ✅ Yalnız onaylı ve düzeltilmiş kayıtlar eklendi |
| T08 | Fotoğraf rerun | ✅ Model tekrar çalışmıyor; çift kayıt yok; rollback |
| T09 | Envanter → tarif | ✅ match_ratio değerleri doğru |
| T10 | Geçmiş stok | ✅ Geçmiş ürün tarifte yok; bugün ve +3 gün uyarıda; tarihsiz ayrı |
| T11 | Tüketim | ✅ 10 → 3 kullan → 7; `used` olayı miktar 3 |
| T12 | İsraf | ✅ 2 l → 0.5 l `expired` → 1.5 l; neden ve grafik doğru |
| T13 | Fazla stok / rollback | ✅ Fazla işlem reddedildi; olay yazma hatasında stok değişmedi |
| T14 | Birimler | ✅ l ve ml ayrı; top 5 birim bazında; dönemsel grafik doğru |
| T15 | Silme ve migration | ✅ Geçmiş olay korundu; aktarım çift kayıt üretmedi |
| T16 | Son kontrol | ✅ Model erişilebilir, git temiz, çakışma yok, testler geçti, uygulama açık; ✅ ekip onayı (§16.1) |

**Yöntem:** Arayüz testleri `main`'in geçici bir kopyasında, temiz veritabanıyla, Playwright ile Chrome'da kullanıcı gibi yapıldı ve her adım veritabanından doğrulandı. Veri ve kural testleri gerçek modüllerle, her test için ayrı geçici veritabanıyla çalıştırıldı. Geliştiricinin kendi veritabanı kullanılmadı. Ayrıntılar, kontrol sayıları ve yeniden çalıştırma talimatı `docs/kabul_testleri/README.md` dosyasında.

**Kanıtlar (`docs/kabul_testleri/`):**
- `ciktilar/`: 6 test çıktısı dosyası,
- `ekran/`: 16 ekran görüntüsü,
- `scriptler/`: testleri yeniden çalıştırmak için script'ler,
- `README.md`: sonuç tablosu, yöntem, bulgular ve ekip onayı tablosu.

**Bulgular (testi düşürmedi):**
- ~~Bozuk fotoğrafta hata mesajının bir kısmı İngilizce (1. kişinin modülünden) ve altındaki bilgi kutusu "Görüntü tanıma kullanılamıyor" diyor; oysa sorun fotoğrafta. Kullanıcıyı yanıltabilir; düzeltilmesi önerilir.~~ Düzeltildi (§13).
- WEBP'ye çevrilen fotoğrafta model biraz farklı sonuç verdi (kayıplı sıkıştırma); hata değil.

**Script yeniden çalıştırmaları:** T11/T12 arayüz script'i ve veri testleri script'i ilk denemede script kaynaklı hatalar verdi (zamanlama, dosya yolu, birim etiketi); uygulama hatası değildi. Script'ler düzeltilip yeniden çalıştırıldı; sonuçlar ikinci çalıştırmadandır.

### 12.1 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti**; T16 ekip onayı bekleniyor |
| `main`'deki tüm testler (görüntü tanıma dahil) | **210/210 geçti** |
| Temiz kurulum (Python 3.12) | Başarılı |

---

## 13. Fotoğraf hata mesajlarının düzeltilmesi (29 Kasım 2026)

### 13.1 Sorun

Kabul testi T06'da bozuk bir dosya (`.jpg` uzantılı ama içinde resim olmayan bir dosya) yüklendiğinde uygulama çökmedi ve manuel giriş çalıştı; test geçti. Ancak ekranda şu iki mesaj çıkıyordu:
- "Görüntü tanıma hatası: ValueError: The selected file is not a valid image." Mesajın bir kısmı İngilizceydi ve teknik bir hata adı içeriyordu (1. kişinin modülünden).
- "Görüntü tanıma kullanılamıyor. Malzemeleri aşağıdan manuel ekleyebilirsiniz." Bu mesaj yanıltıcıydı: görüntü tanıma çalışıyordu, sorun yüklenen dosyadaydı. Kullanıcı sistemin bozuk olduğunu sanabilirdi.

Arayüz, hatanın türünü ancak İngilizce mesaj metnine bakarak ayırt edebilirdi. Bu da 1. kişi mesajı değiştirdiğinde kırılacak bir çözüm olurdu.

### 13.2 Çözüm

**1. kişi (`feature/image-recognition`), `fridgemind/image_recognition.py`:** hata türleri için ayrı sınıflar eklendi. Sınıflar eski hataların alt sınıfı olduğu için `ValueError` / `FileNotFoundError` yakalayan mevcut kod ve testler değişmeden çalışıyor.

| Durum | Yeni sınıf | Eski (üst) sınıf |
|---|---|---|
| Bozuk veya resim olmayan dosya | `InvalidImageError` | `ValueError` |
| Desteklenmeyen uzantı | `UnsupportedImageFormatError` | `InvalidImageError` |
| Model ağırlık dosyası yok | `ModelNotFoundError` | `FileNotFoundError` |

`README_CV.md` güncellendi; `tests/test_image_recognition.py`'ye 4 test eklendi (sınıf ilişkileri ve üç durumun doğru sınıfla bildirilmesi).

**4. kişi (`feature/ui-analytics`):** `app.py` hatayı türüne göre gösteriyor:

| Durum | Önce | Sonra |
|---|---|---|
| Bozuk dosya | 🔴 "Görüntü tanıma hatası: ValueError: The selected file is not a valid image." + ℹ️ "Görüntü tanıma kullanılamıyor…" | 🟡 "Bu dosya geçerli bir resim değil. Lütfen başka bir fotoğraf seçin." |
| Desteklenmeyen biçim | 🔴 teknik mesaj + "kullanılamıyor" | 🟡 "Bu dosya türü desteklenmiyor. Lütfen jpg, png veya webp fotoğraf seçin." |
| Model dosyası yok | 🔴 dosya yolunu içeren teknik mesaj + "kullanılamıyor" | 🔴 "Görüntü tanıma modeli bulunamadı. Malzemeleri aşağıdan manuel ekleyebilirsiniz." |
| Beklenmeyen hata | 🔴 teknik mesaj + "kullanılamıyor" | Değişmedi |

- Teknik ayrıntılar her durumda sunucu kaydına (log) yazılmaya devam ediyor.
- 1. kişinin modülü eski bir sürümse (yeni sınıflar yoksa) hatalar "beklenmeyen hata" gibi gösteriliyor; uygulama çökmüyor.
- `translations.py`: üç yeni mesaj, Türkçe, İngilizce ve Almanca.
- `tests/fakes/image_recognition.py`: yeni hata sınıflarının taklitleri.
- `tests/test_app.py`: 4 yeni test (bozuk dosya, desteklenmeyen biçim, model yok, beklenmeyen hata).

Commit'ler:
- 1. kişinin branch'inde: `99d5aafd` (birleştirme: `6a2ff827`)
- 4. kişinin branch'inde: `cf5e21eb` (birleştirme: `28e835c9`)

### 13.3 Doğrulama

- 1. kişinin testleri 37/37, 4. kişinin testleri 58/58, `main`'deki tüm testler 218/218 geçti.
- Gerçek modülle yeniden denendi (`docs/kabul_testleri/ciktilar/T06_yeni_mesaj.txt`):
  - tarayıcıda bozuk dosya yüklendiğinde yalnız "Bu dosya geçerli bir resim değil…" uyarısı çıktı; teknik ad, İngilizce metin ve "kullanılamıyor" mesajı görünmedi; ardından manuel ekleme çalıştı (`ekran/T06_bozuk_foto_yeni_mesaj.png`),
  - model dosyası silinmiş bir kopyada yalnız "Görüntü tanıma modeli bulunamadı…" mesajı çıktı.

### 13.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti**; T16 ekip onayı bekleniyor |
| `main`'deki tüm testler (görüntü tanıma dahil) | **218/218 geçti** |
| T06 bulgusu (bozuk fotoğraf mesajı) | Düzeltildi |

---

## 14. Sanal ortam ve kurulum belgeleri (29 Kasım 2026)

Sunumda sanal ortam (virtual environment) kullanımı sorulacağı için proje buna göre hazırlandı. Proje El Kitapçığı ortam kurulumu, README ve çalıştırma talimatlarını 4. kişiye verdiği için belgeler 4. kişinin branch'inde yazıldı ve `main`'e birleştirildi.

### 14.1 Başlangıç durumu

| Konu | Durum |
|---|---|
| Sanal ortam | Kökte `.venv` (Python 3.13.2) vardı; gerekli paketler kuruluydu; Git'e eklenmemişti |
| `requirements.txt` | 9 paket; 1. kişinin paketleri `==` ile, diğerleri sürüm aralığıyla yazılmıştı |
| `.gitignore` | `.venv/`, `venv/`, `__pycache__/`, `.idea/` zaten içindeydi |
| `README.md` (kök) | Yoktu; yalnız `README_CV.md` ve `README_ENVANTER.md` vardı |

Kodda doğrudan import edilen dış kütüphaneler Python'un AST ayrıştırıcısıyla tarandı: `streamlit`, `altair`, `PIL` (pillow), `ultralytics`, `yaml` (PyYAML), `pytest`. `torch` ve `opencv-python` `ultralytics` tarafından, `watchdog` Streamlit tarafından kullanılıyor. `playwright` yalnız kabul testi script'lerinde (`docs/kabul_testleri/scriptler/`) kullanılıyor; uygulamanın çalışması için gerekmediğinden listeye eklenmedi.

### 14.2 Kararlar

- **Sanal ortamın adı:** yeni bir `venv` oluşturmak yerine mevcut `.venv` kullanıldı. İkinci bir ortam yaklaşık 1,5 GB daha yer kaplayacaktı; `.venv` adı da `.gitignore`'da zaten vardı.
- **`requirements.txt`:** `pip freeze` 71 satır üretiyor; bunların çoğu dolaylı bağımlılık (ör. `numpy`, `torchvision`). Yalnız doğrudan kullanılan 9 paket tutuldu ve sürümleri `pip freeze` çıktısından alınarak `==` ile sabitlendi.
- **Ekip:** raporda git geçmişi ve el kitapçıklarıyla tutarlı olarak dört kişilik ekip yazıldı.

### 14.3 Değişiklikler

| Dosya | Değişiklik |
|---|---|
| `requirements.txt` | `streamlit==1.66.0`, `altair==6.3.0`, `watchdog==7.0.0` (sonradan 6.0.0, bkz. §31), `pillow==12.3.0` olarak sabitlendi (diğer 5 paket zaten sabitti); başlığa sürümlerin kaynağı yazıldı. Ortak dosya olduğu için doğrudan `main`'de değiştirildi (`663bd3c1`), sonra 4. kişinin branch'ine alındı. |
| `README.md` | Yeni. Proje ve modül sorumluları; macOS ve Windows (PowerShell, cmd) için sanal ortam oluşturma, etkinleştirme, `pip install -r requirements.txt`, çalıştırma ve test komutları; PowerShell betik engeli için çözüm. |
| `docs/rapor_virtual_environment.md` | Yeni. Proje raporu için: sanal ortamın ne olduğu ve neden kullanıldığı (projede yaşanan Streamlit 1.32/1.66 ve Pillow 13 sürüm sorunları örnek olarak), kurulum adımları, kütüphane tablosu (paket, sürüm, görev), bağımlılık yönetimi (`requirements.txt`, `.venv`'in Git'e eklenmemesi, `.gitignore`), başka bilgisayarda çalıştırma. |
| `.gitignore` | Değişmedi; istenen satırlar zaten vardı. |

Commit'ler: `663bd3c1` (`main`, requirements), `c796719c` ve `cd416362` (4. kişinin branch'i; birleştirme: `bb50e3bd`).

### 14.4 Doğrulama

- Mevcut `.venv`'de `python -m pip install -r requirements.txt` hiçbir paketi değiştirmedi; `pip check` temiz; 218 test geçti.
- README'deki macOS adımları, depo sıfırdan kopyalanıp yeni bir sanal ortam (Python 3.12.4) oluşturularak birebir uygulandı:

| Kontrol | Sonuç |
|---|---|
| `python -m pip install -r requirements.txt` | Hatasız; 9 paket sabitlenen sürümlerle kuruldu |
| `python -m pip check` | No broken requirements found. |
| `python -m pytest` | 218 test geçti |
| `python -m streamlit run app.py` | Uygulama açıldı |
| Sanal ortam boyutu | 1,5 GB |

- Windows komutları denenmedi (geliştirme bilgisayarı macOS); bu durum `docs/rapor_virtual_environment.md`'de de belirtildi.

### 14.5 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti**; T16 ekip onayı bekleniyor |
| `main`'deki tüm testler (görüntü tanıma dahil) | **218/218 geçti** |
| Kurulum belgeleri | `README.md` ve `docs/rapor_virtual_environment.md` hazır; macOS'ta sıfırdan kurulumla doğrulandı |

---

## 15. Feature branch'lerinin `main` ile eşitlenmesi (29 Kasım 2026)

### 15.1 Sorun

Sanal ortam branch'e değil, bilgisayara ve proje klasörüne bağlıdır: `.venv` Git'e eklenmediği için `git checkout` ile branch değiştirildiğinde değişmez ve her ekip üyesinin bilgisayarında tek bir sanal ortam bütün branch'lerde kullanılabilir. Ancak branch'lerdeki paket listeleri birbirinden farklıydı:

| Branch | Paket listesi (önce) |
|---|---|
| `main`, `feature/ui-analytics` | Kökte 9 paketlik, sabit sürümlü `requirements.txt` |
| `feature/image-recognition` | Kökte `requirements.txt` yok; eski `fridgemind/requirements.txt` (6 paket) |
| `feature/inventory` | `requirements.txt` var ama yalnız açıklama satırı içeriyor |
| `feature/recipe-engine` | Paket listesi yok |

Bu durumda yalnız kendi branch'ini indiren bir ekip üyesi README'deki `pip install -r requirements.txt` adımını uygulayamıyordu; README ve sanal ortam raporu da yalnız `main`'de ve 4. kişinin branch'indeydi.

### 15.2 Yapılan

Ekip üyelerinin onayıyla üç branch `main`'in güncel hâline getirildi:
- Üç branch'te de `main`'de olmayan commit yoktu (hepsi daha önce `main`'e birleştirilmişti). Bu yüzden ayrı bir birleştirme commit'i gerekmedi; branch'ler `main`'e ileri sarıldı (fast-forward).
- Gönderim zorlamasız (force kullanılmadan) yapıldı; böylece arada bir branch'e yeni commit gelmiş olsaydı GitHub gönderimi reddedecekti. Hiçbir commit silinmedi.

| Branch | Önce | Sonra |
|---|---|---|
| `feature/image-recognition` | `99d5aafd` | `7f7d8615` |
| `feature/inventory` | `fab16905` | `7f7d8615` |
| `feature/recipe-engine` | `ade9b3e1` | `7f7d8615` |

`7f7d8615`'te `main`'deki 218 testin hepsi geçiyordu.

**İkinci ileri sarma:** Bu bölümün notları 4. kişinin branch'inde yazılıp `main`'e birleştirilince (`e32b3ef3`) `main` yeniden bir adım ilerledi. Üç branch'e arada yeni commit gelmediği kontrol edilip yine zorlamasız olarak `e32b3ef3`'e ileri sarıldı (`7f7d8615..e32b3ef3`). Yalnız rapor notları değişmişti; kodda değişiklik yoktu.

Her rapor notu commit'i `main`'i yeniden ilerlettiği için branch'ler bu tür doküman commit'lerinden sonra kısa süreliğine `main`'in gerisinde kalabilir. Bu notun eklendiği gönderimde de branch'ler aynı şekilde `main`'in son hâline ileri sarıldı; kod ve paket listesi bütün branch'lerde aynıdır. Bu adımla her branch'e sabit sürümlü `requirements.txt`, Kurulum bölümlü `README.md`, `docs/rapor_virtual_environment.md` ve bugünkü bütün düzeltmeler geldi; `feature/image-recognition`'daki eski `fridgemind/requirements.txt` kalktı (`main`'de daha önce silinmişti, §8.6).

### 15.3 Ekip üyelerinin yapması gerekenler

1. Kendi branch'inde `git pull`. Yerelde gönderilmemiş commit yoksa ileri sarılır; varsa Git bir birleştirme yapar.
2. Sanal ortam etkinken `python -m pip install -r requirements.txt` (paket listesi artık bütün branch'lerde aynı).
3. Yeni bir paket gerektiğinde kökteki `requirements.txt`'e, sürümüyle birlikte eklenmesi.

Branch başına ayrı sanal ortam gerekmez; ayrı ortam ancak iki branch aynı paketin uyuşmayan sürümlerini isteseydi gerekirdi. Şu an bütün branch'ler aynı listeyi kullanıyor.

### 15.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti**; T16 ekip onayı bekleniyor |
| `main`'deki tüm testler (görüntü tanıma dahil) | **218/218 geçti** |
| Feature branch'leri | Dördü de `main`'in son hâline eşitlendi; aynı `requirements.txt`'i kullanıyor |

---

## 16. Ekip için güncelleme sayfası (29 Kasım 2026)

§15.3'teki adımların her ekip üyesine kolayca iletilmesi için tek sayfalık bir belge hazırlandı: **"FridgeMind — Ekip için güncelleme adımları"** (Claude Docs sayfası: https://claude.ai/artifact/5g9p1LVB1Sn1Cw6NJfcqo9). Sayfa başlangıçta yalnız 4. kişiye açıktır; ekip üyelerinin açabilmesi için sayfanın Paylaş (Share) menüsünden erişim verilmesi gerekir.

Sayfanın içeriği:

| Bölüm | İçerik |
|---|---|
| Herkes için ortak adımlar | Yarım işi kaydetme (`git status`, `git stash`); kendi branch'inde `git pull` ve `f47af1a8` kontrolü; macOS ve Windows için sanal ortam kurma/etkinleştirme ve `pip install -r requirements.txt`; `pip check`, `pytest` (218 test) ve uygulamayı açarak kontrol; kabul testleri için onayın 4. kişiye bildirilmesi (`docs/kabul_testleri/README.md` dosyası çakışma olmasın diye tek kişi tarafından işaretlenir) |
| 1. kişi (görüntü tanıma) | `fridgemind/requirements.txt`'in kaldırılması, `weights/` klasörü, yeni hata sınıfları (§13), Pillow 12.3.0; Windows kurulum adımlarını deneme ricası |
| 2. kişi (envanter) | Fotoğrafın parmak izi özelliği (`photo_uploads`, `DuplicatePhotoError`, `is_photo_saved`, §11); mevcut veritabanının tabloyu `init_db` ile kendiliğinden alması; tabloyu silmeme ricası |
| 3. kişi (tarif motoru) | Kodunda değişiklik olmadığı; yalnız ortak adımlar |
| Sorun çıkarsa | `git pull` çakışması, yerel değişikliklerin üzerine yazılma uyarısı, PowerShell betik engeli ve eksik test durumunda ne yapılacağı |

Bu notların eklendiği gönderimde feature branch'leri yine `main`'in son hâline ileri sarıldı (§15.2).

### 16.1 Ekip onayı

Dört ekip üyesi final kabul testlerinin sonuçlarını (`docs/kabul_testleri/README.md`) onayladı. Onaylar ekip üyeleri tarafından 4. kişiye bildirildi; dosyada çakışma olmaması için onay tablosu 4. kişi tarafından işaretlendi (29 Kasım 2026). Böylece T16'nın son maddesi de tamamlandı ve **T01–T16 final kabul testlerinin hepsi kapandı.**

| Kişi | Rol | Onay |
|---|---|---|
| 1. kişi | Görüntü tanıma | ☑ |
| 2. kişi | Envanter | ☑ |
| 3. kişi | Tarif motoru | ☑ |
| 4. kişi | Arayüz ve analiz | ☑ |

### 16.2 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **218/218 geçti** |
| Feature branch'leri | Bu notların eklendiği gönderimde `main`'in son hâline ileri sarıldı |

---

## 17. Sunum sayfası: ekip görevleri ve yapılanlar (29 Kasım 2026)

Hocaya yapılacak sunum için, dört kişinin el kitapçığındaki görevlerini, yaptıklarını ve sunumda özellikle anlatılması gereken noktaları bir arada gösteren bir sayfa hazırlandı: **"FridgeMind 2.0 — Sunum: ekip görevleri ve yapılanlar"** (Claude Docs sayfası: https://claude.ai/artifact/9pToTst6ANDSmNUpddnfVn). Sayfa başlangıçta yalnız 4. kişiye açıktır; ekibin açabilmesi için Paylaş menüsünden erişim verilmesi gerekir. Sayfa yalnız yapılan işleri anlatır; kalan işler ayrıca takip edilmektedir.

### 17.1 İçerik

| Bölüm | İçerik |
|---|---|
| Sistem nasıl çalışıyor | Modülleri, sorumlu kişileri ve veri akışını gösteren diyagram (fotoğraf → görüntü tanıma → kullanıcı onayı → envanter → tarif motoru / analiz; manuel ekleme → envanter). Ana mesaj: kullanıcı onaylamadan hiçbir şey envantere yazılmaz. |
| 1. kişi — Görüntü tanıma | Kendi veri setiyle iki aşamada eğitilen YOLO11n (9 sınıf, 8.963 görüntü, CPU'da yaklaşık 31,2 saat); V2'nin seçilme gerekçesi (mAP@50 %26,0 → %41,6, recall %24,7 → %46,3, precision %67,1 → %36,1); `detect_ingredients` adımları; hata sınıfları; 37 test |
| 2. kişi — Envanter | `Ingredient` / `Inventory` sınıfları; SQLite şeması ve CHECK kısıtları; doğrulama kuralları; atomik işlemler ve rollback; ortak API; migration; `normalize_name`; fotoğraf parmak izi; 47 test |
| 3. kişi — Tarif motoru | 28 tariflik veri kümesi; `match_ratio` ve `priority_score` formülleri; dört adımlı sıralama kuralı; döngü ve küme (set) karşılaştırması (20.000 tarifte 63,75 ms → 20,82 ms); 76 test |
| 4. kişi — Arayüz ve analiz | Dört sekmeli, üç dilli Streamlit arayüzü; fotoğraf onay formu; analiz ve Altair grafikleri; hata yönetimi; 58 test; entegrasyon ve ortam işleri |
| Ekip olarak | Git iş akışı, ortak sözleşme (V3), sanal ortam, T01–T16 kabul testleri, 218 testin kişilere dağılımı, sürüm sabitlemenin gerekçesi olan iki gerçek olay (§7.2, §8.3) |
| Sunumda öne çıkarılacaklar | Her kişi için tek cümlelik ana mesaj ve hocaya gösterilebilecek kanıt/demo tablosu |

Her kişi bölümü üç kısımdan oluşur: el kitapçığındaki görevler (Proje El Kitapçığı, "Dört kişilik görev dağılımı"), yapılanlar ve "Hocaya vurgulanacaklar".

### 17.2 Kaynaklar ve doğruluk

- Sayılar ve açıklamalar ekip üyelerinin kendi belgelerinden alındı: `README_CV.md`, `README_ENVANTER.md`, `RECIPE_ENGINE.md`, `SCORING.md`, `BENCHMARK.md`.
- Test sayıları `python -m pytest --collect-only` ile dosya bazında sayıldı (toplam 218: 1. kişi 37, 2. kişi 47, 3. kişi 76, 4. kişi 58).
- Model metriklerinin olumsuz yönleri (V2'de precision düşüşü; domates %0,98 ve yumurta %2,83 mAP@50) gizlenmeden yazıldı ve kullanıcı onayının neden zorunlu olduğunun gerekçesi olarak sunuldu.
- El kitapçığında 4. kişiye verilen ama projede yapılmayan maddeler (CSV dışa aktarma; threading, socket gibi ileri konuların uygulanması) sayfada yer almaz.

### 17.3 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **218/218 geçti** |
| Sunum sayfası | Hazır; bu notların eklendiği gönderimde feature branch'leri `main`'in son hâline ileri sarıldı |

---

## 18. Malzeme ve tarif adlarının seçilen dilde gösterilmesi (29 Kasım 2026)

### 18.1 Sorun

- **Malzeme adı alanları:** manuel ekleme formunun ipucu her dilde "(İngilizce, küçük harf — örn. tomato, egg, milk)" diyordu ve kullanıcıdan İngilizce ad bekliyordu. Türkçe arayüzde "domates" yazılırsa malzeme veritabanına "domates" olarak gidiyordu; tarif motoru bu adı tanımadığı için tarif önerilmiyordu. Fotoğraf onay ve düzenleme formlarında da ad İngilizce görünüyordu ("milk", "egg").
- **Tarif adları:** 3. kişinin `data/recipes.json` dosyasındaki adlar ("Eggs with Tomato", "Omelette") her dilde İngilizce görünüyordu.
- Sözlükte tariflerde kullanılan mercimek ve mantar ile görüntü tanıma modelinin tanıdığı brokoli yoktu.

### 18.2 Çözüm

Veritabanında malzeme adları İngilizce anahtar olarak kalıyor (görüntü tanıma ve tarif motoru bu adlarla çalışıyor, §1); yalnız ekrandaki gösterim ve kullanıcının yazdığı ad seçilen dile göre işleniyor. Değişiklikler yalnız 4. kişinin dosyalarında; `recipes.json` değiştirilmedi.

| Değişiklik | Ayrıntı |
|---|---|
| `ingredient_key()` (`translations.py`) | Ekranda yazılan adı veritabanı anahtarına çevirir: "Domates" → `tomato`, "Ei" → `egg`. Önce seçili dilde, sonra İngilizce ve diğer dillerde arar (dil değiştirildiğinde formda kalan eski dildeki ad da tanınır). Türkçede İ/I doğru küçültülür ("ISPANAK" → `spinach`). Sözlükte olmayan ad (ör. "kinoa") küçük harfle olduğu gibi kaydedilir. |
| İpucu ve örnek | Türkçe: "(Türkçe, küçük harf — örn. domates, yumurta, süt)", örnek `domates`; İngilizce: "tomato, egg, milk"; Almanca: "tomate, ei, milch". |
| Üç form | Manuel ekleme, fotoğraf onay ve düzenleme formlarında ad seçilen dilde gösteriliyor ve kaydedilirken `ingredient_key()` ile anahtara çevriliyor. |
| Sözlük | Mercimek (`lentil`), mantar (`mushroom`), brokoli (`broccoli`) üç dilde eklendi. |
| `translate_recipe()` ve `RECIPE_NAMES` | 28 tarifin Türkçe ve Almanca adları (ör. Eggs with Tomato → Domatesli yumurta / Eier mit Tomaten; Lentil Soup → Mercimek çorbası / Linsensuppe). Anahtar tarifin İngilizce adı; çevirisi olmayan yeni bir tarif İngilizce gösterilir. Tarif önerilerindeki başlıklar bu fonksiyonla gösteriliyor. |

Tarif adımları (`instructions`) `recipes.json`'da İngilizce yazılı olduğu için İngilizce gösterilmeye devam ediyordu; sonradan onlar da çevrildi (§19).

### 18.3 Doğrulama

- `tests/test_app.py`'ye 22 test eklendi:
  - üç dilde manuel ekleme (Türkçe "Domates", "Soğan", "ISPANAK", "İncir"; Almanca "Tomate", "ei", "Milch"; sözlükte olmayan "kinoa"),
  - ipucu ve örneğin dili,
  - fotoğraf onay formunda Türkçe adların görünmesi ve İngilizce anahtarla kaydedilmesi,
  - düzenleme formunda çevrilmiş ad ve Almanca adla yeniden adlandırma,
  - tarif adlarının üç dilde gösterilmesi,
  - gerçek `recipes.json`'daki her tarifin Türkçe ve Almanca adının bulunması,
  - çevirisi olmayan tarif adının olduğu gibi kalması.
- `main`'deki testlerin hepsi geçti: **240/240**.
- Gerçek modüllerle, ayrı bir geçici veritabanında denendi: Türkçe "Domates" ve "Yumurta" `tomato` ve `egg` olarak kaydedildi; tarif önerileri Türkçede "Domatesli yumurta, Menemen, Omlet…", Almancada "Eier mit Tomaten, Menemen, Omelett…" olarak göründü.

### 18.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **240/240 geçti** |
| Malzeme ve tarif adları | Türkçe, İngilizce ve Almanca gösteriliyor; veritabanında İngilizce anahtar |

---

## 19. Tarif adımlarının çevrilmesi ve sunum sayfasının güncellenmesi (29 Kasım 2026)

### 19.1 Tarif adımları

Tarif açıldığında görünen adımlar (`recipes.json`'daki `instructions`) seçilen dilde gösteriliyor. `recipes.json` (3. kişi) değiştirilmedi; çeviriler 4. kişinin `translations.py` dosyasında.

- **`RECIPE_STEPS`:** 28 tarifin 56 adımının Türkçe ve Almanca karşılıkları; anahtar tarifin İngilizce adı, adımlar `recipes.json`'daki sırayla.
  - Örnek, Eggs with Tomato: "1. Domatesi tavada pişirin, 2. Yumurtaları kırıp pişirin" / "1. Die Tomate in der Pfanne garen, 2. Die Eier aufschlagen und stocken lassen".
- **`translate_steps(recipe_name, steps)`:** çeviri yoksa ya da çevirideki adım sayısı `recipes.json`'daki adım sayısıyla tutmazsa adımlar İngilizce gösterilir. Tarif sonradan değiştirilirse eskimiş bir çeviri yanlış tarif anlatmaz.
- **`app.py`:** tarif adımları `translate_steps` ile gösteriliyor.

Commit: `26cbc0f2` (birleştirme: `b665e936`).

**Doğrulama:**
- `tests/test_app.py`'ye 5 test eklendi: gerçek `recipes.json`'daki her tarif için Türkçe ve Almanca adım sayısının tutması, adımların üç dilde gösterilmesi, adım sayısı tutmayan ve çevirisi olmayan tarifte İngilizceye dönülmesi.
- `main`'deki testlerin hepsi geçti: **245/245** (1. kişi 37, 2. kişi 47, 3. kişi 76, 4. kişi 85).
- Gerçek tariflerle, ayrı bir geçici veritabanında üç dilde denendi; ilk öneri Türkçede "Domatesli yumurta" ve "1. Domatesi tavada pişirin…", Almancada "Eier mit Tomaten" ve "1. Die Tomate in der Pfanne garen…" olarak göründü.

### 19.2 Sunum sayfasının güncellenmesi

§17'deki sunum sayfası güncellendi:
- Test sayıları: toplam 218 → 245; 4. kişinin testleri 58 → 85 (4. kişi bölümü, "Ekip olarak" bölümü ve özet tablo).
- 4. kişi bölümüne çok dilli içerik eklendi: malzeme adları, 28 tarifin adı ve 56 tarif adımı seçilen dilde; kullanıcı malzeme adını kendi dilinde yazıyor, veritabanına İngilizce anahtar gidiyor.
- "Hocaya vurgulanacaklar" bölümüne "Çok dilli veri, tek anahtar" maddesi eklendi.

### 19.3 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **245/245 geçti** |
| Çok dilli içerik | Arayüz metinleri, malzeme adları, tarif adları ve tarif adımları Türkçe, İngilizce ve Almanca |
| Sunum sayfası | Güncel sayılarla güncellendi |

---

## 20. Tarif veri kümesinin 100 tarife genişletilmesi (29 Kasım 2026)

### 20.1 Neden

Uygulama Türkçe, İngilizce ve Almanca kullanılabildiği hâlde tarif listesi 28 genel tariften (omlet, makarna, pilav gibi) oluşuyordu. Üç dilin konuşulduğu mutfakları temsil etmek ve daha çeşitli öneriler sunmak için veri kümesi Türk, İngiliz ve Alman mutfağından tariflerle genişletildi. Ayrıca görüntü tanıma modelinin tanıdığı elma, muz ve brokoli hiçbir tarifte geçmediği için fotoğraftan tanınsalar bile öneri getirmiyorlardı.

### 20.2 Yapılan

**3. kişi (`feature/recipe-engine`), commit `9f1828d8`:**
- `data/recipes.json`: 72 yeni tarif (id 29–100); mevcut 28 tarifin hiçbir satırı değişmedi.

| Mutfak | id | Örnekler |
|---|---|---|
| Türk | 29–52 | Ezogelin çorbası, Mercimek köftesi, Köfte, İmam bayıldı, Karnıyarık, Kuru fasulye, Çılbır, Cacık, Sütlaç, Lahana sarması, Mücver, Tas kebabı |
| İngiliz | 53–76 | Cottage Pie, Bangers and Mash, Full English Breakfast, Fish and Chips, Yorkshire Pudding, Scones, Apple Crumble, Banana Bread, Kedgeree |
| Alman | 77–100 | Kartoffelsalat, Kartoffelpuffer, Käsespätzle, Bratwurst mit Sauerkraut, Gulaschsuppe, Flammkuchen, Apfelkuchen, Kaiserschmarrn, Frikadellen, Semmelknödel |

- **Malzeme adları 17'den 37'ye çıktı.** Yeni 20 ad: apple, banana, bean, beef, broccoli, bulgur, cabbage, chickpea, cream, cucumber, eggplant, fish, leek, lemon, pea, sausage, spinach, sugar, yogurt, zucchini. Görüntü tanıma modelinin tanıdığı 9 sınıfın hepsi artık en az bir tarifte geçiyor.
- `tests/test_recipe_engine.py`: tarif sayısı kontrolü 28 → 100; standart malzeme listesi 37 ada güncellendi.
- `RECIPE_ENGINE.md`: malzeme listesi ve açıklama güncellendi.
- Öneri algoritması ve puanlama kuralları (`SCORING.md`) değişmedi.

**4. kişi (`feature/ui-analytics`), commit `d74fec20`:**
- `translations.py`: 72 yeni tarifin Türkçe ve Almanca adları ve 144 yeni adımı (toplam 100 tarif, 200 adım); sözlüğe 8 yeni malzeme üç dilde (bulgur, nohut, fasulye, sosis, lahana, krema, bezelye, pırasa; diğer 12 yeni ad sözlükte zaten vardı).
- **Eş anlamlılar (`INGREDIENT_SYNONYMS`):** kullanıcının doğal olarak yazabileceği adlar da tanınıyor: Türkçe "kıyma", "dana eti", "kuru fasulye"; İngilizce "mince", "minced beef", "ground beef"; Almanca "Hackfleisch" ve tekil "Bohne", "Erbse", "Kichererbse", "Linse". Bu adlar ekranda gösterilmiyor, yalnız tanınıyor.
- `tests/test_app.py`: eş anlamlılar ve yeni malzemeler için 6 durum eklendi.

Birleştirme: `main`'e önce 3. kişinin, sonra 4. kişinin değişikliği birleştirildi.

### 20.3 Doğrulama

- Veri tutarlılığı script'le kontrol edildi: id'ler 29–100 arasında tekrarsız ve eksiksiz, adlar mevcut tariflerle çakışmıyor, her mutfaktan 24 tarif, üç dildeki adım sayıları eşit, her malzemenin üç dilde karşılığı var, bir tarifte aynı malzeme iki kez geçmiyor.
- `main`'deki testlerin hepsi geçti: **251/251** (1. kişi 37, 2. kişi 47, 3. kişi 76, 4. kişi 91). Bunlar arasında 100 tarifin her birinin Türkçe ve Almanca adı ve adımları olduğunu kontrol eden testler de var.
- Gerçek modüllerle, ayrı bir geçici veritabanında denendi:

| Dil | Girilen malzemeler | Kaydedilen | Tam eşleşen tarif |
|---|---|---|---|
| Türkçe | yoğurt, salatalık, sarımsak | `yogurt`, `cucumber`, `garlic` | Cacık |
| Türkçe | muz, un, yumurta, tereyağı, şeker | `banana`, `flour`, `egg`, `butter`, `sugar` | Muzlu kek |
| Almanca | Hackfleisch, Zwiebel, Ei, Brot | `beef`, `onion`, `egg`, `bread` | Eier mit Zwiebeln, Türkische Hackfleischbällchen, Frikadellen |

- Tarif adımları ve çeviriler kısa ve genel tutuldu; bir yemek kitabı kadar ayrıntılı değildir. Türkçe ve Almanca çevirilerin bir ekip üyesi tarafından gözden geçirilmesi önerilir.

### 20.4 Sunum sayfası

Sunum sayfası (§17) güncellendi:
- **3. kişi bölümü:** 100 tarif ve 37 malzeme; "Üç mutfak, üç dil" maddesi.
- **4. kişi bölümü:** 100 tarifin adları, 200 adım, eş anlamlılar; 91 test.
- **Test sayıları:** toplam 251.
- **Diyagram:** 3. kişinin kutusunda "100 tarif".

### 20.5 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **251/251 geçti** |
| Tarif veri kümesi | 100 tarif (28 genel, 24 Türk, 24 İngiliz, 24 Alman), 37 malzeme adı, üç dilde |

---

## 21. Dil seçimi ekranı, sol menü ve menü renkleri (29 Kasım 2026)

### 21.1 Değişiklik

| Önce | Sonra |
|---|---|
| Uygulama doğrudan Türkçe açılıyor, dil kenar çubuğundan değiştiriliyordu | İlk açılışta yalnız uygulama adı, üç dilde "Dil seçin · Choose your language · Sprache wählen" başlığı ve üç düğme (🇹🇷 Türkçe, 🇬🇧 English, 🇩🇪 Deutsch) görünüyor; dil seçilmeden hiçbir sayfa açılmıyor |
| Sayfa başında dört sekme | Sol menüde "Menü" başlığı altında Fotoğraf, Envanter, Tarif önerileri, Analiz düğmeleri; açık sayfanın düğmesi vurgulu |
| Her açılışta dört sekmenin içeriği birlikte hesaplanıyordu | Yalnız açık sayfa çiziliyor |
| Açık yeşil kenar çubuğu | Açık temada koyu yeşil menü (`#1E3D30`), açık renk yazı; koyu temada içerikten bir ton koyu menü |

- Dil, kenar çubuğunun altından sonradan da değiştirilebiliyor; seçili sayfa korunuyor.
- **Renk kontrastı:** menü yazısı ile koyu yeşil zemin arası 10,8:1; aktif düğmenin beyaz yazısı ile düğme rengi (`#2E8B60`) arası 4,2:1. Koyu temada daha açık bir yeşil (3,15:1) okunurluğu düşürdüğü için iki temada da aynı yeşil kullanıldı.
- **Değişen dosyalar:** `app.py` (dil ekranı, menü, sayfa seçimi), `.streamlit/config.toml` (menü renkleri), `translations.py` (`menu_label`).

Commit: `4785be60`.

### 21.2 Doğrulama

- **Arayüz testleri:** sekmeler kalktığı için 23 test doğru sayfayı açacak şekilde güncellendi (test yardımcısı `run_app(lang, page)` ve menü düğmesiyle sayfa değiştiren `go_to`). 5 yeni test eklendi:
  - dil seçilmeden hiçbir sayfanın açılmaması,
  - her dil düğmesinin uygulamayı o dilde açması (3 parametre),
  - menü düğmelerinin sayfayı değiştirmesi ve yalnız açık sayfanın düğmesinin vurgulanması.
- **Toplam:** `main`'deki testlerin hepsi geçti, **256/256** (1. kişi 37, 2. kişi 47, 3. kişi 76, 4. kişi 96).
- **Görsel kontrol:** dil ekranı ve sayfalar, örnek verili geçici bir kopyada açık ve koyu temada ekran görüntüleriyle kontrol edildi.
- **Kabul testi script'leri:** `docs/kabul_testleri/scriptler/` altındaki Playwright script'leri eski sekme düzenine göre yazılmıştı. §12'deki sonuçlar ve ekran görüntüleri o günün kanıtı olarak geçerlidir, ancak script'ler yeni arayüzde olduğu gibi yeniden çalışmaz.

### 21.3 Sunum sayfası

Sunum sayfası (§17) güncellendi:
- 4. kişi bölümünde "dört sekme" yerine dil seçimi ekranı ve sol menüden açılan dört sayfa yazıyor.
- Test sayıları: 4. kişi 96, toplam 256.
- Özet tablodaki demo akışı "dil seçimi → fotoğraf → onay → envanter → tarif → analiz grafikleri" oldu.

### 21.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **256/256 geçti** |
| Arayüz | Dil seçimi ekranı, sol menüden dört sayfa, koyu yeşil menü |

---

## 22. Eski kayıtlardaki malzeme adlarının düzeltilmesi (29 Kasım 2026)

### 22.1 Sorun

İngilizce seçiliyken Envanter sayfasında "domates" ve "ege" adları görünüyordu. Geliştirme veritabanı (`data/fridgemind.db`) incelendiğinde dört malzemeden üçünün eski kayıt olduğu görüldü:

| id | Kayıtlı ad | Miktar | Eklenme | Sebep |
|---|---|---|---|---|
| 2 | `domates` | 4,9 kg | 31 Ekim | Malzeme adının seçilen dilde yazılabildiği özellikten (§18) önce Türkçe yazıldığı gibi kaydedilmiş |
| 3 | `ege` | 5 adet | 31 Ekim | "egg" yazılırken yapılmış bir yazım hatası |
| 4 | `domates` | 1 g | 29 Kasım | §18'den önce Türkçe kaydedilmiş |
| 5 | `egg` | 3 adet | 29 Kasım | Doğru (yeni özellikle kaydedilmiş) |

Sorun yalnız görünümde değildi: tarif motoru veritabanındaki adları kullandığı için `domates` ve `ege` kayıtları hiçbir tarifle eşleşmiyordu. 2 numaralı kayıttan yapılmış bir tüketim olayında da ad `domates` olarak duruyordu.

### 22.2 Veri düzeltmesi

4. kişinin onayıyla, geliştirme veritabanında:
- Önce yedek alındı: `data/fridgemind.db.bak-20261129-143159` (`.gitignore` kapsamında, depoya girmez).
- Kayıtlar 2. kişinin `update_ingredient` fonksiyonuyla yeniden adlandırıldı: id 2 ve 4 `domates` → `tomato`, id 3 `ege` → `egg`. Miktarlar ve tarihler değişmedi; kayıtların son kullanma tarihleri farklı olduğu için tekil kayıt kuralıyla çakışma olmadı.
- Tüketim olayındaki ad, envanter API'sinde bunu yapan bir fonksiyon olmadığı için tek satırlık bir SQL güncellemesiyle `tomato` yapıldı.

Bu düzeltme yalnız yerel geliştirme veritabanında yapıldı; veritabanı dosyası depoya eklenmez. Ekip üyelerinin kendi veritabanlarında benzer eski kayıtlar varsa Envanter sayfasındaki düzenleme formundan düzeltilebilir.

### 22.3 Kod önlemi

`translations.py` içindeki `translate_ingredient`: kayıtlı ad İngilizce anahtar değil de herhangi bir dildeki bir malzeme adı ya da eş anlamlıysa (ör. eski bir kayıttaki "domates"), önce anahtarına çevrilip seçili dilde gösteriliyor: İngilizcede "tomato", Almancada "Tomate". Tanınmayan ad (ör. "ege") olduğu gibi gösteriliyor; yazım hataları otomatik tahmin edilmiyor. Bu önlem yalnız görünümü düzeltir; tarif eşleşmesi için kaydın yine anahtarla saklanması gerekir (§22.2).

Commit: `30faf14f` (birleştirme: `2bce444e`).

### 22.4 Doğrulama

- Düzeltmeden sonra veritabanında dört kayıt da anahtarla (`tomato`, `egg`) saklanıyor; tüketim olayı `tomato`.
- `tests/test_app.py`: Türkçe kaydedilmiş eski bir adın İngilizce, Almanca ve Türkçe arayüzde doğru gösterildiğini ve tanınmayan adın değişmediğini kontrol eden test eklendi (3 parametre).
- `main`'deki testlerin hepsi geçti: **259/259** (1. kişi 37, 2. kişi 47, 3. kişi 76, 4. kişi 99).
- Düzeltilen üç kaydın son kullanma tarihi geçmiş olduğu için Analiz sayfasında "Tarihi geçmiş malzemeler" altında görünür ve tarif önerilerinde sayılmaz (§3, madde 4.9; `SCORING.md`).

### 22.5 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **259/259 geçti** |
| Geliştirme veritabanı | Bütün malzeme adları İngilizce anahtar; yedek alındı |

---

## 23. Ayrıntılı ve süreli tarif adımları (29 Kasım 2026)

### 23.1 Kontrol

100 tarifin adımları incelendi:
- Her tarifte yalnız 2 kısa adım vardı (ör. Omelette: "Whisk the eggs and milk", "Cook both sides in a pan").
- Hiçbir adımda süre, ısı ya da pişmenin nasıl anlaşılacağı yazmıyordu; süre yalnız tarifin toplamı olarak (`preparation_minutes`) vardı.
- Bazı tarifler eksik anlatılıyordu; ör. "Chicken Rice" pilavın pişirilmesini anlatmıyordu.

### 23.2 Yapılan

**Adımlar:** her tarif 3–4 ayrıntılı adıma çıkarıldı (toplam 383 adım; 17 tarifte 3, 83 tarifte 4 adım). Adımlarda ısı (kısık/orta/yüksek ateş), fırın derecesi (ör. 180 °C, 200 °C) ve bitme işareti ("altın rengi olana kadar", "kürdan temiz çıkana kadar") yazıyor. Adımlar İngilizce, Türkçe ve Almanca.

**Süreler:** her adımın süresi yeni bir alanda, `step_minutes` içinde tutuluyor; tarifin `preparation_minutes` değeri adım sürelerinin toplamı. Süre metnin içine değil ayrı alana yazıldı; böylece üç dilde aynı sayı gösteriliyor ve çeviride kaybolmuyor. 47 tarifin toplam süresi değişmedi; diğerleri en çok ±12 dakika değişti (ör. Roasted Potatoes with Onion 35 → 47 dakika, çünkü fırının ısınması da hesaba katıldı). Hazırlama süresi eşit puanlı tarifleri sıralamada kullanıldığı için (`SCORING.md`, kural 3) bazı tariflerin sırası değişebilir.

Örnek, Domatesli yumurta (toplam 12 dk):
1. Domatesi küçük küpler hâlinde doğrayın (3 dk)
2. Domatesi biraz yağda yumuşayana kadar pişirin (5 dk)
3. Yumurtaları kırın ve kısık ateşte pişene kadar bekleyin (4 dk)

**3. kişi (`feature/recipe-engine`), commit `92347b5c`:**
- `data/recipes.json`: yeni İngilizce adımlar, `step_minutes`, güncellenen `preparation_minutes`.
- `recipe_engine.py`: `step_minutes` isteğe bağlı alan olarak doğrulanıyor (varsa adım başına bir pozitif tam sayı); hatalıysa `ValueError`.
- `tests/test_recipe_engine.py`: 8 yeni test (gerçek tariflerde en az 3 adım, adım sayısı kadar süre ve sürelerin toplamının hazırlama süresine eşitliği; hatalı `step_minutes` değerlerinin reddi; alanın isteğe bağlı olması).
- `SCORING.md`, `RECIPE_ENGINE.md`: yeni alan açıklandı.

**4. kişi (`feature/ui-analytics`):**
- `translations.py`: `RECIPE_STEPS` 100 tarifin yeni Türkçe ve Almanca adımlarıyla yeniden oluşturuldu.
- `app.py`: `step_minutes` varsa her adımın yanında süre gri renkte gösteriliyor ("(3 dk)", "(3 min)", "(3 Min.)"); süre bilgisi olmayan tarifte adımlar süresiz gösteriliyor.
- `tests/test_app.py`: adımların üç dilde süreleriyle gösterilmesi ve süresiz tarif için testler.

Birleştirme: `main`'e önce 3. kişinin, sonra 4. kişinin değişikliği birleştirildi.

### 23.3 Doğrulama

- Veri script'le kontrol edildi: 100 tarifin her biri bir kez yazılmış, adları `recipes.json` ile birebir; her adımın pozitif süresi ve üç dilde metni var; tarif başına 3–4 adım.
- `main`'deki testlerin hepsi geçti: **268/268** (1. kişi 37, 2. kişi 47, 3. kişi 84, 4. kişi 100).
- Gerçek tarif dosyasıyla Türkçe arayüzde denendi: Domatesli yumurtanın üç adımı süreleriyle gösterildi; hazırlama süresi (12 dk) adımların toplamına eşit.
- Adımlar ve süreler ev mutfağına uygun, makul değerler olarak yazıldı; ölçülerek bulunmuş süreler değildir. Bir ekip üyesi tarafından gözden geçirilmesi önerilir.

### 23.4 Sunum sayfası

Sunum sayfası (§17) güncellendi: 3. kişi bölümüne ayrıntılı ve süreli adımlar ve `step_minutes` alanı; 4. kişi bölümüne 383 adım ve adımların yanındaki süre; test sayıları (3. kişi 84, 4. kişi 100, toplam 268).

### 23.5 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **268/268 geçti** |
| Tarif adımları | 100 tarif, 383 ayrıntılı adım, her adımın süresi; üç dilde |

---

## 24. Analiz sayfasının kontrolü ve iyileştirilmesi (29 Kasım 2026)

### 24.1 Kontrol

Analiz sayfası, geliştirme veritabanındaki gerçek verilerle (4 malzeme, 1 tüketim olayı, israf yok) Streamlit'in test aracıyla ve çalışan uygulamada ekran görüntüleriyle kontrol edildi. Hata yoktu ve bütün sayılar veritabanıyla tutuyordu: yarın dolacak yumurta "Yakında sona erecek", tarihi geçmiş üç kayıt "Tarihi geçmiş" tablosunda; 1 tüketim, 0 israf; 0,1 kg domates tüketimi özet, grafik ve dönemsel görünümde.

Hata olmayan ama iyileştirilebilecek beş nokta bulundu:

| # | Durum |
|---|---|
| 1 | Haftalık görünümde yalnız haftanın başladığı pazartesinin tarihi ("2026-11-23") yazıyordu; tüketim 29 Kasım'da olduğu için yanıltıcıydı |
| 2 | Dönemsel grafikte tek bir tarih olunca çubuk sayfanın yaklaşık yarısını kaplıyordu |
| 3 | İsraf kaydı yokken grafik alanının sağ yarısı boş kalıyordu |
| 4 | Dönemsel grafikte "Birim: kilogram" satırı ile grafik başlığı "Günlük (kilogram)" aynı bilgiyi tekrarlıyordu |
| 5 | Tarihler her dilde ISO biçiminde ("2026-11-30") gösteriliyordu |

### 24.2 Düzeltmeler

| # | Çözüm |
|---|---|
| 1 | Haftalık etiket: "23 Kas haftası" / "Week of 23 Nov" / "Woche ab 23. Nov."; grafikte ve tabloda aynı |
| 2 | 4 veya daha az tarih varken çubuk genişliği 48 piksel ile sınırlı; daha çok tarihte eskisi gibi |
| 3 | İsraf yoksa grafik yerine "İsraf nedenleri — İsraf kaydı yok."; tüketim yoksa "Tüketim kaydı yok." |
| 4 | Dönemsel grafikteki "Birim" satırı kaldırıldı; birim grafik başlığında |
| 5 | Türkçe ve Almanca "30.11.2026", İngilizce "30 Nov 2026"; grafik ekseninde kısa biçim ("29 Kas", "29 Nov", "29. Nov."). Analiz tablolarında ve envanter tablosunda geçerli |

- Tarihler veritabanında ISO biçiminde kalıyor; biçim yalnız ekranda değişiyor, diğer modüller etkilenmiyor.
- Grafik eksenindeki etiketler metin olduğu için alfabetik sıralansalar "1 Ara", "29 Kas"tan önce gelirdi; eksen sırası açıkça kronolojik verildi.
- **Değişen dosyalar:**
  - `translations.py`: `format_date`, `format_date_short`, `format_week` ve yeni metinler (`week_of`, `no_consumption_record`).
  - `analytics.py`: `period_chart`'a `date_label_fn` parametresi; kronolojik eksen sırası; çubuk genişliği sınırı.
  - `app.py`: tabloların ve grafiğin yeni biçimleri kullanması; boş grafik yazıları.
- Commit: `c2353f94` (birleştirme: `5f141631`).

### 24.3 Doğrulama

- 6 yeni test:
  - üç dilde tarih biçimleri ve geçersiz tarihin bozulmadan kalması,
  - envanter ve analiz tablolarında biçimlenmiş tarih,
  - haftalık tabloda hafta etiketi ve israf yokken çıkan yazı,
  - dönemsel grafikte kronolojik sıra ve çubuk genişliği sınırı.
- `main`'deki testlerin hepsi geçti: **274/274** (1. kişi 37, 2. kişi 47, 3. kişi 84, 4. kişi 106).
- Geliştiricinin verisine benzer bir önizleme kopyasında Analiz sayfasının günlük ve haftalık görünümü ekran görüntüleriyle kontrol edildi.

### 24.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **274/274 geçti** |
| Analiz sayfası | Hata yok; tarih biçimi, hafta etiketi, çubuk genişliği ve boş grafik yazıları düzeltildi |

---

## 25. Tercihler sayfası: diyet, alerjiler, sevilmeyen malzemeler (29 Kasım 2026)

### 25.1 Amaç

Tarif önerileri yalnız eldeki malzemelere göre yapılıyordu. Kullanıcının diyetini, alerjilerini ve sevmediği malzemeleri dikkate almak için yeni bir **Tercihler** sayfası eklendi; tarif önerileri bu tercihlere göre süzülüyor.

**Kabul kriteri:**
- Alerjiye "fıstık" eklenince fıstıklı hiçbir tarif önerilerde görünmez.
- Diyet "vegan" yapılınca yumurtalı ve sütlü tarifler kaybolur.
- Uygulama kapatılıp açılınca tercihler yerinde durur.

### 25.2 Veri: yeni tablolar

`database/schema.sql`'e `CREATE TABLE IF NOT EXISTS` ile iki tablo eklendi. Şema dosyası 2. kişinin sorumluluğunda olduğu için değişiklik onun branch'inde (`feature/inventory`) commit'lendi.

| Tablo | İçerik |
|---|---|
| `user_preferences` | Tek satırlık tablo (`id = 1` kısıtı). `diet`: hepsi, vejetaryen, vegan veya pesketaryen (varsayılan: hepsi). `servings`: 1–12 (varsayılan: 2) |
| `preference_ingredients` | Alerjiler ve sevilmeyen malzemeler. `kind`: alerji veya sevilmeyen. Aynı malzeme aynı türde bir kez tutulur (`UNIQUE(name, kind)`) |

- Mevcut bir veritabanı, uygulama açılırken `init_db` çağrıldığında yeni tabloları alıyor; eski veri değişmiyor. Bu bir testle doğrulandı (eski veritabanı → `init_db` iki kez → tablolar var, eski malzeme kaydı aynı).
- `photo_uploads` tablosuna ve mevcut tabloların kolonlarına dokunulmadı.

### 25.3 Modül: `fridgemind/preferences.py`

| Fonksiyon | Görev |
|---|---|
| `Preferences` | Veri sınıfı: `diet`, `servings`, `allergies` (küme), `dislikes` (küme) |
| `get_preferences()` | Kayıtlı tercihleri okur; kayıt yoksa varsayılanları döndürür |
| `save_preferences(diet, servings)` | Diyeti ve kişi sayısını kaydeder |
| `add_ingredient(name, kind)` / `remove_ingredient(name, kind)` | Alerji ya da sevilmeyen malzeme ekler/çıkarır; aynı malzeme ikinci kez eklenirse sessizce yoksayılır |
| `filter_recipes(recipes, prefs, include_disliked=False)` | (gösterilecek tarifler, gizlenen sayısı) döndürür |
| `recipe_diet(recipe)` / `fits_diet(recipe, diet)` | Tarifin uyduğu en kısıtlı diyet; tarif kullanıcının diyetine uyuyor mu |
| `scale_servings(recipe, servings)` | Porsiyon ve miktar bilgisi varsa miktarları orantılı ölçekler, yoksa tarifi değiştirmez |
| `normalize_term(text)` | Türkçe uyumlu küçük harf (I→ı, İ→i) ve boşluk temizliği |

**Süzme kuralları:**
- Alerjen içeren tarif **her zaman** çıkarılır.
- Sevilmeyen malzeme içeren tarif `include_disliked=False` ise çıkarılır.
- Diyet kontrolü: tarifte diyet etiketi varsa o kullanılır; yoksa `ET_URUNLERI`, `BALIK_URUNLERI` ve `HAYVANSAL_URUNLER` (süt, yumurta, peynir, bal vb.) anahtar kelime kümelerine bakılır. Vejetaryen: et ve balık yok; pesketaryen: et yok; vegan: hiçbir hayvansal ürün yok.

**Tasarım kararları:**
- **Hata türü:** hatalı girdide `PreferenceError` fırlatılıyor; bu, `models.py`'deki `ValidationError`'ın alt sınıfı. Düz `ValueError` kullanılmadı.
- **Ayrı normalleştirme fonksiyonu:** `models.py`'deki `normalize_name` Türkçe harfleri doğru çevirmiyor ("IRMIK" → "irmik"). Envanteri etkilememek için ona dokunulmadı; karşılaştırma tek bir yardımcıda (`normalize_term`) toplandı.
- **Kelime bazında eşleşme:** "tavuk göğsü" tavuk sayılıyor, ama "domates" et, "balkabağı" bal, "eggplant" yumurta sayılmıyor.
- **Üç dilde eşleşme:** tariflerdeki malzeme adları İngilizce anahtar ("egg"). Kullanıcının yazdığı ad, malzemenin Türkçe, İngilizce ve Almanca adlarıyla ve eş anlamlılarıyla karşılaştırılıyor; "yumurta", "egg" ve "Ei" aynı malzemeyi yakalıyor.
- **Tarif motoru değişmedi:** 3. kişinin fonksiyonlarının imzasına dokunulmadı. Öneriler `recommend_recipes`'ten sonra arayüzde `filter_recipes` ile süzülüyor.
- **Yeni paket eklenmedi.**

### 25.4 Arayüz

- **Tercihler sayfası** (sol menüde, Tarif önerileri ile Analiz arasında):
  - diyet seçimi ve kişi sayısı (1–12), "Kaydet" butonu ve başarı mesajı;
  - alerjiler ve sevilmeyen malzemeler için ayrı bölümler: metin kutusu, "Ekle" butonu, her malzemenin yanında "Sil" butonu. Boş ad eklenmek istenirse hata mesajı çıkıyor.
- **Tarif önerileri sayfası:**
  - Öneriler tercihlere göre süzülüyor; üstte "Tercihlerine göre N tarif gizlendi." bilgisi var.
  - "Sevmediklerimi de göster" kutusu sevilmeyen malzemeli tarifleri geri getiriyor; alerji filtresini etkilemiyor.
  - Uygun tariflerin hepsi gizlendiyse bunu belirten bir yazı çıkıyor.
- Bütün yeni metinler üç dilde (Türkçe, İngilizce, Almanca).
- README'ye "Tercihler sayfası" bölümü eklendi.

### 25.5 Doğrulama

- **41 yeni test:** `tests/test_preferences.py`'de 36, arayüz testlerinde 5.
  - Modül: varsayılan tercihler; kaydet-oku ve tek satır kalması; geçersiz diyet ve kişi sayısında `ValidationError`; boş ad ve geçersiz türde hata; aynı malzemeyi iki kez ekleme; silme; alerjen tarifin her durumda gizlenmesi; başka dilde yazılan alerji; `include_disliked`; dört diyet filtresi; gerçek tarif verisinde vegan süzme; diyet etiketinin önceliği; yanlış eşleşme olmaması; çok kelimeli ad; Türkçe büyük-küçük harf ("IRMIK" = "ırmık"); porsiyon ölçekleme; eski veritabanına tabloların eklenmesi; şema kısıtları.
  - Arayüz: diyeti ve kişi sayısını kaydedip uygulama yeniden açılınca görme; alerji ekleme ve silme; fıstık alerjisinin kutu işaretliyken de geçerli olması; veganın yumurtalı/sütlü tarifi gizlemesi; sevilmeyen tariflerin kutuyla geri gelmesi.
- `main`'deki testlerin hepsi geçti: **315/315** (1. kişi 37, 2. kişi 47, 3. kişi 84, 4. kişi 147).
- Ayrı bir önizleme kopyasında (geçici veritabanı, vegan, fıstık alerjisi, mantar sevilmeyen) iki sayfa ekran görüntüleriyle kontrol edildi; 100 tariften uygun olanların 79'u gizlendi, kalanlarda hayvansal ürün yoktu.
- **Not:** gerçek tarif verisinde fıstık geçmiyor; fıstık alerjisi testlerde örnek tariflerle denendi. Tariflerde porsiyon ve miktar bilgisi olmadığı için kişi sayısı şimdilik kaydediliyor ama önerileri değiştirmiyor; `scale_servings` bu bilgi eklendiğinde çalışacak.
- Commit'ler: `13519ab8` (tablolar, `feature/inventory`), `64a8304a` (modül, sayfa, testler, README); birleştirmeler: `6906cc37`, `4068dac8`.

### 25.6 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **315/315 geçti** |
| Tercihler sayfası | Kabul kriterinin üçü de sağlanıyor |

---

## 26. Tercihler sayfasının kontrolü ve düzeltmeler (29 Kasım 2026)

### 26.1 Kontrol

Tercihler sayfası iki yoldan kontrol edildi:
- **Eşleşme:** gerçek 100 tarifle, alerji ve sevilmeyen malzeme olarak 30'a yakın farklı yazım denendi (tekil/çoğul, üç dil, eş anlamlılar, genel adlar).
- **Arayüz:** ayrı bir önizleme kopyasında (geçici veritabanı) sayfa tarayıcıda Almanca ve Türkçe kullanıldı: boş ad ekleme, malzeme ekleme ve silme, kaydetme, dil değiştirme, tarif sayfasındaki bilgi ve kutu.

Geliştiricinin veritabanındaki tercihlere dokunulmadı.

### 26.2 Bulunan sorunlar ve çözümler

| # | Sorun | Çözüm |
|---|---|---|
| 1 | **Güvenlik açığı:** alerji çoğul ya da ekli yazılınca ("Eggs", "Eier", "Tomaten", "mantarlar") alerjen tarifler gizlenmiyordu; yalnız tekil yazım ("egg", "Ei", "yumurta") çalışıyordu | Yazılan ad malzeme anahtarına çevriliyor (`term_keys`): üç dildeki adlar, eş anlamlılar, `models.py`'deki çoğul sözlüğü ve birkaç ek ("lar", "ler", "es", "en", "er", "s", "n", "e"). Ek yalnız geriye kalan kök bilinen bir malzeme adıysa atılıyor; "nuts" gibi tanınmayan kelimeler kırpılmıyor. Artık "Eier" 37 yumurtalı tarifin hepsini gizliyor |
| 2 | Genel adlar ("et", "meat", "Fleisch") hiçbir tarifi gizlemiyordu | Bu adlar bütün et ürünlerini kapsıyor (dana, tavuk, sucuk); "balık", "fish", "Fisch" da aynı şekilde |
| 3 | Almanca "Eier" diye eklenen alerji Türkçe ekranda "eier" görünüyordu; aynı malzeme farklı dillerde iki kez eklenebiliyordu | Tanınan ad veri anahtarıyla kaydediliyor (`canonical_term`: "Eier", "yumurta" → `egg`); ekranda seçili dilde görünüyor ve tek kayıt kalıyor. Tanınmayan ad ("fıstık") ve genel adlar ("et") yazıldığı gibi kalıyor. Silme de aynı çeviriyi kullanıyor |
| 4 | "Sevmediklerimi de göster" kutusu sevilmeyen malzeme yokken de görünüyordu | Kutu yalnız sevilmeyen malzeme varken çıkıyor |
| 5 | Tek tarif gizlenince İngilizce ve Almancada çoğul yazıyordu ("1 recipes", "1 Rezepte") | Tekil mesaj eklendi ("1 recipe hidden…", "1 Rezept wurde…") |
| 6 | Kişi sayısının şu an önerileri değiştirmediği sayfada yazmıyordu | Alanın yardım metninde, tariflere porsiyon ve miktar bilgisi eklendiğinde miktarların ölçekleneceği yazıyor |

**Bilinen yan etki:** Almanca "Eis" (dondurma) yazılırsa sondaki "s" atılıp "Ei" (yumurta) sayılıyor. Alerjide fazladan gizlemek eksik gizlemekten daha güvenli olduğu için böyle bırakıldı.

Sorunsuz çalışanlar: boş ad eklemede hata mesajı, kaydetme mesajı, silme, diyet seçimi ve gizlenen tarif sayısı. Örnek: "Eier" alerjisi ve "Pilze" sevilmeyen olarak 39 tarif gizlendi; kutu işaretlenince 37'ye düştü ve yumurtalı tarifler gizli kaldı.

Commit: `e406f788` (birleştirme: `4b558656`).

### 26.3 Doğrulama

- **14 yeni test:**
  - çoğul ve ekli yazımla alerjinin tarifi gizlemesi (9 yazım: Eggs, Eier, Yumurtalar, Tomaten, domatesler, mushrooms, Pilze, Champignons, Äpfel),
  - genel "et" adının bütün et ürünlerini gizleyip domatesi gizlememesi,
  - ekin yalnız kök bilinen bir malzemeyse atılması,
  - adın anahtara çevrilmesi ve farklı dilde ikinci kez eklenmemesi,
  - başka dilde yazılan adla silme,
  - kutunun yalnız sevilmeyen malzeme varken görünmesi,
  - Almanca eklenen alerjinin Türkçe ekranda "yumurta" görünmesi.
- `main`'deki testlerin hepsi geçti: **329/329** (1. kişi 37, 2. kişi 47, 3. kişi 84, 4. kişi 161).

### 26.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **329/329 geçti** |
| Tercihler sayfası | Kabul kriterinin üçü de sağlanıyor; kontrolde bulunan sorunlar düzeltildi |

---

## 27. "Bunu pişirdim", favoriler ve Pişirdiklerim sayfası (29 Kasım 2026)

### 27.1 Amaç

Kullanıcı bir tarifi pişirdiğini işaretleyebilsin: tarifin malzemeleri envanterden düşülsün, pişirme geçmişi kaydedilsin, gerekirse geri alınabilsin ve Analiz sayfası bu veriyi kullansın. Tarifler favorilere de eklenebilsin.

**Kabul kriteri:**
- Envanterde 6 yumurta varken 2 yumurtalı tarif pişirilince 4 kalır; "Geri al" ile 6'ya döner.
- Analiz sayfasındaki grafik güncellenir.
- Uygulama yeniden açılınca geçmiş ve favoriler durur.

### 27.2 Ön koşul: tariflere miktar eklendi

`data/recipes.json`'daki 100 tarifte yalnız malzeme adları vardı, miktar yoktu; envanterden ne kadar düşüleceği bilinemiyordu. Geliştiricinin kararıyla her tarife iki alan eklendi:
- `servings`: 2 (tarif 2 kişilik).
- `quantities`: her malzeme için birimli miktar, örn. `"egg": {"amount": 2, "unit": "piece"}`. Birimler envanterle aynı (piece, g, kg, ml, l).

Ayrıntılar:
- Miktarlar ev mutfağı için yaklaşık değerler: önce malzeme başına bir varsayılan (örn. 2 yumurta, 200 ml süt, 150 g pirinç), sonra yaklaşık 60 tarifte tarife özgü değerler (örn. omletlerde 3 yumurta, kekte 200 g un). Ekmekte `piece` bir dilimdir.
- Görüntü tanımanın adetle saydığı malzemeler (yumurta, domates, patates, havuç, elma, muz, brokoli) tariflerde de adet olarak yazıldı.
- Dosya 3. kişinin sorumluluğunda olduğu için değişiklik onun branch'inde (`feature/recipe-engine`) yapıldı. `validate_recipes` bu alanları isteğe bağlı olarak doğruluyor (her malzeme bir kez, pozitif miktar, geçerli birim); fonksiyon imzaları ve sıralama değişmedi. 8 yeni test.

### 27.3 Veri: yeni tablolar

`database/schema.sql`'e `CREATE TABLE IF NOT EXISTS` ile üç tablo eklendi (2. kişinin branch'inde, `feature/inventory`):

| Tablo | İçerik |
|---|---|
| `cooking_history` | Pişirme kaydı: `recipe_id`, `recipe_name`, `servings` (1–12), `cooked_at` (ISO 8601) |
| `cooking_history_items` | Bir pişirmede düşülen miktarlar: malzeme, miktar, birim, stok satırı, son kullanma tarihi ve tüketim olayı. Geçmiş kaydı silinince birlikte silinir (`ON DELETE CASCADE`). "Geri al" bu tabloyla yapılıyor |
| `favorites` | Favori tarifler: `recipe_id`, `recipe_name`, `added_at` |

- `models.py`'ye `InsufficientIngredientsError` eklendi: `ValidationError`'ın alt sınıfı, eksik malzemelerin listesini (`missing`) taşıyor.
- **Tarif kimliği:** tarif motorunda tarifi tekil tanımlayan alan tamsayı `id`; veritabanında `recipe_id` olarak metin hâlinde saklanıyor (örn. `"25"`). README'de yazıyor.
- Mevcut tablolara ve kolonlara dokunulmadı; mevcut veritabanı `init_db` ile yeni tabloları alıyor, eski veri değişmiyor (testle doğrulandı).

### 27.4 Modül: `fridgemind/history.py`

| Fonksiyon | Görev |
|---|---|
| `preview_cooking(recipe, servings)` | Her malzeme için gereken, envanterde olan, düşülecek miktar ve yetersiz mi; veritabanını değiştirmez |
| `cook_recipe(recipe, servings, allow_partial=False)` | Malzemeleri düşer, geçmişe yazar, `history_id` döndürür |
| `undo_cook(history_id)` | Düşülen miktarları geri ekler, tüketim olaylarını ve geçmiş kaydını siler |
| `get_history(days=None)` | Geçmiş, en yeni önde; isteğe bağlı son N gün |
| `toggle_favorite`, `is_favorite`, `get_favorites` | Favori ekle/çıkar, sorgula, listele |
| `most_cooked(limit=5)` | En çok pişirilen tarifler: [(ad, adet)] |
| `cooks_per_week(weeks=8)` | Son N haftanın pişirme sayısı; kaydı olmayan hafta 0 |

**Kurallar (envanter modülüyle tutarlı):**
- **Ya hepsi ya hiçbiri:** düşme tek transaction'da. Yetersiz malzeme varsa ve `allow_partial=False` ise `InsufficientIngredientsError` fırlatılıyor ve envanter hiç değişmiyor. `allow_partial=True` ise eldeki kadarı düşülüyor.
- **Kişi sayısı:** miktarlar Tercihler'deki `scale_servings` ile ölçekleniyor. `scale_servings` birimli miktarları da ölçekleyecek şekilde genişletildi; birim korunuyor.
- **Hangi stok:** yalnız süresi geçmemiş ve miktarı 0'dan büyük satırlar (tarif motoru da tarihi geçmiş ürünü saymıyor); önce son kullanma tarihi en yakın olan.
- **Birimler:** yalnız aynı ailede çevriliyor (g ↔ kg, ml ↔ l); farklı birimdeki stok "envanterde yok" sayılıyor (örn. tarif adet domates istiyor, envanterde kg var).
- **Sıfıra inen ürün:** envanterin `consume` kuralı gibi satır silinmiyor, 0'da tutuluyor ve listede görünmüyor. Envanter her ürün için miktar tuttuğu için ayrıca "var/yok" işaretlemesi gerekmedi.
- **Analizle bağlantı:** her düşüş `consumption_events`'e "tüketim" olayı olarak da yazılıyor; Analiz'deki tüketim özeti bu yüzden güncelleniyor. Geri alınca bu olaylar siliniyor.
- **Geri alma:** stok satırı bu arada silinmişse aynı ad, birim ve son kullanma tarihiyle yeniden açılıyor.

### 27.5 Arayüz

- **Tarif kartı:**
  - **Bunu pişirdim:** onay penceresi (`st.dialog`) açılıyor. Kişi sayısı (varsayılan: Tercihler'deki), düşülecekler tablosu, yetersizler kırmızı. "Onayla" yetersiz varken kapalı; o durumda "Eksiklere rağmen pişirdim" çıkıyor. Başarılı olunca mesaj ve aynı oturumda "Geri al" butonu.
  - **☆ Favorilere ekle / ★ Favorilerden çıkar.**
- **Pişirdiklerim sayfası** (sol menüde) iki sekme:
  - **Favoriler:** her tarifte "Pişir" ve "Favoriden çıkar".
  - **Geçmiş:** tarih ve saat, tarif, kişi sayısı; "Son 7 gün / Son 30 gün / Tümü" filtresi; her satırda "Tekrar pişir" (aynı kişi sayısıyla).
- **Analiz sayfası:** "En çok pişirilen 5 tarif" çubuk grafiği ve "Haftalık pişirme sayısı" çizgi grafiği (boş haftalar 0). Kayıt yoksa "Henüz pişirme kaydı yok".
- Onay penceresinin açık olup olmadığı oturumda tutuluyor; pencere kapatılınca ya da başka sayfaya geçilince temizleniyor.
- Bütün yeni metinler üç dilde. README'ye yeni bölüm eklendi.

### 27.6 Doğrulama

- **37 yeni test:**
  - `history.py` (21): önizlemenin veritabanını değiştirmemesi; 6 yumurtadan 2 düşülüp 4 kalması ve geri alınca 6 olması; tüketim olaylarının kaydı; yetersiz malzemede hata ve envanterin hiç değişmemesi; `allow_partial` ve 0'da tutulan satır; önce tarihi yakın stok, tarihi geçmişin atlanması; birim çevirisi; kişi sayısıyla miktar ilişkisi; geçersiz kişi sayısı; miktarsız tarif; silinen stok satırının geri alınması; olmayan kaydı geri alma; geçmiş sıralaması ve gün filtresi; favori ekle/çıkar; `most_cooked`; `cooks_per_week`'te boş haftaların 0 gelmesi; eski veritabanına tabloların eklenmesi.
  - Arayüz (5): onay penceresi → onayla → geri al; yetersizlikte "Onayla"nın kapalı olması ve "Eksiklere rağmen pişirdim"; favori butonu ve Pişirdiklerim sayfası; geçmiş filtresi; Analiz'de boş mesaj ve grafikler.
  - Grafikler (2), birimli porsiyon ölçekleme (1), tarif verisi doğrulaması (8, 3. kişinin testleri).
- `main`'deki testlerin hepsi geçti: **366/366** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 190).
- **Tarayıcıda uçtan uca** (ayrı kopya, geçici veritabanı): 6 yumurta ve 4 domatesle "Domatesli yumurta" pişirildi; yumurta 6 → 3 oldu (bu tarif 3 yumurta istiyor), "Geri al" ile 6'ya döndü. Tekrar pişirilip favorilere eklendi; Analiz'deki iki grafik güncellendi. Tarayıcı kapatılıp yeniden açılınca Favoriler ve Geçmiş sekmelerinde kayıtlar duruyordu.
- **Not:** geliştiricinin veritabanında domates kilogram olarak kayıtlı, tarifler adet istiyor; bu yüzden pişirme penceresinde domates "yetersiz" görünüyor (birimler bilerek çevrilmiyor).
- Commit'ler: `255dec61` (tablolar ve hata sınıfı, `feature/inventory`), `e3e97bee` (tarif miktarları, `feature/recipe-engine`), `f5ae04b6` (modül, arayüz, testler, README); birleştirmeler: `dd96af5e`, `f3bb3919`, `76896bcf`.

### 27.7 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **366/366 geçti** |
| "Bunu pişirdim" ve Pişirdiklerim | Kabul kriterinin dördü de sağlanıyor |

---

## 28. Pişirdiklerim sayfasının kontrolü ve düzeltmeler (29 Kasım 2026)

### 28.1 Kontrol

Pişirdiklerim sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında (geçici veritabanı) tarayıcıda kontrol edildi. Kopyaya 3 favori ve farklı tarihlerde 4 pişirme kaydı eklendi (bugün, 3, 12 ve 40 gün önce). Denenen akışlar:
- favoriden "Pişir": onay penceresi, kişi sayısını değiştirme, pencereyi kapatma;
- Geçmiş filtresi (Son 7 gün / Son 30 gün / Tümü);
- "Tekrar pişir" → "Onayla" → "Geri al";
- eksik malzemeli bir favoriyi pişirme;
- favoriden çıkarma;
- Türkçe, İngilizce ve Almanca görünüm.

### 28.2 Bulunan sorunlar ve çözümler

| # | Sorun | Çözüm |
|---|---|---|
| 1 | Geçmiş sekmesinde "Tekrar pişir" ya da "Geri al"a basınca sayfa Favoriler sekmesine dönüyordu; kullanıcı az önce pişirdiği kaydı göremiyordu | Seçili sekme oturumda tutuluyor (`st.tabs` için `key` ve `on_change="rerun"`); işlemden sonra Geçmiş sekmesinde kalınıyor |
| 2 | Satırlardaki butonlar tarif adının uzunluğuna göre her satırda farklı yerde duruyordu; liste dağınık görünüyordu | Favoriler ve Geçmiş satırları sabit sütunlara alındı (tarih, tarif, kişi sayısı, buton); butonlar her satırda aynı hizada |

**Sorunsuz çalışanlar:**
- Favoriden "Pişir" onay penceresini açıyor; kişi sayısı değişince miktarlar güncelleniyor. Pencere kapatılınca (Esc ya da ×) başka bir işlemden sonra kendiliğinden yeniden açılmıyor.
- Eksik malzemeli tarifte (kremalı köfte) eksik dört malzeme kırmızı ve "Yetersiz" görünüyor; "Onayla" kapalı, "Eksiklere rağmen pişirdim" açık.
- Filtre: Tümü 4, Son 30 gün 3, Son 7 gün 2 satır.
- "Tekrar pişir" önceki kişi sayısıyla açılıyor; onaylayınca geçmişin en üstüne yeni kayıt geliyor, "Geri al" ile siliniyor.
- Favoriden çıkarma çalışıyor; üç dilde etiketler, tarif adları ve tarih biçimi doğru.

Commit: `1770a891` (birleştirme: `c0a03027`).

### 28.3 Doğrulama

- `main`'deki testlerin hepsi geçti: **366/366** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 190). Bu aşamada yeni test eklenmedi: düzeltmeler görünümle ilgili ve tarayıcıda doğrulandı (Streamlit'in test aracı seçili sekmeyi ve hizalamayı göstermiyor).

### 28.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **366/366 geçti** |
| Pişirdiklerim sayfası | Kontrol edildi; bulunan iki sorun düzeltildi |

---

## 29. Analiz sayfasının yeniden kontrolü: pişirme grafikleri, malzeme seçimi, dil değişimi (29 Kasım 2026)

### 29.1 Kontrol

Pişirme özelliği eklendikten sonra Analiz sayfası yeniden kontrol edildi. Kontrol, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda yapıldı. Kopyada farklı birimlerde tüketim ve israf, 3 israf nedeni ve 8 haftaya yayılmış 11 pişirme (7 farklı tarif) vardı.

Hata yoktu; sayılar veritabanıyla tutuyordu ve üç dil de doğruydu. Dört iyileştirme noktası bulundu:

| # | Durum |
|---|---|
| 1 | "En çok pişirilen 5 tarif" grafiğinde uzun tarif adları kesiliyordu ("Kremalı soslu köf…") |
| 2 | Eşit sayıda pişirilen tarifler İngilizce adlarına göre sıralanıyordu; Türkçe ekranda sıra anlamsız görünüyordu ve ilk 5'e hangisinin gireceği İngilizce ada bağlıydı |
| 3 | Yan yana duran iki pişirme grafiği farklı yükseklikteydi |
| 4 | Dönemsel grafik aynı birimdeki farklı malzemeleri topluyordu: "Tüketim: 32 adet" yumurta, domates, soğan ve ekmek dilimlerinin toplamıydı. Bu davranış baştan beri vardı; her pişirme birçok malzemeyi birden düştüğü için daha göze batar oldu |

### 29.2 Pişirme grafikleri (1–3)

- Uzun tarif adları kesilmiyor (eksen etiketi sınırı 280 piksel).
- Eşitlikte en son pişirilen tarif önde (`most_cooked`: adet, sonra son pişirme zamanı, sonra ad). Grafik sırayı `history`'den alıyor.
- İki grafik aynı yükseklikte (260 piksel).

### 29.3 Dönemsel grafiğe malzeme seçimi (4)

Geliştiricinin onayıyla dönemsel grafiğe "Dönem" seçiminin yanına bir **Malzeme** kutusu eklendi:
- **Tüm malzemeler** (varsayılan): tüketim ve israf olaylarının **sayısı** gösteriliyor. Altında neden sayı gösterildiği yazıyor (farklı malzemelerin miktarları toplanamaz; miktarı görmek için bir malzeme seçilmeli).
- **Bir malzeme seçilince:** o malzemenin **miktarı** gösteriliyor, başlık "Haftalık — yumurta (adet)" gibi. Malzeme farklı birimlerde kayıtlıysa (örn. süt litre ve ml) her birim ayrı grafikte.
- Kutudaki malzemeler seçili dilde ve alfabetik sırada.
- `analytics.py`: `summarize_by_period`'a isteğe bağlı `ingredient` parametresi, yeni `count_by_period`, `period_chart`'a tam sayı ekseni için `integer_axis`. Eski çağrılar aynı çalışıyor.

### 29.4 Dil değişince seçim kutuları

Malzeme seçimi denenirken bir sorun bulundu: dil değişince kutu eski dildeki adı ("yumurta") göstermeye devam ediyordu. Aynı sorun baştan beri 6 widget'ta daha vardı; örneğin İngilizceye geçince Envanter'deki "Düzenlenecek malzeme" kutusu "#5 tereyağı", ad alanı "tereyağı" gösteriyordu. Kaydetmek veriyi bozmuyordu (Türkçe ad da doğru anahtara çevriliyor), yalnız görüntü yanlıştı.

Geliştiricinin onayıyla hepsi düzeltildi:
- **`lang_key`:** çeviri gösteren widget'ların anahtarı dile bağlı; dil değişince widget yeni dildeki etiketle yeniden oluşuyor.
- **`remembered_index` / `remember`:** seçilen değer (birim kodu, israf nedeni kodu, malzeme id'si gibi dilden bağımsız değer) ayrıca saklanıyor; yeni dildeki kutu aynı seçimle açılıyor.
- **Kapsam:**
  - Envanter: malzeme seçimi, düzenleme formundaki ad ve birim, israf nedeni.
  - Fotoğraf: onay formundaki ad ve birim, elle ekleme formundaki birim.
  - Analiz: dönemsel grafikteki malzeme seçimi.
- **Sınır:** elle ekleme ve düzenleme formları birer `st.form`; Streamlit formdaki değişiklikleri "Ekle"/"Güncelle"ye basılana kadar sunucuya göndermiyor. Bu yüzden gönderilmemiş bir seçim dil değişince kayboluyor; etiketler yine yeni dilde görünüyor.

### 29.5 Doğrulama

- **7 yeni test:**
  - eşitlikte en son pişirilen tarifin önde olması (1);
  - tek malzeme için miktar, farklı birimlerin ayrı kalması, olay sayısı, tam sayı ekseni (3);
  - arayüzde varsayılan olay sayısı, malzeme seçilince miktar ve dil değişince seçimin korunması (1);
  - envanterde dil değişince seçim, ad, israf nedeninin korunması (1);
  - elle ekleme formunda birim etiketinin yeni dilde görünmesi (1).
- Mevcut testlerde değişen 5 widget anahtarı güncellendi; pişirme grafiği testi yeni sıralamaya göre güncellendi.
- `main`'deki testlerin hepsi geçti: **373/373** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 197).
- Tarayıcıda: pişirme grafikleri (tam ad, eşit yükseklik, eşitlikte sıra), dönemsel grafikte günlük/haftalık ve malzeme seçimi, Türkçeden İngilizceye geçince Analiz ve Envanter'deki kutular ("#2 domates" → "#2 tomato — 5 piece", seçim korunuyor).
- Commit'ler: `2ba12017` (pişirme grafikleri), `671b4205` (malzeme seçimi), `877e8e6c` (dil değişimi); birleştirmeler: `5f78b94d`, `fe9220ee`, `7814b9aa`.

### 29.6 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **373/373 geçti** |
| Analiz sayfası | Yeniden kontrol edildi; dört nokta ve dil değişimi sorunu düzeltildi |

---

## 30. Tercihler sayfasının yeniden kontrolü (29 Kasım 2026)

### 30.1 Kontrol

Tercihler sayfası, sonradan eklenen özelliklerle (tarif miktarları, "Bunu pişirdim" penceresi, dil değişimi) birlikte yeniden kontrol edildi. Kontrol, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda yapıldı.

**Sorunsuz çalışanlar:**
- Diyet "Vejetaryen" ve 4 kişi kaydedildi; başarı mesajı çıktı.
- Almanca çoğul "Eier" alerjisi listede "yumurta", "mantarlar" sevilmeyeni "mantar" olarak göründü (bkz. §26).
- Tarif önerilerinde "Tercihlerine göre 58 tarif gizlendi" yazdı; kalan 32 tarifte et, balık, yumurta ya da mantar yoktu.
- "Bunu pişirdim" penceresi kaydedilen 4 kişiyle açıldı ve miktarlar ölçeklendi (2 kişilik tarifte 4 domates → 8 adet).
- Almanca görünümde hata yok.

### 30.2 Düzeltme

Kişi sayısının yardım metni hâlâ "tariflere porsiyon ve miktar bilgisi eklendiğinde miktarlar ölçeklenecek" diyordu (§26'da yazılmıştı). Tariflerde artık miktar olduğu ve pişirme penceresi bu kişi sayısıyla açıldığı için metin üç dilde güncellendi: "Bunu pişirdim" penceresi bu kişi sayısıyla açılır; envanterden düşülecek miktarlar buna göre ölçeklenir (tarifler 2 kişiliktir).

Commit: `89df0ba2` (birleştirme: `10fa4457`).

### 30.3 Doğrulama

- **1 yeni test:** kaydedilen kişi sayısının pişirme penceresinde varsayılan olması, miktarların ölçeklenmesi ve yardım metninin pişirmeden söz etmesi.
- `main`'deki testlerin hepsi geçti: **374/374** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 198).

### 30.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **374/374 geçti** |
| Tercihler sayfası | Yeniden kontrol edildi; yardım metni güncellendi |

**Öneri (yapılmadı):** tarif kartlarında yalnız malzeme adları görünüyor. Tariflerde miktar olduğu için kartta kişi sayısına göre ölçeklenmiş bir malzeme listesi ("Malzemeler (4 kişilik): 4 adet yumurta, 400 ml süt…") gösterilebilir; geliştiricinin kararına bırakıldı.

---

## 31. Paket kurulumunda watchdog çakışması (29 Kasım 2026)

### 31.1 Sorun

Paket kurulumunda şu hata bildirildi:

```
ERROR: Cannot install -r requirements.txt (line 15) and watchdog==7.0.0 because these package versions have conflicting dependencies.
streamlit 1.66.0 depends on watchdog<7 and >=2.1.5; platform_system != "Darwin"
ERROR: ResolutionImpossible
```

`requirements.txt`'te `streamlit==1.66.0` ve `watchdog==7.0.0` sabitlenmişti (§14). Streamlit 1.66.0'ın paket bilgisinde ise şu kural var:

`watchdog<7,>=2.1.5; platform_system != "Darwin"`

Yani macOS'ta watchdog sürümü serbest, Windows ve Linux'ta 7'den küçük olmalı. Sürümler §14'te macOS'taki geliştirme ortamının `pip freeze` çıktısından alındığı ve bu kural macOS'ta uygulanmadığı için çakışma o sırada görünmemişti. 1. kişi Windows kullandığı için kurulum onda başarısız oluyor.

### 31.2 Doğrulama ve çözüm

- **Kural değerlendirmesi:** Streamlit'in kuralı `packaging` kütüphanesiyle üç işletim sistemi için değerlendirildi:

| | watchdog 7.0.0 | watchdog 6.0.0 |
|---|---|---|
| Windows | çakışıyor | uyumlu |
| Linux | çakışıyor | uyumlu |
| macOS | uyumlu | uyumlu |

- **Paket:** watchdog 6.0.0'ın Windows (`win_amd64`) ve Linux (`manylinux2014_x86_64`) için hazır paketi PyPI'da var (Python 3.13 için indirilerek denendi).
- **Çözüm:** `requirements.txt`'te `watchdog==6.0.0`; satıra nedeni yazıldı ("Streamlit 1.66 Windows/Linux'ta watchdog<7 gerektirir"). Bütün işletim sistemlerinde aynı sürüm kullanılsın diye platforma göre ayrı satır yazılmadı. `docs/rapor_virtual_environment.md`'deki paket tablosu da güncellendi.
- **Geliştirme ortamı:** 6.0.0 macOS'taki `.venv`'e kuruldu; `pip check` bağımlılık sorunu bulmadı, testlerin hepsi geçti (374/374). Uygulama yeniden başlatıldı; Streamlit'in dosya izleyicisi watchdog ile çalışıyor (`EventBasedPathWatcher`).
- **Sınır:** hata macOS'ta birebir yeniden üretilemedi; pip hedef platform verilse bile bu tür koşulları çalıştığı bilgisayara göre değerlendiriyor. Kesin sınama, 1. kişinin Windows'ta `git pull` ve `python -m pip install -r requirements.txt` çalıştırması.
- `requirements.txt` ortak dosya olduğu için değişiklik §14'teki gibi doğrudan `main`'de yapıldı, sonra branch'ler `main`'e ileri sarıldı. Commit: `ffb4c2f3`.

**Ders:** sürümler tek bir işletim sisteminin `pip freeze` çıktısından sabitlenince, yalnız başka işletim sistemlerinde geçerli bağımlılık kuralları gözden kaçabiliyor. Ekipte farklı işletim sistemleri varsa kurulum her birinde denenmeli (§14'teki "Windows'ta README adımlarının denenmesi" kalan işi bu yüzden önemli).

### 31.3 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **374/374 geçti** |
| `requirements.txt` | watchdog 6.0.0; Streamlit 1.66.0 ile üç işletim sisteminde uyumlu |

---

## 32. Pişirdiklerim sayfasının yeniden kontrolü (29 Kasım 2026)

### 32.1 Kontrol

Pişirdiklerim sayfası, sonradan yapılan değişikliklerle (dil değişiminde seçim kutuları §29, kişi sayısı §30) birlikte yeniden kontrol edildi. Kontrol, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda yapıldı. Kopyada 2 favori ve farklı tarihlerde 4 pişirme vardı (biri 4 kişilik). §28'de denenmeyen durumlara da bakıldı: dil değişince seçili sekme ve filtre, Almanca pişirme penceresi, 4 kişilik kaydı tekrar pişirme, sayfa değiştirip geri dönme.

### 32.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| Geçmiş sekmesindeyken dil değişince sayfa Favoriler sekmesine dönüyordu. §28'de sekme durumu `st.tabs`'ın `key`'iyle tutulmuştu; Streamlit bu durumu sekmenin **etiketiyle** saklıyor ("Geçmiş") ve İngilizcedeki etiket ("History") eşleşmiyordu | Seçili sekme dilden bağımsız bir değerle ("favorites" / "history") hatırlanıyor; sekmelerin anahtarı dile bağlı (`lang_key`, §29) ve yeni dildeki sekme `default` ile aynı sekmede açılıyor |

**Sorunsuz çalışanlar:**
- Türkçede "Geçmiş" ve "Son 30 gün" seçiliyken İngilizceye geçince "History" sekmesi açık kalıyor, filtre de korunuyor (3 satır).
- 4 kişilik kaydın "Tekrar pişir" butonu pencereyi 4 kişiyle açıyor.
- Almanca pişirme penceresi: başlık, sütunlar, malzeme adları ve "Stück" birimi Almanca.
- Almancada favoriden pişirip "Bestätigen" ile onaylayınca geçmiş 4 → 5, "Rückgängig" ile 4.
- Başka sayfaya gidip geri dönünce aynı sekme açık; kapatılan pencere kendiliğinden yeniden açılmıyor.

Commit: `c0635046` (birleştirme: `e79e2e29`).

### 32.3 Doğrulama

- **1 yeni test:** Geçmiş sekmesi açıkken dil değişince yeni dilde de Geçmiş sekmesinin seçili kalması.
- `main`'deki testlerin hepsi geçti: **375/375** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 199).

### 32.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **375/375 geçti** |
| Pişirdiklerim sayfası | Yeniden kontrol edildi; dil değişiminde sekme sorunu düzeltildi |

---

## 33. Market fişi okuma (29 Kasım 2026)

### 33.1 Amaç ve ön deneme

Fotoğraf sayfasına market fişi yüklendiğinde hiçbir şey okunmadığı bildirildi. Neden: 1. kişinin YOLO modeli buzdolabı fotoğrafında 9 sınıf **nesne** arıyor, yazı okumuyor; projede OCR paketi de yoktu. Fiş okumak için iki adım gerekiyordu: yazıyı okumak (OCR) ve satırları malzeme, miktar ve birime çevirmek.

Üç seçenek karşılaştırıldı: bilgisayarda çalışan EasyOCR, ayrı program kurulumu isteyen Tesseract, bulut yapay zekâ (API anahtarı, internet, ücret; fiş bilgisi bilgisayardan çıkar). Geliştiricinin kararıyla **EasyOCR** seçildi ve önce projeye dokunmadan ayrı bir klasörde denendi:
- **Paket çakışması:** EasyOCR `opencv-python-headless` istiyor; 1. kişinin `ultralytics`'i `opencv-python` kullanıyor. İkisi de aynı `cv2` modülünü kuruyor, birlikte kurulunca biri diğerinin dosyalarının üzerine yazıyor.
- **Okuma başarısı:** elde gerçek fiş olmadığı için tipik Türk market fişi satırlarıyla bir örnek fiş oluşturuldu (temiz ve "telefonla çekilmiş" hâli: 2,5 derece eğik, bulanık, gürültülü). EasyOCR satırları okudu ama parça parça verdi; eğik fotoğrafta satırlar karıştı.

### 33.2 Modül: `fridgemind/receipt_reader.py`

| Adım | Nasıl |
|---|---|
| Eğim düzeltme (`deskew`) | -10..+10 derece arası açılar denenir; yazı satırları yatayken satır toplamlarının varyansı en yüksektir (projeksiyon profili). EasyOCR kutuları düz dikdörtgen verdiği için açı kutulardan çıkarılamıyordu |
| Okuma | EasyOCR (Türkçe + İngilizce), bir kez yüklenip önbellekte tutulur; kurulu değilse `ReceiptReaderUnavailableError` |
| Satırlar (`group_lines`) | Aynı yükseklikteki parçalar soldan sağa tek satır |
| Ürün adı (`match_ingredient`) | Türkçe karaktersiz fiş yazımları (SUT, SOGAN), üç dildeki malzeme adları, eş anlamlılar ve fiş kelimeleri (KASAR → peynir); önce iki kelimelik adlar; 4 harf ve üstünde bulanık eşleşme (3 harfte "SUT"~"SET" gibi yanlış eşleşme olmasın diye yok) |
| Miktar (`parse_quantity`) | Tartılı ürün alt satırdan ("1,234 KG x 24,90" → 1,234 kg), "10LU" → 10 adet, "1 LT"/"1,5L" → l, "200 ML", "200 G", "2 x" çarpanı. OCR'ın düşürdüğü baştaki sıfır (",850" → 0,850) ve rakama bitişik O harfi ("1OLU" → 10) düzeltilir |
| Atlananlar | Toplam, KDV, ödeme, poşet, mağaza adı, tarih/saat ve yalnız fiyat satırları; tam kelime olarak eşleştirilir ("BAR" yüzünden "BARBUNYA" atlanmaz) |

Sonuç `{"items", "unknown", "lines", "angle"}`; gıda dışı ürünler ve tanınmayan kısaltmalar `unknown`'da.

### 33.3 Arayüz

- Fotoğraf sayfasında **"Ne yükleyeceksin?"**: Buzdolabı fotoğrafı / Market fişi. Başlık seçime göre değişiyor.
- **Fişi oku** (OCR yalnız butona basılınca çalışır, geçici dosya her durumda silinir) → okunan ürünler mevcut fotoğraf onay formuna gelir: birim ve miktar fişten önceden dolu, altında fiş satırı ve eşleşme yüzdesi. Miktarı okunamayan satırda miktar boş gelir; kullanıcı girmeden ya da satırı kaldırmadan kaydedilemez.
- **Tanınmayan satırlar** ayrı bir listede; kullanıcı gerekirse elle ekler.
- Envantere yalnız onaylananlar eklenir; aynı fiş ikinci kez kaydedilmez (buzdolabı fotoğraflarındaki fotoğraf özeti koruması, §11).
- EasyOCR kurulu değilse kurulum komutunu gösteren bir uyarı çıkar; uygulamanın geri kalanı çalışır.
- Ek düzeltmeler: kg ve l miktarları onay formunda 3 ondalıkla gösteriliyor (1,234 kg "1,23" görünmesin); İngilizcede onay kutusu etiketi kesilmesin diye ilk sütun genişletildi.

### 33.4 Paketler

- `requirements.txt`: `easyocr==1.7.2` ve `opencv-python-headless==5.0.0.93`. Headless paketi `opencv-python` ile **aynı sürüme** sabitlendi; iki paketin kurduğu `cv2` aynı olsun diye.
- Geliştirme ortamına kuruldu; `pip check` sorun bulmadı, görüntü tanıma testleri dahil testlerin hepsi geçti (1. kişinin modeli etkilenmedi).
- Okuma modelleri ilk kullanımda internetten indiriliyor (~100 MB, `~/.EasyOCR/model`). Sunumdan önce her bilgisayarda bir kez fiş okutulmalı.
- EasyOCR'ın kullandığı bir `torch` özelliği (quantization) ileride kaldırılacak; testlerde 6 uyarı olarak görünüyor. Sürümler sabit olduğu için şu an etkilemiyor.
- README'ye "Market fişi okuma" bölümü, `docs/rapor_virtual_environment.md`'deki paket tablosuna iki paket eklendi.

### 33.5 Doğrulama

- **26 yeni test:**
  - Modül (22): Türkçe karakter katlama; örnek fişin tamamı (7 ürün, miktar ve birimler, gıda dışı ürün); 12 miktar biçimi (O/0 ve düşen sıfır dahil); tam, Türkçe karakterli, Almanca ve bulanık eşleşme, 3 harfte eşleşmeme; atlanacak kelimelerin tam kelime olması; satır birleştirme; eğim bulma (3 derece); sahte OCR okuyucusuyla `read_receipt`; bozuk görüntü; EasyOCR yokken hata; gerçek EasyOCR ile eğik fiş (modeller yoksa atlanır).
  - Arayüz (4): okunan ürünlerin birim ve miktarla gelmesi, miktarsız satırda kaydın kapalı olması, onaylananların kaydedilmesi; aynı fişin ikinci kez kaydedilmemesi; EasyOCR yokken uyarı; bozuk görüntü mesajı.
- `main`'deki testlerin hepsi geçti: **401/401** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 225).
- **Tarayıcıda uçtan uca** (ayrı kopya, geçici veritabanı, gerçek EasyOCR, eğik ve bulanık örnek fiş): 7 ürün kaydedildi (domates 1,234 kg, yumurta 10 adet, süt 1 l, peynir 400 g, patates 2 kg, soğan 0,85 kg, muz 1,1 kg); gıda dışı ürün "Tanınmayan satırlar"da; aynı fiş tekrar okununca "daha önce kaydedildi" uyarısı; İngilizce görünüm doğru.
- **Sınırlar:** yalnız oluşturulan örnek fişlerle denendi; gerçek kâğıt fişte (soluk baskı, kıvrım, kısaltmalar, marka adları) sonuç daha zayıf olabilir. İki opencv paketinin birlikte kurulması Windows'ta denenmedi. Fişte domates kg gelir, tarifler adet ister; birimler çevrilmediği için "Bunu pişirdim" domatesi yetersiz gösterir (§27).
- Commit: `51c1ba65` (birleştirme: `cfa028b8`).

### 33.6 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **401/401 geçti** |
| Market fişi okuma | Örnek fişlerde 7/7 ürün; gerçek fişle denenmedi |

---

## 34. Fotoğraf sayfasının kontrolü: sekmeler ve sekme durumu (29 Kasım 2026)

### 34.1 Kontrol

Fotoğraf sayfası, fiş okuma eklendikten sonra kontrol edildi. Kontrol, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda, gerçek YOLO modeli ve EasyOCR ile yapıldı. Kullanılan dosyalar: veri setinin test klasöründen bir buzdolabı fotoğrafı, §33'teki örnek fiş ve bozuk bir dosya. Denenenler:
- buzdolabı modunda fotoğraf, fiş ve bozuk dosya;
- fiş modunda fiş, buzdolabı fotoğrafı ve bozuk dosya;
- fiş okuduktan sonra kaynak değiştirip geri dönme;
- dil değişimi ve elle ekleme.

### 34.2 Bulunan sorunlar ve çözümler

| # | Sorun | Çözüm |
|---|---|---|
| 1 | Fiş okunduktan sonra "Buzdolabı fotoğrafı"na geçip geri dönünce yüklenen fiş de okunan ürünler de kayboluyordu. Kaynak seçimi segment kontrolüydü; Streamlit, gizlenen bölümün dosya yükleme alanını siliyordu | Kaynak seçimi **sekmeye** çevrildi: iki bölüm de çalışıyor, her birinin dosyası ve sonucu korunuyor. İki onay formu aynı anda ekranda olabildiği için anahtarları ayrıldı (fiş formunda `r_` öneki). Sayfa başlığı "Fotoğraf veya fiş yükle" oldu |
| 2 | Buzdolabı modunda fiş yüklenince yalnız "malzeme tespit edilemedi" yazıyordu | Hiçbir şey bulunamazsa "Market fişi yüklediysen Market fişi sekmesini kullan" notu çıkıyor |
| 3 | **Sekme tıklamaları sıfırlanıyordu:** sekmeler arasında art arda gidip gelince ikinci tıklama kaydedilmiyor, sayfa önceki sekmede kalıyordu. Nedeni §32'de yazılan kod: sekmenin `default` değeri her çalıştırmada son seçime göre güncelleniyordu; `default` değişince Streamlit sekmeyi yeni bir bileşen sayıp kullanıcının tıklamasını siliyordu. Aynı hata Pişirdiklerim sayfasında da vardı (§28, §32); orada tek bir sekme değişikliği denendiği için görülmemişti | Ortak yardımcı `remembered_tabs`: seçili sekme dilden bağımsız hatırlanıyor (§32), `default` ise bir anahtar ilk oluşturulduğunda **bir kez** belirlenip sabit kalıyor; yalnız dil değişip yeni anahtar oluşunca önceki seçimden yeniden hesaplanıyor. Fotoğraf ve Pişirdiklerim sayfaları bu fonksiyonu kullanıyor |

**Sorunsuz çalışanlar:** buzdolabı fotoğrafında 2 malzeme tespit edildi; bozuk dosyada iki sekmede de anlaşılır uyarı; fiş sekmesine buzdolabı fotoğrafı yüklenince "tanınan malzeme bulunamadı"; okunan fiş dil değişince yerinde; elle eklemede Almanca "Kartoffel" "patates" olarak kaydedildi.

**Düzeltme notu:** §28 ve §32'de "seçili sekme korunuyor" diye yazılan davranış yalnız tek bir sekme değişikliğinde doğruydu; art arda değişiklikte bu bölümdeki düzeltmeyle doğru çalışıyor.

Commit: `0d2b2290` (birleştirme: `a233b0e6`).

### 34.3 Doğrulama

- **2 yeni test:** sekme değiştirip geri dönünce okunan fişin ekranda kalması ve yeniden okunmaması; boş tespitte fiş sekmesi notu.
- **Güncellenen testler:** sekme testleri artık kullanıcı tıklamasını sekmenin kendi değerini değiştirerek taklit ediyor ve art arda üç değişikliği kontrol ediyor (önceki test iç değeri doğrudan değiştirdiği için 3 numaralı hatayı yakalayamamıştı). Başlık ve fiş testleri sekmelere göre güncellendi; kullanılmayan iki metin kaldırıldı.
- `main`'deki testlerin hepsi geçti: **403/403** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 227).
- Tarayıcıda: Fotoğraf sayfasında fiş okunduktan sonra buzdolabı → fiş → Almanca sırasında doğru sekme ("Kassenbon") açık; Pişirdiklerim'de Geçmiş → Favoriler → Geçmiş → İngilizce sırasında doğru sekme ("History") açık.
- README'deki fiş bölümü sekmelere göre güncellendi.

### 34.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **403/403 geçti** |
| Fotoğraf sayfası | Kontrol edildi; sekmeler ve sekme durumu düzeltildi |

---

## 35. Envanter sayfasının kontrolü ve iyileştirmeler (29 Kasım 2026)

### 35.1 Kontrol

Envanter sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda kontrol edildi. Kopyada farklı birimlerde kayıtlar vardı: tarihi geçmiş süt, yarın dolacak muz, fişten gelmiş domates ve yumurta, aynı malzemenin iki kaydı (domates kg ve adet).

Denenenler ve sonuçları:
- **Tüketim:** 0,4 l süt düşüldü, tüketim olayı kaydedildi.
- **İsraf:** sıfıra inen muz listeden kalktı.
- **Güncelleme:** peynir 400 g → 0,4 kg.
- **Çakışan güncelleme:** aynı ad, birim ve tarihli ikinci kayıt reddedildi.
- **Silme:** çalışıyor.
- **Stoktan fazla miktar:** yanlış mesaj (aşağıda).

### 35.2 Bulunan sorunlar ve çözümler

| # | Sorun | Çözüm |
|---|---|---|
| 1 | Stokta 1 l süt varken 5 l tüketmeye ya da atmaya çalışınca "Miktar sıfırdan büyük olmalı" yazıyordu. Tüketim ve israf alanlarında `max_value=stok` vardı; Streamlit büyük değeri tarayıcıda reddedip alanı 0'da bırakıyordu, uygulamanın "stoktan fazla" kontrolüne hiç ulaşılamıyordu | Alanlardaki sınır kaldırıldı; uygulamanın kendi kontrolü "Miktar mevcut stoktan fazla olamaz" diyor ve stok değişmiyor |
| 2 | Tarih alanları (fotoğraf onayı, elle ekleme, düzenleme) "2026/11/27" gösteriyordu; tablolarda tarih "27.11.2026" (§24) | Tarih alanları tablolarla aynı biçimde: Türkçe ve Almanca GG.AA.YYYY, İngilizce YYYY/AA/GG |
| 3 | Türkçe ekranda malzeme seçimi ve tablolar "0.5 kilogram", "1.234" gibi noktalı ondalık gösteriyordu | `fmt_qty` Türkçe ve Almancada virgül kullanıyor. `qty_columns`: bütün tablolarda (envanter; Analiz'deki özet, yaklaşan/geçmiş, en çok israf, dönemsel) miktar seçili dile göre biçimli metin ve sağa yaslı |
| 4 | Tarihi geçmiş ürün envanter tablosunda işaretlenmiyordu (yalnız Analiz'deki ayrı listede görünüyordu) | Envanter tablosuna **Durum** sütunu: "Tarihi geçti (2 gün önce)", "Bugün son gün", "1 gün kaldı", "N gün kaldı"; tarih yoksa boş. Tarihi geçmiş kırmızı, 3 gün içinde dolacak turuncu yazı (renk yalnız yardımcı; metin durumu söylüyor). Üç dilde tekil/çoğul doğru |
| 5 | İngilizce ve Almanca ekranda envanter hatalarının ayrıntısı Türkçe çıkıyordu; metin 2. kişinin envanter modülünden geliyor | `explain_error`: bilinen mesajlar (aynı kayıt, yetersiz stok, geçersiz miktar/tarih/birim, boş ad) arayüzde seçili dile çevriliyor. 2. kişinin dosyasına dokunulmadı; tanınmayan mesaj olduğu gibi gösteriliyor |

**Bilinen yan etki:** miktar sütunları metin olarak tutulduğu için tabloda miktar başlığına tıklanıp sıralanırsa sıralama metin sırasına göre olur ("10", "2"den önce gelir). Diğer sütunların sıralaması etkilenmedi. Yerel ondalık için bu tercih geliştiricinin onayıyla yapıldı.

Commit'ler: `14408031` (stok mesajı, ondalık seçim kutusu, tarih biçimi), `276f7a1d` (tablolarda ondalık, Durum sütunu, hata mesajları); birleştirmeler: `61eeaeba`, `8309d728`.

### 35.3 Doğrulama

- **12 yeni test:**
  - stoktan fazla tüketim ve israfta doğru mesaj ve stokun değişmemesi;
  - üç dilde malzeme seçimindeki ondalık ve tarih alanı biçimi;
  - üç dilde tablodaki ondalık;
  - üç dilde Durum sütunu (geçmiş, bugün, 1 gün, 5 gün, tarihsiz);
  - İngilizce ve Almanca ekranda çakışma mesajının çevrilmesi.
- 2 test, miktarların artık metin olmasına göre güncellendi.
- `main`'deki testlerin hepsi geçti: **415/415** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 239).
- Tarayıcıda: stoktan fazla miktarda doğru mesaj ve değişmeyen stok; tarih alanı "27.11.2026"; Türkçe ve İngilizce tabloda ondalıklar ve renkli Durum sütunu.

### 35.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **415/415 geçti** |
| Envanter sayfası | Kontrol edildi; beş nokta düzeltildi |

---

## 36. Windows testi: fiş okumada Türkçe karakterli dosya yolları (30 Kasım 2026)

### 36.1 1. kişinin Windows testi

1. kişi, fiş okuma için Windows'ta paket kurulumunu ve uyumluluğu denedi (Python 3.14.3, pip 26.2.2, `feature/image-recognition`, commit `14838e3b`):
- `python -m pip install -r requirements.txt` sorunsuz; `opencv-python` ve `opencv-python-headless` (5.0.0.93) ile `easyocr` (1.7.2) aynı sanal ortama kuruldu, `pip check` sorun bulmadı. OpenCV, EasyOCR ve YOLO içe aktarmaları çalıştı. Böylece §33'te "Windows'ta denenmedi" diye yazılan iki opencv paketinin birlikte kurulması ve §31'deki watchdog düzeltmesi Windows'ta doğrulandı.
- `python -m pytest`: 400 geçti, 1 atlandı. Görüntü tanımanın 37 testi geçti.
- **Ancak** `python -m pytest tests/test_receipt_reader.py` tek başına çalışınca `test_deskew_finds_rotation_angle` başarısız oldu (`AttributeError: 'NoneType' object has no attribute 'ndim'`; OpenCV: `can't open/read file` … `eğik.png`).

1. kişi, sorunu bağımsız bir denemeyle izole etti: Windows'ta `cv2.imread` ASCII adlı dosyayı okuyor, Türkçe karakterli adlı dosyayı (`eğik.png`) okuyamıyor; aynı dosya `np.fromfile` + `cv2.imdecode` ile okunabiliyor. Kaynak kodda aynı `cv2.imread` kullanımının uygulamanın `read_receipt` fonksiyonunda da olduğunu buldu (Hata 2). Çözüm olarak Unicode uyumlu okumayı ve ek testleri önerdi; kodu değiştirmedi.

### 36.2 Kontrol

- **İki hata da gerçek.** Testte `cv2.imread` `None` döndürüp `deskew`'e gidiyordu. `read_receipt` ise geçerli bir fişi `ReceiptImageError` ile reddederdi.
- **Uygulamadaki risk:** arayüz yüklenen fişi geçici bir dosyaya kaydediyor. Dosya adı ASCII, ama Windows'ta geçici klasör `C:\Users\<kullanıcı adı>\AppData\Local\Temp`; kullanıcı adında Türkçe karakter varsa ("Çağrı") yol yine Türkçe karakterli oluyor.
- **"Tek başına başarısız, hepsiyle birlikte başarılı" sorusu:** `ultralytics`, yalnız Windows'ta içe aktarıldığında `cv2.imread`'i kendi Unicode uyumlu sürümüyle değiştiriyor (`ultralytics/utils/__init__.py`: `if WINDOWS: cv2.imread, cv2.imwrite, cv2.imshow = imread_unicode, imwrite, imshow`). Tüm testler birlikte çalışınca görüntü tanıma testleri `ultralytics`'i önce yüklüyor ve sorun gizleniyor. Uygulama da şu ana kadar bu yan etki sayesinde çalışıyordu (görüntü tanıma açılışta yükleniyor). Ama torch yüklenemezse (Windows'ta DLL hatası gibi) fiş okuma bozulurdu.

### 36.3 Düzeltme

- `receipt_reader.load_image(image_path)`: dosya baytları `np.fromfile` ile okunup `cv2.imdecode` ile çözülüyor (1. kişinin önerdiği yöntem). Dosya yoksa ya da açılamıyorsa, boşsa, resim değilse `ReceiptImageError`. `read_receipt` bunu kullanıyor; `ultralytics`'in yan etkisine bağlı değil.
- Eğim testi `load_image` kullanıyor; Türkçe karakterli dosya adları bilerek korundu, böylece Unicode yollar da test ediliyor.
- Gerçek OCR testinin atlanması bir hata değil: okuma modelleri o bilgisayara henüz inmemişti. Atlanma mesajı buna göre açıklandı (uygulamada bir kez fiş okutunca modeller iner, ~100 MB).
- Commit: `0ec46eda` (birleştirme: `6934b35c`).

### 36.4 Doğrulama

- **7 yeni test** (1. kişinin önerdiği durumlar): ASCII ad, Türkçe karakterli ad, Türkçe karakterli klasör ("Çağrı Masaüstü/alışveriş.png"), boş dosya, bozuk dosya, olmayan dosya ve bir **Windows benzetimi**. macOS'ta `cv2.imread` Türkçe yolları okuyabildiği için hata burada doğal olarak üretilemiyor. Bu test `cv2.imread`'i Windows gibi davranacak şekilde değiştiriyor (Türkçe yolda `None`) ve fiş okumanın yine çalıştığını kontrol ediyor. Test eski kodla çalıştırıldı ve 1. kişinin gördüğü hatanın aynısıyla başarısız oldu ("Fiş görüntüsü açılamadı: …/Çağrı/eğik_fiş.png"); yeni kodla geçiyor.
- Fiş testleri tek başına **29/29**; `main`'deki testlerin hepsi **422/422** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 246).
- **Sınır:** düzeltme Windows'ta henüz denenmedi. 1. kişi, düzeltmeden sonra Windows'ta fiş testlerini tek başına ve hepsiyle birlikte, gerçek OCR'ı ve temiz kurulumu yeniden deneyecek; nihai Windows onayı o zaman verilecek.

**Ders:** bir kütüphanenin başka bir kütüphaneyi yalnız belirli bir işletim sisteminde sessizce değiştirmesi (burada `ultralytics` → `cv2.imread`), testlerin çalışma sırasına göre farklı sonuç vermesine yol açabiliyor. Modüller tek başına da test edilmeli.

### 36.5 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **422/422 geçti** |
| Windows (1. kişi) | Kurulum, `pip check` ve iki opencv paketi doğrulandı; Türkçe yol sorunu düzeltildi, düzeltmenin Windows'ta denenmesi bekleniyor |

---

## 37. Tarif önerileri sayfasının kontrolü ve iyileştirmeler (30 Kasım 2026)

### 37.1 Kontrol

Tarif önerileri sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda kontrol edildi. Kopyada 8 malzeme vardı: biri tarihi geçmiş (süt), biri yarın doluyor (domates), domates kilogramla kayıtlı.

Hata yoktu:
- sıralama doğruydu (eksiği olmayanlar üstte, eşitlikte yarın dolacak domatesi kullananlar önde);
- tarihi geçmiş süt eldeki malzeme sayılmıyordu;
- pişirme ve favori butonları ile adım süreleri yerindeydi.

Üç iyileştirme noktası bulundu:

| # | Durum |
|---|---|
| 1 | 8 malzemeyle 91 tarif kartı çıkıyordu (tek malzemesi eşleşen tarifler dahil); sayfa ~6000 piksel uzunluğundaydı |
| 2 | "Tüm malzemeler mevcut!" yanıltıcı olabiliyordu: tarif motoru yalnız malzeme adlarına bakıyor, miktara bakmıyor. "Domatesli yumurta" kartı "Tüm malzemeler mevcut!" derken "Bunu pişirdim" penceresi domatesi "yetersiz" gösteriyordu (tarif adet, envanter kg) |
| 3 | "Öncelik puanı: 1.10" açıklamasızdı |

Geliştiricinin onayıyla üçü de yapıldı; hepsi 4. kişinin arayüzünde, 3. kişinin tarif motoru değişmedi.

### 37.2 Yapılanlar

- **Özet, filtre, sayfalama:** üstte "91 tarif bulundu · 6 tanesi için bütün malzemeler var"; filtre **Hepsi / Eksiksiz / En fazla 1 eksik**; ilk 10 kart, **Daha fazla göster (10 tarif daha)** 10'ar ekler; filtre değişince liste başa döner.
- **Miktarlı malzeme listesi:** her kartta Tercihler'deki kişi sayısına göre ölçeklenmiş liste ("Malzemeler (2 kişilik)"). Yeterli olan yeşil tikle; yetersiz olan kırmızı ve nedeniyle: "envanterde 1 adet", "birim uyuşmuyor (envanterde kilogram)", "envanterde yok".
  - Hesap "Bunu pişirdim" penceresindekiyle aynı. Kod kopyalanmadı: `history.py`'deki hesap ayrıldı ve yeni `preview_with_stock` fonksiyonu ekranda zaten okunmuş envanter listesiyle çalışıyor (her kart için veritabanına gidilmiyor). Veritabanından okuyan `preview_cooking` ile aynı sonucu verdiği testle doğrulandı.
  - "Tüm malzemeler mevcut" yalnız miktarlar da yetiyorsa çıkıyor; değilse "Eksik ya da yetersiz: …".
  - Miktar bilgisi olmayan tariflerde eski davranış (adlar) korunuyor.
- **Özet ve filtre de miktara bakıyor:** tarayıcıda denerken bulundu. İlk sürümde özet ve "Eksiksiz" filtresi hâlâ tarif motorunun adlara bakan sonucunu kullanıyordu ve kartla çelişiyordu. Artık kartla aynı hesabı kullanıyorlar; denemede "eksiksiz" tarif sayısı 8'den 6'ya düştü ("Domatesli yumurta" ve "Menemen", domates kg olduğu için).
- **Öncelik açıklaması:** kartta turuncu "Yakında dolacak malzemeyi kullanıyor: domates (yarın)"; puan küçük yazıyla ("Öncelik puanı: 1,1"), yanındaki soru işaretinde sıralama kuralı ve formül.
- Kart başlığındaki "Eşleşme: %100" 3. kişinin tarif motorunun ölçüsü (adlara göre); değiştirilmedi.
- Commit: `a5deafff` (birleştirme: `d036fdd5`).

### 37.3 Doğrulama

- **4 yeni test:**
  - 25 tariflik listede özet, ilk 10 kart, "Daha fazla göster" (10 → 20 → 25) ve filtre;
  - 4 kişilik ölçekleme, birim uyuşmazlığı, yetersiz uyarısı ve miktara bakan özet ve filtre;
  - yakında dolacak malzeme açıklaması ve formül yardımı;
  - stoklu önizlemenin veritabanı önizlemesiyle aynı olması.
- `main`'deki testlerin hepsi geçti: **426/426** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 250).
- Tarayıcıda (gerçek 100 tarif): 10 kart, "Daha fazla göster" ile 20; "Eksiksiz" 6 kart; "En fazla 1 eksik"te sayfalama; İngilizce özet doğru; sayfa 0,2 saniyede açılıyor.

### 37.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **426/426 geçti** |
| Tarif önerileri sayfası | Kontrol edildi; üç iyileştirme yapıldı |

---

## 38. Pişirdiklerim sayfası: favori durumu, düşülenler, sayfalama (30 Kasım 2026)

### 38.1 Kontrol

Pişirdiklerim sayfası, tarif sayfasındaki iyileştirmelerden (§37) sonra üçüncü kez kontrol edildi. Kontrol, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda yapıldı; kopyada 15 pişirme kaydı ve 3 favori vardı, favorilerden birinin (kremalı köfte) malzemeleri envanterde yoktu.

Hata yoktu: favoriler ve geçmiş listeleniyor, tarihler yerel biçimde, kişi sayıları doğru, satırlar hizalı, sekme ve filtre korunuyor (§34). Tarif sayfasındaki iyileştirmelerin burada eksik kaldığı üç nokta bulundu:

| # | Durum |
|---|---|
| 1 | Favorilerde "şimdi pişirebilir miyim?" bilgisi yoktu; köftenin malzemelerinin eksik olduğu ancak "Pişir"e basıp pencere açılınca görülüyordu |
| 2 | Bir pişirmede envanterden ne düşüldüğü veritabanında kayıtlı (`cooking_history_items`, "Geri al" için) ama ekranda görünmüyordu |
| 3 | "Tümü" seçiliyken bütün kayıtlar alt alta diziliyordu (15 kayıtta ~1900 piksel); zamanla yüzlerce satır olur |

Geliştiricinin onayıyla üçü de yapıldı.

### 38.2 Yapılanlar

- **Favori durumu:** her favorinin adının altında "Bütün malzemeler var" (yeşil) ya da "Eksik: sığır eti, ekmek, krema, limon" (turuncu). Hesap tarif kartları ve "Bunu pişirdim" penceresiyle aynı (`recipe_shortages` → `history.preview_with_stock`, §37): kişi sayısına ve miktarlara bakıyor; miktarsız tariflerde adlara.
- **Düşülenler:** her geçmiş satırının altında "Düşülenler: 6 adet yumurta, 4 adet domates, 4 adet biber". Miktarlar envanterdeki birimle gösteriliyor (un kg ile kayıtlıysa "0,15 kilogram un"). Hiçbir şey düşülmediyse ("Eksiklere rağmen pişirdim", envanter boş) "Envanterden bir şey düşülmedi". Yeni `history.get_history_items(history_ids)`: gösterilen satırların hepsi tek sorguda; aynı malzemenin farklı stok satırlarından düşülen miktarlar toplanıyor.
- **Sayfalama:** geçmişte ilk 10 kayıt; "Daha fazla göster (N kayıt daha)" 10'ar ekler; dönem filtresi değişince başa döner.
- Commit: `39a2e974` (birleştirme: `ae52f9c0`).

### 38.3 Doğrulama

- **4 yeni test:**
  - favoride hazır ve eksik durumu;
  - geçmiş satırında düşülenler;
  - 12 kayıtta 10 satır, "2 kayıt daha" ve tıklayınca 12 satır;
  - `get_history_items`: iki stok satırından düşülen yumurtanın toplanması, hiçbir şey düşülmeyen pişirme, boş liste.
- `main`'deki testlerin hepsi geçti: **430/430** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 254).
- Tarayıcıda: favorilerde iki "Bütün malzemeler var", köftede "Eksik: …"; geçmişte düşülenler; 10 satır → "Daha fazla göster" → 15; "Son 30 gün"de 10 kayıt, buton yok.

### 38.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **430/430 geçti** |
| Pişirdiklerim sayfası | Kontrol edildi; üç iyileştirme yapıldı |

---

## 39. Analiz sayfasının üçüncü kontrolü: grafiklerde yerel ondalık (30 Kasım 2026)

### 39.1 Kontrol

Analiz sayfası, tablolardaki ondalık değişikliğinden (§35) ve pişirme verisinden sonra yeniden kontrol edildi. Kontrol, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda yapıldı. Kopyadaki veriler: birkaç haftaya yayılmış 24 tüketim ve israf olayı, 4 israf nedeni, 8 pişirme, tarihi geçmiş ve yakında dolacak ürünler.

**Sorunsuz çalışanlar:**
- yakında sona erecek ve tarihi geçmiş tablolar (yerel tarih ve ondalık);
- tüketim ve israf özetleri;
- birim birim en çok israf edilenler;
- tüketim ve israf nedeni grafikleri;
- dönemsel grafik ("Tüm malzemeler"de olay sayısı; 25 günlük veride gün etiketleri okunuyor);
- pişirme grafikleri (tam tarif adları, eşit yükseklik, boş haftalar 0).

İlk ekran görüntüsünde dönemsel grafiğin gün etiketleri kesik görünmüştü; grafiğin tamamının görüntüsünde etiketlerin tam olduğu ("6 Kas", "8 Kas" …) anlaşıldı, kesiklik ekran görüntüsünün kenarından kaynaklanıyordu.

### 39.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| Türkçe ve Almanca ekranda grafik eksenleri ve ipuçları noktalı ondalık gösteriyordu ("0.05 … 0.45"), oysa §35'ten beri tablolar virgüllü ("0,45"). §35'teki düzeltmede grafikler gözden kaçmıştı | `show_chart`, Vega'nın sayı biçimini (`config.locale`) seçili dile göre veriyor: Türkçe ve Almancada ondalık virgül ve binlik nokta, İngilizcede varsayılan. Bütün grafikler bu fonksiyondan geçtiği için tek yerde düzeltildi |

Commit: `d37e035b` (birleştirme: `68b28d6c`).

### 39.3 Doğrulama

- **3 yeni test:** üç dilde grafik ayarı (Türkçe ve Almancada virgül, İngilizcede ayar yok).
- `main`'deki testlerin hepsi geçti: **433/433** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 257).
- Tarayıcıda: Türkçede eksen "0,00 … 0,45", İngilizcede "0.00 … 0.45".

### 39.4 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **433/433 geçti** |
| Analiz sayfası | Üçüncü kez kontrol edildi; grafiklerde yerel ondalık düzeltildi |

---

## 40. Envanter sayfasının ikinci kontrolü (30 Kasım 2026)

### 40.1 Kontrol

Envanter sayfası, §35'teki değişikliklerden sonra (Durum sütunu, yerel ondalık, çevrilen hata mesajları) ikinci kez kontrol edildi. Kontrol, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda yapıldı. Kopyada 21 ürün vardı: tarihi geçmiş, yakında dolacak, tarihsiz, aynı malzemenin iki birimde kaydı (domates adet ve kg).

§35'te denenmeyen durumlara bakıldı:

| Durum | Sonuç |
|---|---|
| Çok ürünlü tablo (21 ürün) | Son kullanma tarihine göre sıralı, tablo kendi içinde kayıyor; Durum sütunu doğru ("Tarihi geçti (2 gün önce)" kırmızı, "1 gün kaldı" turuncu, "4 gün kaldı" normal) |
| Stoğun tamamını tüketmek (1 l süt) | Tüketim olayı kaydedildi; ürün listeden kalktı, seçim listedeki ilk ürüne geçti. Envanterin kuralı gereği satır veritabanında 0 miktarla duruyor |
| Almanca ekranda çakışan güncelleme (domates adet → kg, aynı tarihli kg kaydı var) | Hata Almanca çıktı ("Es gibt bereits einen Eintrag mit gleichem Namen, gleicher Einheit und gleichem Ablaufdatum …"), kayıt değişmedi (§35'teki `explain_error`) |
| Bütün ürünleri silmek (20 ürün tek tek) | Sonunda "Envanter boş. Fotoğraf yükleyin veya manuel ekleyin."; hata yok |

§35'teki düzeltmeler de hâlâ çalışıyor: stoktan fazla miktarda doğru mesaj, Türkçede virgüllü ondalık, "GG.AA.YYYY" tarih alanları.

### 40.2 Sonuç

Yeni sorun bulunmadı; kodda değişiklik yapılmadı. Testler değişmedi: `main`'de **433/433** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 257).

### 40.3 Bu aşamanın sonundaki durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **433/433 geçti** |
| Envanter sayfası | İkinci kez kontrol edildi; sorun yok |

---

## 41. Tercihler sayfasının üçüncü kontrolü: alerjen uyarısı (30 Kasım 2026)

### 41.1 Kontrol

Tercihler sayfası bu kez diğer sayfalarla etkileşimi üzerinden kontrol edildi: tercihler değişince tarif sayfasındaki yeni özet, filtre ve miktar listesi (§37) ile Pişirdiklerim'deki favori durumu (§38) doğru güncelleniyor mu? Kontrol, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda yapıldı; kopyada 9 malzeme ve 2 favori (Menemen, Sebze çorbası) vardı.

**Sorunsuz çalışanlar:**
- Tercihlerden önce tarif sayfasında 94 tarif vardı. Vejetaryen, 4 kişi, "Eier" (yumurta) alerjisi ve mantar sevilmeyen olarak kaydedilince özet "33 tarif bulundu · 1 tanesi için bütün malzemeler var" oldu ve "Tercihlerine göre 61 tarif gizlendi" bilgisi çıktı.
- Kartlar "Malzemeler (4 kişilik)" ile geliyor; hiçbirinde yumurta yok.
- "Sevmediklerimi de göster" işaretlenince yalnız mantarlı tarif geri geldi (34 tarif, 60 gizli); yumurtalılar gizli kaldı.
- "Eksiksiz" filtresi tercihlerle birlikte doğru çalışıyor.

### 41.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| **Güvenlik açığı:** tarif sayfası alerjen içeren tarifi her zaman gizliyor (§25). Ama alerji sonradan eklenince favoriler ve geçmiş bu kuralı uygulamıyordu: yumurta alerjisine rağmen favorilerdeki Menemen yeşil "Bütün malzemeler var" gösteriyordu ve "Pişir"e basınca açılan pencerede uyarı yoktu. Kullanıcı alerjisi olan bir tarifi farkında olmadan pişirebilirdi | Yeni `preferences.allergens_in(recipe, prefs)`: tarifin alerjen malzemeleri (`filter_recipes` ile aynı eşleşme; üç dil ve çoğul, §26). Favorilerde ve geçmiş satırlarında kırmızı "Alerjen içeriyor: yumurta" (favoride malzeme durumunun yerine). Pişirme penceresinin en üstünde kırmızı uyarı: "Dikkat: bu tarif alerjilerinde olan malzeme içeriyor: yumurta. Bu yüzden tarif önerilerinde gizleniyor." |

Pişirme engellenmedi; karar kullanıcıya bırakıldı (örneğin tarifi başkası için pişiriyor olabilir).

Commit: `a7df7b75` (birleştirme: `2c261125`).

### 41.3 Doğrulama

- **2 yeni test:**
  - `allergens_in`: başka dilde ve çoğul yazılan alerji, birden çok alerjen, sevilmeyenin alerji sayılmaması, boş tercih;
  - arayüz: alerjiden önce favoriye eklenip pişirilen tarifin favoride ve geçmişte uyarıyla görünmesi ("Bütün malzemeler var" yok), pişirme penceresinde uyarı, tarif sayfasında gizli.
- `main`'deki testlerin hepsi geçti: **435/435** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 259).
- Tarayıcıda: favorilerde Menemen kırmızı "Alerjen içeriyor: yumurta"; pişirme penceresinin üstünde uyarı.

### 41.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **435/435 geçti** |
| Tercihler sayfası | Üçüncü kez kontrol edildi; alerjen uyarısı eklendi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (alerjen uyarısı; 4. kişi 259, toplam 435).
- 1. kişinin Windows'ta `git pull` sonrası `python -m pytest tests/test_receipt_reader.py -v -rs` ve `python -m pytest` çalıştırması; bir fiş okutup gerçek OCR'ı denemesi (modeller iner); sonuca göre Windows onayı (§36).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 42. Analiz sayfasının dördüncü kontrolü: pişirme grafiğinde üst üste binen çubuklar (30 Kasım 2026)

### 42.1 Kontrol

Analiz sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda baştan sona kontrol edildi. Kopyaya gerçekçi veri yüklendi: 10 malzeme (farklı birimlerde süt, tarihi geçmiş peynir ve domates), son 25 güne yayılmış 19 tüketim/israf kaydı ve son 30 güne yayılmış 7 pişirme (Menemen 3, Sebze çorbası 2, iki tarif 1'er).

**Sorunsuz çalışanlar:**
- Yakında sona eren ve tarihi geçmiş malzeme tabloları doğru; litre ve mililitre süt ayrı satırlarda.
- Tüketim (15) ve israf (4) özetleri, birim birim ayrılmış "En çok israf edilen malzemeler" tabloları; ondalıklar virgüllü ("0,75", "0,3").
- Tüketim grafikleri her birim için ayrı (gram, kilogram, litre, mililitre, adet); israf nedenleri grafiği.
- Dönemsel grafik: "Tüm malzemeler"de günlük olay sayısı ve altındaki tablo; tarihler "6 Kas" ve "06.11.2026" biçiminde.
- "Haftalık pişirme sayısı" elle hesaplanan değerlerle aynı (boş haftalar 0).
- Sayfada hiç hata çıkmadı.

### 42.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| "En çok pişirilen 5 tarif" grafiğinde 4 tarif olunca çubuklar birbirine yapışıyor, basamaklı tek bir şekil gibi görünüyordu. Çubuk kalınlığı az tarif için 48 piksele sabitlenmişti (§29); ama grafiğin toplam yüksekliği (260 px) başlık ve ekseni de içerdiği için çizim alanı yaklaşık 150 px, yani tarif başına yaklaşık 37 px kalıyordu | Sabit kalınlık kaldırıldı; çubuklar arasında her zaman boşluk bırakılıyor (`paddingInner=0.25`). Az tarifte kenar boşluğu büyütülüyor (1 tarifte en fazla 1, 4 ve üstünde 0,15; Vega-Lite 1'den büyüğünü kabul etmiyor), böylece tek bir çubuk bütün alanı kaplamıyor. Grafik yüksekliği değişmedi; yanındaki haftalık grafikle aynı hizada |

Tarayıcıda 4 tarifle ve 1 tarifle denendi; ikisinde de çubuklar ayrı ve orantılı.

Commit: `78eac757` (birleştirme: `b4ea89fb`).

### 42.3 Doğrulama

- **1 yeni test:** 1'den 5'e kadar tarif sayısında çubuk kalınlığının sabit olmadığı, çubuklar arasında boşluk bulunduğu ve tek tarifte kenar boşluğunun daha büyük olduğu kontrol ediliyor. Var olan test de yeni duruma göre güncellendi.
- `main`'deki testlerin hepsi geçti: **436/436** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 260).

### 42.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **436/436 geçti** |
| Analiz sayfası | Dördüncü kez kontrol edildi; pişirme grafiği düzeltildi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (4. kişi 260, toplam 436).
- 1. kişinin Windows'ta `git pull` sonrası `python -m pytest tests/test_receipt_reader.py -v -rs` ve `python -m pytest` çalıştırması; bir fiş okutup gerçek OCR'ı denemesi (modeller iner); sonuca göre Windows onayı (§36).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 43. Fotoğraf sayfasının ikinci kontrolü: kayıt mesajı ve fiş satırı (30 Kasım 2026)

### 43.1 Kontrol

Fotoğraf sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında (gerçek model ve EasyOCR ile), tarayıcıda kaydetmeye kadar uçtan uca denendi. Kopyada başta yalnız 1 l süt vardı.

**Sorunsuz çalışanlar:**
- Buzdolabı fotoğrafı: model 2 malzeme buldu (güven %35 ve %34); onaylanınca envantere eklendi.
- Market fişi (`fis_foto.jpg`): 7 ürün doğru miktar ve birimle forma geldi (domates 1,234 kg, yumurta 10 adet, süt 1 l, kaşar 400 g, patates 2 kg, soğan 0,85 kg, muz 1,1 kg).
- Kayıtta var olan stokla birleşme: 1 l süt + fişteki 1 l = 2 l; fotoğraftaki 2 yumurta + fişteki 10 = 12.
- Aynı fiş yeni bir oturumda yüklenince "Bu fişin malzemeleri daha önce kaydedildi" uyarısı çıkıyor ve kaydet düğmesi kapalı.
- Sayfada hiç hata çıkmadı.

### 43.2 Bulunan sorunlar ve çözümler

| Sorun | Çözüm |
|---|---|
| Kaydın hemen ardından "2 malzeme envantere eklendi" mesajının altında bir de "Bu fotoğrafın malzemeleri zaten kaydedildi" çıkıyordu; az önce kaydeden kullanıcıya "zaten" demek çelişkili | Kayıt başarılı olunca fotoğrafın/fişin özeti `just_saved_photo` olarak bir sonraki çalıştırmaya aktarılıyor; o çalıştırmada yalnız başarı mesajı gösteriliyor. Sonraki etkileşimde ve yeni oturumda "daha önce kaydedildi" uyarısı yine çıkıyor; tekrar kaydetme koruması değişmedi |
| Tartılı ürünlerde miktar fişin alt satırından okunuyor ama formda yalnız üst satır yazıyordu ("Fiş satırı: DOMATES KG"); kullanıcı 1,234 kg'ın nereden geldiğini göremiyordu | `parse_receipt` miktar satırını da ekliyor: "Fiş satırı: DOMATES KG / 1,234 KG X 24 , 90 30,73" |

Commit: `a1d3e4aa` (birleştirme: `098a8cf2`).

**Not:** fişten eklenen malzemeler veritabanında `source = 'image'` olarak kaydediliyor; 2. kişinin şeması kaynak olarak yalnız `manual` ve `image` kabul ediyor. Ayrı bir `receipt` değeri şema değişikliği gerektirir; şimdilik yapılmadı.

### 43.3 Doğrulama

- Var olan testlere eklenen adımlar (yeni test fonksiyonu yok):
  - fiş ve fotoğraf kaydında: kayıttan hemen sonra yalnız başarı mesajı, sonraki çalıştırmada "daha önce kaydedildi" / "already saved"; düğme iki durumda da kapalı;
  - `parse_receipt`: tartılı üründe kaynak satır miktar satırını içeriyor, tek satırlı üründe değişmiyor.
- `main`'deki testlerin hepsi geçti: **436/436** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 260).
- Tarayıcıda: kayıttan sonra tek başarı mesajı; fiş satırlarında miktar satırları görünüyor.

### 43.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **436/436 geçti** |
| Fotoğraf sayfası | İkinci kez kontrol edildi; iki küçük sorun düzeltildi |

**Kalan işler:**
- 1. kişinin Windows'ta `git pull` sonrası `python -m pytest tests/test_receipt_reader.py -v -rs` ve `python -m pytest` çalıştırması; bir fiş okutup gerçek OCR'ı denemesi (modeller iner); sonuca göre Windows onayı (§36).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 44. Tarif önerileri sayfasının ikinci kontrolü: miktara göre sıralama (30 Kasım 2026)

### 44.1 Kontrol

Tarif önerileri sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda kontrol edildi. Kopyada az miktarlı, gerçekçi bir envanter vardı: 2 yumurta (yarın doluyor), 3 domates, 1 soğan, 500 ml süt, 100 g peynir, 1 kg patates, 2 biber (bugün doluyor), 50 g tereyağı, 1 kg un.

**Sorunsuz çalışanlar:** özet ("98 tarif bulundu · 3 tanesi için bütün malzemeler var"), filtreler (Hepsi / Eksiksiz / En fazla 1 eksik), kartlardaki 2 kişilik miktar listesi ve yetersizlik nedeni ("3 adet yumurta — envanterde 2 adet"), yakında dolacak malzeme açıklaması ("biber (bugün), yumurta (yarın), domates (2 gün içinde)"), üç dil.

### 44.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| Tarif motoru (3. kişi) sıralarken yalnız malzeme adlarına bakıyor: 2 yumurta varken 3-4 yumurtalı tarifler "eksiksiz" sayılıyordu. İlk 6 kart (Menemen, Domatesli yumurta, omletler) başlıkta "Eşleşme: 100%" diyor ama içinde "yumurta yetersiz" yazıyordu; gerçekten pişirilebilen Pankek ve Krep 7. ve 10. sıradaydı. Özet (§37'den beri miktara bakıyor) doğru olduğu için kartlarla çelişiyordu | Arayüz kartları, özetle aynı miktar hesabındaki eksik sayısına göre yeniden sıralıyor (`sorted` kararlı olduğundan eşitlikte motorun sırası, yani öncelik puanı, süre ve id korunuyor). Kart başlığına durum eklendi: "Pankek — Eşleşme: 100% · hepsi var", "Menemen — Eşleşme: 100% · 1 eksik/yetersiz" (İngilizce "all in stock" / "missing/short", Almanca "alles vorrätig" / "fehlt/zu wenig"). Tarif motorunun fonksiyonları değiştirilmedi |

Düzeltmeden sonra ilk üç kart Pankek, Krep ve Yorkshire pudingi (özetteki 3 tarif); ardından 1 eksiği olanlar geliyor.

Commit: `5f7ed443` (birleştirme: `75b68d22`).

### 44.3 Doğrulama

- **1 yeni test:** 2 yumurtayla, motorda önde olan 4 yumurtalı tarifin 1 yumurtalı tarifin arkasına geçtiği; başlıklarda "hepsi var" ve "1 eksik/yetersiz" yazdığı; özetin "2 tarif bulundu · 1 tanesi için bütün malzemeler var" olduğu.
- `main`'deki testlerin hepsi geçti: **437/437** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 261).
- Tarayıcıda: Türkçe, İngilizce ve Almanca başlıklar; "En fazla 1 eksik" filtresi; hiç hata yok.

### 44.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **437/437 geçti** |
| Tarif önerileri sayfası | İkinci kez kontrol edildi; sıralama miktara göre düzeltildi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (miktara göre sıralama; 4. kişi 261, toplam 437).
- 1. kişinin Windows'ta `git pull` sonrası `python -m pytest tests/test_receipt_reader.py -v -rs` ve `python -m pytest` çalıştırması; bir fiş okutup gerçek OCR'ı denemesi (modeller iner); sonuca göre Windows onayı (§36).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 45. 1. kişinin model raporu: fotoğraf onay formunda uyarılar (30 Kasım 2026)

### 45.1 Rapor

1. kişi, YOLO modelinin eğitim sürecini, performansını ve sınırlamalarını anlatan bir değerlendirme raporu paylaştı (29.11.2026). Özet:
- **Yazılım tarafı tamam:** CV modülünün 37 testi Windows'ta geçiyor; model yükleme, tespit, sayım, mükerrer kutu ayıklama ve veri sözleşmesi çalışıyor.
- **Model performansı yetersiz:** V2 (entegre model) ortak test setinde precision %36,1, recall %46,3, mAP@50 %41,6. Sınıf bazında mAP@50: domates %0,98, yumurta %2,83, havuç %18,2, muz %29,6; patates %90,5 ve brokoli %89,8.
- **Manuel test:** 7 örnek görüntüde yalnız patates ve brokoli doğru bulundu; elma, muz, havuç ve yumurta hiç algılanmadı, domates havuç olarak algılandı.
- **Olası nedenler:** sınıf dengesizliği (ilk veri setinde 26.521 patates nesnesine karşı 24 muz, 30 havuç), veri setleri arası görüntü farkları, benzer görünen ürünler, CPU'da eğitim. Domatesin validation (%76,2) ile test (%0,98) arasındaki farkının nedeni henüz bilinmiyor.
- **Öneri:** V2 korunsun, sınırlamalar raporda açıkça yazılsın, V3 eğitimi zaman ve donanım olursa ayrı bir branch'te (`feature/model-v3`) yapılsın; kullanıcı onayı korunsun.

Rapordaki metrikler `README_CV.md` ve sunum sayfasıyla karşılaştırıldı; aynı.

### 45.2 Arayüzde yapılanlar

Rapor (§14), modelin çıktısının kullanıcı onayı olmadan envantere yazılmaması gerektiğini vurguluyor. Onay formu zaten vardı; artık kullanıcıya neyi kontrol etmesi gerektiğini de söylüyor:

| Değişiklik | Ayrıntı |
|---|---|
| Genel not | "Tespit edilen malzemeler" başlığının altında: model bir prototip; bazı ürünleri bulamayabilir ya da karıştırabilir; her satırı fotoğrafla karşılaştır, eksikleri elle ya da "Market fişi" sekmesinden ekle |
| Zayıf sınıf uyarısı | Domates, yumurta, havuç ve muz satırlarında turuncu "Model bu malzemede sık yanılıyor; fotoğrafla karşılaştırıp adını kontrol et" (`WEAK_DETECTION_CLASSES`; ortak test setinde mAP@50 %30'un altındaki sınıflar) |
| Düşük güven uyarısı | Güveni %50'nin altındaki tespitlerde "Düşük güven: model bu tespitten emin değil" (`LOW_CONFIDENCE = 0.5`; modelin kendi eşiği 0,25) |

Uyarılar üç dilde. Görüntü tanıma modülüne (1. kişi) dokunulmadı; değişiklik yalnız arayüzde.

Commit: `07f51e0e` (birleştirme).

### 45.3 Doğrulama

- **1 yeni test:** zayıf sınıf (domates), düşük güven (süt %34) ve uyarısız satır (brokoli %93) ayrı ayrı doğru işaretleniyor; genel not görünüyor; İngilizce metin.
- `main`'deki testlerin hepsi geçti: **438/438** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 262).
- Tarayıcıda gerçek modelle: `buzdolabi.jpg`'de yumurta (%35) iki uyarı, süt (%34) düşük güven uyarısı aldı; `test_images/fridge_test.png`'de brokoli (%93) uyarısız.

### 45.4 `README_CV.md`'de eskimiş ifadeler (1. kişinin dosyası; değiştirilmedi)

- 290. satır: "33 passed" ve "Clean-environment tests remain pending"; raporda 37/37 test ve temiz Windows ortamı testi tamam.
- 279. satır: "live integration remains pending"; entegrasyon tamamlandı.
- 360. satır: "final delivery is conditional on the pending checks"; 244. ve 352. satırlarda da "pending" ifadeleri.
- Raporun bazı bölümleri README'de yok: V1'in kendi validation ve test sonuçları, sınıf bazlı validation tablosu, 7 görüntülük manuel test, sınıf başına eğitim örneği sayıları, V3 önerileri.

### 45.5 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **438/438 geçti** |
| Fotoğraf onay formu | Model sınırlamalarına göre uyarılar eklendi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (model uyarıları ve manuel test sonucu; 4. kişi 262, toplam 438).
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- 1. kişinin Windows'ta `git pull` sonrası `python -m pytest tests/test_receipt_reader.py -v -rs` ve `python -m pytest` çalıştırması; bir fiş okutup gerçek OCR'ı denemesi (modeller iner); sonuca göre Windows onayı (§36).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 46. 1. kişinin Windows uyumluluk ve OCR raporunun kontrolü (30 Kasım 2026)

### 46.1 Rapor

1. kişi, OCR paketleri eklendikten sonra Windows'ta (Python 3.14.3) yaptığı uyumluluk testinin raporunu paylaştı. Test edilen commit: `0ccd66b7` (`feature/image-recognition`). Özet:
- Ana ortamda ve sıfırdan kurulan temiz sanal ortamda `pip install -r requirements.txt` ve `pip check` sorunsuz; iki OpenCV paketi (5.0.0.93) birlikte kurulu; OpenCV, EasyOCR ve YOLO aynı işlemde import ediliyor.
- Gerçek YOLO testi (`test_images/fridge_test.png`): brokoli 2 adet, ortalama güven 0,927; önceki sonuçla aynı. CV testleri 37/37.
- Gerçek OCR testi iki ortamda da geçti (6 uyarı: quantization ve `pin_memory`).
- Temiz ortamda tüm testler: 415/415. Streamlit iki ortamda da açıldı; gerçek fiş okutuldu.
- Önceki kurulum sorunları: Git "Filename too long" (yerel `core.longpaths` ile çözüldü) ve watchdog (§31'de düzeltildi).
- **Açık hata:** `test_deskew_finds_rotation_angle` tek başına çalışınca `cv2.imread` Türkçe karakterli yolda `None` döndürdüğü için başarısız, tüm testlerle birlikte geçiyor; `read_receipt` içinde de aynı risk. Öneri: `np.fromfile` + `cv2.imdecode`, Türkçe dosya adı ve klasör için regresyon testleri.

### 46.2 Kontrol sonucu

| Rapordaki konu | Durum |
|---|---|
| Türkçe karakterli yol hatası | **Zaten düzeltilmiş (§36).** Rapor düzeltmeden önceki bir commit'i test etmiş; `main` 38 commit ileride. `receipt_reader.load_image` önerilen yöntemi kullanıyor; kodda `cv2.imread` kalmadı. Türkçe dosya adı, Türkçe klasör, boş/bozuk/olmayan dosya ve Windows davranışını taklit eden regresyon testleri var. `test_deskew_finds_rotation_angle` tek başına geçiyor; `tests/test_receipt_reader.py` tek başına 29/29 |
| Tek başına / tüm testlerle farkı | **Nedeni bulundu:** ultralytics yalnız Windows'ta `cv2.imread`'i Unicode uyumlu kendi sürümüyle değiştiriyor. Tüm testler birlikte çalışınca görüntü tanıma testleri ultralytics'i yüklediği için hata gizleniyordu. Düzeltme bu yan etkiye bağlı değil |
| Aynı işlemde art arda gerçek YOLO ve OCR | Denendi (macOS): Türkçe karakterli klasörde ("Çağrı Masaüstü/buzdolabı.png", "market_fişi.jpg") iki tur; YOLO brokoli 2 adet 0,927 (1. kişiyle aynı), OCR 7 ürün doğru. Windows'ta denenmesi 1. kişide |
| Git "Filename too long" | `datasets/` içinde 200 karakterden uzun 185 dosya yolu var (en uzunu 278). README'nin Windows bölümüne `git clone -c core.longpaths=true` ve indirilmiş depo için `git config --local core.longpaths true` + `git restore --source=HEAD --staged --worktree -- :/` eklendi |
| Python 3.14 | README'ye "Windows'ta 3.14 ile test edildi" eklendi |
| 6 uyarı | README'ye zararsız olduğu notu eklendi; rapordaki öneriye uyularak paket sürümü değiştirilmedi |

Commit: `77732b47` (birleştirme).

### 46.3 Doğrulama

- `python -m pytest tests/test_receipt_reader.py::test_deskew_finds_rotation_angle`: 1 passed; `tests/test_receipt_reader.py`: 29 passed.
- `main`'deki testlerin hepsi geçti: **438/438** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 262). Kod değişmediği için test sayısı aynı.

### 46.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **438/438 geçti** |
| Windows uyumluluğu | Kurulum ve CV onaylandı; Türkçe yol düzeltmesi sonrası 1. kişinin son kontrolü bekleniyor |

**Kalan işler:**
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- Sunum sayfasının güncellenmesi (model uyarıları ve manuel test sonucu; 4. kişi 262, toplam 438).
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 47. Pişirdiklerim sayfasının dördüncü kontrolü: eksik pişirme işareti (30 Kasım 2026)

### 47.1 Kontrol

Pişirdiklerim sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda kontrol edildi. Kopyada 4 favori (Menemen, Pankek, Lahana sarması, Peynirli omlet), son 40 güne yayılmış 13 pişirme ve peynir alerjisi vardı.

**Sorunsuz çalışanlar:**
- Favori durumları: Menemen ve Pankek "Bütün malzemeler var", Lahana sarması "Eksik: lahana, pirinç, sığır eti", Peynirli omlet kırmızı "Alerjen içeriyor: peynir" (§41).
- Favoriden pişirme: Pankek penceresi açıldı; onaylanınca 2 yumurta, 0,15 kg un, 0,25 l süt ve 30 g tereyağı düşüldü; "Geri al" ile stok birebir eski hâline döndü.
- Geçmiş: ilk 10 kayıt, "Daha fazla göster (3 kayıt daha)" ile 13; son 7 gün 2, son 30 gün 9 kayıt (doğru); dil değişince Geçmiş sekmesi seçili kalıyor.
- Sayfada hiç hata çıkmadı.

### 47.2 Bulunan eksik ve çözüm

| Sorun | Çözüm |
|---|---|
| "Eksiklere rağmen pişirdim" ile yapılan pişirmeler geçmişte sıradan kayıt gibi görünüyordu: Omlet satırında yalnız "Düşülenler: 0,05 litre süt" yazıyor, yumurtanın neden düşülmediği anlaşılmıyordu; hiçbir şey düşülmemiş kayıtta da yalnız "Envanterden bir şey düşülmedi" vardı | Yeni `history.not_deducted(recipe, servings, items)`: tarifin o kişi sayısındaki ihtiyacı (`_requirements`) düşülenlerle karşılaştırılır; birimler aynı ailede çevrilir (1 l = 1000 ml). Tam düşülemeyen malzeme varsa satırda turuncu "Eksiklere rağmen pişirildi; tam düşülemeyen: yumurta". Tam pişirmelerde ve miktarsız tariflerde çıkmaz. Üç dilde. Şema değişmedi |

Commit: `51ea13bf` (birleştirme).

### 47.3 Doğrulama

- **2 yeni test:**
  - `not_deducted`: eksik pişirmede yalnız eksik malzeme; birim çevrilen tam pişirmede (1 l süt, tarif 500 ml) boş liste; hiçbir şey düşülmemişse bütün malzemeler; miktarsız tarifte boş liste;
  - arayüz: bir eksik ve bir tam pişirme varken işaret yalnız bir kez (eksik olanda).
- `main`'deki testlerin hepsi geçti: **440/440** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 264).
- Tarayıcıda: geçmişte 6 eksik pişirme işaretli ("yumurta, domates", "yumurta, biber"…); Almanca metin; hiç hata yok.

### 47.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **440/440 geçti** |
| Pişirdiklerim sayfası | Dördüncü kez kontrol edildi; eksik pişirme işareti eklendi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (eksik pişirme işareti; 4. kişi 264, toplam 440).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 48. Tercihler sayfasının dördüncü kontrolü: alerji grupları ve eşleşmeyen ad uyarısı (30 Kasım 2026)

### 48.1 Kontrol

Tercihler sayfası bu kez alerji güvenliği açısından kontrol edildi: kullanıcının yazabileceği adlar gerçek 100 tarifin 37 malzemesiyle eşleştirildi (`_ingredient_mentions`). Tarayıcı kontrolü, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında yapıldı (8 malzeme; başta 81 tarif).

**Sorunsuz çalışanlar:** "yumurta", "Eier", "eggs" → yumurta; "domatesler", "Tomaten" → domates; "mantar", "Pilze" → mantar; "et" → sığır eti, tavuk, sosis; "balık" → balık.

### 48.2 Bulunan sorunlar ve çözümler

| Sorun | Çözüm |
|---|---|
| **Güvenlik açığı:** en sık görülen alerjilerden "süt ürünleri", "laktoz" ve "gluten" hiçbir tarifle eşleşmiyordu; bunları alerji olarak giren kullanıcı peynirli, tereyağlı, unlu ve makarnalı tarifleri görmeye devam ediyordu | `CATEGORY_TERMS`'e iki grup eklendi ("et" ve "balık" gibi): `SUT_URUNLERI` (süt, peynir, tereyağı, krema, yoğurt) için "süt ürünleri", "süt ürünü", "laktoz", "dairy", "lactose", "Milchprodukte", "Laktose"; `GLUTENLI` (un, ekmek, makarna, bulgur) için "gluten". Grup adı kayıtta olduğu gibi kalır. Pişirdiklerim'deki alerjen uyarısı (`allergens_in`, §41) da grupları tanıyor. Alerjiler bölümünün açıklamasına grupların yazılabileceği eklendi |
| **Güvenlik açığı:** yazım hatası ("yumurtta") ya da tariflerde geçmeyen bir ad ("fıstık") sessizce kaydediliyordu; hiçbir tarif gizlenmiyor ama kullanıcı korunduğunu sanıyordu | Yeni `preferences.matches_any_recipe(term, recipes)`. Ekleme anında uyarı: "\"yumurtta\" hiçbir tarifte geçmiyor; bu adla gizlenecek tarif yok. Yazımı kontrol et (ör. \"yumurta\", \"süt ürünleri\", \"gluten\")."; listede o adın yanında turuncu "tariflerde geçmiyor". Ad yine kaydedilir (tarif veri kümesi büyürse işe yarar). Tarifler okunamazsa uyarı gösterilmez (yanlış uyarı verilmesin) |

Üç dilde. Commit: `b61523da` (birleştirme).

**Not:** "fıstık", "fındık" gibi kuruyemişler 100 tarifin hiçbirinde geçmiyor; onlar için uyarı doğru bir bilgi.

### 48.3 Doğrulama

- **9 yeni test:**
  - süt ürünleri grubu (6 yazım: "süt ürünleri", "Süt Ürünleri", "laktoz", "dairy", "Milchprodukte", "Laktose") 5 süt ürünlü tarifi gizliyor, yumurtalı tarifi gizlemiyor;
  - gluten grubu 4 tarifi gizliyor, pilavı gizlemiyor; `allergens_in` grubu tanıyor;
  - `matches_any_recipe`: tanınan ad, başka dildeki ad ve gruplar eşleşiyor; yazım hatası ve tariflerde olmayan ad eşleşmiyor;
  - arayüz: "yumurtta" eklenince uyarı ve liste işareti, "Eier" eklenince uyarı yok.
- `main`'deki testlerin hepsi geçti: **449/449** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 273).
- Tarayıcıda: "yumurtta" eklenince uyarı, tarif sayısı değişmedi (81); "süt ürünleri" eklenince 54 tarif gizlendi (27 kaldı); "Gluten" eklenince toplam 66 gizli (15 kaldı); İngilizcede "not in any recipe"; hiç hata yok.

### 48.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **449/449 geçti** |
| Tercihler sayfası | Dördüncü kez kontrol edildi; iki alerji güvenliği açığı kapatıldı |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (alerji grupları ve eşleşmeyen ad uyarısı; 4. kişi 273, toplam 449).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 49. Envanter sayfasının üçüncü kontrolü: miktar alanlarının ondalığı (30 Kasım 2026)

### 49.1 Kontrol

Envanter sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda kontrol edildi. Kopyada fişten gelir gibi 1,234 kg domates, 10 yumurta ve tarihi dün geçmiş 0,85 l süt vardı.

**Sorunsuz çalışanlar:** miktarı 0'a inen satırlar tabloda gösterilmiyor (`list_all` yalnız `quantity > 0`); tarihi geçmiş süt kırmızı "Tarihi geçti"; düzenleme ve güncelleme; sayfada hiç hata yok.

### 49.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| Düzenleme, tüketim ve israf formlarındaki miktar alanları Streamlit'in varsayılan biçimiyle 2 ondalık gösteriyordu: fişten gelen 1,234 kg domates düzenleme formunda "1.23" görünüyor, tüketime "0.234" yazınca alan "0.23"e dönüyordu. Değer arka planda doğru kalıyordu (0,234 düşüldü, 1,0 kg kaldı; yalnız tarih değiştirilince miktar 1,234 kaldı), ama kullanıcı yanlış miktar girdiğini sanabilirdi | Yeni `qty_input_options(unit)`: kg ve l'de `format="%.3f"` (fotoğraf/fiş formuyla aynı, §33); adım adette 1, g ve ml'de 10, kg ve l'de 0,1. Düzenleme, tüketim ve israf alanlarına uygulandı |

Commit: `b7849d22` (birleştirme).

**Not:** "Sil" düğmesi onay istemeden siliyor. Silinen malzemenin tüketim/israf geçmişi korunuyor (2. kişinin şeması, `ON DELETE SET NULL`), ama yanlışlıkla basılırsa malzeme kayboluyor; onay adımı istenirse eklenebilir.

### 49.3 Doğrulama

- **1 yeni test:** 1,234 kg domateste düzenleme, tüketim ve israf alanlarının biçimi `%.3f`, düzenleme değeri 1,234; yumurtada tüketim adımı 1, biçim `%.2f`.
- `main`'deki testlerin hepsi geçti: **450/450** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 274).
- Tarayıcıda: düzenleme alanı "1.234", tüketim alanı "0.234"; veritabanında 1,0 kg kaldı; hiç hata yok.

### 49.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **450/450 geçti** |
| Envanter sayfası | Üçüncü kez kontrol edildi; miktar alanları düzeltildi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (4. kişi 274, toplam 450).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 50. Analiz sayfasının beşinci kontrolü: dönemsel grafikte boş dönemler (30 Kasım 2026)

### 50.1 Kontrol

Analiz sayfası bu kez önceki kontrollerde denenmeyen durumlarla, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda kontrol edildi: aynı malzeme iki birimde (3 l ve 1000 ml süt), silinmiş bir malzemenin olayı (balık; `ingredient_id` NULL), olaylar 15 güne yayılmış ve aralarında boş haftalar var, haftalık görünüm, Almanca, pişirme kaydı yok.

**Sorunsuz çalışanlar:**
- Süt litre ve mililitre için ayrı grafik ve tabloda; birimler toplanmıyor.
- Silinmiş balığın tüketim olayı analizde ve malzeme seçiminde duruyor.
- Dil değişince seçili malzeme korunuyor (süt → Milch); başlıklar ve hafta etiketleri Almanca ("Woche ab 16. Nov.").
- Pişirme kaydı yokken "Henüz pişirme kaydı yok."; hiç hata yok.

### 50.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| Dönemsel grafiğin zaman ekseni kayıtsız dönemleri atlıyordu: haftalık süt (litre) grafiğinde "16 Kas haftası"nın hemen yanında "30 Kas haftası" duruyor, aradaki 23 Kas haftası görünmediği için haftalar ardışık gibi okunuyordu; günlük grafikte de 7 Kas'tan sonra 9 Kas geliyordu. "Haftalık pişirme sayısı" grafiği (§27) boş haftaları 0 olarak gösterdiği için iki grafik tutarsızdı | `period_chart`'a `fill_period` ("day"/"week") eklendi: ilk ve son kayıt arasındaki bütün günler/haftalar x ekseninin alanına (`scale.domain`) konuyor, kayıtsız olanlar boş kalıyor. Veri ve grafiğin altındaki tablo değişmedi (yalnız kayıtlı dönemler). Arayüz hem "Tüm malzemeler" (olay sayısı) hem tek malzeme (miktar) grafiğine seçili dönemi geçiriyor |

Commit: `b48e6c83` (birleştirme).

### 50.3 Doğrulama

- **1 yeni test:** iki hafta arayla iki kayıtta eksen 3 hafta (ortadaki boş), veri 2 satır; günlükte 6 ve 9 Kasım arasında 4 gün; `fill_period` verilmezse eski davranış.
- `main`'deki testlerin hepsi geçti: **451/451** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 275).
- Tarayıcıda: "16 Kas haftası · 23 Kas haftası (boş) · 30 Kas haftası"; Almancada "Woche ab 23. Nov." boş; hiç hata yok.

### 50.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **451/451 geçti** |
| Analiz sayfası | Beşinci kez kontrol edildi; zaman ekseni düzeltildi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (boş dönemler; 4. kişi 275, toplam 451).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 51. Fotoğraf sayfasının üçüncü kontrolü: çoğul adlar, 0 miktar, ad korunması (30 Kasım 2026)

### 51.1 Kontrol

Fotoğraf sayfası bu kez önceki kontrollerde (§34, §43, §45) denenmeyen yollarla, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda (gerçek model ve EasyOCR ile) kontrol edildi: elle ekleme formunda başka dilde ve çoğul ad, boş ad, 0 miktar, eş anlamlı ve tanınmayan ad; fiş sekmesine fiş olmayan bir fotoğraf; onay formunda ad düzenleyip dil değiştirme.

**Sorunsuz çalışanlar:** boş ad hatası; "Kıyma" → sığır eti; tanınmayan ad ("xyzabc") olduğu gibi ekleniyor (kitapçıktaki "desteklenmeyen malzemeler elle eklenebilir" kuralı); fiş sekmesine buzdolabı fotoğrafı yüklenince "Fişte tanınan bir malzeme bulunamadı" bilgisi ve tanınmayan satır listesi; işareti kaldırılan satır dil değişince işaretsiz kalıyor; hiç hata yok.

### 51.2 Bulunan sorunlar ve çözümler

| Sorun | Çözüm |
|---|---|
| Elle eklemede "Tomaten" yazınca `ingredient_key` "tomato" yerine "tomaten" döndürüyordu: ayrı bir envanter satırı açılıyor, tariflerle eşleşmiyordu. Tercihler sayfası çoğulu tanıyordu (§26), ekleme formu tanımıyordu | `ingredient_key`'e çoğul ek denemesi eklendi ("ler", "lar", "es", "en", "er", "s", "n", "e"); ek yalnız kalan kök bilinen bir adsa atılıyor ("pasta" pasta kalıyor). Almanca sesli harf değişen çoğullar için eş anlamlı: "äpfel" → elma, "möhre" → havuç. Envanterdeki ad düzenleme alanı da aynı fonksiyonu kullandığı için orada da geçerli |
| Elle eklemede miktar 0 kabul ediliyordu: envanter 0'ı kabul ettiği için "süt eklendi" deniyor ama 0'lık satır listede görünmüyordu | Arayüzde kontrol: miktar 0 ise "Miktar sıfırdan büyük olmalı." ve kayıt yok (fotoğraf onay formundaki kuralla aynı) |
| Onay formunda kullanıcı adı düzeltip (model "yumurta", kullanıcı "domates") dili değiştirince düzeltme kayboluyor, alan tespitteki ada ("egg") dönüyordu: ad alanı dile bağlı anahtarla yeniden çiziliyor | Düzenlenen adın anahtarı (`ingredient_key`, ör. "tomato") oturumda saklanıyor ve yeni dilde gösteriliyor ("tomato", "Tomate") |

Commit: `168ed83f` (birleştirme).

### 51.3 Doğrulama

- **13 yeni test:**
  - elle eklemede 11 yeni yazım: "Tomaten" (Almanca ve Türkçe ekranda), "domatesler", "eggs", "Kartoffeln", "Zwiebeln", "Äpfel", "Möhren", "soğanlar" doğru anahtara; "pasta" ve "xyzabc" değişmeden;
  - elle eklemede 0 miktar reddediliyor;
  - onay formunda düzenlenen ad İngilizce ve Almancaya geçince korunuyor ve öyle kaydediliyor.
- `main`'deki testlerin hepsi geçti: **464/464** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 288).
- Tarayıcıda: "Tomaten 3" eklenince var olan 2 domatesle birleşti (5 adet); 0 miktar hatası; düzenlenen "domates" İngilizcede "tomato"; hiç hata yok.

### 51.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **464/464 geçti** |
| Fotoğraf sayfası | Üçüncü kez kontrol edildi; üç sorun düzeltildi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (çoğul adlar, 0 miktar; 4. kişi 288, toplam 464).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 52. Tarif önerileri sayfasının üçüncü kontrolü: tarihi geçmiş stokun nedeni (30 Kasım 2026)

### 52.1 Kontrol

Tarif önerileri sayfası bu kez önceki kontrollerde (§37, §44) denenmeyen durumlarla, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda kontrol edildi: tarihi 2 gün önce geçmiş 4 biber, yarın dolacak domates, Tercihler'de 4 kişi, karttan favoriye ekleme ve pişirme, filtre ve "Daha fazla göster" açıkken dil değiştirme.

**Sorunsuz çalışanlar:**
- 4 kişilik tercih: kartlarda "Malzemeler (4 kişilik)" ve ölçeklenmiş miktarlar; pişirme penceresi 4 kişiyle açılıyor.
- Karttan "Favorilere ekle" → düğme "Favorilerden çıkar" oluyor.
- Karttan pişirme: envanterden düşüldü; özet hemen güncellendi ("99 tarif bulundu · 9 tanesi için bütün malzemeler var" → "· 1 tanesi"; yumurta 8'den 4'e indiği için beklenen).
- "En fazla 1 eksik" filtresi ve "Daha fazla göster" ile açılan 20 kart İngilizceye geçince korunuyor; hiç hata yok.

### 52.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| Menemen kartında tarihi geçmiş biber için "4 adet biber — birim uyuşmuyor (envanterde adet)" yazıyordu: tarif de envanter de adet kullandığı için mesaj anlamsızdı; asıl neden tarihin geçmesiydi. Nedeni seçen kod birim listesine tarihi geçmiş satırları da katıyordu (tarif motoru ve pişirme o satırları kullanmıyor) | Tarihi geçmiş satırlar ayrı tutuluyor; birim kontrolüne yalnız kullanılabilir stok giriyor. Kullanılabilir stok yoksa ve tarihi geçmiş stok varsa neden "envanterdekinin tarihi geçmiş" (İngilizce "the stock is past its expiry date", Almanca "der Vorrat ist abgelaufen"). Gerçek birim uyuşmazlığında (kg domates, tarif adet) eski mesaj korunuyor |

Commit: `2272d52e` (birleştirme).

### 52.3 Doğrulama

- **1 yeni test:** tarihi geçmiş domates (adet) için kartta "1 adet domates — envanterdekinin tarihi geçmiş", "birim uyuşmuyor" yok; İngilizce metin. Var olan birim uyuşmazlığı testi (§37) değişmeden geçiyor.
- `main`'deki testlerin hepsi geçti: **465/465** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 289).
- Tarayıcıda: Menemen kartında "4 adet biber — envanterdekinin tarihi geçmiş".

### 52.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **465/465 geçti** |
| Tarif önerileri sayfası | Üçüncü kez kontrol edildi; tarihi geçmiş stokun nedeni düzeltildi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (tarihi geçmiş nedeni; 4. kişi 289, toplam 465).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 53. Pişirdiklerim sayfasının beşinci kontrolü: adet yuvarlama ve pencerede ondalık (30 Kasım 2026)

### 53.1 Kontrol

Pişirdiklerim sayfası bu kez pişirme penceresinin ayrıntılarıyla, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, tarayıcıda kontrol edildi: kişi sayısını değiştirme, "Eksiklere rağmen pişirdim", pencereyi kapatıp yeniden açma, "Tekrar pişir"in kişi sayısı, tarif listesinde olmayan favori ve favoriden çıkarma. Kopyada 2 favori (Menemen, Pankek), listede olmayan bir favori ("Old Recipe") ve 3 kişilik bir Omlet kaydı vardı.

**Sorunsuz çalışanlar:**
- Kişi sayısı 2'den 6'ya çıkınca tablo güncelleniyor; yetersiz malzeme varken "Onayla" kapalı ve "Eksiklere rağmen pişirdim" çıkıyor.
- Esc ile kapanan pencere yeniden açılınca kişi sayısı varsayılanda (2).
- Eksik pişirmede eldeki kadarı düşülüyor ve geçmişte işaretleniyor (§47).
- "Tekrar pişir" kaydın kişi sayısıyla (3) açılıyor.
- Listede olmayan favoride "Bu tarif artık tarif listesinde yok." ve favoriden çıkarılabiliyor; hiç hata yok.

### 53.2 Bulunan sorunlar ve çözümler

| Sorun | Çözüm |
|---|---|
| Kişi sayısına göre ölçeklemede adetli malzemeler kesirli çıkıyordu: 2 kişilik Omlet 3 yumurta istiyor, 3 kişide 4,5 adet; pişirince 4,5 yumurta düşülüyor, envanterde ve geçmişte "1,5 adet yumurta" görünüyordu | `preferences.scale_servings`: birimi `piece` olan miktarlar yarım yukarı yuvarlanıyor, en az 1 (3 kişide 5 yumurta, 1 kişide 2; 1 yumurtalı tarif 1 kişide 1). Diğer birimler orantılı (3 kişide 150 ml süt). Tarif kartları, pişirme penceresi ve pişirme aynı fonksiyonu kullandığı için hepsinde geçerli |
| Pişirme penceresindeki miktarlar ondalık noktayla yazılıyordu ("1.5 adet"); uygulamanın geri kalanı Türkçe ve Almancada virgül kullanıyor (§35) | Pencere `fmt_qty` kullanıyor: "1,5 adet", "0,75 litre" |

Commit: `d8469e5a` (birleştirme).

### 53.3 Doğrulama

- **6 yeni test:** `scale_servings` 1, 3, 4, 5 ve 12 kişide yumurtayı tam sayıya yuvarlıyor, sütü orantılı ölçekliyor, 0,5 adet en az 1 oluyor; pişirme penceresinde "1,5 adet" (nokta yok). Var olan bir test yeni kurala göre güncellendi (3 kişide domates 1,5 → 2).
- `main`'deki testlerin hepsi geçti: **471/471** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 295).
- Tarayıcıda: 3 kişilik Omlet penceresinde "Gereken 5 adet"; onaylanınca tam 5 yumurta düşüldü (10 → 5).

### 53.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **471/471 geçti** |
| Pişirdiklerim sayfası | Beşinci kez kontrol edildi; adet yuvarlama ve ondalık düzeltildi |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (adet yuvarlama; 4. kişi 295, toplam 471).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 54. Tercihler sayfasının beşinci kontrolü: grup adları tek anahtarla ve seçili dilde (1 Aralık 2026)

### 54.1 Kontrol

Tercihler sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, üç dilde tarayıcıda kontrol edildi. Diyet süzmesi 100 tarifin hepsi üzerinde kodla da denetlendi.

**Sorunsuz çalışanlar:**
- Diyet süzmesi: vejetaryende 66, pesketaryende 71, vegan diyette 15 tarif kalıyor; hiçbirinde diyete aykırı malzeme (et, balık, süt ürünü, yumurta) yok.

### 54.2 Bulunan sorunlar ve çözümler

| Sorun | Çözüm |
|---|---|
| Grup adları yazıldığı dilde kalıyordu: "süt ürünleri" İngilizce ve Almanca ekranda da öyle görünüyordu, Almanca eklenen "Milchprodukte" Türkçe ekranda "milchprodukte", "et" İngilizce ekranda "et" yazıyordu | Gruplar dilden bağımsız bir anahtarla saklanıyor (`preferences.GROUP_KEYS`: meat, fish, dairy, gluten) ve `translations.translate_preference` ile seçili dilde gösteriliyor: süt ürünleri / dairy / Milchprodukte, et / meat / Fleisch |
| Aynı grup farklı dillerde iki kez eklenebiliyordu ("süt ürünleri" ve "dairy" iki ayrı satır) | Hangi dilde yazılırsa yazılsın aynı anahtara çevriliyor; listede tek satır kalıyor |

Eski veritabanlarındaki "et", "süt ürünleri" gibi satırlar okunurken yeni anahtara çevriliyor; süzmede çalışıyor ve "Sil" eski satırı da siliyor. Veritabanı şeması değişmedi.

Commit: `ff68af4a` (birleştirme).

### 54.3 Doğrulama

- **5 yeni test durumu:** grup adı üç dilde yazılınca tek kez saklanıyor; eski satırlar yeni anahtarla okunup siliniyor; grup üç dilde seçili dilde gösteriliyor (3 parametre). Eski saklama biçimini bekleyen 2 test (`canonical_term`, süt ürünleri) yeni anahtara göre güncellendi.
- `main`'deki testlerin hepsi geçti: **476/476** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 300).
- Tarayıcıda: "süt ürünleri" ve "dairy" eklenince tek satır; üç dilde "süt ürünleri", "dairy", "Milchprodukte"; eski "et" kaydı Almancada "Fleisch" olarak göründü ve silindi; hata yok.

### 54.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **476/476 geçti** |
| Tercihler sayfası | Beşinci kez kontrol edildi; grup adları tek anahtarla ve seçili dilde |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (tercih gruplarının seçili dilde gösterilmesi; 4. kişi 300, toplam 476).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 55. Envanter sayfasının dördüncü kontrolü: tüketimden sonra düzenleme formu (1 Aralık 2026)

### 55.1 Kontrol

Envanter sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, 5 deneme kaydıyla (biri tarihi geçmiş süt) tarayıcıda kontrol edildi. Bu kez işlemlerin art arda yapılması denendi: tüketim, israf ve ardından düzenleme formuyla güncelleme.

**Sorunsuz çalışanlar:**
- Tablo, Durum sütunu, 3 ondalıklı kg alanları (§49) ve seçim kutusundaki etiketler doğru.
- Ad ve miktar düzenleme kaydediliyor; hiç hata yok.

### 55.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| Tüketim ya da israftan sonra düzenleme formunda eski miktar kalıyordu: 2 kg domatesten 0,5 kg tüketilince veritabanında 1,5 kg, formda 2,000. Ardından (örneğin yalnız tarihi değiştirmek için) "Güncelle"ye basılınca miktar 2 kg'a dönüyor, tüketim olayı dururken stok geri geliyordu. Tüketim ve israf alanlarında da girilen miktar kalıyor, ikinci bir tıklamayla aynı miktar yeniden düşülebiliyordu | Streamlit'te anahtarlı bir alan, verilen değer değişse de eski değerini korur. Alanların anahtarına malzemenin kayıtlı hâlinden (ad, miktar, birim, tarih) türeyen bir ek eklendi (`item_version`); kayıt değişince form yeni değerlerle, tüketim ve israf alanları 0 ile açılıyor |

Commit: `11789e8a` (birleştirme).

### 55.3 Doğrulama

- **2 yeni test durumu** (tüketim ve israf): işlemden sonra form yeni stoğu gösteriyor, miktar alanı 0'a dönüyor, hiçbir şey değiştirmeden "Güncelle" stoğu değiştirmiyor. Testler eski kodda başarısız, yenisinde başarılı. Alan anahtarı kullanan var olan testler `item_widget` yardımcısıyla yeni anahtarlara uyarlandı.
- `main`'deki testlerin hepsi geçti: **478/478** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 302).
- Tarayıcıda: tüketimden sonra formda 1,500 ve tüketim alanında 0; israftan sonra 1,000 ve 0; değişiklik yapmadan "Güncelle" sonrası stok 1 kg'da kaldı.

### 55.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **478/478 geçti** |
| Envanter sayfası | Dördüncü kez kontrol edildi; form tüketim ve israftan sonra yeni stoğu gösteriyor |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (envanter formunun stokla güncellenmesi; 4. kişi 302, toplam 478).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 56. Analiz sayfasının altıncı kontrolü: dönemsel grafiğin ekseni (1 Aralık 2026)

### 56.1 Kontrol

Analiz sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında tarayıcıda, Türkçe ve Almanca kontrol edildi. Kopyada 8 malzeme (biri litre ve mililitre olmak üzere iki birimde süt, tarihi geçmiş süt ve tereyağı), 21 güne yayılmış tüketim ve israf olayları ve 4 pişirme kaydı vardı.

**Sorunsuz çalışanlar:**
- Yaklaşan ve tarihi geçmiş malzeme tabloları doğru.
- Tüketim ve israf özetlerinde birimler ayrı satırlarda (süt 0,5 litre ve 450 mililitre).
- En çok israf edilenler birime göre ayrılıyor; israf nedenleri grafiği doğru.
- Pişirme grafikleri ve 8 haftalık eksen doğru; tarih ve ondalık biçimleri her dilde doğru; hiç hata yok.

### 56.2 Bulunan sorunlar ve çözümler

| Sorun | Çözüm |
|---|---|
| Dönemsel grafiğin ekseni son kayıtta bitiyordu: patatesin tek kaydı 25 Kasım'da olduğu için günlük grafik yalnız o günü gösteriyor, sonraki günlerde kayıt olmadığı görünmüyordu (§50'deki boş dönem düzeltmesi yalnız ilk ve son kayıt arasını kapsıyordu) | Yeni `analytics.period_span`: eksen ilk kaydın döneminden bugünün dönemine kadar (haftalıkta bugünün haftasının pazartesisi). `period_chart` yeni `span` parametresiyle bu aralığı kapsıyor |
| Aynı malzemenin birim grafikleri farklı aralıktaydı: süt seçilince litre grafiği 9 Kasım haftasından, mililitre grafiği 23 Kasım haftasından başlıyordu | Aralık seçili malzemenin bütün olaylarından hesaplanıyor; birim grafikleri aynı haftaları gösteriyor |

Commit: `c4421a4d` (birleştirme).

### 56.3 Doğrulama

- **2 yeni test:** `period_span` günlük ve haftalık aralık, malzemeye göre aralık, boş liste ve bugünden sonraki kayıt; `span` ile birim grafiğinin ekseni kayıtsız haftaları da gösteriyor.
- `main`'deki testlerin hepsi geçti: **480/480** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 304).
- Tarayıcıda: patates günlük grafiği 25 Kas … 1 Ara; süt haftalık litre ve mililitre grafikleri ikisi de 9 Kas … 30 Kas haftası; hiç hata yok.

### 56.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **480/480 geçti** |
| Analiz sayfası | Altıncı kez kontrol edildi; dönemsel grafiğin ekseni bugüne kadar |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (dönemsel grafik ekseni bugüne kadar; 4. kişi 304, toplam 480).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 57. Fotoğraf sayfasının dördüncü kontrolü: elle eklemede çift kayıt ve yazım hatası (1 Aralık 2026)

### 57.1 Kontrol

Fotoğraf sayfası, geliştiricinin veritabanına dokunmadan boş bir veritabanıyla ayrı bir önizleme kopyasında tarayıcıda kontrol edildi: elle eklemeyi art arda kullanma, yazım hatalı ad ve gerçek buzdolabı fotoğrafıyla onay formu.

**Sorunsuz çalışanlar:**
- Gerçek fotoğrafta yumurta ve süt bulundu; onay formu, uyarılar ve dil değişimi doğru.
- Boş ad ve 0 miktar reddediliyor (§51).

### 57.2 Bulunan sorunlar ve çözümler

| Sorun | Çözüm |
|---|---|
| Elle eklemeden sonra form dolu kalıyordu: "domates 2" eklendikten sonra "Ekle"ye yeniden basınca domates 4 oluyor, ekranda yine yalnız "domates eklendi" yazıyordu | Başarılı eklemeden sonra formun alan anahtarları yenileniyor (`manual_rev`) ve form boş açılıyor; son seçilen birim korunuyor. Hatalı girişte (boş ad, 0 miktar) yazılanlar kalıyor |
| "domatez" gibi yazım hataları envantere sessizce giriyordu; tarif motoru adları birebir eşleştirdiği için bu malzeme hiçbir tarifte kullanılmıyordu | Yeni `in_any_recipe`: ad hiçbir tarifte geçmiyorsa elle eklemede ve fotoğraf/fiş onay formunda turuncu uyarı (`stock_not_in_recipes`, üç dilde): "domatez" hiçbir tarifte geçmiyor; tarif önerilerinde kullanılmayacak. Yazımı kontrol et. Ekleme engellenmiyor: tariflerde olmayan gerçek bir malzeme de kaydedilebilir |

Commit: `e5c1ce51` (birleştirme).

### 57.3 Doğrulama

- **6 yeni test durumu:** başarılı eklemeden sonra form boş ve ikinci tıklama bir şey eklemiyor; reddedilen girişte ad kalıyor; "domatez" uyarı veriyor, "domates" ve "Eggs" vermiyor; onay formunda ad "domatez" yapılınca uyarı çıkıyor. Elle ekleme alanlarının anahtarını kullanan var olan testler yeni anahtarlara uyarlandı.
- `main`'deki testlerin hepsi geçti: **486/486** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 310).
- Tarayıcıda: eklemeden sonra form boş, ikinci "Ekle" "Malzeme adı boş olamaz" dedi ve stok 2'de kaldı; "domatez" için uyarı Türkçe ve İngilizce göründü; hiç hata yok.
- `fridgemind/` altında dosya değiştiği için geliştiricinin açık uygulaması yeniden başlatıldı ve altı sayfa hatasız açıldı (bkz. aşağıdaki not).

**Not (açık uygulamada hata):** Aynı gün Analiz düzeltmesinden sonra geliştiricinin açık uygulaması "cannot import name 'period_span'" hatası verdi. Neden: Streamlit sayfa yenilenince `app.py`'yi yeniden çalıştırıyor, ama `fridgemind/` modüllerinin ilk açılıştaki hâlini bellekte tutuyor. Kodda hata yoktu; uygulama yeniden başlatılınca düzeldi. `fridgemind/` altında bir dosya değiştiğinde uygulama yeniden başlatılmalı.

### 57.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **486/486 geçti** |
| Fotoğraf sayfası | Dördüncü kez kontrol edildi; elle eklemede çift kayıt önlendi, tariflerde geçmeyen ad uyarısı |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (elle eklemede form sıfırlama ve ad uyarısı; 4. kişi 310, toplam 486).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 58. Tarif önerileri sayfasının dördüncü kontrolü: yüzdelerin yerel biçimi (1 Aralık 2026)

### 58.1 Kontrol

Tarif önerileri sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında, 9 malzemeyle (2 yumurta, 3 domates, 1 l süt, 200 g peynir, 1 kg un vb.) Türkçe ve Almanca tarayıcıda kontrol edildi.

**Sorunsuz çalışanlar:**
- Özet doğru ("98 tarif bulundu · 4 tanesi için bütün malzemeler var").
- Kartlar miktara göre sıralanıyor: önce hepsi olanlar, sonra 1 eksiği olanlar (§44).
- Birim çevirisi: tarif 250 g un istiyor, envanterde 1 kg var, yeterli sayılıyor.
- Yakında dolacak malzeme satırı ve öncelik puanı doğru; hiç hata yok.

### 58.2 Bulunan sorun ve çözüm

| Sorun | Çözüm |
|---|---|
| Eşleşme oranı her dilde "100%" yazıyordu; Türkçede yüzde işareti başta ("%100"), Almancada boşlukla ("100 %") yazılır. Fotoğraf onay formundaki güven oranında da aynısı vardı | Yeni `fmt_pct`: Türkçe "%100", İngilizce "100%", Almanca "100 %". Kart başlığında ve güven/eşleşme puanında kullanılıyor |

**Not:** Bazı kartlarda "Eşleşme: %100 · 1 eksik/yetersiz" yazıyor. Bu çelişki değil: oran tarif motorunun (3. kişi) adlara göre eşleşme oranıdır; "yetersiz" ise o malzemenin miktarının yetmediğini söyler (§44).

Commit: `ea28f7b3` (birleştirme).

### 58.3 Doğrulama

- **3 yeni test durumu:** tarif kartında ve fotoğraftaki güven oranında Türkçe "%100"/"%85", İngilizce "100%"/"85%", Almanca "100 %"/"85 %". Var olan bir testin beklenen metni güncellendi.
- `main`'deki testlerin hepsi geçti: **489/489** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 313).
- Tarayıcıda: "Peynirli börek — Eşleşme: %100 · hepsi var", Almancada "Käsetarte — Übereinstimmung: 100 % · alles vorrätig".

### 58.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **489/489 geçti** |
| Tarif önerileri sayfası | Dördüncü kez kontrol edildi; yüzdeler dile göre |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (yüzdelerin yerel biçimi; 4. kişi 313, toplam 489).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 59. Pişirdiklerim sayfasının altıncı kontrolü: yeni sorun yok (1 Aralık 2026)

### 59.1 Kontrol

Pişirdiklerim sayfası, geliştiricinin veritabanına dokunmadan ayrı bir önizleme kopyasında tarayıcıda, Türkçe ve Almanca kontrol edildi. Kopyada 3 favori (Menemen, Omlet, Peynirli omlet) ve 10, 6 ve 0 gün önce yapılmış 3 pişirme kaydı vardı; sonuncusu eksik malzemeyle pişirilmişti.

| Denenen | Sonuç |
|---|---|
| Favorilerde pişirilebilirlik | Menemen'de "Eksik: biber" (biber bitmişti), diğerlerinde "Bütün malzemeler var" |
| Favoriden Pişir → Onayla → Geri al | Omlet pişirilince yumurta 6 → 3 ve geçmişe kayıt eklendi; "Geri al" sonrası yumurta yine 6, kayıt silindi |
| Geçmiş filtreleri | "Son 7 gün" 2 kayıt, "Son 30 gün" 3 kayıt (10 ve 6 gün önceki kayıtlara göre doğru) |
| Tekrar pişir | Pencere kaydın kişi sayısıyla (3) açılıyor |
| Eksik pişirme | Turuncu işaret ("tam düşülemeyen: yumurta, biber"); her satırda düşülen miktarlar |
| Almanca | Sekmeler, filtreler ve kayıtlar çevrilmiş ("4 Portionen", "Nochmal kochen", "Abgezogen: 4 Stück Ei…"); tarih biçimi doğru |

Hiç hata çıkmadı. Kod değişmedi; test sayısı aynı: **489/489** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 313).

**Not:** Envanterde süt litre olarak kayıtlıysa geçmişte "0,075 litre süt" gibi küçük ondalıklar görünüyor. Yanlış değil (envanterdeki birimle yazılıyor); istenirse küçük miktarlar "75 mililitre" olarak gösterilebilir.

### 59.2 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **489/489 geçti** |
| Pişirdiklerim sayfası | Altıncı kez kontrol edildi; yeni sorun yok |

Sunum sayfası güncel (489 test, §58'e kadar); bu kontrol için güncelleme gerekmiyor.

**Kalan işler:**
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 60. Tercihler sayfasının altıncı kontrolü: Enter ile ekleme ve tekrar eden ad (1 Aralık 2026)

### 60.1 Kontrol

Tercihler sayfası, geliştiricinin veritabanına dokunmadan boş bir veritabanıyla ayrı bir önizleme kopyasında tarayıcıda kontrol edildi. Bu kez alerji ve sevilmeyen listelerine ekleme yolları denendi: Enter tuşu, aynı adı ikinci kez ekleme ve aynı adı iki listeye ekleme.

**Sorunsuz çalışanlar:** diyet ve kişi sayısının kaydı, tariflerde geçmeyen ad uyarısı (§48), grup adları (§54), silme; hiç hata yok.

### 60.2 Bulunan sorunlar ve çözümler

| Sorun | Çözüm |
|---|---|
| Ad yazıp Enter'a basınca hiçbir şey eklenmiyordu; yazı kutuda kalıyordu, yalnız "Ekle" butonu çalışıyordu | Ekleme satırı bir `st.form` içine alındı: Enter da ekliyor; kutu her durumda boşalıyor |
| Listede olan ad sessizce yok sayılıyordu ("süt" ikinci kez eklenince hiçbir mesaj yok); kullanıcı eklendiğini sanabiliyordu | Bilgi mesajı: "süt" zaten listede. (`pref_already_listed`, üç dilde) |
| Alerjide olan ad sevilmeyenlere de ekleniyordu; alerjen tarifler zaten her zaman gizlendiği için hiçbir etkisi yoktu | Eklenmiyor; bilgi mesajı: "süt" alerjilerinde var; bu tarifler zaten her zaman gizleniyor. (`pref_already_allergy`). Tersi serbest: sevilmeyen bir malzeme alerjiye eklenebilir (süzmeyi sıkılaştırır) |

Commit: `209e1d47` (birleştirme).

### 60.3 Doğrulama

- **1 yeni test:** aynı ad iki kez yazılınca tek kayıt ve bilgi mesajı, kutu boş; alerjideki ad sevilmeyenlere eklenmiyor; sevilmeyen ad alerjiye ekleniyor. Enter tuşu AppTest'te denenemediği için tarayıcıda denendi.
- `main`'deki testlerin hepsi geçti: **490/490** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 314).
- Tarayıcıda: Enter ile "fıstık" eklendi ve kutu boşaldı; ikinci "süt" için "zaten listede"; sevilmeyenlere "süt" eklenmedi ve alerji mesajı çıktı; hiç hata yok.
- `fridgemind/translations.py` değiştiği için geliştiricinin açık uygulaması yeniden başlatıldı; altı sayfa hatasız açıldı.

### 60.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **490/490 geçti** |
| Tercihler sayfası | Altıncı kez kontrol edildi; Enter ile ekleme ve tekrar eden ad mesajları |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (tercihlerde Enter ile ekleme ve tekrar eden ad; 4. kişi 314, toplam 490).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 61. Arayüz görünümü: "Sıcak mutfak" teması ve başlık kartları (1 Aralık 2026)

### 61.1 Nasıl seçildi

Geliştirici arayüzü sade buldu ve daha modern bir görünüm istedi. Önce kalıcı bir şey değiştirmeden, projenin bir kopyasında örnek verilerle üç renk seçeneği hazırlandı ve ayrı adreslerde yan yana açıldı:

| Seçenek | Özellik |
|---|---|
| A: Taze yeşil | Açık yeşil-krem zemin, beyaz menü |
| B: Grafit ve zümrüt | Lacivert-siyah menü, açık gri zemin, zümrüt vurgu |
| C: Sıcak mutfak | Krem zemin, kiremit turuncusu vurgu, beyaz menü |

Geliştirici C'yi seçti; ek olarak sayfa başlıklarının büyütülmesini ve kutu içinde gösterilmesini istedi.

### 61.2 Yapılanlar

| Değişiklik | Ayrıntı |
|---|---|
| Tema (`.streamlit/config.toml`) | Krem zemin `#FFFBF5`, vurgu `#C2410C`, beyaz sol menü; koyu modda kahve tonları ve `#F97316`. Buton yazısı kontrastı 5,2:1 (eski yeşil 4,3:1, sınırın altındaydı). Tüketim/israf grafik renkleri önceden renk körlüğüne göre kontrol edildiği için korundu |
| Yazı tipleri | Metin Inter, başlıklar Plus Jakarta Sans. Dosyalar projede (`static/fonts/`, SIL Open Font License, lisans metinleriyle); `[server] enableStaticServing = true`. Sunumda internet gerekmez |
| Logo | `assets/logo.svg` ve `assets/icon.svg`: sol üstte logo (`st.logo`), tarayıcı sekmesi simgesi; yazısı açık ve koyu menüde okunur renkte |
| Sayfa başlıkları | Her sayfada tekrar eden büyük "FridgeMind 2.0" başlığı kaldırıldı (logo sol menüde). Yerine `page_header`: kutu içinde büyük başlık (yaklaşık 1,5 kat) ve sayfanın ne işe yaradığını anlatan bir satır (üç dilde). Bölüm başlıkları biraz küçültüldü; hiyerarşi belirginleşti |
| Dil seçim ekranı | Ortada logolu bir kart |
| "Buzdolabım" kutusu | Sol menüde ürün sayısı, 3 gün içinde dolacak ve tarihi geçmiş ürün sayısı renkli rozetlerle (`inventory_counts`) |
| Envanter özet kartları | Tablonun üstünde dört kart: Ürün, 3 gün içinde dolacak, Tarihi geçmiş, Tarihsiz |
| Tarif kartları | Durum renkli rozetle ("hepsi var" yeşil, "1 eksik/yetersiz" turuncu); eşleşme oranı yanında gri |
| README | Kısa "Görünüm" bölümü: tema, logo, yazı tipleri ve lisansları; tema değişince yeniden başlatma gerektiği |

Commit: `33825e2e` (birleştirme).

### 61.3 Doğrulama

- **7 yeni test durumu:** Envanter özet kartlarının ve "Buzdolabım" kutusunun sayıları (3 gün içinde, tarihi geçmiş, tarihsiz); beş sayfada başlık kartı ve açıklama satırı. Tarif kartı başlığını bekleyen var olan testler yeni biçime uyarlandı.
- `main`'deki testlerin hepsi geçti: **496/496** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 320).
- Tarayıcıda altı sayfa açık ve koyu modda denendi; hiç hata yok; yazı tipleri yerelden yüklendi.
- Geliştiricinin açık uygulaması yeniden başlatıldı; altı sayfa hatasız açıldı.

### 61.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **496/496 geçti** |
| Arayüz görünümü | "Sıcak mutfak" teması, logo, başlık kartları |

**Kalan işler:**
- Sunum sayfasının güncellenmesi (yeni tema ve başlık kartları; 4. kişi 320, toplam 496).
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 62. Arayüz görünümü: yazı tipleri ve büyük başlıklar (1 Aralık 2026)

### 62.1 Nasıl seçildi

Geliştirici yeni temada (§61) başlıkları küçük buldu ve daha modern bir yazı tipi istedi. Kalıcı bir şey değiştirmeden, projenin kopyalarında örnek verilerle üç seçenek yan yana gösterildi; adayların Türkçe harfleri (ğ, ş, ı, İ) desteklediği önceden kontrol edildi:

| Seçenek | Başlık / metin | Karakter |
|---|---|---|
| A | Plus Jakarta Sans / Inter (önceki, büyütülmüş) | En az değişiklik |
| B | Outfit / Manrope | Yuvarlak, geometrik; "uygulama" görünümü |
| C | Fraunces / DM Sans | Tırnaklı (serif) başlıklar, yemek dergisi havası; sıcak temayla uyumlu |

Geliştirici C'yi seçti.

### 62.2 Yapılanlar

| Değişiklik | Ayrıntı |
|---|---|
| Yazı tipleri | Başlıklar Fraunces (600–800), metin DM Sans (400–700); latin ve latin-ext alt kümeleri `static/fonts/` altında, SIL Open Font License metinleriyle. Kullanılmayan Inter ve Plus Jakarta Sans dosyaları kaldırıldı. Sunumda internet gerekmez |
| Boyutlar | Sayfa başlıkları 2,4 → 3,2 rem; bölüm başlıkları 1,4 → 1,6 rem; özet kartlarındaki sayılar 2,6 rem |
| Geliştirici düğmeleri | Sağ üstteki "Deploy" sunumda görünmesin diye `[client] toolbarMode = "viewer"`; ⋮ menüsü ve koyu mod için Settings duruyor |
| README | "Görünüm" bölümü yeni yazı tiplerine ve gizli düğmeye göre güncellendi |

Kod (`app.py`) değişmedi; yalnız `.streamlit/config.toml`, yazı tipi dosyaları ve README. Commit: `b985d3f4` (birleştirme).

### 62.3 Doğrulama

- `main`'deki testlerin hepsi geçti: **496/496** (test sayısı değişmedi; 1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 320).
- Tarayıcıda altı sayfa açık ve koyu modda denendi; hiç hata yok; Fraunces ve DM Sans projenin içinden yüklendi.
- Tema değiştiği için geliştiricinin açık uygulaması yeniden başlatıldı; altı sayfa hatasız açıldı.

### 62.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **496/496 geçti** |
| Arayüz görünümü | "Sıcak mutfak" teması; başlıklar Fraunces, metin DM Sans |

Sunum sayfası bu değişiklikle birlikte güncellendi.

**Kalan işler:**
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 63. Arayüz görünümü: karşılama (dil seçim) ekranı (1 Aralık 2026)

### 63.1 İstek ve seçim

Geliştirici uygulama açılınca gelen dil seçim ekranını sade buldu. Yeni ekran önce projenin bir kopyasında örnek verilerle gösterildi; geliştirici beğenince kalıcı yapıldı.

### 63.2 Yeni ekran

| Bölüm | İçerik |
|---|---|
| Üst | Büyük logo; altında başlık yazı tipiyle (Fraunces) üç dilde "Akıllı mutfak asistanı" |
| Dil kartları | Her dil kendi kartında: büyük bayrak, kendi dilinde karşılama ("Hoş geldin!", "Welcome!", "Willkommen!"), kısa slogan ve geniş buton ("Türkçe · Başla →", "English · Start →", "Deutsch · Los geht's →") |
| Özellikler | Dört ikonlu kart: fotoğraftan malzeme tanıma, market fişi okuma, 100 tarif ve 3 mutfak, tüketim ve israf analizi (Türkçe ad, altında İngilizcesi). Hoca açar açmaz projenin ne yaptığını görür |
| Alt satır | Kullanılan teknolojiler: YOLO11 · EasyOCR · SQLite · Streamlit |

Dil butonları ekranın üst yarısında; ekran 1440×900'de kaydırmadan sığıyor. Butonların anahtarları (`lang_tr`, `lang_en`, `lang_de`) ve davranışı değişmedi: dil seçilmeden hiçbir sayfa gösterilmiyor. Commit: `2bebead6` (birleştirme).

### 63.3 Doğrulama

- **1 yeni test:** üç karşılama yazısı, buton adları ve dört özellik ekranda; hata yok. Dil seçimiyle ilgili var olan testler değişmeden geçti.
- `main`'deki testlerin hepsi geçti: **497/497** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 321).
- Tarayıcıda (geliştiricinin çalışan uygulamasında): karşılama ekranı açık ve koyu modda hatasız; "Türkçe · Başla" uygulamayı Türkçe açtı; altı sayfa hatasız.

### 63.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **497/497 geçti** |
| Karşılama ekranı | Dil kartları, özellikler ve teknolojiler |

Sunum sayfası bu değişiklikle birlikte güncellendi.

**Kalan işler:**
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 64. Profil: profil oluşturma ekranı ve Profilim sayfası (1 Aralık 2026)

### 64.1 Karar

Geliştirici profil benzeri bir özellik istedi. Giriş/şifreli, birden çok kullanıcılı bir sistem önerilmedi: envanter, geçmiş ve favori tablolarına (2. kişinin şeması dahil) kullanıcı alanı eklemek gerekirdi; kitapçıkta (V3) böyle bir gereksinim yok, kabul testleri tek kullanıcıya göre yapıldı ve şifre saklamak ayrı bir güvenlik konusu olurdu. Bunun yerine **tek kullanıcılık yerel profil** yapıldı; hepsi 4. kişinin alanında.

Geliştiricinin isteğiyle profil, dil seçiminden hemen sonraki ilk ekranda oluşturuluyor; sonradan Profilim sayfasından değiştiriliyor.

### 64.2 Yapılanlar

| Bölüm | Ayrıntı |
|---|---|
| Profil oluşturma ekranı | Dil seçildikten sonra, kayıtlı ad yoksa: "Profilini oluştur" kartı; ad, diyet ve kişi sayısı. "Kaydet ve başla" (ad zorunlu) ya da "Şimdilik atla". Ad varsa ekran gösterilmez |
| Profilim sayfası | Sol menüdeki "Tercihler" artık "Profilim" (kişi simgesi). Üstte profil kartı: adın baş harfiyle avatar (Türkçe büyük harf: "irem" → İ), "Merhaba, Murat!" ve ad kutusu (en fazla 30 karakter) |
| Mutfak karnem | Dört kart: pişirilen tarif sayısı, en çok pişirilen tarif ("En çok pişirilen: Menemen — 2 kez"), favori tarif sayısı, son 30 günde israf; var olan geçmişten hesaplanıyor |
| Tercihler | Diyet, kişi sayısı, alerjiler ve sevilmeyen malzemeler aynı sayfanın altında, eskisi gibi |
| Adla karşılama | Sol menünün üstünde "Merhaba, Murat!"; dil seçim ekranındaki kartlarda "Hoş geldin, Murat!" / "Welcome, Murat!" / "Willkommen, Murat!" |
| Veri | Yeni `user_profile` tablosu (tek satır, `display_name`, en fazla 30 karakter; `database/schema.sql`). `preferences.get_display_name` / `save_display_name`. Mevcut veritabanları tabloyu açılışta (`init_db`) kendiliğinden alır; başka tablo değişmedi |
| README | "Profilim sayfası (tercihler)" bölümü ve ilk açılış akışı |

Commit'ler: `b832eb79` (Profilim) ve `78843598` (profil oluşturma ekranı), birleştirme.

### 64.3 Doğrulama

- **15 yeni test durumu:** ad kaydetme, boşluk temizleme, silme, 30 karakter sınırı ve metin olmayan değer; eski veritabanına tablonun eklenmesi; Profilim'de ad kaydı ve sol menü ile karşılama ekranında ad; avatarın Türkçe baş harfi ve HTML kaçışı; "Mutfak karnem" sayıları; profil ekranının dil seçiminden hemen sonra üç dilde gelmesi, ad/diyet/kişi sayısını kaydedip uygulamayı açması, adsız kaydı reddetmesi, atlanabilmesi ve ad varken gösterilmemesi. Testlerin uygulama yardımcısı (`run_app`) profili hazır başlatıyor; dil butonu testi profil ekranını atlayarak sürüyor.
- `main`'deki testlerin hepsi geçti: **512/512** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 336).
- Tarayıcıda: boş adla "Kaydet ve başla" uyarı verdi; "Murat" kaydedilince profil, diyet ve kişi sayısı veritabanına yazıldı ve uygulama açıldı; Profilim sayfası Türkçe ve İngilizce; "En çok pişirilen" kartında tarif adı ilk denemede kesiliyordu ("Menem…"), ad kart başlığına taşındı. Geliştiricinin uygulaması yeniden başlatıldı; altı sayfa hatasız.

### 64.4 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **512/512 geçti** |
| Profil | Dil seçiminden sonra profil oluşturma; Profilim sayfası |

Sunum sayfası bu değişiklikle birlikte güncellendi.

**Kalan işler:**
- 2. kişinin şemaya eklenen `user_profile` tablosundan haberdar edilmesi (`database/schema.sql`; yalnız yeni bir tablo, mevcut tablolar değişmedi).
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 65. Karşılama hizası, her açılışta profil ve profil ekranında alerjiler (1 Aralık 2026)

Geliştiricinin üç isteği birlikte uygulandı.

### 65.1 Karşılama ekranındaki kartların hizası

| Sorun | Çözüm |
|---|---|
| Bayraklar ve "Hoş geldin" yazıları kartların ortasından ~12 px soldaydı (en çok ortadaki İngilizce kartta göze çarpıyordu): başlıkların sağındaki gizli bağlantı simgesine yer ayrılıyordu | Başlıklar `anchor=False` ile (`st.title`, `st.subheader`); tarayıcıda ölçüldü, üç kartta da sapma 0 px |
| Uzun ad Almanca kartı iki satıra taşıyor ("Willkommen, Murat Eren YUR!"), kart uzuyor ve butonu aşağı kayıyordu | Kartlar eşit boyda (`height="stretch"`), butonlar en altta (`st.space("stretch")`). Karşılama ekranı artık adsız olduğu için (65.2) uzun ad sorunu da kalmadı |

### 65.2 Profil adı kaydedilmiyor, her açılışta soruluyor

Geliştirici, adının program açılır açılmaz görünmesini ve profilin bir kez kaydedilip bir daha sorulmamasını istemedi. Sorulan seçenek üzerine:

- Ad veritabanına yazılmıyor, yalnız o oturumda tutuluyor (sol menüde "Merhaba, Murat!", Profilim sayfası). §64'teki `user_profile` tablosu ve kaydetme fonksiyonları kaldırıldı; `preferences.clean_display_name` yalnız doğruluyor (en fazla 30 karakter).
- Dil seçiminden sonra **her açılışta** "Profilini oluştur" ekranı geliyor; karşılama ekranı her zaman adsız ("Hoş geldin!").
- Profilim'deki buton "Adı güncelle"; ekranlardaki açıklamalar adın kaydedilmediğini söylüyor.
- Not: geliştiricinin veritabanı dosyasında önceki sürümden kalan `user_profile` tablosu duruyor; program artık okumuyor, etkisi yok.

### 65.3 Profil ekranında kişi sayısı yerine alerjiler

Kişi sayısı her yemekte değişebildiği için profil ekranından kaldırıldı (Profilim'de duruyor). Yerine kalıcı ve güvenlik açısından önemli bilgi geldi: "Alerjin var mı?" sorusu, tek dokunuşla seçilen dört seçenek (`st.pills`): süt ürünleri, gluten, yumurta, balık. Dördü de tariflerde geçiyor; seçimler üç dilde. Diyet ve alerjiler kaydediliyor ve sonraki açılışta seçili geliyor; seçimi kaldırılan alerji siliniyor, ekranda olmayan alerjilere (ör. "fıstık") dokunulmuyor. "balık" grubu için üç dilde etiket eklendi.

Commit'ler: `474cc5f4`, `073c920f`, `407941e8` (birleştirmeler).

### 65.4 Doğrulama

- Testler yeni davranışa göre güncellendi ve eklendi: karşılama kartlarında adın olmaması; adın oturumla sınırlı kalması ve yeni açılışta yeniden sorulması; profil ekranında kişi sayısının olmaması, alerjilerin kaydedilmesi, sonraki açılışta seçili gelmesi, kaldırılanın silinmesi ve ekranda olmayan alerjinin korunması; ad doğrulaması; şemada profil tablosu olmaması.
- `main`'deki testlerin hepsi geçti: **512/512** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 336).
- Tarayıcıda: kartlar hizalı; karşılama adsız; profil ekranı her açılışta geliyor, ad kutusu boş; gluten ve yumurta seçilince veritabanına alerji olarak yazıldı; Almanca ekran hatasız. Geliştiricinin uygulaması yeniden başlatıldı; altı sayfa hatasız.

### 65.5 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **512/512 geçti** |
| Profil | Her açılışta: ad (kaydedilmez), diyet ve sık alerjiler; Profilim'den değiştirilebilir |
| Açılış akışı | Karşılama (adsız) → dil seçimi → "Profilini oluştur" → uygulama; **geliştirici onayladı** |

Sunum sayfası bu değişikliklerle birlikte güncellendi.

**Kalan işler:**
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 66. Sunum demosu: demo veritabanı ve demo senaryosu (1 Aralık 2026)

### 66.1 Neden

Geliştiricinin gerçek envanterinde 5 ürün vardı ve 3'ünün tarihi geçmişti; sunumda sayfalar boş ya da tek tip görünürdü. Gerçek veriye dokunmadan, her açılışta aynı ve dolu görünen bir demo istendi; ayrıca sunumda kimin neyi göstereceğini anlatan bir senaryo.

### 66.2 Demo veritabanı ve başlatıcı

| Parça | Ayrıntı |
|---|---|
| `scripts/demo.py` | Tek komut: `python scripts/demo.py` demo veritabanını sıfırdan kurar ve uygulamayı onunla açar. `--keep` önceki demo verisini korur, `--port` portu seçer |
| `fridgemind/demo_data.py` | `build_demo_database(path, today)`: `data/demo.db` (Git'e eklenmez). 16 ürün (4'ü 3 gün içinde dolacak, 2'si tarihi geçmiş, 1'i tarihsiz; adet/g/kg/l), son beş haftaya yayılmış 18 tüketim/israf olayı (üç israf nedeni), 8 pişirme (en çok Menemen), 3 favori. Tarihler kurulduğu güne göre hesaplanır. Veriler yalnız modüllerin ortak fonksiyonlarıyla eklenir; geçmişe yalnız olay ve pişirme tarihleri taşınır. Pişirmeler için tam gereken miktar geçici stok olarak eklendiğinden geçmişte eksik pişirme görünmez ve bugünkü envanter pişirmelerden etkilenmez. Gerçek veritabanı yolu verilirse reddeder |
| Yönlendirme | `FRIDGEMIND_DB` ortam değişkeni verilince `app.py` envanter, geçmiş ve tercih modüllerini o dosyaya yönlendirir (`demo_data.use_database`); 2. kişinin `database.py` dosyası değişmedi. Demo açıkken sol menüde mor "Demo verisi" rozeti |
| `demo/` | `buzdolabi_ornek.jpg` (1. kişinin veri setinin test bölümünden, CC BY 4.0; model elma 7, muz 2 buluyor, yumurta ve domates düşük güvenle) ve `ornek_fis.png` (programla üretilmiş "ÖRNEK MARKET" fişi; domates 1,234 kg, yumurta 10, süt 1 l, kaşar 400 g, makarna 500 g) |
| README | "Sunum demosu" bölümü |

### 66.3 Demo senaryosu (sunum sayfasında)

Sunum sayfasına "Demo senaryosu (yaklaşık 7 dakika)" bölümü eklendi: sunumdan önceki hazırlık (fiş okuma modellerinin bir kez indirilmesi dahil), sekiz adımlık akış tablosu (süre, ekranda yapılacak, konuşan kişi, söylenecek ana cümle; her kişi kendi modülünü anlatıyor), bir şey ters giderse yapılacaklar ve hocanın sorabileceği üç soru ile kısa yanıtları.

### 66.4 Doğrulama

- **5 yeni test** (`tests/test_demo_data.py`): kurulum modül yollarını değiştirmiyor ve gerçek veritabanını reddediyor; envanterde yakında dolacak, tarihi geçmiş ve farklı birimli ürünler var, pişirmeler bugünkü stoğu azaltmıyor; olaylar ve pişirmeler geçmiş haftalara yayılmış, geçmişte eksik pişirme yok; yeniden kurulum temiz başlıyor; başlatıcı demo dosyasını kurup Streamlit'i doğru ortam değişkeni ve portla başlatıyor.
- `main`'deki testlerin hepsi geçti: **517/517** (1. kişi 37, 2. kişi 47, 3. kişi 92, 4. kişi 341).
- **Senaryo tarayıcıda baştan sona denendi:** profil (gluten alerjisi), fotoğraf (elma ve muz; yumurta ve domates uyarılı, onayları kaldırılınca 2 malzeme eklendi), fiş (5 malzeme), tarifler (gluten nedeniyle 46 tarif gizlendi; "Bunu pişirdim" → Onayla → Geri al), envanter (0,5 l süt tüketimi), analiz (süt için litre ve mililitre grafikleri ayrı), Profilim (karne). Hiç hata yok.
- Gerçek veritabanının parmak izi (MD5) demo öncesi ve sonrası aynı: dokunulmadı.

### 66.5 Güncel durum

| Kontrol | Sonuç |
|---|---|
| Final kabul testleri T01–T16 | **15/15 geçti; ekip onayı alındı** |
| `main`'deki tüm testler (görüntü tanıma dahil) | **517/517 geçti** |
| Sunum demosu | `python scripts/demo.py`; senaryo sunum sayfasında |

Sunum sayfası bu değişiklikle birlikte güncellendi.

**Kalan işler:**
- Sunumdan önce demo senaryosunun ekipçe bir kez prova edilmesi (sunum sayfası, "Demo senaryosu"); kim hangi adımı anlatacak.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 3. kişinin, branch'ine eklenen tarif genişletmesi, ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması.
- Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi.
- Sunum sayfasının ve güncelleme sayfasının, paylaşılmadıysa, Paylaş menüsünden ekiple paylaşılması (§16, §17).
- 2. ve 3. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadılarsa.

## 67. Ekipten gelen bilgi: 3. kişinin tamamladıkları (3 Aralık 2026)

Geliştiricinin aktardığına göre 3. kişi, kalan işler listesindeki şu üç maddeyi tamamladı:

| Madde | Durum |
|---|---|
| 3. kişinin, branch'ine eklenen tarif genişletmesi (100 tarif), ayrıntılı adımlar ve miktarlardan haberdar edilmesi ve `git pull` yapması | **Yapıldı** |
| Yeni tarif adımlarının, sürelerinin ve çevirilerinin (Türkçe ve Almanca) bir ekip üyesi tarafından gözden geçirilmesi | **Yapıldı** (3. kişi gözden geçirdi) |
| Sunum sayfasının ve güncelleme sayfasının Paylaş menüsünden ekiple paylaşılması (§16, §17) | **Yapıldı** |

Bu maddeler kalan işlerden çıkarıldı. Gözden geçirmede düzeltilmesi istenen bir tarif ya da çeviri bildirilmedi; bildirilirse ayrı bir bölümde işlenecek. Kod değişmedi; test sayısı aynı: **517/517**.

**Kalan işler:**
- Sunumdan önce demo senaryosunun ekipçe bir kez prova edilmesi (sunum sayfası, "Demo senaryosu"); kim hangi adımı anlatacak.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.

## 68. Yapay zekâ kullanım beyanı (3 Aralık 2026)

Hoca yapay zekâ kullanımına izin verdi; ancak işin tamamının ona yaptırılmamasını ve raporda nerede kullanıldığının gösterilmesini istedi. Buna göre `docs/yapay_zeka_kullanimi.md` eklendi:

- **Araç:** Claude Code (Anthropic), terminal tabanlı kodlama asistanı. 4. kişinin 150 commit'inin 146'sında `Co-Authored-By: Claude` satırı var.
- **Nerede kullanıldı:** arayüz kodu, 4. kişinin modülleri, testler, sayfa kontrolleri ve hata bulma, entegrasyon ve ortam, tasarım denemeleri, belgeler. Her alan için yapay zekânın yaptığı, 4. kişinin yaptığı ve nasıl doğrulandığı tablo hâlinde.
- **Hatalar:** asistanın yanlış yönlendirdiği ya da kaçırdığı, sonradan düzeltilen örnekler.
- **Sorumluluk:** görev tanımı, kararlar, koordinasyon ve doğrulama 4. kişinin.
- Diğer üyeler için kendi beyanlarını yazacakları bir bölüm.

README'ye belgeye giden bir satır eklendi. Kod değişmedi; test sayısı aynı: **517/517**.

**Kalan işler:**
- 1., 2. ve 3. kişinin `docs/yapay_zeka_kullanimi.md` dosyasındaki kendi bölümünü doldurması (yapay zekâ kullandıysa nerede ve nasıl).
- Sunumdan önce demo senaryosunun ekipçe bir kez prova edilmesi (sunum sayfası, "Demo senaryosu"); kim hangi adımı anlatacak.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin, branch'ine eklenen yeni tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar edilmesi ve `git pull` yapması; envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.

## 69. Pişirme geçmişi, tercihler ve filtrelerin 3. kişiye devri (3 Aralık 2026)

Ekip kararıyla "Bunu pişirdim" (pişirme geçmişi, geri alma, favoriler) ile tercihler ve tarif filtreleri modüllerinin sorumluluğu 4. kişiden 3. kişiye geçti. Bu modüller tarif motorunun devamı: önerilen tarifleri diyete ve alerjilere göre süzmek (`filter_recipes`), tarifi kişi sayısına göre ölçeklemek (`scale_servings`) ve seçilen tarifi pişirip malzemeleri düşmek (`cook_recipe`). Yani 3. kişinin tarif alanına yakın.

*Düzeltme:* Bu bölümün ilk sürümünde devralan yanlışlıkla 2. kişi yazılmıştı; doğrusu 3. kişi.

### 69.1 Devredilenler

| Dosya | İçerik |
|---|---|
| `fridgemind/history.py` | `cook_recipe`, `undo_cook`, `preview_cooking`, `preview_with_stock`, `get_history`, `get_history_items`, `not_deducted`, favoriler, `most_cooked`, `cooks_per_week` |
| `fridgemind/preferences.py` | Diyet, alerjiler, sevilmeyenler; `filter_recipes`, `allergens_in`, `scale_servings`, `clean_display_name` |
| `tests/test_history.py`, `tests/test_preferences.py` | Bu modüllerin testleri |
| `database/schema.sql` içinde 5 tablo | `user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites` |

### 69.2 4. kişide kalanlar

- `app.py`'deki ekranlar: pişirme penceresi, Pişirdiklerim, Profilim ve profil oluşturma ekranı, tarif sayfasındaki filtreleme. Envanterde olduğu gibi arayüz bu modüllerin belgelenmiş fonksiyonlarını çağırır.
- `analytics.py`'deki pişirme grafikleri (`most_cooked_chart`, `cooks_per_week_chart`): `history.py`'nin çıktısını çizer.
- `fridgemind/demo_data.py`: örnek veriyi bu modüllerin fonksiyonlarıyla ekler.

### 69.3 Dosyalar neden silinmedi

Bütün branch'ler aynı commit'teydi. Dosyalar 4. kişinin branch'inden silinip `main`'e birleştirilseydi git bunu "dosya silindi" olarak uygular ve dosyalar `main`'den de giderdi; 3. kişi dosyaları değiştirmiş olsaydı silme–değiştirme çakışması çıkardı. Ayrıca `app.py`, `demo_data.py` ve `tests/test_app.py` bu modülleri içe aktardığı için uygulama açılmaz, testler çökerdi. Bu yüzden devir yalnız sorumluluk değişikliği olarak yapıldı: dosyalar yerinde, bundan sonra yalnız 3. kişi değiştirir.

### 69.4 Kurallar

- İki modülü yalnız 3. kişi değiştirir; 4. kişi kendi branch'inde onlara dokunmaz (çakışma olmaz).
- `app.py`'nin kullandığı fonksiyonların adı ve parametreleri değişecekse önce 4. kişiye haber verilir.
- Modüllerin geçmişteki commit'leri 4. kişiye aittir; sunumda "3. kişi bu modülleri devraldı ve bundan sonra geliştiriyor" diye anlatılır.

README'deki modül tablosu ve `docs/yapay_zeka_kullanimi.md` buna göre güncellendi. Kod değişmedi; test sayısı aynı: **517/517**.

**Kalan işler:**
- 3. kişinin devri onaylaması; `feature/recipe-engine`'de `git pull` yapıp `history.py`, `preferences.py` ve testlerini çalıştırması (`python -m pytest tests/test_history.py tests/test_preferences.py`); bu modüllerin kullandığı tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar olması.
- 2. kişinin, envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli); `history.py` envanter tablosunu pişirmede doğrudan güncellediği için envanter şeması değişecekse 3. ve 4. kişiye haber vermesi.
- Devirden sonra iki modülü yalnız 3. kişinin değiştirmesi; fonksiyon adı ya da parametresi değişecekse önce 4. kişiye haber vermesi (`app.py` ve `demo_data.py` bunlara bağlı).
- 3. kişinin `docs/yapay_zeka_kullanimi.md`'deki kendi bölümüne, devraldığı modüllerde yapacağı değişiklikleri de yazması.
- 1., 2. ve 3. kişinin `docs/yapay_zeka_kullanimi.md` dosyasındaki kendi bölümünü doldurması (yapay zekâ kullandıysa nerede ve nasıl).
- Sunumdan önce demo senaryosunun ekipçe bir kez prova edilmesi (sunum sayfası, "Demo senaryosu"); kim hangi adımı anlatacak.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.

## 70. Çevrimiçi demo: Hugging Face Spaces (3 Aralık 2026)

Sunumda ve sonrasında uygulamanın indirme gerektirmeden tarayıcıdan açılabilmesi istendi. Depo ~500 MB (1. kişinin eğitim verisi ve eğitim çıktıları), bu yüzden indirmesi zor. Uygulamanın çalışması için ise yalnız ~6 MB gerekiyor. Ücretsiz Hugging Face Spaces (Docker) seçildi: 16 GB bellek PyTorch, YOLO ve EasyOCR'ı birlikte çalıştırmaya yetiyor; Streamlit Community Cloud'un ~2,7 GB belleği bu üçü için sınırda kalıyordu.

### 70.1 Eklenenler

| Dosya | İçerik |
|---|---|
| `deploy/huggingface/Dockerfile` | Python 3.13; OpenCV için sistem kütüphaneleri; PyTorch ve torchvision'ın CPU sürümü (GPU sürümü birkaç GB, Space'te GPU yok); fiş okuma modelleri görüntü kurulurken indiriliyor; uygulama 1000 numaralı kullanıcıyla çalışıyor (Spaces kuralı). |
| `deploy/huggingface/start.sh` | Her açılışta demo veritabanını sıfırdan kurar (`FRIDGEMIND_DB`), Streamlit'i 7860 portunda başlatır. Space sayfası uygulamayı iframe içinde gösterdiği için XSRF ve CORS korumaları kapalı; yoksa dosya yükleme 403 verir. |
| `deploy/huggingface/requirements.txt` | Linux paketleri; sürümler projenin `requirements.txt`'iyle aynı, geliştirme paketleri (watchdog, pytest) yok. |
| `deploy/huggingface/README.md` | Space açıklaması (Docker, port 7860) ve örnek dosyaların nerede olduğu. |
| `scripts/build_space.py` | Git'te kayıtlı uygulama dosyalarını (kod, tarifler, model ağırlığı, tema, örnek fotoğraflar) ve Space dosyalarını `build/hf_space/` klasörüne kopyalar (35 dosya, 6,2 MB). Gerçek veritabanı, veri setleri, eğitim çıktıları, testler ve eğitim/ölçüm araçları kopyalanmaz. `build/` Git'e eklenmez. |
| `tests/test_build_space.py` | 10 test: gerekli dosyalar var, gerçek veri ve veri setleri yok, paket 20 MB'tan küçük, Space ayarları, paket sürümleri projeyle aynı, proje klasörü ve proje içinde `build/` dışındaki bir klasör (ör. `data/`) çıktı olarak verilemez, yoksa silinirdi. |

README'ye "Çevrimiçi demo (Hugging Face Spaces)" bölümü eklendi: Space'in ne içerdiği ve yayımlama/güncelleme komutları (`hf auth login`, `hf repos create`, `hf upload`).

### 70.2 Yerel deneme

Paket kendi klasöründe, Space'teki gibi `sh start.sh` ile açıldı ve tarayıcıda baştan sona denendi: dil seçimi ve profil, "Demo verisi" rozeti, envanter tablosu, örnek buzdolabı fotoğrafında tespit (4 malzeme onay formunda), örnek fişin okunması (domates 1,234 kg, yumurta 10 adet…), tarif önerileri (10 kart) ve Analiz; hata yok. Gerçek veritabanına dokunulmadı (demo veritabanı paketin kendi `data/` klasöründe).

### 70.3 Sınırlar

- Bu bilgisayarda Docker kurulu olmadığı için Linux görüntüsü yerelde kurulamadı; Dockerfile'daki paketlerin Linux'ta Python 3.13 için bulunduğu (PyTorch 2.15.0 CPU, torchvision 0.29.1 CPU, OpenCV 5.0.0.93) paket sunucularından kontrol edildi. Projede torchvision 0.29.2 var; bunun CPU sürümü yayımlanmadığı için Space'te 0.29.1 kullanılıyor (ultralytics ve easyocr bu farktan etkilenmiyor).
- Space'teki veri kalıcı değil; yeniden başlayınca demo verisine döner.
- Space herkese açık olursa kod da Files sekmesinde görünür; GitHub deposu ise özel kalır.

Test sayısı: **527/527** (4. kişi 10 test ekledi).

**Kalan işler:**
- Hugging Face hesabının açılması, Space'in oluşturulup paketin yüklenmesi (README, "Çevrimiçi demo"); Space'in herkese açık mı özel mi olacağına ekipçe karar verilmesi (hocanın hesapsız açabilmesi için herkese açık olmalı; o zaman kod da Files sekmesinde görünür).
- Space kurulduktan sonra linkin README'ye ve sunuma eklenmesi; Space'te fotoğraf tespiti ve fiş okumanın bir kez denenmesi (Linux görüntüsü yerelde kurulamadı, bkz. §70.3).
- Sunum günü için yedek: demo senaryosunun ekran kaydı (internet ya da Space sorun çıkarırsa).
- 3. kişinin devri açıkça onaylaması (iki modülün testlerini çalıştırdı, 96 test geçti; bkz. `docs/yapay_zeka_kullanimi.md`, 3. kişi bölümü); bu modüllerin kullandığı tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar olması.
- 2. kişinin, envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli); `history.py` envanter tablosunu pişirmede doğrudan güncellediği için envanter şeması değişecekse 3. ve 4. kişiye haber vermesi.
- Devirden sonra iki modülü yalnız 3. kişinin değiştirmesi; fonksiyon adı ya da parametresi değişecekse önce 4. kişiye haber vermesi (`app.py` ve `demo_data.py` bunlara bağlı).
- 1. ve 2. kişinin `docs/yapay_zeka_kullanimi.md` dosyasındaki kendi bölümünü doldurması (yapay zekâ kullandıysa nerede ve nasıl); 3. kişi kendi bölümünü yazdı.
- Sunumdan önce demo senaryosunun ekipçe bir kez prova edilmesi (sunum sayfası, "Demo senaryosu"); kim hangi adımı anlatacak.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.

## 71. Main kontrolü, fotoğraf ve fiş yüklemede JPG kontrolü (4 Aralık 2026)

### 71.1 Main kontrolü

- Yerel `main` (= `feature/ui-analytics`) üzerinde bütün testler çalıştırıldı: 524/524 geçti (`tests/test_build_space.py` dahil).
- GitHub'daki `main`'de 3. kişinin yapay zekâ beyanı vardı (`527cd4d1`, `docs/yapay_zeka_kullanimi.md`). Beyandaki bilgiler kodla karşılaştırıldı ve doğru çıktı: `python -m pytest tests/test_history.py tests/test_preferences.py` 96 test geçiyor; `benchmark.py`'de `@timed`, `time.perf_counter()` ve 7 ölçümün medyanı var. 4. kişinin değişiklikleriyle çakışma yok.

### 71.2 Space betiğinde bulunan hata (düzeltildi)

`scripts/build_space.py` çıktı klasörünü önce tamamen siliyor. Koruma yalnız proje kökünü engelliyordu; bu yüzden `python scripts/build_space.py --out data` gerçek veritabanını (`data/fridgemind.db`), `--out fridgemind` kaynak kodu silerdi. Artık proje içinde yalnız `build/` altına yazılabiliyor; aksi hâlde betik hata verip hiçbir şey silmiyor. `tests/test_build_space.py`'ye `data`, `fridgemind` ve `build/../data` için 3 test eklendi (testler klasörün içeriğinin değişmediğini de kontrol ediyor). Test sayısı: **527/527**.

Aynı commit'te eskimiş bilgiler güncellendi:
- `docs/yapay_zeka_kullanimi.md` (4. kişi bölümü): test sayısı 527; commit sayısı "154 commit'in 150'si (4 Aralık 2026)" (commit'ten sonra `git log` ile sayıldı).
- §70 "Kalan işler": 3. kişinin yapay zekâ beyanı maddesi kaldırıldı; bölümünü doldurması gerekenler 1. ve 2. kişi; devir maddesine 3. kişinin testleri çalıştırdığı eklendi (açık onay hâlâ bekleniyor).
- `build_space.py` açıklaması: Git'te kayıtlı dosyalar klasördeki güncel hâlleriyle kopyalanıyor (commit edilmemiş değişiklikler de gider), bu yüzden yüklemeden önce commit edilmeli.

Commit `4bda25d9` (`feature/ui-analytics`), birleştirme `805f2f41` (`main`); ikisi de GitHub'a gönderildi.

### 71.3 Fotoğraf ve fiş yüklemede JPG kontrolü

Ekipten "fotoğrafta ve fişte JPG çalışmıyor" bilgisi geldi; kontrol edildi, sorun bulunmadı.

- **Modüller (gerçek modellerle):** örnek buzdolabı fotoğrafı ve örnek fiş 7 JPG türüne çevrilip denendi: normal, büyük harfli `.JPG`, progressive, CMYK, siyah-beyaz, 12 MP (4032 piksel genişlik) ve telefonun yan kaydettiği EXIF döndürmeli fotoğraf. Hepsinde fotoğraf tespiti (elma, muz, yumurta, domates) ve fiş okuma (domates 1,234 kg, yumurta 10 adet, süt 1 l, peynir 400 g, makarna 500 g) çalıştı. Not: 12 MP fişte okuma ~16 saniye sürdü ve yumurta satırının adedi okunamadı; fişin normal boyutta çekilmesi yeterli.
- **Arayüz (tarayıcıda, demo verisiyle, 8502 portunda):** Fotoğraf sayfasına dosya gerçekten yüklendi; buzdolabı için 4 dosya (normal, `.JPG`, EXIF döndürmeli, CMYK), fiş için 2 dosya (normal, `.JPG`). Hepsinde "Tespit et" ve "Fişi oku" sonuç verdi ve onay formu geldi. Gerçek veritabanına dokunulmadı.
- **Diğer sayfalar:** Fotoğraf, Envanter, Tarif önerileri, Pişirdiklerim, Profilim ve Analiz sayfaları Türkçe, İngilizce ve Almanca açıldı; hiçbirinde hata ya da tarayıcı konsolu hatası yok.
- **Uygulamanın kabul etmediği biçimler:** yalnız `.jpg`, `.jpeg`, `.png`, `.webp` kabul ediliyor. iPhone fotoğrafları (`.heic`) ve Windows'ta internetten kaydedilen resimler (çoğu zaman `.jfif`) dosya seçme penceresinde görünmüyor; kullanıcı bunları JPG sanabilir. Geçici çözüm: iPhone'da Ayarlar → Kamera → Biçimler → "En Uyumlu"; `.jfif` dosyasının uzantısı `.jpg` yapılabilir.
- **Karar:** Ekip arkadaşları programı kendi bilgisayarlarında çalıştırıp sorun olmadığını söyledi; `.jfif` ve `.heic` desteği eklenmedi. İleride biri iPhone fotoğrafı ya da internetten indirilmiş resim yükleyemezse sebep büyük ihtimalle bu iki biçimdir (`.jfif` için uzantı listesine eklemek yeterli; `.heic` için `pillow-heif` paketi ve yüklemede JPG'ye çevirme gerekir).
- **Kod notu (1. kişinin modülü):** `image_recognition.py` her tespiti listeye iki kez ekliyor; aynı kutular `remove_duplicate_detections` ile silindiği için adetler doğru, kullanıcıya etkisi yok.

### 71.4 Space askıya alındı

Hugging Face Space şimdilik askıya alındı. Hiçbir yere yükleme yapılmadı; dosyalar (`deploy/huggingface/`, `scripts/build_space.py`) depoda duruyor ve istenirse §70'teki komutlarla yayımlanabilir.

Test sayısı: **527/527** (bu bölümde kod değişmedi).

**Kalan işler:**
- Hugging Face Space askıda (§71.4): ileride açılacaksa hesap, Space'in herkese açık mı özel mi olacağı kararı, paketin yüklenmesi, linkin README'ye ve sunuma eklenmesi ve Space'te fotoğraf ile fişin bir kez denenmesi (README, "Çevrimiçi demo"; §70).
- Sunum günü için yedek: demo senaryosunun ekran kaydı (internet ya da bilgisayar sorun çıkarırsa).
- 3. kişinin devri açıkça onaylaması (iki modülün testlerini çalıştırdı, 96 test geçti; bkz. `docs/yapay_zeka_kullanimi.md`, 3. kişi bölümü); bu modüllerin kullandığı tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar olması.
- 2. kişinin, envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli); `history.py` envanter tablosunu pişirmede doğrudan güncellediği için envanter şeması değişecekse 3. ve 4. kişiye haber vermesi.
- Devirden sonra iki modülü yalnız 3. kişinin değiştirmesi; fonksiyon adı ya da parametresi değişecekse önce 4. kişiye haber vermesi (`app.py` ve `demo_data.py` bunlara bağlı).
- 1. ve 2. kişinin `docs/yapay_zeka_kullanimi.md` dosyasındaki kendi bölümünü doldurması (yapay zekâ kullandıysa nerede ve nasıl); 3. kişi kendi bölümünü yazdı.
- Sunumdan önce demo senaryosunun ekipçe bir kez prova edilmesi (sunum sayfası, "Demo senaryosu"); kim hangi adımı anlatacak.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.

## 72. Genel kontrol: bütün branch'ler ve fiş okumada küçük görseller (4 Aralık 2026)

### 72.1 Branch'lerin durumu

| Branch | `main`'e göre | Durum |
|---|---|---|
| `feature/image-recognition` (1. kişi) | 2 commit ileride, 5 geride | Kök klasördeki `test_pipeline.py` ve `test_yolo.py` `tests/` altına taşınmış (pytest bunları çalıştırırken modeli yüklemiyor), `FridgeMindDemoGörsel/` klasörüne 16 sunum görseli eklenmiş (12 MB). |
| `feature/inventory` (2. kişi) | 2 commit ileride, 5 geride | `normalize_name` için çoğul ve yazım hatası eşleşmeleri genişletilmiş (100 tarifin 37 malzemesi ve modelin 9 sınıfı), 3 test eklenmiş. |
| `feature/recipe-engine` (3. kişi) | 0 ileride, 5 geride | Yeni iş yok; yalnız `git pull` gerekiyor. |
| `feature/ui-analytics` (4. kişi) | güncel | — |

İki branch geçici bir kopyada `main`'le birleştirildi: çakışma yok, 530/530 test geçti. Kontroller:
- **Malzeme adları (2. kişi):** gerçek veritabanında eşleşme tablosundaki çoğul adlarla kayıtlı eski bir ürün yok; yeni eşleşmeler eski kayıtları bozmuyor.
- **Demo görselleri (1. kişi):** 11 buzdolabı görselinin 10'unda model en az bir malzeme buluyor (`demo10`, `11`, `12`, `14`, `15` fiş görselleri, `demo7` ve `demo13`'te yalnız süt bulunuyor). `demo10.png` ile `demo15.png` aynı dosya; sunumda ikisi art arda yüklenirse uygulama ikincisini "zaten kaydedildi" sayar. Klasör adında Türkçe karakter var; fiş okuma bu yolları okuyabiliyor (§36), yine de `demo/` altında Türkçe karaktersiz bir ad daha güvenli.
- Silinen kök betiklere belgelerde atıf yok.

### 72.2 Fiş okumada küçük görseller (düzeltildi)

1. kişinin 4 fiş görseli (genişliği ~325 piksel) okutulduğunda malzeme adları doğru bulunuyordu ama 17 satırın hiçbirinde miktar okunmuyordu: küçük yazıda OCR "1 KG"deki 1'i kaçırıyor ve "500 G"deki G'yi 6 okuyordu ("MAKARNA 500 6 18,50").

`fridgemind/receipt_reader.py`:
- **Büyütme:** genişliği 1000 pikselden küçük fişler okumadan önce en çok 4 kat büyütülüyor (`upscale_small`).
- **G yerine 6:** miktardan sonra gelen ve ardından fiyat gelen tek başına 6 gram sayılıyor ("500 6 18,50" → 500 g); miktarsız "EKMEK 6 12,50" gram sayılmıyor.

Sonuç: 4 fişte miktarı okunan satır **0/17 → 16/17**. Kalan satırda ("TEREYAGI 250 G 98,00") OCR virgülü de 9 okuyor; miktar onay formunda elle girilebilir. `demo/ornek_fis.png` ve §71.3'teki JPG türlerinde sonuç değişmedi; okuma 1–4 saniye. 8 test eklendi (4 satır örneği, 4 büyütme durumu).

Test sayısı: **535/535** (1. ve 2. kişinin branch'leri birleşince 538).

**Kalan işler:**
- 1. kişinin (`feature/image-recognition`) ve 2. kişinin (`feature/inventory`) yeni commit'lerinin `main`'e birleştirilmesi (§72.1; çakışma yok, birlikte 538 test geçiyor).
- 1. kişinin `demo15.png`'yi silmesi ya da başka bir görselle değiştirmesi (`demo10.png` ile aynı dosya); isterse klasörü Türkçe karaktersiz bir adla `demo/` altına taşıması (§72.1).
- Herkesin `main`'i ve kendi branch'ini güncellemesi (`git pull`), ardından uygulamayı yeniden başlatması; yeni paket yok, `pip install` gerekmiyor.
- Hugging Face Space askıda (§71.4): ileride açılacaksa hesap, Space'in herkese açık mı özel mi olacağı kararı, paketin yüklenmesi, linkin README'ye ve sunuma eklenmesi ve Space'te fotoğraf ile fişin bir kez denenmesi (README, "Çevrimiçi demo"; §70).
- Sunum günü için yedek: demo senaryosunun ekran kaydı (internet ya da bilgisayar sorun çıkarırsa).
- 3. kişinin devri açıkça onaylaması (iki modülün testlerini çalıştırdı, 96 test geçti; bkz. `docs/yapay_zeka_kullanimi.md`, 3. kişi bölümü); bu modüllerin kullandığı tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar olması.
- 2. kişinin, envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli); `history.py` envanter tablosunu pişirmede doğrudan güncellediği için envanter şeması değişecekse 3. ve 4. kişiye haber vermesi.
- Devirden sonra iki modülü yalnız 3. kişinin değiştirmesi; fonksiyon adı ya da parametresi değişecekse önce 4. kişiye haber vermesi (`app.py` ve `demo_data.py` bunlara bağlı).
- 1. ve 2. kişinin `docs/yapay_zeka_kullanimi.md` dosyasındaki kendi bölümünü doldurması (yapay zekâ kullandıysa nerede ve nasıl); 3. kişi kendi bölümünü yazdı.
- Sunumdan önce demo senaryosunun ekipçe bir kez prova edilmesi (sunum sayfası, "Demo senaryosu"); kim hangi adımı anlatacak.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- Sunum öncesi her bilgisayarda bir kez fiş okutulması (okuma modelleri ~100 MB iner).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.

## 73. Branch'lerin birleştirilmesi ve ekibin bilgilendirilmesi (4 Aralık 2026)

### 73.1 Birleştirme

§72'de kontrol edilen branch'ler `main`'e birleştirildi ve GitHub'a gönderildi:

| Commit | İçerik |
|---|---|
| `f8068570` | `feature/inventory` (2. kişi): malzeme adlarında çoğul ve yazım hatası eşleşmeleri |
| `cfbeeca7` | `feature/image-recognition` (1. kişi): 16 demo görseli, deneme betikleri `tests/` altında |
| `00bf2f37` | `feature/ui-analytics` (4. kişi): fiş okuma düzeltmesi, rapor notları §72 |

Çakışma olmadı; birleştirmeden sonra **538/538** test geçti (§72'deki tahminle aynı). Diğer kişilerin branch'lerine dokunulmadı; her kişi kendi branch'inde `git pull origin main` ile günceller.

### 73.2 Ekibe gönderilen mesaj

Ekip grubuna şu bilgiler iletildi:
- **Herkes:** kendi branch'inde `git pull`, `git pull origin main`, `git push`; ardından uygulamanın yeniden başlatılması (sayfa yenileme yetmez); yeni paket yok.
- **1. kişi:** `demo10.png` ile `demo15.png` aynı dosya, biri silinmeli ya da değiştirilmeli; `demo10`, `11`, `12`, `14`, `15` fiş görselleri, "Market fişi" sekmesinden yüklenmeli; sunumda `demo7` ve `demo13` (yalnız süt bulunuyor) yerine `demo2`, `demo8` ya da `demo16` önerildi.
- **3. kişi:** `history.py` ve `preferences.py` devrini açıkça onaylaması istendi.
- **1. ve 2. kişi:** `docs/yapay_zeka_kullanimi.md`'deki kendi bölümlerini doldurmaları istendi (3. kişinin bölümü örnek).
- **Ekip:** demo senaryosunun sunumdan önce birlikte prova edilmesi ve kimin hangi adımı anlatacağının belirlenmesi; kalıcı linkin (Hugging Face Space) her şey bitince en son kurulacağı.

### 73.3 Sunum hazırlığı

Ekipten gelen bilgiye göre sunum hazırlığı tamamlandı. Sunumla ilgili maddeler (demo senaryosunun provası, kimin hangi adımı anlatacağı, sunum günü için ekran kaydı, sunum bilgisayarında bir kez fiş okutulması) kalan işlerden çıkarıldı.

Test sayısı: **538/538** (bu bölümde kod değişmedi).

**Kalan işler:**
- 1. kişinin `demo15.png`'yi silmesi ya da başka bir görselle değiştirmesi (`demo10.png` ile aynı dosya); isterse klasörü Türkçe karaktersiz bir adla `demo/` altına taşıması (§72.1).
- Herkesin kendi branch'inde `git pull` ve `git pull origin main` yapıp göndermesi, ardından uygulamayı yeniden başlatması; yeni paket yok, `pip install` gerekmiyor (ekibe iletildi, §73).
- Hugging Face Space askıda (§71.4): ileride açılacaksa hesap, Space'in herkese açık mı özel mi olacağı kararı, paketin yüklenmesi, linkin README'ye ve sunuma eklenmesi ve Space'te fotoğraf ile fişin bir kez denenmesi (README, "Çevrimiçi demo"; §70).
- 3. kişinin devri açıkça onaylaması (iki modülün testlerini çalıştırdı, 96 test geçti; bkz. `docs/yapay_zeka_kullanimi.md`, 3. kişi bölümü); bu modüllerin kullandığı tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar olması.
- 2. kişinin, envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli); `history.py` envanter tablosunu pişirmede doğrudan güncellediği için envanter şeması değişecekse 3. ve 4. kişiye haber vermesi.
- Devirden sonra iki modülü yalnız 3. kişinin değiştirmesi; fonksiyon adı ya da parametresi değişecekse önce 4. kişiye haber vermesi (`app.py` ve `demo_data.py` bunlara bağlı).
- 1. ve 2. kişinin `docs/yapay_zeka_kullanimi.md` dosyasındaki kendi bölümünü doldurması (yapay zekâ kullandıysa nerede ve nasıl); 3. kişi kendi bölümünü yazdı.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.

## 74. 3. kişi devri onayladı (4 Aralık 2026)

3. kişi, pişirme geçmişi ve tercih filtreleri modüllerinin (`fridgemind/history.py`, `fridgemind/preferences.py`) ve testlerinin (`tests/test_history.py`, `tests/test_preferences.py`) devrini onayladı (ekip arkadaşı aracılığıyla iletildi). Böylece §69'daki devir tamamlandı: iki modülün sorumlusu artık 3. kişi. Fonksiyon adı ya da parametresi değişecekse 4. kişiye önceden haber verilir (`app.py` ve `demo_data.py` bunlara bağlı).

Daha önce 3. kişi iki modülün testlerini çalıştırmış (96 test geçti) ve yapay zekâ beyanında bu modüllere de yer vermişti (`docs/yapay_zeka_kullanimi.md`, 3. kişi bölümü).

Test sayısı: **538/538** (bu bölümde kod değişmedi).

**Kalan işler:**
- 1. kişinin `demo15.png`'yi silmesi ya da başka bir görselle değiştirmesi (`demo10.png` ile aynı dosya); isterse klasörü Türkçe karaktersiz bir adla `demo/` altına taşıması (§72.1).
- Herkesin kendi branch'inde `git pull` ve `git pull origin main` yapıp göndermesi, ardından uygulamayı yeniden başlatması; yeni paket yok, `pip install` gerekmiyor (ekibe iletildi, §73).
- Hugging Face Space askıda (§71.4): ileride açılacaksa hesap, Space'in herkese açık mı özel mi olacağı kararı, paketin yüklenmesi, linkin README'ye ve sunuma eklenmesi ve Space'te fotoğraf ile fişin bir kez denenmesi (README, "Çevrimiçi demo"; §70).
- 3. kişinin, devraldığı modüllerin kullandığı tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar olması (bkz. §69).
- 2. kişinin, envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli); `history.py` envanter tablosunu pişirmede doğrudan güncellediği için envanter şeması değişecekse 3. ve 4. kişiye haber vermesi.
- Devirden sonra iki modülü yalnız 3. kişinin değiştirmesi; fonksiyon adı ya da parametresi değişecekse önce 4. kişiye haber vermesi (`app.py` ve `demo_data.py` bunlara bağlı).
- 1. ve 2. kişinin `docs/yapay_zeka_kullanimi.md` dosyasındaki kendi bölümünü doldurması (yapay zekâ kullandıysa nerede ve nasıl); 3. kişi kendi bölümünü yazdı.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.

## 75. Kalıcı link kullanılmayacak (9 Aralık 2026)

Hoca kalıcı linke gerek olmadığını söyledi. Bu yüzden Hugging Face Space kurulmayacak; uygulama hocaya yerelde demo olarak gösterilecek (`python scripts/demo.py`; örnek verili demo veritabanı, gerçek veritabanına dokunulmaz, bkz. §66).

- Space dosyaları (`deploy/huggingface/`, `scripts/build_space.py`, `tests/test_build_space.py`) silinmedi; ileride gerekirse §70'teki adımlarla kullanılabilir. Testleri çalışmaya devam ediyor.
- README'deki "Çevrimiçi demo (Hugging Face Spaces)" bölümüne kullanılmadığı notu eklendi; "Link" satırı "yok" olarak değiştirildi.
- "Kalan işler"den Space maddesi çıkarıldı.

Test sayısı: **538/538** (bu bölümde kod değişmedi).

**Kalan işler:**
- 1. kişinin `demo15.png`'yi silmesi ya da başka bir görselle değiştirmesi (`demo10.png` ile aynı dosya); isterse klasörü Türkçe karaktersiz bir adla `demo/` altına taşıması (§72.1).
- Herkesin kendi branch'inde `git pull` ve `git pull origin main` yapıp göndermesi, ardından uygulamayı yeniden başlatması; yeni paket yok, `pip install` gerekmiyor (ekibe iletildi, §73).
- 3. kişinin, devraldığı modüllerin kullandığı tablolardan (`user_preferences`, `preference_ingredients`, `cooking_history`, `cooking_history_items`, `favorites`) ve `InsufficientIngredientsError`'dan haberdar olması (bkz. §69).
- 2. kişinin, envanter mesajlarının arayüzde çevrildiğini bilmesi (mesaj metni değişirse `explain_error`'daki eşleşme de güncellenmeli); `history.py` envanter tablosunu pişirmede doğrudan güncellediği için envanter şeması değişecekse 3. ve 4. kişiye haber vermesi.
- Devirden sonra iki modülü yalnız 3. kişinin değiştirmesi; fonksiyon adı ya da parametresi değişecekse önce 4. kişiye haber vermesi (`app.py` ve `demo_data.py` bunlara bağlı).
- 1. ve 2. kişinin `docs/yapay_zeka_kullanimi.md` dosyasındaki kendi bölümünü doldurması (yapay zekâ kullandıysa nerede ve nasıl); 3. kişi kendi bölümünü yazdı.
- Ekibin `git pull` sonrası uygulamayı yeniden başlatması (tema ve yazı tipleri sayfa yenilemeyle gelmez).
- 1. kişinin `git pull` sonrası raporunun 18. bölümündeki komutları çalıştırması (beklenen: tek başına deskew testi geçer, toplam 438 test); aynı Streamlit oturumunda gerçek fotoğraf ve gerçek fiş okutması; ardından koşulsuz Windows onayı.
- 1. kişinin `README_CV.md`'deki eskimiş ifadeleri düzeltmesi ve değerlendirme raporunu depoya eklemesi (ya da 4. kişinin 1. kişinin branch'inde yapması) (§45.4).
- Gerçek bir market fişiyle deneme.
- Ekibin fiş okuma özelliğinden haberdar edilmesi (kitapçıkta olmayan ek özellik; OCR görüntü işleme olduğu için 1. kişinin alanına yakın).
- 100 tarife eklenen miktarların bir ekip üyesi (tercihen 3. kişi) tarafından gözden geçirilmesi (tarif kartlarında da görünüyor).
- 2. kişinin güncelleme sayfasındaki adımları uygulaması (`git pull`, `python -m pip install -r requirements.txt`), henüz yapmadıysa; 3. kişi `git pull` yaptı, `pip install` adımı teyit edilmedi.
