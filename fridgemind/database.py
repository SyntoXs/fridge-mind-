"""
database.py — SQLite bağlantısı ve tablo oluşturma.
Kişi 2 sorumluluğu.
"""

import sqlite3
from pathlib import Path

# Veri tabanı dosyasının yolu: data/fridgemind.db
DB_PATH = Path(__file__).parent.parent / "data" / "fridgemind.db"


def get_db_connection() -> sqlite3.Connection:
    """SQLite bağlantısı döndürür. Veri tabanı dosyası yoksa oluşturur."""
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row  # Sütunlara isimle erişim
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    """Gerekli tabloları oluşturur (yoksa)."""
    conn = get_db_connection()
    cursor = conn.cursor()

    # Malzeme tablosu
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ingredients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity REAL NOT NULL CHECK(quantity >= 0),
            unit TEXT NOT NULL,
            expiry_date TEXT,
            source TEXT NOT NULL DEFAULT 'manual',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # Tüketim/israf olayları tablosu
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consumption_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ingredient_id INTEGER,
            ingredient_name TEXT NOT NULL,
            event_type TEXT NOT NULL CHECK(event_type IN ('used', 'wasted')),
            quantity REAL NOT NULL CHECK(quantity >= 0),
            unit TEXT NOT NULL,
            event_date TEXT NOT NULL,
            reason TEXT,
            FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
        );
    """)

    conn.commit()
    conn.close()