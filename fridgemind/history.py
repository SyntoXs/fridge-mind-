"""Pişirme geçmişi ve favoriler (4. kişi).

"Bunu pişirdim": tarifin malzemeleri envanterden düşülür, geçmiş kaydedilir ve
"Geri al" ile eski hâline getirilebilir. Tablolar database/schema.sql'de
(cooking_history, cooking_history_items, favorites); init_db() ile kurulur.

Kurallar (envanter modülüyle tutarlı):
- Miktarlar tarifin "quantities" alanından gelir ve Tercihler'deki
  scale_servings ile kişi sayısına göre ölçeklenir.
- Yalnız süresi geçmemiş ve miktarı > 0 olan stok satırları kullanılır (tarif
  motoru da tarihi geçmiş ürünü saymaz); önce son kullanma tarihi en yakın olan.
- Birimler yalnız aynı ailede çevrilir: g ↔ kg, ml ↔ l, piece yalnız piece.
  Uyuşmayan birimdeki stok "envanterde yok" sayılır.
- Miktarı sıfıra inen ürün silinmez, 0'da tutulur (envanterin consume kuralı);
  listede görünmez.
- Her düşüş, analizde görünsün diye consumption_events'e "used" olayı olarak da
  yazılır; geri almada bu olaylar silinir.
- Bütün yazma işlemleri tek transaction'da: ya hepsi ya hiçbiri.
"""
from __future__ import annotations

from contextlib import contextmanager
from datetime import date, datetime, timedelta

from . import database
from .models import InsufficientIngredientsError, ValidationError
from .preferences import MAX_SERVINGS, MIN_SERVINGS, scale_servings

# Testler bu yolu geçici bir dosyaya çevirebilir.
DB_PATH = database.DEFAULT_DB_PATH

_EPS = 1e-9
# Birim → (aile, temel birime çarpan)
_UNITS = {"piece": ("piece", 1.0), "g": ("mass", 1.0), "kg": ("mass", 1000.0),
          "ml": ("volume", 1.0), "l": ("volume", 1000.0)}


class HistoryError(ValidationError):
    """Geçersiz pişirme isteği (tarif, kişi sayısı, olmayan geçmiş kaydı)."""


# --------------------------------------------------------------- yardımcılar
def recipe_key(recipe: dict) -> str:
    """Tarif motorunda tarifi tekil tanımlayan alan: tamsayı "id"; metin olarak saklanır."""
    if not isinstance(recipe, dict) or recipe.get("id") is None or not recipe.get("name"):
        raise HistoryError("Tarifin id ve name alanları olmalı.")
    return str(recipe["id"])


def _convert(amount: float, from_unit: str, to_unit: str):
    """Aynı ailedeki birimler arasında çevirir; uyuşmazsa None."""
    fam_a, fac_a = _UNITS[from_unit]
    fam_b, fac_b = _UNITS[to_unit]
    if fam_a != fam_b:
        return None
    return amount * fac_a / fac_b


def _now() -> str:
    return datetime.now().replace(microsecond=0).isoformat()


@contextmanager
def _connection():
    conn = database.get_connection(DB_PATH)
    try:
        yield conn
    finally:
        conn.close()


def _requirements(recipe: dict, servings: int) -> list[tuple[str, float, str]]:
    """[(malzeme, miktar, birim)] — kişi sayısına göre ölçeklenmiş."""
    recipe_key(recipe)
    if type(servings) is not int or not MIN_SERVINGS <= servings <= MAX_SERVINGS:
        raise HistoryError(f"Kişi sayısı {MIN_SERVINGS} ile {MAX_SERVINGS} arasında bir tam sayı olmalı.")
    scaled = scale_servings(recipe, servings)
    quantities = scaled.get("quantities")
    if scaled is recipe and recipe.get("servings") != servings or not isinstance(quantities, dict):
        raise HistoryError(f"{recipe['name']}: tarifte kişi sayısı ve miktar bilgisi yok.")
    result = []
    for name in recipe.get("ingredients", []):
        q = quantities.get(name)
        if not isinstance(q, dict) or q.get("unit") not in _UNITS:
            raise HistoryError(f"{recipe['name']}: {name} için miktar bilgisi yok.")
        result.append((name, float(q["amount"]), q["unit"]))
    return result


def _stock_rows(conn, name: str, today: str):
    """Kullanılabilir stok: miktarı > 0, süresi geçmemiş; önce tarihi en yakın olan."""
    return conn.execute(
        "SELECT id, name, quantity, unit, expiry_date FROM ingredients "
        "WHERE name = ? AND quantity > 0 AND (expiry_date IS NULL OR expiry_date >= ?) "
        "ORDER BY expiry_date IS NULL, expiry_date, id",
        (name, today),
    ).fetchall()


def _usable(rows, name: str, today: str) -> list:
    """Bellekteki envanter satırlarından _stock_rows ile aynı süzme ve sıralama."""
    picked = [r for r in rows if r["name"] == name and float(r["quantity"]) > 0
              and (not r.get("expiry_date") or r["expiry_date"] >= today)]
    return sorted(picked, key=lambda r: (r.get("expiry_date") is None, r.get("expiry_date") or "", r.get("id") or 0))


def _plan(conn, recipe: dict, servings: int, stock=None):
    """
    Her malzeme için ne kadar gerektiği, ne kadar olduğu ve hangi satırdan ne düşüleceği.
    stock verilirse (get_ingredients biçiminde satırlar) veritabanı yerine o kullanılır.
    """
    today = date.today().isoformat()
    plan = []
    for name, required, unit in _requirements(recipe, servings):
        available, steps, remaining = 0.0, [], required
        rows = _usable(stock, name, today) if stock is not None else _stock_rows(conn, name, today)
        for row in rows:
            in_recipe_unit = _convert(row["quantity"], row["unit"], unit)
            if in_recipe_unit is None:
                continue                                  # birim uyuşmuyor (ör. kg domates, tarif adet)
            available += in_recipe_unit
            if remaining > _EPS:
                take = min(remaining, in_recipe_unit)
                remaining -= take
                steps.append((row, _convert(take, unit, row["unit"])))
        to_deduct = min(required, available)
        plan.append({
            "ad": name,
            "birim": unit,
            "gereken": round(required, 3),
            "envanterde_olan": round(available, 3),
            "düşülecek": round(to_deduct, 3),
            "yetersiz_mi": available + _EPS < required,
            "_steps": steps,
        })
    return plan


def _public(plan):
    return [{k: v for k, v in item.items() if not k.startswith("_")} for item in plan]


# --------------------------------------------------------------- pişirme
def preview_cooking(recipe: dict, servings: int) -> list[dict]:
    """
    Pişirmeden önce: her malzeme için {ad, birim, gereken, envanterde_olan,
    düşülecek, yetersiz_mi}. Veritabanını değiştirmez.
    """
    with _connection() as conn:
        return _public(_plan(conn, recipe, servings))


def preview_with_stock(recipe: dict, servings: int, stock: list) -> list[dict]:
    """
    preview_cooking ile aynı hesap, ama veritabanı yerine verilen envanter satırlarıyla
    (get_ingredients çıktısı). Tarif kartları ekranda zaten okunmuş envanteri kullanır;
    her kart için ayrıca veritabanına gidilmez.
    """
    return _public(_plan(None, recipe, servings, stock=list(stock)))


def cook_recipe(recipe: dict, servings: int, allow_partial: bool = False) -> int:
    """
    Tarifin malzemelerini envanterden düşer ve geçmişe yazar; history_id döndürür.
    Yetersiz malzeme varsa ve allow_partial=False ise InsufficientIngredientsError
    (eksikler .missing'de) ve envanter hiç değişmez. allow_partial=True ise eldeki kadarı düşülür.
    """
    key = recipe_key(recipe)
    with _connection() as conn:
        conn.execute("BEGIN IMMEDIATE")
        try:
            plan = _plan(conn, recipe, servings)
            missing = [{"name": p["ad"], "required": p["gereken"], "available": p["envanterde_olan"],
                        "unit": p["birim"]} for p in plan if p["yetersiz_mi"]]
            if missing and not allow_partial:
                raise InsufficientIngredientsError(missing)
            cur = conn.execute(
                "INSERT INTO cooking_history (recipe_id, recipe_name, servings, cooked_at) VALUES (?, ?, ?, ?)",
                (key, recipe["name"], servings, _now()),
            )
            history_id = cur.lastrowid
            today = date.today().isoformat()
            for item in plan:
                for row, amount in item["_steps"]:
                    if amount <= _EPS:
                        continue
                    left = row["quantity"] - amount
                    conn.execute("UPDATE ingredients SET quantity = ? WHERE id = ?",
                                 (0.0 if abs(left) < 1e-6 else left, row["id"]))
                    event = conn.execute(
                        "INSERT INTO consumption_events "
                        "(ingredient_id, ingredient_name, event_type, quantity, unit, event_date, reason) "
                        "VALUES (?, ?, 'used', ?, ?, ?, NULL)",
                        (row["id"], row["name"], amount, row["unit"], today),
                    )
                    conn.execute(
                        "INSERT INTO cooking_history_items "
                        "(history_id, ingredient_name, amount_used, unit, ingredient_id, expiry_date, event_id) "
                        "VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (history_id, row["name"], amount, row["unit"], row["id"], row["expiry_date"],
                         event.lastrowid),
                    )
            conn.execute("COMMIT")
            return history_id
        except BaseException:
            conn.execute("ROLLBACK")
            raise


def undo_cook(history_id: int) -> None:
    """Düşülen miktarları envantere geri ekler, tüketim olaylarını ve geçmiş kaydını siler."""
    with _connection() as conn:
        conn.execute("BEGIN IMMEDIATE")
        try:
            if conn.execute("SELECT 1 FROM cooking_history WHERE id = ?", (history_id,)).fetchone() is None:
                raise HistoryError(f"Pişirme kaydı bulunamadı: {history_id}")
            items = conn.execute("SELECT * FROM cooking_history_items WHERE history_id = ?",
                                 (history_id,)).fetchall()
            for item in items:
                restored = 0
                if item["ingredient_id"] is not None:
                    restored = conn.execute("UPDATE ingredients SET quantity = quantity + ? WHERE id = ?",
                                            (item["amount_used"], item["ingredient_id"])).rowcount
                if not restored:                           # stok satırı silinmiş: aynı kimlikle geri ekle
                    same = conn.execute(
                        "SELECT id FROM ingredients WHERE name = ? AND unit = ? "
                        "AND IFNULL(expiry_date, '') = IFNULL(?, '')",
                        (item["ingredient_name"], item["unit"], item["expiry_date"]),
                    ).fetchone()
                    if same:
                        conn.execute("UPDATE ingredients SET quantity = quantity + ? WHERE id = ?",
                                     (item["amount_used"], same["id"]))
                    else:
                        conn.execute(
                            "INSERT INTO ingredients (name, quantity, unit, expiry_date, source, created_at) "
                            "VALUES (?, ?, ?, ?, 'manual', ?)",
                            (item["ingredient_name"], item["amount_used"], item["unit"], item["expiry_date"],
                             _now()),
                        )
                if item["event_id"] is not None:
                    conn.execute("DELETE FROM consumption_events WHERE id = ?", (item["event_id"],))
            conn.execute("DELETE FROM cooking_history WHERE id = ?", (history_id,))
            conn.execute("COMMIT")
        except BaseException:
            conn.execute("ROLLBACK")
            raise


def get_history(days=None) -> list[dict]:
    """Pişirme geçmişi, en yeni önde. days verilirse yalnız son N gün."""
    if days is not None and (type(days) is not int or days <= 0):
        raise HistoryError("days pozitif bir tam sayı olmalı.")
    sql = "SELECT id, recipe_id, recipe_name, servings, cooked_at FROM cooking_history"
    params = ()
    if days is not None:
        sql += " WHERE cooked_at >= ?"
        params = ((datetime.now() - timedelta(days=days)).replace(microsecond=0).isoformat(),)
    sql += " ORDER BY cooked_at DESC, id DESC"
    with _connection() as conn:
        return [dict(r) for r in conn.execute(sql, params)]


def get_history_items(history_ids) -> dict:
    """
    Pişirmelerde envanterden düşülenler: {history_id: [{"name", "amount", "unit"}]}.
    Bir malzeme birden çok stok satırından düşülmüşse (aynı birimde) toplanır;
    hiçbir şey düşülmemiş pişirme (eksiklere rağmen, envanter boş) boş liste alır.
    """
    ids = [int(i) for i in history_ids]
    result = {i: [] for i in ids}
    if not ids:
        return result
    placeholders = ",".join("?" * len(ids))
    with _connection() as conn:
        rows = conn.execute(
            f"SELECT history_id, ingredient_name, unit, SUM(amount_used) AS amount, MIN(id) AS first "
            f"FROM cooking_history_items WHERE history_id IN ({placeholders}) "
            f"GROUP BY history_id, ingredient_name, unit ORDER BY history_id, first", ids).fetchall()
    for r in rows:
        result[r["history_id"]].append({"name": r["ingredient_name"], "amount": round(r["amount"], 3),
                                        "unit": r["unit"]})
    return result


def not_deducted(recipe: dict, servings: int, items: list) -> list[str]:
    """
    Bir pişirmede tam düşülemeyen malzemeler ("Eksiklere rağmen pişirdim"): tarifin o kişi
    sayısındaki ihtiyacı ile get_history_items'ın döndürdüğü düşülenler karşılaştırılır.
    Tarifte miktar bilgisi yoksa boş liste.
    """
    try:
        requirements = _requirements(recipe, servings)
    except HistoryError:
        return []
    short = []
    for name, required, unit in requirements:
        deducted = sum(_convert(i["amount"], i["unit"], unit) or 0.0 for i in items if i["name"] == name)
        if deducted + _EPS < required:
            short.append(name)
    return short


# --------------------------------------------------------------- favoriler
def is_favorite(recipe_id) -> bool:
    with _connection() as conn:
        return conn.execute("SELECT 1 FROM favorites WHERE recipe_id = ?", (str(recipe_id),)).fetchone() is not None


def toggle_favorite(recipe: dict) -> bool:
    """Favoriye ekler ya da çıkarır; yeni durumu döndürür (True = favori)."""
    key = recipe_key(recipe)
    with _connection() as conn:
        if conn.execute("DELETE FROM favorites WHERE recipe_id = ?", (key,)).rowcount:
            return False
        conn.execute("INSERT INTO favorites (recipe_id, recipe_name, added_at) VALUES (?, ?, ?)",
                     (key, recipe["name"], _now()))
        return True


def get_favorites() -> list[dict]:
    """Favoriler, en son eklenen önde."""
    with _connection() as conn:
        return [dict(r) for r in conn.execute(
            "SELECT recipe_id, recipe_name, added_at FROM favorites ORDER BY added_at DESC, recipe_id")]


# --------------------------------------------------------------- analiz
def most_cooked(limit: int = 5) -> list[tuple[str, int]]:
    """
    En çok pişirilen tarifler: [(recipe_name, adet)], çoktan aza. Eşitlikte en son
    pişirilen önde (ada göre sıralamak İngilizce ada bağlı kalırdı); sonra ada göre.
    """
    with _connection() as conn:
        rows = conn.execute(
            "SELECT recipe_name, COUNT(*) AS n, MAX(cooked_at) AS last FROM cooking_history "
            "GROUP BY recipe_id ORDER BY n DESC, last DESC, recipe_name LIMIT ?", (int(limit),)).fetchall()
    return [(r["recipe_name"], r["n"]) for r in rows]


def cooks_per_week(weeks: int = 8, today=None) -> list[tuple[str, int]]:
    """
    Son N haftanın (bu hafta dahil) pişirme sayısı: [(hafta başlangıcı "YYYY-MM-DD", adet)],
    eskiden yeniye. Hafta pazartesi başlar; kaydı olmayan hafta 0.
    """
    if type(weeks) is not int or weeks <= 0:
        raise HistoryError("weeks pozitif bir tam sayı olmalı.")
    today = today or date.today()
    this_monday = today - timedelta(days=today.weekday())
    mondays = [this_monday - timedelta(weeks=i) for i in range(weeks - 1, -1, -1)]
    counts = {m.isoformat(): 0 for m in mondays}
    with _connection() as conn:
        for (cooked_at,) in conn.execute("SELECT cooked_at FROM cooking_history WHERE cooked_at >= ?",
                                         (mondays[0].isoformat(),)):
            day = date.fromisoformat(cooked_at[:10])
            monday = (day - timedelta(days=day.weekday())).isoformat()
            if monday in counts:
                counts[monday] += 1
    return list(counts.items())
