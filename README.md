# FridgeMind 2.0 — Akıllı mutfak asistanı

Buzdolabı fotoğrafından malzemeleri tanıyan, envanteri tutan, eldeki malzemelere göre tarif öneren ve tüketim/israf analizi yapan bir Python uygulaması. Arayüz Streamlit ile yazılmıştır.

| Modül | Sorumlu | Belge |
|---|---|---|
| Görüntü tanıma (`fridgemind/image_recognition.py`) | 1. kişi | `README_CV.md` |
| Envanter ve veritabanı (`fridgemind/inventory.py`) | 2. kişi | `README_ENVANTER.md` |
| Tarif motoru (`fridgemind/recipe_engine.py`) | 3. kişi | `RECIPE_ENGINE.md` |
| Arayüz, analiz ve tercihler (`app.py`, `fridgemind/analytics.py`, `fridgemind/preferences.py`) | 4. kişi | `docs/rapor_notlari.md` |

## Tercihler sayfası

Sol menüdeki **Tercihler** sayfasında tarif önerilerinin nasıl süzüleceği ayarlanır:

- **Diyet:** Hepsi, Vejetaryen (et ve balık yok), Pesketaryen (et yok), Vegan (hiçbir hayvansal ürün yok: süt, yumurta, peynir, bal vb.).
- **Kişi sayısı:** 1–12.
- **Alerjiler:** alerjen içeren tarifler önerilerde **her zaman** gizlenir.
- **Sevmediğim malzemeler:** bu malzemeleri içeren tarifler gizlenir. Tarif önerileri sayfasındaki "Sevmediklerimi de göster" kutusuyla yeniden gösterilebilir; bu kutu alerji filtresini etkilemez.

Tarif önerileri sayfasının üstünde kaç tarifin gizlendiği yazar. Malzeme adı Türkçe, İngilizce veya Almanca yazılabilir ("yumurta", "egg", "Ei"); büyük-küçük harf Türkçeye uygun karşılaştırılır ("IRMIK" = "ırmık") ve eşleşme kelime bazındadır ("tavuk göğsü" tavuk sayılır, "domates" et sayılmaz).

Tercihler veritabanındaki `user_preferences` ve `preference_ingredients` tablolarında saklanır; uygulama kapatılıp açıldığında yerinde durur. Mevcut bir veritabanı, uygulama açılırken (`init_db`) bu tabloları kendiliğinden alır; eski veri değişmez. Kod: `fridgemind/preferences.py`, testler: `tests/test_preferences.py`.

## Kurulum

Gereken: Python 3 (proje Python 3.12 ve 3.13 ile test edildi) ve Git. Komutlar proje kök klasöründe (`app.py` dosyasının olduğu yerde) çalıştırılır.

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

Sanal ortam ve bağımlılık yönetiminin ayrıntıları: `docs/rapor_virtual_environment.md`.
