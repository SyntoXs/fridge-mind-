# FridgeMind 2.0 — Sanal Ortam (Virtual Environment) ve Bağımlılık Yönetimi

## 1. Virtual Environment Nedir ve Neden Kullandık

Sanal ortam (virtual environment), bir Python projesine ait paketlerin bilgisayardaki genel Python kurulumundan ayrı, projeye özel bir klasörde tutulmasını sağlayan yapıdır. Her sanal ortamın kendi Python yorumlayıcı bağlantısı ve kendi paket klasörü (`site-packages`) vardır. Bir sanal ortama kurulan paket, diğer projeleri ve sistem Python'unu etkilemez.

FridgeMind dört kişilik bir ekip tarafından geliştirildi: görüntü tanıma (1. kişi), envanter ve veritabanı (2. kişi), tarif motoru (3. kişi), arayüz ve analiz (4. kişi). Her ekip üyesi kendi bilgisayarında ayrı bir branch üzerinde çalıştı ve kodlar sonunda `main` dalında birleştirildi. Sanal ortamı iki temel amaçla kullandık:

- **Farklı bilgisayarlarda aynı ortamı sağlamak.** Ekip üyeleri farklı işletim sistemleri ve Python sürümleriyle çalıştı. Sanal ortam ve `requirements.txt` sayesinde herkes aynı paketleri aynı sürümlerle kurabildi; bir bilgisayarda çalışan kodun diğerinde de aynı şekilde çalışması sağlandı.
- **Sürüm çakışmalarını önlemek.** Projenin kullandığı paketlerin (ör. Streamlit, PyTorch) belirli sürümleri birbirine bağımlıdır. Sanal ortam, bu sürümlerin bilgisayardaki başka projelerin ihtiyaç duyduğu sürümlerle karışmasını engeller.

Proje sırasında sürüm yönetiminin önemini gösteren iki somut durum yaşandı:
- Arayüz testleri Streamlit 1.32 sürümüne göre yazılmıştı; geliştirme ortamında Streamlit 1.66 kurulu olduğu için 11 test başarısız oldu. Testler 1.66'ya uyarlandı ve sürüm `requirements.txt`'te sabitlendi.
- Görüntü tanıma modülünün paket listesi Pillow 13.0.0 istiyordu; Streamlit 1.66 ise Pillow'un 13'ten küçük bir sürümünü gerektiriyor. İki liste birlikte kurulduğunda paketler çakışıyordu. Pillow 12.3.0'da birleşildi.

## 2. Kurulum Adımları

Sanal ortam proje kök klasöründe `.venv` adıyla oluşturulur. Komutlar `app.py` dosyasının bulunduğu klasörde çalıştırılır.

| Adım | macOS | Windows (PowerShell) |
|---|---|---|
| 1. Sanal ortamı oluşturma (yalnız ilk seferde) | `python3 -m venv .venv` | `py -m venv .venv` |
| 2. Sanal ortamı etkinleştirme (her yeni terminalde) | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| 3. pip'i güncelleme | `python -m pip install --upgrade pip` | `python -m pip install --upgrade pip` |
| 4. Paketleri kurma | `python -m pip install -r requirements.txt` | `python -m pip install -r requirements.txt` |
| 5. Uygulamayı çalıştırma | `python -m streamlit run app.py` | `python -m streamlit run app.py` |
| 6. Testleri çalıştırma | `python -m pytest` | `python -m pytest` |
| 7. Sanal ortamdan çıkma | `deactivate` | `deactivate` |

Açıklamalar:
- Etkinleştirme başarılı olduğunda terminal satırının başında `(.venv)` görünür. Bundan sonra `python` ve `pip` komutları sanal ortamdaki yorumlayıcıyı ve paketleri kullanır.
- Windows'ta Komut İstemi (cmd) kullanılıyorsa 2. adım `.venv\Scripts\activate.bat` olur. PowerShell betik çalıştırmayı engellerse bir kez `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` komutu çalıştırılır.
- `pip` yerine `python -m pip` yazılması, paketlerin etkin sanal ortama kurulduğundan emin olmak içindir.

## 3. Kullanılan Kütüphaneler

Aşağıdaki tablo `requirements.txt` dosyasındaki paketleri listeler. Sürümler, geliştirme ortamındaki `pip freeze` çıktısından alınarak sabitlenmiştir.

| Paket | Sürüm | Projedeki görevi |
|---|---|---|
| `ultralytics` | 8.4.197 | Eğitilmiş YOLO11n modelini yükleyip buzdolabı fotoğraflarındaki malzemeleri tespit eder (`fridgemind/image_recognition.py`). |
| `torch` | 2.15.0 | YOLO modelinin üzerinde çalıştığı derin öğrenme kütüphanesidir (PyTorch); kodda doğrudan import edilmez, `ultralytics` tarafından kullanılır. |
| `opencv-python` | 5.0.0.93 | `ultralytics`'in görüntü işleme adımlarında kullandığı görüntü işleme kütüphanesidir; kodda doğrudan import edilmez. |
| `PyYAML` | 6.0.4 | Model eğitiminde kullanılan veri seti yapılandırma dosyalarını (YAML) okur (`fridgemind/count_dataset_classes.py`). |
| `streamlit` | 1.66.0 | Uygulamanın web arayüzünü oluşturur (`app.py`); arayüz testleri de Streamlit'in test aracıyla (AppTest) yazılmıştır. |
| `altair` | 6.3.0 | Analiz sekmesindeki tüketim, israf nedeni ve dönemsel grafikleri çizer (`fridgemind/analytics.py`). |
| `watchdog` | 6.0.0 | Geliştirme sırasında dosya değiştiğinde Streamlit'in uygulamayı otomatik yenilemesini sağlar; kodda import edilmez. |
| `easyocr` | 1.7.2 | Market fişi fotoğrafındaki yazıyı okur (OCR, `fridgemind/receipt_reader.py`); okuma modelleri ilk kullanımda indirilir. Sonradan eklendi (fiş okuma). |
| `opencv-python-headless` | 5.0.0.93 | `easyocr`'ın istediği görüntü işleme paketi; `opencv-python` ile aynı `cv2` modülünü kurduğu için aynı sürümde tutulur. Sonradan eklendi. |
| `pillow` | 12.3.0 | Yüklenen fotoğrafların geçerli bir resim olup olmadığını açıp doğrular (`fridgemind/image_recognition.py`). |
| `pytest` | 9.2.0 | Projenin otomatik testlerini çalıştırır (`tests/`). |

Envanter (2. kişi) ve tarif motoru (3. kişi) modülleri yalnız Python'un standart kütüphanesini kullanır (`sqlite3`, `dataclasses`, `json`, `unittest`); bu modüller için ek paket gerekmez.

## 4. Bağımlılık Yönetimi

### 4.1 `requirements.txt` dosyasının rolü

`requirements.txt`, projenin çalışması için gereken paketlerin ve sürümlerinin listesidir. Başka bir bilgisayarda `python -m pip install -r requirements.txt` komutu bu listedeki paketleri aynı sürümlerle kurar. Böylece paketlerin elle tek tek kurulması ve sürümlerin hatırlanması gerekmez.

Projede bu dosya şu kurallarla hazırlandı:
- **Yalnız doğrudan kullanılan paketler yazıldı.** `pip freeze` komutu geliştirme ortamında 71 satır üretiyor; bunların çoğu, listedeki paketlerin kendi bağımlılıklarıdır (ör. `numpy`, `torchvision`). Bu dolaylı bağımlılıklar `pip` tarafından otomatik kurulduğu için listeye eklenmedi; böylece dosya okunabilir ve bakımı kolay kaldı.
- **Sürümler `==` ile sabitlendi.** Her paketin sürümü `pip freeze` çıktısından alındı. Sabit sürüm, yeni bir paket sürümünün davranışı değiştirip projeyi bozmasını önler.
- **Tek dosya kullanıldı.** Başlangıçta görüntü tanıma paketleri ayrı bir dosyada (`fridgemind/requirements.txt`) tutuluyordu. İki dosya, ortak paketlerin sürümlerinin birbirinden habersiz değişmesine yol açtığı için tek bir `requirements.txt`'te birleştirildi.
- **Her satıra açıklama eklendi.** Paketin ne için kullanıldığı ve hangi ekip üyesinin modülüne ait olduğu dosyada yazılıdır.

### 4.2 Sanal ortam klasörünün Git'e eklenmemesi

`.venv` klasörü Git deposuna eklenmez:
- **Boyut:** Projenin sanal ortamı, `torch` paketi nedeniyle yaklaşık 1,5 GB yer kaplıyor. Bu boyuttaki bir klasör depoyu şişirir ve her kopyalamayı yavaşlatır.
- **Taşınamazlık:** Sanal ortam, oluşturulduğu bilgisayarın Python kurulumuna ve işletim sistemine bağlıdır. İçindeki dosyalar mutlak yollar ve o işletim sistemine özel derlenmiş dosyalar içerir; macOS'ta oluşturulmuş bir sanal ortam Windows'ta çalışmaz.
- **Gereksizlik:** Sanal ortam `requirements.txt`'ten her zaman yeniden oluşturulabilir. Depoda paketlerin kendisini değil, listesini tutmak yeterlidir.

### 4.3 `.gitignore` dosyası

`.gitignore`, Git'in takip etmeyeceği dosya ve klasörleri belirtir. Projede ilgili satırlar şunlardır:

```
.venv/
venv/
__pycache__/
*.pyc
.idea/
.vscode/
```

- `.venv/` ve `venv/`: sanal ortam klasörleri (iki yaygın ad da kapsandı).
- `__pycache__/`, `*.pyc`: Python'un çalışırken ürettiği derlenmiş ara dosyalar.
- `.idea/`, `.vscode/`: geliştirme ortamlarının (PyCharm, VS Code) kişisel ayar klasörleri.

Bunlara ek olarak veritabanı dosyaları (`*.db`), test önbellekleri ve geçici dosyalar da `.gitignore`'dadır.

## 5. Projenin Başka Bir Bilgisayarda Çalıştırılması

1. **Gereksinimler:** Bilgisayarda Python 3 ve Git kurulu olmalıdır.
2. **Projeyi indirme:**
   ```bash
   git clone https://github.com/SyntoXs/fridge-mind-.git
   cd fridge-mind-
   ```
3. **Sanal ortamı oluşturma:** macOS'ta `python3 -m venv .venv`, Windows'ta `py -m venv .venv`.
4. **Sanal ortamı etkinleştirme:** macOS'ta `source .venv/bin/activate`, Windows PowerShell'de `.venv\Scripts\Activate.ps1`. Terminal satırının başında `(.venv)` görünmelidir.
5. **Paketleri kurma:**
   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```
   İlk kurulum, `torch` paketi büyük olduğu için birkaç dakika sürer.
6. **Kurulumu doğrulama:**
   ```bash
   python -m pip check
   python -m pytest
   ```
   `pip check` "No broken requirements found." yazmalı ve testler geçmelidir.
7. **Uygulamayı çalıştırma:**
   ```bash
   python -m streamlit run app.py
   ```
   Uygulama tarayıcıda `http://localhost:8501` adresinde açılır. Görüntü tanıma modeli (`fridgemind/weights/fridgemind_best.pt`) depoda bulunduğu için ayrıca indirilmesi gerekmez. Veritabanı (`data/fridgemind.db`) ilk açılışta otomatik oluşturulur.

### Doğrulama

Bu adımlar 29 Kasım 2026'da macOS'ta, depo sıfırdan kopyalanarak ve yeni bir sanal ortam (Python 3.12.4) oluşturularak denendi:

| Kontrol | Sonuç |
|---|---|
| `python -m pip install -r requirements.txt` | Hatasız; 9 paket tablodaki sürümlerle kuruldu |
| `python -m pip check` | No broken requirements found. |
| `python -m pytest` | 218 test geçti |
| `python -m streamlit run app.py` | Uygulama açıldı |
| Sanal ortam boyutu | 1,5 GB |

Geliştirme ortamında aynı paketler Python 3.13.2 ile kullanılmaktadır. Windows komutları Python'un resmi belgelerindeki standart komutlardır; bu doğrulama yalnız macOS'ta yapılmıştır.
