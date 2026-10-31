"""
translations.py — FridgeMind 2.0 çok dilli destek modülü.

Desteklenen diller: tr (Türkçe), en (English), de (Deutsch)
Kullanım:
    from fridgemind.translations import t, set_language, get_language
    set_language("tr")
    st.title(t("app_title"))
"""
import streamlit as st
# ---------------------------------------------------------------------------
# 1) Arayüz metinleri (UI strings)
# ---------------------------------------------------------------------------
UI_STRINGS = {
    # --- Genel ---
    "app_title": {
        "tr": "🧊 FridgeMind 2.0",
        "en": "🧊 FridgeMind 2.0",
        "de": "🧊 FridgeMind 2.0",
    },
    "app_subtitle": {
        "tr": "Akıllı Mutfak Asistanı",
        "en": "Smart Kitchen Assistant",
        "de": "Intelligenter Küchenassistent",
    },

    # --- Sekmeler ---
    "tab_photo": {
        "tr": "📷 Fotoğraf",
        "en": "📷 Photo",
        "de": "📷 Foto",
    },
    "tab_inventory": {
        "tr": "🗂️ Envanter",
        "en": "🗂️ Inventory",
        "de": "🗂️ Inventar",
    },
    "tab_recipes": {
        "tr": "🍳 Tarif Önerileri",
        "en": "🍳 Recipe Suggestions",
        "de": "🍳 Rezeptvorschläge",
    },
    "tab_analytics": {
        "tr": "📊 Analiz",
        "en": "📊 Analytics",
        "de": "📊 Analyse",
    },

    # --- Dil seçici ---
    "language_label": {
        "tr": "🌍 Dil / Language / Sprache",
        "en": "🌍 Dil / Language / Sprache",
        "de": "🌍 Dil / Language / Sprache",
    },

    # --- Fotoğraf sekmesi ---
    "photo_header": {
        "tr": "Buzdolabı Fotoğrafı Yükle",
        "en": "Upload Fridge Photo",
        "de": "Kühlschrankfoto hochladen",
    },
    "photo_uploader_label": {
        "tr": "Bir fotoğraf seçin (jpg, png)",
        "en": "Select a photo (jpg, png)",
        "de": "Ein Foto auswählen (jpg, png)",
    },
    "detected_header": {
        "tr": "Tespit Edilen Malzemeler",
        "en": "Detected Ingredients",
        "de": "Erkannte Zutaten",
    },
    "btn_add_confirmed": {
        "tr": "Onaylananları Envantere Ekle",
        "en": "Add Confirmed to Inventory",
        "de": "Bestätigte zum Inventar hinzufügen",
    },
    "success_added": {
        "tr": "malzeme envantere eklendi. Miktar ve tarih için Envanter sekmesinden düzenleyin.",
        "en": "ingredients added to inventory. Edit quantity and date in the Inventory tab.",
        "de": "Zutaten zum Inventar hinzugefügt. Menge und Datum im Inventar-Tab bearbeiten.",
    },
    "no_detection": {
        "tr": "Fotoğrafta malzeme tespit edilemedi. Manuel olarak ekleyebilirsiniz.",
        "en": "No ingredients detected in the photo. You can add them manually.",
        "de": "Keine Zutaten im Foto erkannt. Sie können sie manuell hinzufügen.",
    },
    "image_module_not_ready": {
        "tr": "Görüntü tanıma modülü henüz hazır değil (Kişi 1). Manuel ekleme yapabilirsiniz.",
        "en": "Image recognition module is not ready yet (Person 1). You can add manually.",
        "de": "Bilderkennungsmodul noch nicht fertig (Person 1). Manuelle Eingabe möglich.",
    },
    "manual_add_header": {
        "tr": "Manuel Malzeme Ekle",
        "en": "Add Ingredient Manually",
        "de": "Zutat manuell hinzufügen",
    },
    "field_name": {
    "tr": "Malzeme adı",
    "en": "Ingredient name",
    "de": "Zutatname",
},
"field_name_hint": {
    "tr": "(İngilizce, küçük harf — örn. tomato, egg, milk)",
    "en": "(English, lowercase — e.g. tomato, egg, milk)",
    "de": "(Englisch, Kleinbuchstaben — z.B. tomato, egg, milk)",
},
"field_name_placeholder": {
    "tr": "domates",
    "en": "tomato",
    "de": "Tomate",
},
    "field_quantity": {
        "tr": "Miktar",
        "en": "Quantity",
        "de": "Menge",
    },
    "field_unit": {
        "tr": "Birim",
        "en": "Unit",
        "de": "Einheit",
    },
    "field_date": {
        "tr": "Son kullanma tarihi (opsiyonel)",
        "en": "Expiry date (optional)",
        "de": "Ablaufdatum (optional)",
    },
    "btn_add": {
        "tr": "Ekle",
        "en": "Add",
        "de": "Hinzufügen",
    },
    "success_added_manual": {
        "tr": "eklendi.",
        "en": "added.",
        "de": "hinzugefügt.",
    },

    # --- Envanter sekmesi ---
    "inventory_header": {
        "tr": "Envanter",
        "en": "Inventory",
        "de": "Inventar",
    },
    "inventory_empty": {
        "tr": "Envanter boş. Fotoğraf yükleyin veya manuel ekleyin.",
        "en": "Inventory is empty. Upload a photo or add manually.",
        "de": "Inventar ist leer. Foto hochladen oder manuell hinzufügen.",
    },
    "edit_header": {
        "tr": "Malzeme Düzenle / Sil",
        "en": "Edit / Delete Ingredient",
        "de": "Zutat bearbeiten / löschen",
    },
    "select_ingredient": {
        "tr": "Düzenlenecek malzeme",
        "en": "Ingredient to edit",
        "de": "Zutat bearbeiten",
    },
    "field_new_qty": {
        "tr": "Yeni miktar",
        "en": "New quantity",
        "de": "Neue Menge",
    },
    "field_new_unit": {
        "tr": "Yeni birim",
        "en": "New unit",
        "de": "Neue Einheit",
    },
    "field_new_date": {
        "tr": "Yeni tarih",
        "en": "New date",
        "de": "Neues Datum",
    },
    "btn_update": {
        "tr": "Güncelle",
        "en": "Update",
        "de": "Aktualisieren",
    },
    "btn_delete": {
        "tr": "Sil",
        "en": "Delete",
        "de": "Löschen",
    },
    "success_updated": {
        "tr": "Güncellendi.",
        "en": "Updated.",
        "de": "Aktualisiert.",
    },
    "success_deleted": {
        "tr": "Silindi.",
        "en": "Deleted.",
        "de": "Gelöscht.",
    },
    "col_id": {"tr": "ID", "en": "ID", "de": "ID"},
    "col_name": {"tr": "Malzeme", "en": "Ingredient", "de": "Zutat"},
    "col_qty": {"tr": "Miktar", "en": "Quantity", "de": "Menge"},
    "col_unit": {"tr": "Birim", "en": "Unit", "de": "Einheit"},
    "col_expiry": {"tr": "Son Kullanma Tarihi", "en": "Expiry Date", "de": "Ablaufdatum"},
    "col_source": {"tr": "Kaynak", "en": "Source", "de": "Quelle"},
    "not_specified": {"tr": "Belirtilmedi", "en": "Not specified", "de": "Nicht angegeben"},

    # --- Tarif sekmesi ---
    "recipes_header": {
        "tr": "Tarif Önerileri",
        "en": "Recipe Suggestions",
        "de": "Rezeptvorschläge",
    },
    "recipe_module_not_ready": {
        "tr": "Tarif motoru henüz hazır değil (Kişi 3).",
        "en": "Recipe engine is not ready yet (Person 3).",
        "de": "Rezeptmotor noch nicht fertig (Person 3).",
    },
    "add_ingredients_first": {
        "tr": "Öneri için önce envantere malzeme ekleyin.",
        "en": "Add ingredients to inventory first for suggestions.",
        "de": "Fügen Sie zuerst Zutaten zum Inventar hinzu.",
    },
    "recipes_file_missing": {
        "tr": "data/recipes.json bulunamadı. Kişi 3'ün tarif dosyasını eklemesi gerekiyor.",
        "en": "data/recipes.json not found. Person 3 needs to add the recipe file.",
        "de": "data/recipes.json nicht gefunden. Person 3 muss die Rezeptdatei hinzufügen.",
    },
    "no_matches": {
        "tr": "Eşleşen tarif bulunamadı.",
        "en": "No matching recipes found.",
        "de": "Keine passenden Rezepte gefunden.",
    },
    "priority_score": {
        "tr": "Öncelik puanı",
        "en": "Priority score",
        "de": "Prioritätspunktzahl",
    },
    "matched_ingredients": {
        "tr": "Eşleşen malzemeler",
        "en": "Matched ingredients",
        "de": "Übereinstimmende Zutaten",
    },
    "missing_ingredients": {
        "tr": "Eksik malzemeler",
        "en": "Missing ingredients",
        "de": "Fehlende Zutaten",
    },
    "all_available": {
        "tr": "Tüm malzemeler mevcut!",
        "en": "All ingredients available!",
        "de": "Alle Zutaten vorhanden!",
    },
    "none": {"tr": "Yok", "en": "None", "de": "Keine"},

    # --- Analiz sekmesi ---
    "analytics_header": {
        "tr": "Tüketim ve İsraf Analizi",
        "en": "Consumption and Waste Analytics",
        "de": "Verbrauchs- und Abfallanalyse",
    },
    "no_events": {
        "tr": "Henüz tüketim/israf kaydı yok. Envanter sekmesinden malzeme tüketin veya israf kaydedin.",
        "en": "No consumption/waste records yet. Use or waste ingredients from the Inventory tab.",
        "de": "Noch keine Verbrauchs-/Abfalldatensätze. Zutaten im Inventar-Tab verbrauchen oder verschwenden.",
    },
    "consumption_summary": {
        "tr": "Tüketim Özeti",
        "en": "Consumption Summary",
        "de": "Verbrauchsübersicht",
    },
    "waste_summary": {
        "tr": "İsraf Özeti",
        "en": "Waste Summary",
        "de": "Abfallübersicht",
    },
    "total_consumption_events": {
        "tr": "Toplam tüketim olayı",
        "en": "Total consumption events",
        "de": "Gesamte Verbrauchsereignisse",
    },
    "total_waste_events": {
        "tr": "Toplam israf olayı",
        "en": "Total waste events",
        "de": "Gesamte Abfallereignisse",
    },
    "by_ingredient": {
        "tr": "Malzemeye göre",
        "en": "By ingredient",
        "de": "Nach Zutat",
    },
    "top_wasted_header": {
        "tr": "En Çok İsraf Edilen Malzemeler",
        "en": "Top Wasted Ingredients",
        "de": "Meist verschwendete Zutaten",
    },
    "no_waste_record": {
        "tr": "İsraf kaydı yok.",
        "en": "No waste records.",
        "de": "Keine Abfalldatensätze.",
    },
    "expiring_soon_header": {
        "tr": "Yakında Sona Erecek Malzemeler",
        "en": "Expiring Soon Ingredients",
        "de": "Bald ablaufende Zutaten",
    },
    "no_expiring": {
        "tr": "Önümüzdeki 3 gün içinde son kullanma tarihi dolacak malzeme yok.",
        "en": "No ingredients expiring in the next 3 days.",
        "de": "Keine Zutaten laufen in den nächsten 3 Tagen ab.",
    },
    "charts_header": {
        "tr": "Grafikler",
        "en": "Charts",
        "de": "Diagramme",
    },
    "consumption_chart_caption": {
        "tr": "Tüketim Grafiği",
        "en": "Consumption Chart",
        "de": "Verbrauchsdiagramm",
    },
    "waste_chart_caption": {
        "tr": "İsraf Nedenleri",
        "en": "Waste Reasons",
        "de": "Abfallgründe",
    },
    "col_days_left": {"tr": "Kalan Gün", "en": "Days Left", "de": "Tage übrig"},
    "col_total_wasted": {"tr": "Toplam İsraf", "en": "Total Wasted", "de": "Gesamt verschwendet"},

    # --- Hatalar ---
    "inventory_module_missing": {
        "tr": "inventory modülü bulunamadı. Kişi 2'nin database.py ve inventory.py dosyalarını kontrol edin.",
        "en": "inventory module not found. Check Person 2's database.py and inventory.py files.",
        "de": "inventory-Modul nicht gefunden. database.py und inventory.py von Person 2 prüfen.",
    },
    "image_error": {
        "tr": "Görüntü tanıma hatası",
        "en": "Image recognition error",
        "de": "Bilderkennungsfehler",
    },
}


# ---------------------------------------------------------------------------
# 2) Malzeme isimleri (Ingredient names)
# ---------------------------------------------------------------------------
INGREDIENT_TR = {
    "egg": "yumurta", "tomato": "domates", "pepper": "biber",
    "onion": "soğan", "milk": "süt", "cheese": "peynir",
    "flour": "un", "pasta": "makarna", "rice": "pirinç",
    "butter": "tereyağı", "oil": "yağ", "salt": "tuz",
    "sugar": "şeker", "garlic": "sarımsak", "potato": "patates",
    "carrot": "havuç", "chicken": "tavuk", "beef": "sığır eti",
    "fish": "balık", "bread": "ekmek", "yogurt": "yoğurt",
    "cucumber": "salatalık", "lettuce": "marul", "apple": "elma",
    "banana": "muz", "orange": "portakal", "lemon": "limon",
    "strawberry": "çilek", "watermelon": "karpuz", "grape": "üzüm",
    "zucchini": "kabak", "eggplant": "patlıcan", "spinach": "ıspanak",
}

INGREDIENT_EN = {  # İngilizce zaten ana dil, ama tutarlılık için
    "egg": "egg", "tomato": "tomato", "pepper": "pepper",
    "onion": "onion", "milk": "milk", "cheese": "cheese",
    "flour": "flour", "pasta": "pasta", "rice": "rice",
    "butter": "butter", "oil": "oil", "salt": "salt",
    "sugar": "sugar", "garlic": "garlic", "potato": "potato",
    "carrot": "carrot", "chicken": "chicken", "beef": "beef",
    "fish": "fish", "bread": "bread", "yogurt": "yogurt",
    "cucumber": "cucumber", "lettuce": "lettuce", "apple": "apple",
    "banana": "banana", "orange": "orange", "lemon": "lemon",
    "strawberry": "strawberry", "watermelon": "watermelon", "grape": "grape",
    "zucchini": "zucchini", "eggplant": "eggplant", "spinach": "spinach",
}

INGREDIENT_DE = {
    "egg": "Ei", "tomato": "Tomate", "pepper": "Paprika",
    "onion": "Zwiebel", "milk": "Milch", "cheese": "Käse",
    "flour": "Mehl", "pasta": "Nudeln", "rice": "Reis",
    "butter": "Butter", "oil": "Öl", "salt": "Salz",
    "sugar": "Zucker", "garlic": "Knoblauch", "potato": "Kartoffel",
    "carrot": "Karotte", "chicken": "Hähnchen", "beef": "Rindfleisch",
    "fish": "Fisch", "bread": "Brot", "yogurt": "Joghurt",
    "cucumber": "Gurke", "lettuce": "Salat", "apple": "Apfel",
    "banana": "Banane", "orange": "Orange", "lemon": "Zitrone",
    "strawberry": "Erdbeere", "watermelon": "Wassermelone", "grape": "Traube",
    "zucchini": "Zucchini", "eggplant": "Aubergine", "spinach": "Spinat",
}

INGREDIENT_DICTS = {
    "tr": INGREDIENT_TR,
    "en": INGREDIENT_EN,
    "de": INGREDIENT_DE,
}


# ---------------------------------------------------------------------------
# 3) Fonksiyonlar
# ---------------------------------------------------------------------------
import streamlit as st


def set_language(lang: str) -> None:
    """Seçilen dili session_state'e kaydeder."""
    if lang in ("tr", "en", "de"):
        st.session_state["language"] = lang


def get_language() -> str:
    """Mevcut dili döndürür. Varsayılan: tr."""
    return st.session_state.get("language", "tr")


def t(key: str) -> str:
    """
    UI metnini mevcut dile göre döndürür.
    Çeviri bulunamazsa İngilizce, o da yoksa anahtarın kendisi döner.
    """
    lang = get_language()
    entry = UI_STRINGS.get(key)
    if not entry:
        return key
    return entry.get(lang) or entry.get("en") or key


def translate_ingredient(name: str) -> str:
    """Malzeme adını mevcut dile çevirir."""
    if not name:
        return name
    lang = get_language()
    dictionary = INGREDIENT_DICTS.get(lang, INGREDIENT_EN)
    return dictionary.get(name.lower().strip(), name)


def translate_ingredients(names: list[str]) -> list[str]:
    """Malzeme listesini toplu çevirir."""
    return [translate_ingredient(n) for n in names]
# ---------------------------------------------------------------------------
# 4) Birim çevirileri (Unit labels)
# Veri tabanına İngilizce kaydedilir, ekranda çevrilir.
# ---------------------------------------------------------------------------
UNIT_LABELS = {
    "piece": {"tr": "adet", "en": "piece", "de": "Stück"},
    "g":     {"tr": "gram", "en": "gram", "de": "Gramm"},
    "kg":    {"tr": "kilogram", "en": "kilogram", "de": "Kilogramm"},
    "ml":    {"tr": "mililitre", "en": "milliliter", "de": "Milliliter"},
    "l":     {"tr": "litre", "en": "liter", "de": "Liter"},
}

# Birim değerleri listesi (İngilizce, sabit)
UNIT_VALUES = ["piece", "g", "kg", "ml", "l"]


def translate_unit(unit: str) -> str:
    """Birim değerini mevcut dile göre çevirir."""
    if not unit:
        return unit
    lang = get_language()
    entry = UNIT_LABELS.get(unit.lower().strip())
    if not entry:
        return unit
    return entry.get(lang) or entry.get("en") or unit


def translate_units(units: list[str]) -> list[str]:
    """Birim listesini toplu çevirir."""
    return [translate_unit(u) for u in units]

__all__ = [
    "t", "set_language", "get_language",
    "translate_ingredient", "translate_ingredients",
    "translate_unit", "translate_units", "UNIT_VALUES",
]