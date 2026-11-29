"""SQLite bağlantısı, şema kurulumu ve eski 'events' tablosunun taşınması (Kişi 2).

- get_connection(): YALNIZCA bağlanır (row_factory, foreign_keys). Şema çalıştırmaz.
- init_db(): şemayı kurar ve gerekirse migration yapar. Tekrar çağrılması veri silmez.
"""
from __future__ import annotations

import shutil
import sqlite3
from datetime import datetime
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parent.parent / "database" / "schema.sql"
DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "fridgemind.db"

LEGACY_TABLE = "events"
LEGACY_BACKUP_TABLE = "events_legacy_backup"


def get_connection(db_path=DEFAULT_DB_PATH) -> sqlite3.Connection:
    """db_path=':memory:' testler için geçici veritabanı açar (init_db(conn=...) ile kurun)."""
    if str(db_path) != ":memory:":
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    # isolation_level=None: işlemleri (BEGIN IMMEDIATE / COMMIT) kod açıkça yönetir.
    conn = sqlite3.connect(str(db_path), isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path=DEFAULT_DB_PATH, conn: sqlite3.Connection | None = None) -> None:
    """Şemayı kurar; eski events tablosu varsa yedekleyip consumption_events'e taşır."""
    own = conn is None
    if own:
        conn = get_connection(db_path)
    try:
        if own and _table_exists(conn, LEGACY_TABLE) and str(db_path) != ":memory:":
            _backup_file(conn, Path(db_path))
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        migrate_legacy_events(conn)
    finally:
        if own:
            conn.close()


def migrate_legacy_events(conn: sqlite3.Connection) -> int:
    """Eski events -> consumption_events. Tek transaction; tekrar çalıştırmak çift kayıt üretmez.
    Taşınan satır sayısını döndürür. Bitince eski tablo events_legacy_backup adıyla saklanır."""
    if not _table_exists(conn, LEGACY_TABLE):
        return 0
    conn.execute("BEGIN IMMEDIATE")
    try:
        old_count, old_sum = conn.execute(
            f"SELECT COUNT(*), IFNULL(SUM(quantity), 0) FROM {LEGACY_TABLE}").fetchone()
        before_count, before_sum = conn.execute(
            "SELECT COUNT(*), IFNULL(SUM(quantity), 0) FROM consumption_events").fetchone()
        # Aynı id varsa atlanır (INSERT OR IGNORE) -> çift kayıt yok.
        cur = conn.execute(f"""
            INSERT OR IGNORE INTO consumption_events
                (id, ingredient_id, ingredient_name, event_type, quantity, unit, event_date, reason)
            SELECT id, ingredient_id, name,
                   CASE event_type WHEN 'consumed' THEN 'used' ELSE event_type END,
                   quantity, unit, substr(created_at, 1, 10), NULL
            FROM {LEGACY_TABLE}
        """)
        inserted = cur.rowcount
        after_count, after_sum = conn.execute(
            "SELECT COUNT(*), IFNULL(SUM(quantity), 0) FROM consumption_events").fetchone()
        if inserted != old_count or after_count != before_count + old_count \
                or abs((after_sum - before_sum) - old_sum) > 1e-9:
            raise RuntimeError(
                f"Migration doğrulaması başarısız: eski {old_count} satır, taşınan {inserted}.")
        conn.execute(f"ALTER TABLE {LEGACY_TABLE} RENAME TO {LEGACY_BACKUP_TABLE}")
        conn.execute("COMMIT")
        return inserted
    except Exception:
        conn.execute("ROLLBACK")
        raise


def _table_exists(conn: sqlite3.Connection, name: str) -> bool:
    return conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (name,)).fetchone() is not None


def _backup_file(conn: sqlite3.Connection, db_path: Path) -> Path:
    """Migration öncesi DB dosyasının yanına zaman damgalı yedek alır."""
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_path = db_path.with_name(f"{db_path.name}.bak-{stamp}")
    dest = sqlite3.connect(str(backup_path))
    try:
        conn.backup(dest)
    finally:
        dest.close()
    return backup_path
