"""Kullanıcı tercihleri ve profil: görünen ad, diyet, kişi sayısı, alerjiler ve sevilmeyen malzemeler (4. kişi).

Veri `user_preferences` (tek satır) ve `preference_ingredients` tablolarındadır
(database/schema.sql). Tablolar init_db() ile kurulur; bu modül yalnız bağlanır.

Tarif motorunun fonksiyonlarına dokunulmaz: öneriler arayüzde `filter_recipes`
ile süzülür. Malzeme adları tek bir yardımcıyla (`normalize_term`) Türkçe uyumlu
küçük harfe çevrilip kelime bazında karşılaştırılır; böylece "tavuk göğsü"
"tavuk" olarak yakalanır ama "domates" "et" sanılmaz.
"""
from __future__ import annotations

import math
import re
from dataclasses import dataclass, field

from . import database
from .models import ValidationError

# Testler bu yolu geçici bir dosyaya çevirebilir.
DB_PATH = database.DEFAULT_DB_PATH

DIETS = ("hepsi", "vejetaryen", "vegan", "pesketaryen")
KINDS = ("alerji", "sevilmeyen")
DEFAULT_DIET = "hepsi"
DEFAULT_SERVINGS = 2
MIN_SERVINGS, MAX_SERVINGS = 1, 12

# Kısıtlayıcıdan serbeste: bir tarif hangi en kısıtlı diyete uyuyorsa, ondan
# daha serbest bütün diyetlere de uyar (vegan ⊂ vejetaryen ⊂ pesketaryen ⊂ hepsi).
_DIET_LEVEL = {"vegan": 0, "vejetaryen": 1, "pesketaryen": 2, "hepsi": 3}

# Anahtar kelimeler (normalize_term ile küçük harf). Tariflerdeki adlar İngilizce
# anahtardır; kullanıcı Türkçe veya Almanca da yazabildiği için üç dil birden.
ET_URUNLERI = frozenset({
    "beef", "chicken", "sausage", "bacon", "ham", "pork", "lamb", "turkey", "meat", "mince", "salami",
    "et", "eti", "tavuk", "dana", "kuzu", "kıyma", "sucuk", "sosis", "pastırma", "salam", "hindi",
    "köfte", "jambon", "fleisch", "rind", "rindfleisch", "hähnchen", "huhn", "wurst", "speck",
    "schinken", "hackfleisch", "lamm", "pute", "schwein",
})
BALIK_URUNLERI = frozenset({
    "fish", "salmon", "tuna", "shrimp", "prawn", "anchovy", "sardine", "cod", "mussel",
    "balık", "somon", "karides", "hamsi", "sardalya", "levrek", "çipura", "midye",
    "fisch", "lachs", "thunfisch", "garnele", "kabeljau",
})
HAYVANSAL_URUNLER = frozenset({
    "milk", "egg", "cheese", "butter", "yogurt", "cream", "honey",
    "süt", "yumurta", "peynir", "tereyağı", "yoğurt", "krema", "bal", "kaymak", "lor",
    "milch", "ei", "eier", "käse", "joghurt", "sahne", "honig", "quark",
})


class PreferenceError(ValidationError):
    """Geçersiz tercih (diyet, kişi sayısı, malzeme adı veya türü)."""


@dataclass
class Preferences:
    diet: str = DEFAULT_DIET
    servings: int = DEFAULT_SERVINGS
    allergies: set = field(default_factory=set)
    dislikes: set = field(default_factory=set)


# --------------------------------------------------------------- yardımcılar
def normalize_term(text) -> str:
    """Türkçe uyumlu küçük harf (I→ı, İ→i), baştaki/sondaki ve tekrarlı boşluklar silinir."""
    if not isinstance(text, str):
        return ""
    collapsed = " ".join(text.split())
    return collapsed.replace("I", "ı").replace("İ", "i").lower()


def _words(text: str) -> list[str]:
    return [w for w in re.split(r"[^\w]+", normalize_term(text)) if w]


def _mentions(ingredient: str, term: str) -> bool:
    """term, ingredient içinde kelime olarak (çok kelimeliyse ardışık) geçiyor mu?"""
    hay, needle = _words(ingredient), _words(term)
    if not needle:
        return False
    n = len(needle)
    return any(hay[i:i + n] == needle for i in range(len(hay) - n + 1))


def _names_of(ingredient: str) -> list[str]:
    """
    Tarifteki malzemenin bütün adları: veri anahtarı ("egg") ve üç dildeki
    karşılıkları ("yumurta", "Ei") ile eş anlamlıları ("kıyma" → beef). Böylece
    kullanıcı alerjiyi hangi dilde yazarsa yazsın İngilizce anahtarlı tarifte yakalanır.
    """
    from .translations import INGREDIENT_DICTS, INGREDIENT_SYNONYMS
    key = normalize_term(ingredient)
    names = [ingredient]
    names += [labels[key] for labels in INGREDIENT_DICTS.values() if key in labels]
    names += [syn for syns in INGREDIENT_SYNONYMS.values() for syn, k in syns.items() if k == key]
    return names


# Çoğul ve çekim ekleri: "Eggs", "Eier", "Tomaten", "mantarlar" gibi yazımlar da
# malzemeye bağlansın. Ek yalnız kalan kök bilinen bir malzeme adıysa kabul edilir;
# böylece rastgele kelimeler kırpılmaz. Alerjide fazla gizlemek, eksik gizlemekten iyidir.
_SUFFIXES = ("lar", "ler", "es", "en", "er", "s", "n", "e")
EXTRA_SYNONYMS = {"champignon": "mushroom", "champignons": "mushroom", "möhre": "carrot", "möhren": "carrot",
                  "äpfel": "apple"}
# Sık görülen alerji grupları: "süt ürünleri" ya da "gluten" yazan kullanıcı tek bir malzemeyi değil,
# gruptaki hepsini kastediyor (veri anahtarları; tariflerde geçenler).
SUT_URUNLERI = frozenset({"milk", "cheese", "butter", "cream", "yogurt"})
GLUTENLI = frozenset({"flour", "bread", "pasta", "bulgur"})
# Genel adlar: "et" yazan kullanıcı bütün et ürünlerini kastediyor.
CATEGORY_TERMS = {"et": ET_URUNLERI, "meat": ET_URUNLERI, "fleisch": ET_URUNLERI,
                  "balık": BALIK_URUNLERI, "fish": BALIK_URUNLERI, "fisch": BALIK_URUNLERI,
                  "süt ürünleri": SUT_URUNLERI, "süt ürünü": SUT_URUNLERI, "dairy": SUT_URUNLERI,
                  "milchprodukte": SUT_URUNLERI, "laktoz": SUT_URUNLERI, "lactose": SUT_URUNLERI,
                  "laktose": SUT_URUNLERI,
                  "gluten": GLUTENLI}
# Aynı grubun farklı dillerdeki adları tek bir anahtarla saklanır ("süt ürünleri" ve "dairy" iki
# kez eklenmesin) ve ekranda seçili dilde gösterilir (translations.translate_preference).
GROUP_KEYS = {"et": "meat", "meat": "meat", "fleisch": "meat",
              "balık": "fish", "fish": "fish", "fisch": "fish",
              "süt ürünleri": "dairy", "süt ürünü": "dairy", "dairy": "dairy", "milchprodukte": "dairy",
              "laktoz": "dairy", "lactose": "dairy", "laktose": "dairy",
              "gluten": "gluten"}


def _known_names() -> dict:
    """Bilinen her malzeme adı (üç dil, eş anlamlılar, çoğul alias'ları) → veri anahtarı."""
    from . import models
    from .translations import INGREDIENT_DICTS, INGREDIENT_SYNONYMS
    names = {}
    for labels in INGREDIENT_DICTS.values():
        for key, label in labels.items():
            names[normalize_term(key)] = key
            names[normalize_term(label)] = key
    for syns in INGREDIENT_SYNONYMS.values():
        names.update({normalize_term(syn): key for syn, key in syns.items()})
    names.update(getattr(models, "ALIASES", {}))
    names.update(EXTRA_SYNONYMS)
    return names


def term_keys(term: str) -> set:
    """Kullanıcının yazdığı adın karşılık geldiği malzeme anahtarları ("Eier" → {"egg"})."""
    known = _known_names()
    text = normalize_term(term)
    keys = {known[text]} if text in known else set()
    if text in CATEGORY_TERMS:
        keys |= {known[w] for w in CATEGORY_TERMS[text] if w in known}
    for suffix in _SUFFIXES:
        stem = text[: -len(suffix)]
        if text.endswith(suffix) and len(stem) >= 2 and stem in known:
            keys.add(known[stem])
    return keys


def _ingredient_mentions(ingredient: str, term: str) -> bool:
    if normalize_term(ingredient) in term_keys(term):
        return True
    return any(_mentions(name, term) for name in _names_of(ingredient))


def _has_any_word(ingredient: str, keywords: frozenset) -> bool:
    return any(word in keywords for name in _names_of(ingredient) for word in _words(name))


def _validate_diet(diet) -> str:
    if diet not in DIETS:
        raise PreferenceError(f"Geçersiz diyet: {diet!r} (seçenekler: {', '.join(DIETS)})")
    return diet


def _validate_servings(servings) -> int:
    if type(servings) is not int or not MIN_SERVINGS <= servings <= MAX_SERVINGS:
        raise PreferenceError(f"Kişi sayısı {MIN_SERVINGS} ile {MAX_SERVINGS} arasında bir tam sayı olmalı.")
    return servings


def _validate_kind(kind) -> str:
    if kind not in KINDS:
        raise PreferenceError(f"Geçersiz tür: {kind!r} (seçenekler: {', '.join(KINDS)})")
    return kind


def _connect():
    return database.get_connection(DB_PATH)


# --------------------------------------------------------------- veritabanı
def get_preferences() -> Preferences:
    """Kayıtlı tercihler; kayıt yoksa varsayılanlar (hepsi, 2 kişi, boş listeler)."""
    conn = _connect()
    try:
        row = conn.execute("SELECT diet, servings FROM user_preferences WHERE id = 1").fetchone()
        prefs = Preferences(diet=row["diet"], servings=row["servings"]) if row else Preferences()
        for item in conn.execute("SELECT name, kind FROM preference_ingredients"):
            # Eski kayıtlar ("et", "süt ürünleri") de güncel anahtarla döner: listede tek satır.
            (prefs.allergies if item["kind"] == "alerji" else prefs.dislikes).add(_stored_key(item["name"]))
        return prefs
    finally:
        conn.close()


def save_preferences(diet, servings) -> None:
    """Diyet ve kişi sayısını kaydeder; geçersiz değerde PreferenceError."""
    diet, servings = _validate_diet(diet), _validate_servings(servings)
    conn = _connect()
    try:
        conn.execute(
            "INSERT INTO user_preferences (id, diet, servings) VALUES (1, ?, ?) "
            "ON CONFLICT(id) DO UPDATE SET diet = excluded.diet, servings = excluded.servings",
            (diet, servings),
        )
    finally:
        conn.close()


MAX_NAME_LENGTH = 30


def get_display_name() -> str:
    """Profildeki görünen ad; kayıt yoksa boş."""
    conn = _connect()
    try:
        row = conn.execute("SELECT display_name FROM user_profile WHERE id = 1").fetchone()
        return row["display_name"] if row else ""
    finally:
        conn.close()


def save_display_name(name) -> str:
    """
    Görünen adı kaydeder ve kaydedilen hâlini döndürür. Boşluklar toplanır; boş ad
    adı siler. 30 karakterden uzun ya da metin olmayan değerde PreferenceError.
    """
    if not isinstance(name, str):
        raise PreferenceError("Ad metin olmalı.")
    clean = " ".join(name.split())
    if len(clean) > MAX_NAME_LENGTH:
        raise PreferenceError(f"Ad en fazla {MAX_NAME_LENGTH} karakter olabilir.")
    conn = _connect()
    try:
        conn.execute(
            "INSERT INTO user_profile (id, display_name) VALUES (1, ?) "
            "ON CONFLICT(id) DO UPDATE SET display_name = excluded.display_name",
            (clean,),
        )
    finally:
        conn.close()
    return clean


def canonical_term(name) -> str:
    """
    Kaydedilecek ad: tanınan malzeme veri anahtarına çevrilir ("Eier", "yumurta" → "egg");
    böylece ekranda her dilde doğru gösterilir ve farklı dillerde iki kez eklenmez.
    Tanınmayan ad ("fıstık") ve genel adlar ("et") normalize edilmiş hâliyle kalır.
    """
    term = normalize_term(name)
    if not term:
        raise PreferenceError("Malzeme adı boş olamaz.")
    if term in GROUP_KEYS:
        return GROUP_KEYS[term]
    keys = term_keys(term)
    if len(keys) == 1 and term not in CATEGORY_TERMS:
        return next(iter(keys))
    return term


def matches_any_recipe(term, recipes) -> bool:
    """
    Kayıtlı ad en az bir tarifin bir malzemesiyle eşleşiyor mu? Eşleşmiyorsa ya yazım hatası
    ("yumurtta") ya da tariflerde hiç geçmeyen bir malzeme ("fıstık"): süzme bu adla hiçbir
    tarifi gizlemez; arayüz kullanıcıyı uyarır.
    """
    ingredients = {i for r in recipes for i in (r.get("ingredients") or [])}
    return any(_ingredient_mentions(i, term) for i in ingredients)


def add_ingredient(name, kind) -> None:
    """Alerji ya da sevilmeyen malzeme ekler; aynısı varsa sessizce yoksayar."""
    kind = _validate_kind(kind)
    term = canonical_term(name)
    conn = _connect()
    try:
        conn.execute("INSERT OR IGNORE INTO preference_ingredients (name, kind) VALUES (?, ?)", (term, kind))
    finally:
        conn.close()


def _stored_key(name: str) -> str:
    try:
        return canonical_term(name)
    except PreferenceError:
        return name


def remove_ingredient(name, kind) -> bool:
    """
    Malzemeyi listeden çıkarır; silinecek kayıt yoksa False. Aynı anahtara çıkan eski
    kayıtlar da silinir ("meat" silinince eskiden kaydedilmiş "et" de gider).
    """
    kind = _validate_kind(kind)
    term = canonical_term(name)
    conn = _connect()
    try:
        names = [r["name"] for r in conn.execute("SELECT name FROM preference_ingredients WHERE kind = ?", (kind,))
                 if _stored_key(r["name"]) == term]
        conn.executemany("DELETE FROM preference_ingredients WHERE name = ? AND kind = ?",
                         [(n, kind) for n in names])
        return bool(names)
    finally:
        conn.close()


# --------------------------------------------------------------- süzme ve ölçekleme
def recipe_diet(recipe: dict) -> str:
    """
    Tarifin uyduğu en kısıtlı diyet. Tarifte geçerli bir "diet" etiketi varsa o
    kullanılır; yoksa malzeme adlarına bakılır: et → hepsi, balık → pesketaryen,
    diğer hayvansal ürün → vejetaryen, hiçbiri → vegan.
    """
    tag = recipe.get("diet")
    if tag in _DIET_LEVEL:
        return tag
    ingredients = recipe.get("ingredients") or []
    if any(_has_any_word(i, ET_URUNLERI) for i in ingredients):
        return "hepsi"
    if any(_has_any_word(i, BALIK_URUNLERI) for i in ingredients):
        return "pesketaryen"
    if any(_has_any_word(i, HAYVANSAL_URUNLER) for i in ingredients):
        return "vejetaryen"
    return "vegan"


def fits_diet(recipe: dict, diet: str) -> bool:
    """Tarif kullanıcının diyetine uyuyor mu?"""
    return _DIET_LEVEL[recipe_diet(recipe)] <= _DIET_LEVEL[_validate_diet(diet)]


def allergens_in(recipe: dict, prefs: Preferences) -> list[str]:
    """
    Tarifin alerjen içeren malzemeleri (tarifteki anahtarlar, sırasıyla). filter_recipes ile
    aynı eşleşme. Tarif sayfası bu tarifleri gizler; favoriler ve geçmiş gibi tarifi
    önceden kaydedilmiş yerler bununla uyarı gösterir.
    """
    allergies = [a for a in prefs.allergies if normalize_term(a)]
    return [i for i in (recipe.get("ingredients") or [])
            if any(_ingredient_mentions(i, term) for term in allergies)]


def filter_recipes(recipes, prefs: Preferences, include_disliked: bool = False):
    """
    (gösterilecek tarifler, gizlenen tarif sayısı) döndürür.
    Alerjen içeren tarif her zaman çıkarılır; sevilmeyen malzeme içeren tarif
    include_disliked=False ise çıkarılır; diyete uymayan tarif çıkarılır.
    """
    allergies = [a for a in prefs.allergies if normalize_term(a)]
    dislikes = [d for d in prefs.dislikes if normalize_term(d)]
    visible, hidden = [], 0
    for recipe in recipes:
        ingredients = recipe.get("ingredients") or []
        has = lambda terms: any(_ingredient_mentions(i, term) for i in ingredients for term in terms)  # noqa: E731
        if has(allergies) or (not include_disliked and has(dislikes)) or not fits_diet(recipe, prefs.diet):
            hidden += 1
        else:
            visible.append(recipe)
    return visible, hidden


def scale_servings(recipe: dict, servings: int) -> dict:
    """
    Tarifte porsiyon ("servings") ve miktar ("quantities") bilgisi varsa miktarları
    kişi sayısına göre orantılı ölçekleyen yeni bir tarif döndürür; yoksa tarifi
    değiştirmeden döndürür. Miktar ya sayı ({malzeme: 200}) ya da birimli
    ({malzeme: {"amount": 200, "unit": "g"}}) olabilir; birim korunur.
    """
    servings = _validate_servings(servings)
    base = recipe.get("servings")
    quantities = recipe.get("quantities")

    def amount_of(q):
        value = q.get("amount") if isinstance(q, dict) else q
        return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None

    if (type(base) is not int or base <= 0 or not isinstance(quantities, dict) or not quantities
            or any(amount_of(q) is None for q in quantities.values())):
        return recipe
    factor = servings / base

    def scaled(q):
        value = round(amount_of(q) * factor, 2)
        if isinstance(q, dict) and q.get("unit") == "piece":
            # Adetle sayılan malzeme yarım olamaz: 2 kişilik 3 yumurta 3 kişide 4,5 değil 5 olur
            # (yarım yukarı yuvarlanır, en az 1); envanterde "1,5 adet yumurta" kalmasın.
            value = max(1, math.floor(value + 0.5))
        return {**q, "amount": value} if isinstance(q, dict) else value

    return {**recipe, "servings": servings, "quantities": {n: scaled(q) for n, q in quantities.items()}}
