-- FridgeMind 2.0 - Envanter şeması (Kişi 2)
-- Tarih biçimi: ISO 8601 (YYYY-MM-DD, zaman damgaları YYYY-MM-DDTHH:MM:SS)

CREATE TABLE IF NOT EXISTS ingredients (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name         TEXT    NOT NULL,                 -- normalize edilmiş: küçük harf, İngilizce, tekil (ör. "tomato")
    quantity     REAL    NOT NULL CHECK (quantity >= 0),
    unit         TEXT    NOT NULL,                 -- models.ALLOWED_UNITS içinden
    expiry_date  TEXT,                             -- NULL olabilir (kullanıcı girmediyse)
    source       TEXT    NOT NULL DEFAULT 'manual' CHECK (source IN ('manual', 'image')),
    created_at   TEXT    NOT NULL
);

-- Aynı isim + birim + son kullanma tarihi = aynı kayıt (yinelenen kayıt engeli)
CREATE UNIQUE INDEX IF NOT EXISTS ux_ingredient_identity
    ON ingredients (name, unit, IFNULL(expiry_date, ''));

-- Tüketim ve atılma olayları (Kişi 4'ün analiz modülü bunu okur)
CREATE TABLE IF NOT EXISTS events (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    ingredient_id  INTEGER,                        -- malzeme silinse de olay kaydı kalır
    name           TEXT    NOT NULL,
    quantity       REAL    NOT NULL CHECK (quantity > 0),
    unit           TEXT    NOT NULL,
    event_type     TEXT    NOT NULL CHECK (event_type IN ('consumed', 'wasted')),
    created_at     TEXT    NOT NULL,
    FOREIGN KEY (ingredient_id) REFERENCES ingredients(id) ON DELETE SET NULL
);

CREATE INDEX IF NOT EXISTS ix_events_type_date ON events (event_type, created_at);
