-- FridgeMind 2.0 - Envanter şeması (Kişi 2) - Entegrasyon V3 sözleşmesi
-- Tarih biçimi: YYYY-MM-DD (expiry_date, event_date); created_at: YYYY-MM-DDTHH:MM:SS
-- Bu dosyayı database.init_db() çalıştırır. Eski "events" tablosunun taşınması da orada yapılır.

CREATE TABLE IF NOT EXISTS ingredients (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name         TEXT    NOT NULL,                 -- normalize_name() çıktısı: İngilizce, küçük harf
    quantity     REAL    NOT NULL CHECK (quantity >= 0),
    unit         TEXT    NOT NULL CHECK (unit IN ('piece', 'g', 'kg', 'ml', 'l')),
    expiry_date  TEXT,                             -- YYYY-MM-DD veya NULL
    source       TEXT    NOT NULL DEFAULT 'manual' CHECK (source IN ('manual', 'image')),
    created_at   TEXT    NOT NULL
);

-- Aynı isim + birim + son kullanma tarihi = aynı kayıt (yinelenen kayıt engeli)
CREATE UNIQUE INDEX IF NOT EXISTS ux_ingredient_identity
    ON ingredients (name, unit, IFNULL(expiry_date, ''));

-- Tüketim ve israf olayları (Kişi 4'ün analiz modülü get_events() ile okur)
CREATE TABLE IF NOT EXISTS consumption_events (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    ingredient_id    INTEGER REFERENCES ingredients(id) ON DELETE SET NULL,
    ingredient_name  TEXT    NOT NULL,
    event_type       TEXT    NOT NULL CHECK (event_type IN ('used', 'wasted')),
    quantity         REAL    NOT NULL CHECK (quantity > 0),
    unit             TEXT    NOT NULL,
    event_date       TEXT    NOT NULL,
    reason           TEXT
);

CREATE INDEX IF NOT EXISTS ix_consumption_date
    ON consumption_events (event_type, event_date);

-- Kaydedilen fotoğrafların parmak izi (dosyanın SHA-256 hash'i): aynı fotoğraf farklı oturumlarda da ikinci kez
-- kaydedilmez (V3 §16, oturumlar arası idempotency). Fotoğrafın kendisi saklanmaz.
CREATE TABLE IF NOT EXISTS photo_uploads (
    photo_hash  TEXT    PRIMARY KEY CHECK (length(photo_hash) = 64),
    item_count  INTEGER NOT NULL CHECK (item_count >= 0),
    saved_at    TEXT    NOT NULL                    -- YYYY-MM-DDTHH:MM:SS
);

-- Kullanıcı tercihleri (Tercihler sayfası): tek satırlık tablo. Kayıt yoksa uygulama
-- varsayılanları (hepsi, 2 kişi) kullanır.
CREATE TABLE IF NOT EXISTS user_preferences (
    id        INTEGER PRIMARY KEY CHECK (id = 1),
    diet      TEXT    NOT NULL DEFAULT 'hepsi'
                      CHECK (diet IN ('hepsi', 'vejetaryen', 'vegan', 'pesketaryen')),
    servings  INTEGER NOT NULL DEFAULT 2 CHECK (servings BETWEEN 1 AND 12)
);

-- Profil (4. kişi): tek kullanıcılık yerel uygulama; yalnız görünen ad saklanır, giriş/şifre yok.
CREATE TABLE IF NOT EXISTS user_profile (
    id            INTEGER PRIMARY KEY CHECK (id = 1),
    display_name  TEXT    NOT NULL DEFAULT '' CHECK (length(display_name) <= 30)
);

-- Alerjiler ve sevilmeyen malzemeler; aynı malzeme aynı türde bir kez tutulur.
CREATE TABLE IF NOT EXISTS preference_ingredients (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT    NOT NULL,
    kind  TEXT    NOT NULL CHECK (kind IN ('alerji', 'sevilmeyen')),
    UNIQUE (name, kind)
);

-- Pişirme geçmişi ("Bunu pişirdim"). recipe_id: tarif motorundaki tekil tamsayı id, metin olarak.
CREATE TABLE IF NOT EXISTS cooking_history (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    recipe_id    TEXT    NOT NULL,
    recipe_name  TEXT    NOT NULL,
    servings     INTEGER NOT NULL CHECK (servings BETWEEN 1 AND 12),
    cooked_at    TEXT    NOT NULL                    -- ISO 8601: YYYY-MM-DDTHH:MM:SS
);

CREATE INDEX IF NOT EXISTS ix_cooking_history_date ON cooking_history (cooked_at);

-- Bir pişirmede envanterden düşülen miktarlar; "Geri al" bunlarla yapılır.
-- Bir malzeme birden çok stok satırından düşülebilir (önce tarihi en yakın olan), her satır ayrı kayıt.
CREATE TABLE IF NOT EXISTS cooking_history_items (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    history_id       INTEGER NOT NULL REFERENCES cooking_history(id) ON DELETE CASCADE,
    ingredient_name  TEXT    NOT NULL,
    amount_used      REAL    NOT NULL CHECK (amount_used > 0),
    unit             TEXT    NOT NULL CHECK (unit IN ('piece', 'g', 'kg', 'ml', 'l')),
    ingredient_id    INTEGER REFERENCES ingredients(id) ON DELETE SET NULL,
    expiry_date      TEXT,                           -- stok satırı silinmişse geri eklemek için
    event_id         INTEGER REFERENCES consumption_events(id) ON DELETE SET NULL
);

-- Favori tarifler.
CREATE TABLE IF NOT EXISTS favorites (
    recipe_id    TEXT    PRIMARY KEY,
    recipe_name  TEXT    NOT NULL,
    added_at     TEXT    NOT NULL                    -- ISO 8601
);
