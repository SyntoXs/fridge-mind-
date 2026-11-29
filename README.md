# FridgeMind 2.0 — Akıllı mutfak asistanı

Buzdolabı fotoğrafından malzemeleri tanıyan, envanteri tutan, eldeki malzemelere göre tarif öneren ve tüketim/israf analizi yapan bir Python uygulaması. Arayüz Streamlit ile yazılmıştır.

| Modül | Sorumlu | Belge |
|---|---|---|
| Görüntü tanıma (`fridgemind/image_recognition.py`) | 1. kişi | `README_CV.md` |
| Envanter ve veritabanı (`fridgemind/inventory.py`) | 2. kişi | `README_ENVANTER.md` |
| Tarif motoru (`fridgemind/recipe_engine.py`) | 3. kişi | `RECIPE_ENGINE.md` |
| Arayüz ve analiz (`app.py`, `fridgemind/analytics.py`) | 4. kişi | `docs/rapor_notlari.md` |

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
