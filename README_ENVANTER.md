## Envanter modülü (Kişi 2)

Dosyalar: `database/schema.sql`, `fridgemind/models.py`, `fridgemind/database.py`, `fridgemind/inventory.py`, `tests/test_inventory.py`. Yalnızca standart kütüphane kullanılır.

### Ortak API (UI yalnızca bunları çağırır, SQL çalıştırmaz)

| Fonksiyon | Dönüş | Hata davranışı |
|---|---|---|
| `init_db()` | `None` | Açılışta bir kez. Tekrar çağrılması veri silmez. |
| `add_ingredient(name, quantity, unit, expiry_date=None, source="manual")` | `int` (id) | Geçersiz veri → `ValidationError` |
| `get_ingredients()` | `list[dict]` | Boş DB → `[]`. Miktarı 0 olanlar listelenmez. |
| `update_ingredient(id, **changes)` | `bool` | Olmayan id → `False`; geçersiz alan/değer veya çakışma → `ValidationError` |
| `delete_ingredient(id)` | `bool` | Olmayan id → `False`. Geçmiş olaylar korunur. |
| `use_ingredient(id, amount)` | `bool` | Olmayan id → `False`; yetersiz stok / geçersiz miktar → `ValidationError` |
| `record_waste(id, amount, reason)` | `None` | Olmayan id → `KeyError`; geçersiz veri → `ValidationError` |
| `get_events()` | `list[dict]` | Boş → `[]` |
| `add_confirmed_ingredients(confirmed, photo_hash=None)` | `list[int]` | Tek transaction: biri hatalıysa hiçbiri eklenmez. `photo_hash` verilirse aynı fotoğraf ikinci kez kaydedilemez → `DuplicatePhotoError` |
| `is_photo_saved(photo_hash)` | `bool` | Bu fotoğrafın malzemeleri daha önce kaydedildi mi? Geçersiz parmak izi → `ValidationError` |

`ValidationError`, `ValueError` alt sınıfıdır; UI `except ValueError` ile yakalayabilir.
`update_ingredient` yalnızca `name`, `quantity`, `unit`, `expiry_date` alanlarını kabul eder.

### Kurallar
- **Birimler:** `piece`, `g`, `kg`, `ml`, `l`
- **İsimler:** İngilizce, küçük harf. `fridgemind.models.normalize_name` ortak fonksiyondur; Kişi 1 ve Kişi 3 bunu import eder. Çoğul/eş anlamlı eşleştirmeler yalnızca `ALIASES` sözlüğünden yapılır (genel "s silme" kuralı yoktur).
- **Tarih:** tam olarak `YYYY-MM-DD` veya `None`. `20260201`, `2026-02-30`, saat içeren değerler reddedilir.
- **Miktar:** sonlu sayı; stokta `>= 0`, tüketim/israfta `> 0`. NaN, inf, metin ve `True/False` reddedilir.
- **İsraf nedenleri:** `expired`, `spoiled`, `over_purchase`, `leftover`, `other`. Tüketimde (`used`) neden `None`.
- **Yinelenen kayıt:** aynı isim + birim + son kullanma tarihi tek kayıttır; yeni ekleme miktarı artırır.
- **Aynı fotoğraf:** `photo_hash` fotoğrafın parmak izidir: fotoğraf dosyasının baytlarından üretilen SHA-256 hash kodu (64 karakter, küçük harf hex). Aynı dosya her zaman aynı kodu verir; koddan fotoğraf geri elde edilemez ve fotoğrafın kendisi saklanmaz. Fotoğrafın içeriğinin (içindeki malzemelerin) bir özeti değildir. Başarılı kayıtta `photo_uploads` tablosuna malzemelerle aynı transaction içinde yazılır; kayıt başarısız olursa parmak izi de yazılmaz. Engel oturumdan bağımsızdır. `DuplicatePhotoError`, `ValidationError` alt sınıfıdır.
- **Tarih durumu:** bugün dolan ürün "yaklaşan" sayılır; geçmiş ürün `expired()` listesindedir.

### Örnek çıktılar
```python
# get_ingredients() öğesi
{"id": 1, "name": "tomato", "quantity": 3.0, "unit": "piece",
 "expiry_date": None, "source": "image", "created_at": "2026-11-29T10:15:00"}

# get_events() öğesi
{"id": 1, "ingredient_id": 1, "ingredient_name": "milk", "event_type": "wasted",
 "quantity": 0.5, "unit": "l", "event_date": "2026-11-29", "reason": "expired"}

# add_confirmed_ingredients() girdisi (quantity ve unit zorunlu)
[{"name": "tomato", "quantity": 2, "unit": "piece", "expiry_date": None}]
```

### Veritabanı
- Tablolar: `ingredients`, `consumption_events` (şema: `database/schema.sql`).
- Varsayılan dosya: `data/fridgemind.db` (Git'e eklenmez).
- Eski sürümün `events` tablosu varsa `init_db()` önce DB dosyasının yanına `.bak-<tarih>` yedeği alır, sonra kayıtları `consumption_events` tablosuna taşır (`consumed` → `used`, tarih `created_at`'ten, neden `NULL`). Eski tablo `events_legacy_backup` adıyla saklanır; tekrar çalıştırmak çift kayıt üretmez.
- Tüketim/israfta stok okuma, azaltma ve olay ekleme tek `BEGIN IMMEDIATE` transaction'ındadır; olay yazılamazsa stok değişmez.

### Test
```
python -m pytest tests/test_inventory.py -v
```
38 test: CRUD, doğrulama (NaN/inf/tarih/birim/kaynak), update whitelist ve çakışma, atomik tüketim/israf, toplu kayıt rollback, silmede geçmişin korunması, migration ve adaptör dönüş tipleri.
