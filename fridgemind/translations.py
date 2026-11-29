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
        "tr": "FridgeMind 2.0",
        "en": "FridgeMind 2.0",
        "de": "FridgeMind 2.0",
    },
    "app_subtitle": {
        "tr": "Akıllı mutfak asistanı",
        "en": "Smart kitchen assistant",
        "de": "Intelligenter Küchenassistent",
    },

    # --- Sekmeler ---
    "menu_label": {
        "tr": "Menü",
        "en": "Menu",
        "de": "Menü",
    },
    "tab_photo": {
        "tr": "Fotoğraf",
        "en": "Photo",
        "de": "Foto",
    },
    "tab_inventory": {
        "tr": "Envanter",
        "en": "Inventory",
        "de": "Inventar",
    },
    "tab_recipes": {
        "tr": "Tarif önerileri",
        "en": "Recipe suggestions",
        "de": "Rezeptvorschläge",
    },
    "tab_analytics": {
        "tr": "Analiz",
        "en": "Analytics",
        "de": "Analyse",
    },

    # --- Dil seçici ---
    "language_label": {
        "tr": "Dil / Language / Sprache",
        "en": "Dil / Language / Sprache",
        "de": "Dil / Language / Sprache",
    },

    # --- Fotoğraf sekmesi ---
    "photo_header": {
        "tr": "Buzdolabı fotoğrafı yükle",
        "en": "Upload fridge photo",
        "de": "Kühlschrankfoto hochladen",
    },
    "photo_uploader_label": {
        "tr": "Bir fotoğraf seçin (jpg, png, webp)",
        "en": "Select a photo (jpg, png, webp)",
        "de": "Ein Foto auswählen (jpg, png, webp)",
    },
    "detected_header": {
        "tr": "Tespit edilen malzemeler",
        "en": "Detected ingredients",
        "de": "Erkannte Zutaten",
    },
    "btn_add_confirmed": {
        "tr": "Onaylananları envantere ekle",
        "en": "Add confirmed to inventory",
        "de": "Bestätigte zum Inventar hinzufügen",
    },
    "success_added": {
        "tr": "malzeme envantere eklendi.",
        "en": "ingredients added to inventory.",
        "de": "Zutaten zum Inventar hinzugefügt.",
    },
    "no_detection": {
        "tr": "Fotoğrafta malzeme tespit edilemedi. Manuel olarak ekleyebilirsiniz.",
        "en": "No ingredients detected in the photo. You can add them manually.",
        "de": "Keine Zutaten im Foto erkannt. Sie können sie manuell hinzufügen.",
    },
    "manual_add_header": {
        "tr": "Manuel malzeme ekle",
        "en": "Add ingredient manually",
        "de": "Zutat manuell hinzufügen",
    },
    "field_name": {
        "tr": "Malzeme adı",
        "en": "Ingredient name",
        "de": "Zutatname",
    },
    "field_name_hint": {
        "tr": "(Türkçe, küçük harf — örn. domates, yumurta, süt)",
        "en": "(English, lowercase — e.g. tomato, egg, milk)",
        "de": "(Deutsch, Kleinbuchstaben — z. B. tomate, ei, milch)",
    },
    "field_name_placeholder": {
        "tr": "domates",
        "en": "tomato",
        "de": "tomate",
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
        "tr": "Malzeme düzenle / sil",
        "en": "Edit / delete ingredient",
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
    "col_expiry": {"tr": "Son kullanma tarihi", "en": "Expiry date", "de": "Ablaufdatum"},
    "col_source": {"tr": "Kaynak", "en": "Source", "de": "Quelle"},
    "not_specified": {"tr": "Belirtilmedi", "en": "Not specified", "de": "Nicht angegeben"},

    # --- Tarif sekmesi ---
    "recipes_header": {
        "tr": "Tarif önerileri",
        "en": "Recipe suggestions",
        "de": "Rezeptvorschläge",
    },
    "add_ingredients_first": {
        "tr": "Öneri için önce envantere malzeme ekleyin.",
        "en": "Add ingredients to inventory first for suggestions.",
        "de": "Fügen Sie zuerst Zutaten zum Inventar hinzu.",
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
        "tr": "Tüketim ve israf analizi",
        "en": "Consumption and waste analytics",
        "de": "Verbrauchs- und Abfallanalyse",
    },
    "no_events": {
        "tr": "Henüz tüketim/israf kaydı yok. Envanter sekmesinden malzeme tüketin veya israf kaydedin.",
        "en": "No consumption/waste records yet. Use or waste ingredients from the Inventory tab.",
        "de": "Noch keine Verbrauchs-/Abfalldatensätze. Zutaten im Inventar-Tab verbrauchen oder verschwenden.",
    },
    "consumption_summary": {
        "tr": "Tüketim özeti",
        "en": "Consumption summary",
        "de": "Verbrauchsübersicht",
    },
    "waste_summary": {
        "tr": "İsraf özeti",
        "en": "Waste summary",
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
        "tr": "En çok israf edilen malzemeler",
        "en": "Top wasted ingredients",
        "de": "Meist verschwendete Zutaten",
    },
    "no_waste_record": {
        "tr": "İsraf kaydı yok.",
        "en": "No waste records.",
        "de": "Keine Abfalldatensätze.",
    },
    "expiring_soon_header": {
        "tr": "Yakında sona erecek malzemeler",
        "en": "Expiring soon ingredients",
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
        "tr": "Tüketim grafiği",
        "en": "Consumption chart",
        "de": "Verbrauchsdiagramm",
    },
    "waste_chart_caption": {
        "tr": "İsraf nedenleri",
        "en": "Waste reasons",
        "de": "Abfallgründe",
    },
    "col_days_left": {"tr": "Kalan gün", "en": "Days left", "de": "Tage übrig"},
    "col_total_wasted": {"tr": "Toplam israf", "en": "Total wasted", "de": "Gesamt verschwendet"},

    # --- Hatalar ---
    "image_error": {
        "tr": "Görüntü tanıma hatası",
        "en": "Image recognition error",
        "de": "Bilderkennungsfehler",
    },

    # --- V3: Fotoğraf onayı ---
    "btn_detect": {"tr": "Tespit et", "en": "Detect", "de": "Erkennen"},
    "confirm_item": {"tr": "Onayla", "en": "Confirm", "de": "Bestätigen"},
    "confidence": {"tr": "Güven", "en": "Confidence", "de": "Konfidenz"},
    "detected_count": {
        "tr": "Fotoğraftaki adet",
        "en": "Count in photo",
        "de": "Anzahl im Foto",
    },
    "detected_count_hint": {
        "tr": "Fotoğraftaki adet yalnızca 'adet' birimi için öneridir; diğer birimlerde miktarı kendiniz girin.",
        "en": "The photo count is only a suggestion for 'piece'; enter the quantity yourself for other units.",
        "de": "Die Fotoanzahl ist nur ein Vorschlag für 'Stück'; bei anderen Einheiten Menge selbst eingeben.",
    },
    "photo_already_saved": {
        "tr": "Bu fotoğrafın malzemeleri zaten kaydedildi.",
        "en": "Ingredients from this photo were already saved.",
        "de": "Zutaten aus diesem Foto wurden bereits gespeichert.",
    },
    "detect_first": {
        "tr": "Malzemeleri bulmak için 'Tespit et' düğmesine basın.",
        "en": "Press 'Detect' to find ingredients.",
        "de": "Drücken Sie 'Erkennen', um Zutaten zu finden.",
    },
    "error_invalid_image": {
        "tr": "Bu dosya geçerli bir resim değil. Lütfen başka bir fotoğraf seçin.",
        "en": "This file is not a valid image. Please choose another photo.",
        "de": "Diese Datei ist kein gültiges Bild. Bitte wählen Sie ein anderes Foto.",
    },
    "error_unsupported_format": {
        "tr": "Bu dosya türü desteklenmiyor. Lütfen jpg, png veya webp fotoğraf seçin.",
        "en": "This file type is not supported. Please choose a jpg, png or webp photo.",
        "de": "Dieser Dateityp wird nicht unterstützt. Bitte wählen Sie ein jpg-, png- oder webp-Foto.",
    },
    "error_model_missing": {
        "tr": "Görüntü tanıma modeli bulunamadı. Malzemeleri aşağıdan manuel ekleyebilirsiniz.",
        "en": "The image recognition model was not found. You can add ingredients manually below.",
        "de": "Das Bilderkennungsmodell wurde nicht gefunden. Sie können Zutaten unten manuell hinzufügen.",
    },
    "image_module_unavailable": {
        "tr": "Görüntü tanıma kullanılamıyor. Malzemeleri aşağıdan manuel ekleyebilirsiniz.",
        "en": "Image recognition is unavailable. You can add ingredients manually below.",
        "de": "Bilderkennung ist nicht verfügbar. Sie können Zutaten unten manuell hinzufügen.",
    },
    "error_item_row": {"tr": "Satır", "en": "Row", "de": "Zeile"},

    # --- V3: Tüketim / israf ---
    "use_header": {"tr": "Tüketim kaydet", "en": "Record use", "de": "Verbrauch erfassen"},
    "waste_header": {"tr": "İsraf kaydet", "en": "Record waste", "de": "Abfall erfassen"},
    "current_stock": {"tr": "Mevcut stok", "en": "Current stock", "de": "Aktueller Bestand"},
    "field_use_amount": {"tr": "Tüketilen miktar", "en": "Amount used", "de": "Verbrauchte Menge"},
    "field_waste_amount": {"tr": "İsraf edilen miktar", "en": "Amount wasted", "de": "Verschwendete Menge"},
    "field_reason": {"tr": "Neden", "en": "Reason", "de": "Grund"},
    "btn_use": {"tr": "Tüket", "en": "Use", "de": "Verbrauchen"},
    "btn_waste": {"tr": "İsraf kaydet", "en": "Record waste", "de": "Abfall speichern"},
    "success_used": {"tr": "Tüketim kaydedildi.", "en": "Use recorded.", "de": "Verbrauch gespeichert."},
    "success_wasted": {"tr": "İsraf kaydedildi.", "en": "Waste recorded.", "de": "Abfall gespeichert."},
    "event_used": {"tr": "Tüketim", "en": "Used", "de": "Verbraucht"},
    "event_wasted": {"tr": "İsraf", "en": "Wasted", "de": "Verschwendet"},
    "no_stock": {
        "tr": "Bu malzemenin stoğu yok.",
        "en": "This ingredient is out of stock.",
        "de": "Diese Zutat ist nicht vorrätig.",
    },

    # --- V3: Tarih uyarıları / dönem ---
    "expired_header": {
        "tr": "Tarihi geçmiş malzemeler",
        "en": "Expired ingredients",
        "de": "Abgelaufene Zutaten",
    },
    "no_expired": {
        "tr": "Tarihi geçmiş malzeme yok.",
        "en": "No expired ingredients.",
        "de": "Keine abgelaufenen Zutaten.",
    },
    "col_days_expired": {"tr": "Geçen gün", "en": "Days expired", "de": "Tage abgelaufen"},
    "period_header": {"tr": "Dönemsel grafik", "en": "Period chart", "de": "Zeitraumdiagramm"},
    "period": {"tr": "Dönem", "en": "Period", "de": "Zeitraum"},
    "period_day": {"tr": "Günlük", "en": "Daily", "de": "Täglich"},
    "period_week": {"tr": "Haftalık", "en": "Weekly", "de": "Wöchentlich"},
    "col_date": {"tr": "Tarih", "en": "Date", "de": "Datum"},
    "col_type": {"tr": "Tür", "en": "Type", "de": "Typ"},
    "col_event_count": {"tr": "Olay sayısı", "en": "Events", "de": "Ereignisse"},
    "unit_section": {"tr": "Birim", "en": "Unit", "de": "Einheit"},
    "consumption_chart_title": {
        "tr": "Malzemeye göre tüketim",
        "en": "Consumption by ingredient",
        "de": "Verbrauch nach Zutat",
    },

    # --- V3: Tarif detayları ---
    "match": {"tr": "Eşleşme", "en": "Match", "de": "Übereinstimmung"},
    "preparation_time": {"tr": "Hazırlama süresi", "en": "Preparation time", "de": "Zubereitungszeit"},
    "minutes_short": {"tr": "dk", "en": "min", "de": "Min."},
    "instructions": {"tr": "Yapılışı", "en": "Instructions", "de": "Zubereitung"},
    "recipes_load_error": {
        "tr": "Tarifler yüklenemedi",
        "en": "Recipes could not be loaded",
        "de": "Rezepte konnten nicht geladen werden",
    },
    "recipe_details_missing": {
        "tr": "Tarif ayrıntısı bulunamadı.",
        "en": "Recipe details not found.",
        "de": "Rezeptdetails nicht gefunden.",
    },

    # --- V3: Hata / başarı ---
    "error_empty_name": {
        "tr": "Malzeme adı boş olamaz.",
        "en": "Ingredient name cannot be empty.",
        "de": "Der Zutatname darf nicht leer sein.",
    },
    "error_invalid_quantity": {
        "tr": "Miktar sıfırdan büyük olmalı.",
        "en": "Quantity must be greater than zero.",
        "de": "Die Menge muss größer als null sein.",
    },
    "error_exceeds_stock": {
        "tr": "Miktar mevcut stoktan fazla olamaz.",
        "en": "Amount cannot exceed current stock.",
        "de": "Die Menge darf den Bestand nicht überschreiten.",
    },
    "error_not_found": {
        "tr": "Malzeme bulunamadı.",
        "en": "Ingredient not found.",
        "de": "Zutat nicht gefunden.",
    },
    "error_save": {"tr": "Kaydedilemedi", "en": "Could not save", "de": "Speichern fehlgeschlagen"},
    "error_events_load": {
        "tr": "Tüketim/israf kayıtları okunamadı",
        "en": "Could not load consumption/waste records",
        "de": "Verbrauchs-/Abfalldaten konnten nicht geladen werden",
    },
    "error_inventory_load": {
        "tr": "Envanter okunamadı",
        "en": "Could not load inventory",
        "de": "Inventar konnte nicht geladen werden",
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
    "lentil": "mercimek", "mushroom": "mantar", "broccoli": "brokoli",
    "bulgur": "bulgur",
    "chickpea": "nohut",
    "bean": "fasulye",
    "sausage": "sosis",
    "cabbage": "lahana",
    "cream": "krema",
    "pea": "bezelye",
    "leek": "pırasa",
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
    "lentil": "lentil", "mushroom": "mushroom", "broccoli": "broccoli",
    "bulgur": "bulgur",
    "chickpea": "chickpea",
    "bean": "bean",
    "sausage": "sausage",
    "cabbage": "cabbage",
    "cream": "cream",
    "pea": "pea",
    "leek": "leek",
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
    "lentil": "Linsen", "mushroom": "Pilz", "broccoli": "Brokkoli",
    "bulgur": "Bulgur",
    "chickpea": "Kichererbsen",
    "bean": "Bohnen",
    "sausage": "Wurst",
    "cabbage": "Kohl",
    "cream": "Sahne",
    "pea": "Erbsen",
    "leek": "Lauch",
}

INGREDIENT_DICTS = {
    "tr": INGREDIENT_TR,
    "en": INGREDIENT_EN,
    "de": INGREDIENT_DE,
}


# ---------------------------------------------------------------------------
# 3) Fonksiyonlar
# ---------------------------------------------------------------------------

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


def _key_from_any_label(name: str) -> str | None:
    """Herhangi bir dildeki malzeme adının (veya eş anlamlısının) anahtarı; yoksa None."""
    for code in ("tr", "en", "de"):
        folded = _fold(name, code)
        for key, label in INGREDIENT_DICTS[code].items():
            if _fold(label, code) == folded:
                return key
        if folded in INGREDIENT_SYNONYMS.get(code, {}):
            return INGREDIENT_SYNONYMS[code][folded]
    return None


def translate_ingredient(name: str) -> str:
    """
    Malzeme adını mevcut dile çevirir. Kayıtlı ad İngilizce anahtar değil de
    başka bir dildeki ad ise (eski kayıtlarda "domates" gibi) önce anahtarına
    çevrilir; tanınmayan ad olduğu gibi gösterilir.
    """
    if not name:
        return name
    dictionary = INGREDIENT_DICTS.get(get_language(), INGREDIENT_EN)
    key = name.lower().strip()
    if key not in dictionary:
        key = _key_from_any_label(name) or key
    return dictionary.get(key, name)


# Kullanıcının yazabileceği eş anlamlılar (gösterilmez, yalnız tanınır).
INGREDIENT_SYNONYMS = {
    "tr": {"kıyma": "beef", "dana eti": "beef", "kuru fasulye": "bean"},
    "en": {"mince": "beef", "minced beef": "beef", "ground beef": "beef"},
    "de": {"hackfleisch": "beef", "bohne": "bean", "erbse": "pea",
           "kichererbse": "chickpea", "linse": "lentil"},
}


def _fold(text: str, lang: str) -> str:
    """Boşlukları sadeleştirip küçük harfe çevirir; Türkçede İ→i, I→ı."""
    folded = " ".join(str(text or "").split())
    if lang == "tr":
        folded = folded.replace("İ", "i").replace("I", "ı")
    return folded.lower()


def ingredient_key(text: str) -> str:
    """
    Ekranda seçilen dilde yazılan malzeme adını veri tabanı anahtarına
    (İngilizce, küçük harf) çevirir: "Domates" → "tomato", "Ei" → "egg".
    Önce seçili dil, sonra İngilizce, sonra diğer diller aranır; dil
    değiştirildiğinde formda kalan eski dildeki ad da tanınır. Sözlükte
    olmayan ad küçük harfle olduğu gibi döner (yeni malzemeler eklenebilir).
    """
    lang = get_language()
    folded = _fold(text, lang)
    if not folded:
        return ""
    order = [lang] + [code for code in ("en", "tr", "de") if code != lang]
    for code in order:
        for key, label in INGREDIENT_DICTS[code].items():
            if _fold(label, code) == folded or _fold(label, lang) == folded:
                return key
        synonym = INGREDIENT_SYNONYMS.get(code, {}).get(folded)
        if synonym:
            return synonym
    return folded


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

# ---------------------------------------------------------------------------
# 5) İsraf nedeni ve olay türü çevirileri
# Kodlar Kişi 2'nin sözleşmesiyle aynıdır; DB'ye kod yazılır, ekranda çevrilir.
# ---------------------------------------------------------------------------
REASON_VALUES = ["expired", "spoiled", "over_purchase", "leftover", "other"]

REASON_LABELS = {
    "expired":       {"tr": "Tarihi geçti", "en": "Expired", "de": "Abgelaufen"},
    "spoiled":       {"tr": "Bozuldu", "en": "Spoiled", "de": "Verdorben"},
    "over_purchase": {"tr": "Fazla alındı", "en": "Over-purchased", "de": "Zu viel gekauft"},
    "leftover":      {"tr": "Artık", "en": "Leftover", "de": "Reste"},
    "other":         {"tr": "Diğer", "en": "Other", "de": "Sonstiges"},
    "unspecified":   {"tr": "Belirtilmedi", "en": "Unspecified", "de": "Nicht angegeben"},
}


def translate_reason(reason: str) -> str:
    """İsraf nedeni kodunu mevcut dile çevirir; bilinmeyen kod aynen döner."""
    entry = REASON_LABELS.get(reason or "")
    if not entry:
        return reason
    return entry.get(get_language()) or entry.get("en") or reason


# Malzemenin envantere nasıl girdiği (Kişi 2'nin "source" alanı); DB'de kod kalır.
SOURCE_LABELS = {
    "manual": {"tr": "Manuel", "en": "Manual", "de": "Manuell"},
    "image":  {"tr": "Fotoğraf", "en": "Photo", "de": "Foto"},
}


def translate_source(source: str) -> str:
    """'manual'/'image' kaynak kodunu mevcut dile çevirir; bilinmeyen kod aynen döner."""
    entry = SOURCE_LABELS.get(source or "")
    if not entry:
        return source
    return entry.get(get_language()) or entry.get("en") or source


# ---------------------------------------------------------------------------
# Tarif adları — data/recipes.json (Kişi 3) İngilizce tutulur; ekranda çevrilir.
# Anahtar tarifin İngilizce adıdır; çevirisi olmayan tarif İngilizce gösterilir.
# ---------------------------------------------------------------------------
RECIPE_NAMES = {
    "Menemen": {"tr": "Menemen", "de": "Menemen"},
    "Omelette": {"tr": "Omlet", "de": "Omelett"},
    "Cheese Omelette": {"tr": "Peynirli omlet", "de": "Käseomelett"},
    "Tomato Pasta": {"tr": "Domatesli makarna", "de": "Tomatennudeln"},
    "Cheesy Pasta": {"tr": "Peynirli makarna", "de": "Käsenudeln"},
    "Roasted Potatoes with Onion": {"tr": "Soğanlı fırın patates", "de": "Ofenkartoffeln mit Zwiebeln"},
    "Potato Omelette": {"tr": "Patatesli omlet", "de": "Kartoffelomelett"},
    "Buttered Rice": {"tr": "Tereyağlı pilav", "de": "Butterreis"},
    "Chicken Rice": {"tr": "Tavuklu pilav", "de": "Hähnchen mit Reis"},
    "Chicken Saute": {"tr": "Tavuk sote", "de": "Hähnchenpfanne"},
    "Tomato Soup": {"tr": "Domates çorbası", "de": "Tomatensuppe"},
    "Mushroom Omelette": {"tr": "Mantarlı omlet", "de": "Pilzomelett"},
    "Vegetable Pasta": {"tr": "Sebzeli makarna", "de": "Gemüsenudeln"},
    "Garlic Butter Pasta": {"tr": "Sarımsaklı tereyağlı makarna", "de": "Nudeln mit Knoblauchbutter"},
    "Crepes": {"tr": "Krep", "de": "Crêpes"},
    "Pancakes": {"tr": "Pankek", "de": "Pfannkuchen"},
    "Cheese Toast": {"tr": "Kaşarlı tost", "de": "Käsetoast"},
    "French Toast": {"tr": "Yumurtalı ekmek", "de": "Arme Ritter"},
    "Mashed Potatoes": {"tr": "Patates püresi", "de": "Kartoffelpüree"},
    "Garlic Roasted Potatoes": {"tr": "Sarımsaklı fırın patates", "de": "Knoblauch-Ofenkartoffeln"},
    "Carrot Rice": {"tr": "Havuçlu pilav", "de": "Karottenreis"},
    "Vegetable Soup": {"tr": "Sebze çorbası", "de": "Gemüsesuppe"},
    "Cheese Pie": {"tr": "Peynirli börek", "de": "Käsetarte"},
    "Chicken Pasta": {"tr": "Tavuklu makarna", "de": "Hähnchennudeln"},
    "Eggs with Tomato": {"tr": "Domatesli yumurta", "de": "Eier mit Tomaten"},
    "Eggs with Onion": {"tr": "Soğanlı yumurta", "de": "Eier mit Zwiebeln"},
    "Lentil Soup": {"tr": "Mercimek çorbası", "de": "Linsensuppe"},
    "Chicken Vegetable Casserole": {"tr": "Sebzeli tavuk güveç", "de": "Hähnchen-Gemüse-Auflauf"},
    # --- Türk (29-52), İngiliz (53-76) ve Alman (77-100) mutfağı ---
    "Ezogelin Soup": {"tr": "Ezogelin çorbası", "de": "Ezogelin-Suppe"},
    "Lentil Patties": {"tr": "Mercimek köftesi", "de": "Linsenbällchen"},
    "Turkish Meatballs": {"tr": "Köfte", "de": "Türkische Hackfleischbällchen"},
    "Imam Bayildi": {"tr": "İmam bayıldı", "de": "Gefüllte Aubergine (Imam Bayildi)"},
    "Karniyarik": {"tr": "Karnıyarık", "de": "Aubergine mit Hackfleischfüllung"},
    "Turkish Bean Stew": {"tr": "Kuru fasulye", "de": "Türkischer Bohneneintopf"},
    "Chickpea Stew": {"tr": "Nohut yemeği", "de": "Kichererbseneintopf"},
    "Turkish Poached Eggs": {"tr": "Çılbır", "de": "Türkische pochierte Eier"},
    "Cacik": {"tr": "Cacık", "de": "Joghurt mit Gurke (Cacık)"},
    "Bulgur Pilaf": {"tr": "Bulgur pilavı", "de": "Bulgur-Pilaw"},
    "Turkish Rice Pudding": {"tr": "Sütlaç", "de": "Türkischer Milchreis"},
    "Stuffed Cabbage Rolls": {"tr": "Lahana sarması", "de": "Gefüllte Kohlblätter"},
    "Spinach Borek": {"tr": "Ispanaklı börek", "de": "Spinat-Börek"},
    "Zucchini Fritters": {"tr": "Mücver", "de": "Zucchinipuffer"},
    "Fried Eggplant with Tomato Sauce": {"tr": "Şakşuka", "de": "Gebratene Aubergine mit Tomatensoße"},
    "Leeks in Olive Oil": {"tr": "Zeytinyağlı pırasa", "de": "Lauch in Olivenöl"},
    "Peas with Meat": {"tr": "Etli bezelye", "de": "Erbsen mit Rindfleisch"},
    "Spinach with Rice": {"tr": "Ispanak yemeği", "de": "Spinat mit Reis"},
    "Tas Kebab": {"tr": "Tas kebabı", "de": "Rindfleischschmorgericht (Tas Kebap)"},
    "Yogurt Soup": {"tr": "Yayla çorbası", "de": "Joghurtsuppe"},
    "Rice with Chickpeas": {"tr": "Nohutlu pilav", "de": "Reis mit Kichererbsen"},
    "Potato Patties": {"tr": "Patates köftesi", "de": "Kartoffelfrikadellen"},
    "Steamed Fish Stew": {"tr": "Balık buğulama", "de": "Gedünsteter Fisch mit Gemüse"},
    "Turkish Chicken Soup": {"tr": "Terbiyeli tavuk çorbası", "de": "Türkische Hühnersuppe"},
    "Cottage Pie": {"tr": "Kıymalı patates püresi turtası (Cottage Pie)", "de": "Hackfleisch-Kartoffelauflauf (Cottage Pie)"},
    "Bangers and Mash": {"tr": "Sosis ve patates püresi", "de": "Würstchen mit Kartoffelpüree"},
    "Full English Breakfast": {"tr": "İngiliz kahvaltısı", "de": "Englisches Frühstück"},
    "Fish and Chips": {"tr": "Balık ve patates kızartması", "de": "Fisch mit Pommes"},
    "Toad in the Hole": {"tr": "Hamur içinde sosis (Toad in the Hole)", "de": "Würstchen im Teig (Toad in the Hole)"},
    "Yorkshire Pudding": {"tr": "Yorkshire pudingi", "de": "Yorkshire Pudding"},
    "Leek and Potato Soup": {"tr": "Pırasa ve patates çorbası", "de": "Lauch-Kartoffel-Suppe"},
    "Green Pea Soup": {"tr": "Bezelye çorbası", "de": "Grüne Erbsensuppe"},
    "Welsh Rarebit": {"tr": "Galler usulü peynirli tost", "de": "Überbackener Käsetoast (Welsh Rarebit)"},
    "Scrambled Eggs on Toast": {"tr": "Kızarmış ekmek üzerinde çırpılmış yumurta", "de": "Rührei auf Toast"},
    "Jacket Potato with Beans and Cheese": {"tr": "Fasulyeli ve peynirli fırın patates", "de": "Ofenkartoffel mit Bohnen und Käse"},
    "Beans on Toast": {"tr": "Kızarmış ekmek üzerinde fasulye", "de": "Bohnen auf Toast"},
    "Cheese and Onion Pie": {"tr": "Peynirli ve soğanlı turta", "de": "Käse-Zwiebel-Pastete"},
    "Fish Pie": {"tr": "Balıklı fırın püresi (Fish Pie)", "de": "Fischauflauf mit Kartoffelpüree"},
    "Chicken and Leek Pie": {"tr": "Tavuklu ve pırasalı turta", "de": "Hähnchen-Lauch-Pastete"},
    "Bubble and Squeak": {"tr": "Patates ve lahana kızartması (Bubble and Squeak)", "de": "Kartoffel-Kohl-Pfanne (Bubble and Squeak)"},
    "Scones": {"tr": "Scone", "de": "Scones"},
    "Apple Crumble": {"tr": "Elmalı crumble", "de": "Apfel-Crumble"},
    "Banana Bread": {"tr": "Muzlu kek", "de": "Bananenbrot"},
    "Broccoli and Cheese Soup": {"tr": "Brokolili ve peynirli çorba", "de": "Brokkoli-Käse-Suppe"},
    "Chicken and Mushroom Pie": {"tr": "Tavuklu ve mantarlı turta", "de": "Hähnchen-Pilz-Pastete"},
    "Kedgeree": {"tr": "Balıklı ve yumurtalı pilav (Kedgeree)", "de": "Reis mit Fisch und Ei (Kedgeree)"},
    "Cornish Pasty": {"tr": "Etli ve patatesli el turtası (Cornish Pasty)", "de": "Gefüllte Teigtasche (Cornish Pasty)"},
    "Beef Hotpot": {"tr": "Etli ve patatesli güveç (Hotpot)", "de": "Rindfleisch-Kartoffel-Eintopf (Hotpot)"},
    "German Potato Salad": {"tr": "Alman usulü patates salatası", "de": "Kartoffelsalat"},
    "Potato Pancakes": {"tr": "Patates rösti (Kartoffelpuffer)", "de": "Kartoffelpuffer"},
    "Chicken Schnitzel": {"tr": "Tavuk şinitzel", "de": "Hähnchenschnitzel"},
    "Cheese Spaetzle": {"tr": "Peynirli şpetzle", "de": "Käsespätzle"},
    "Bratwurst with Sauerkraut": {"tr": "Lahana turşulu sosis (Bratwurst)", "de": "Bratwurst mit Sauerkraut"},
    "Farmer's Breakfast": {"tr": "Çiftçi kahvaltısı (Bauernfrühstück)", "de": "Bauernfrühstück"},
    "German Red Cabbage": {"tr": "Alman usulü kırmızı lahana", "de": "Rotkohl"},
    "Goulash Soup": {"tr": "Gulaş çorbası", "de": "Gulaschsuppe"},
    "German Lentil Stew": {"tr": "Alman usulü mercimek yahnisi", "de": "Linseneintopf"},
    "Pea Soup with Sausage": {"tr": "Sosisli bezelye çorbası", "de": "Erbsensuppe mit Wurst"},
    "Tarte Flambee": {"tr": "Alsas usulü ince pizza (Flammkuchen)", "de": "Flammkuchen"},
    "Apple Pancakes": {"tr": "Elmalı krep (Apfelpfannkuchen)", "de": "Apfelpfannkuchen"},
    "German Apple Cake": {"tr": "Alman usulü elmalı kek", "de": "Apfelkuchen"},
    "Kaiserschmarrn": {"tr": "Parçalanmış tatlı krep (Kaiserschmarrn)", "de": "Kaiserschmarrn"},
    "Pan-fried Fish with Butter Potatoes": {"tr": "Tereyağlı patatesli tava balık", "de": "Gebratener Fisch mit Butterkartoffeln"},
    "German Cabbage Rolls": {"tr": "Alman usulü lahana dolması", "de": "Kohlrouladen"},
    "Meatballs in Cream Sauce": {"tr": "Kremalı soslu köfte (Königsberger Klopse)", "de": "Königsberger Klopse"},
    "Frikadellen": {"tr": "Alman köftesi (Frikadellen)", "de": "Frikadellen"},
    "Cheese and Leek Soup": {"tr": "Peynirli pırasa çorbası", "de": "Käse-Lauch-Suppe"},
    "Creamy Mushrooms": {"tr": "Kremalı mantar", "de": "Rahmchampignons"},
    "Peas and Carrots": {"tr": "Bezelyeli havuç sote", "de": "Erbsen und Möhren"},
    "German Potato Soup": {"tr": "Alman usulü patates çorbası", "de": "Kartoffelsuppe"},
    "Bread Dumplings": {"tr": "Ekmek köftesi (Semmelknödel)", "de": "Semmelknödel"},
    "Strammer Max": {"tr": "Yumurtalı tost (Strammer Max)", "de": "Strammer Max"},
}


def translate_recipe(name: str) -> str:
    """Tarif adını mevcut dile çevirir; İngilizcede veya çevirisi yoksa adı aynen döner."""
    entry = RECIPE_NAMES.get(name or "")
    if not entry:
        return name
    return entry.get(get_language()) or name


# Tarif adımları — recipes.json'daki İngilizce adımların sırasıyla karşılığı.
# Adım sayısı recipes.json ile tutmazsa (tarif sonradan değiştiyse) İngilizce gösterilir.
RECIPE_STEPS = {
    "Menemen": {
        "tr": ["Biberleri ve domatesleri doğrayın", "Tavada pişirin, ardından yumurtaları ekleyin"],
        "de": ["Paprika und Tomaten klein schneiden", "In der Pfanne garen, dann die Eier dazugeben"],
    },
    "Omelette": {
        "tr": ["Yumurtaları ve sütü çırpın", "Tavada iki tarafını da pişirin"],
        "de": ["Eier und Milch verquirlen", "In der Pfanne von beiden Seiten braten"],
    },
    "Cheese Omelette": {
        "tr": ["Yumurtaları çırpın", "Peyniri ekleyip tavada pişirin"],
        "de": ["Die Eier verquirlen", "Den Käse dazugeben und in der Pfanne braten"],
    },
    "Tomato Pasta": {
        "tr": ["Makarnayı haşlayın", "Soğan ve domatesle sos hazırlayıp karıştırın"],
        "de": ["Die Nudeln kochen", "Aus Zwiebel und Tomate eine Soße zubereiten und untermischen"],
    },
    "Cheesy Pasta": {
        "tr": ["Makarnayı haşlayın", "Süt ve peynirle sos hazırlayıp birleştirin"],
        "de": ["Die Nudeln kochen", "Aus Milch und Käse eine Soße zubereiten und vermengen"],
    },
    "Roasted Potatoes with Onion": {
        "tr": ["Patatesleri doğrayın", "Soğanla birlikte fırında ya da tavada kızartın"],
        "de": ["Die Kartoffeln schneiden", "Mit Zwiebeln im Ofen oder in der Pfanne rösten"],
    },
    "Potato Omelette": {
        "tr": ["Patatesleri kızartın", "Soğan ve yumurtaları ekleyip pişirin"],
        "de": ["Die Kartoffeln braten", "Zwiebeln und Eier dazugeben und garen"],
    },
    "Buttered Rice": {
        "tr": ["Pirinci yıkayın", "Tereyağında kavurun, su ekleyip pişirin"],
        "de": ["Den Reis waschen", "In Butter anschwitzen, Wasser dazugeben und garen"],
    },
    "Chicken Rice": {
        "tr": ["Tavuğu haşlayın", "Tereyağlı pilavla birleştirin"],
        "de": ["Das Hähnchen kochen", "Mit dem Butterreis vermengen"],
    },
    "Chicken Saute": {
        "tr": ["Tavuğu kızartın", "Sebzeleri ekleyip pişirin"],
        "de": ["Das Hähnchen anbraten", "Das Gemüse dazugeben und garen"],
    },
    "Tomato Soup": {
        "tr": ["Soğanı ve unu tereyağında kavurun", "Domates ve su ekleyip kaynatın, ardından blenderdan geçirin"],
        "de": ["Zwiebel und Mehl in Butter anschwitzen", "Tomaten und Wasser dazugeben, köcheln lassen und pürieren"],
    },
    "Mushroom Omelette": {
        "tr": ["Mantarları soteleyin", "Yumurta ve peyniri ekleyip pişirin"],
        "de": ["Die Pilze anbraten", "Eier und Käse dazugeben und garen"],
    },
    "Vegetable Pasta": {
        "tr": ["Makarnayı haşlayın", "Sebzeleri ve sarımsağı soteleyip karıştırın"],
        "de": ["Die Nudeln kochen", "Gemüse und Knoblauch anbraten und untermischen"],
    },
    "Garlic Butter Pasta": {
        "tr": ["Makarnayı haşlayın", "Sarımsağı tereyağında kavurup makarnayla karıştırın"],
        "de": ["Die Nudeln kochen", "Knoblauch in Butter anschwitzen und mit den Nudeln schwenken"],
    },
    "Crepes": {
        "tr": ["Malzemeleri çırpıp hamur hazırlayın", "Tavada ince katmanlar hâlinde pişirin"],
        "de": ["Die Zutaten zu einem Teig verrühren", "In der Pfanne dünn ausbacken"],
    },
    "Pancakes": {
        "tr": ["Hamuru hazırlayın", "Tavada küçük parçalar hâlinde pişirin"],
        "de": ["Den Teig zubereiten", "In der Pfanne in kleinen Portionen ausbacken"],
    },
    "Cheese Toast": {
        "tr": ["Peyniri ekmeğin üzerine koyun", "Tereyağlı tavada kızartın"],
        "de": ["Den Käse auf das Brot legen", "In einer gebutterten Pfanne rösten"],
    },
    "French Toast": {
        "tr": ["Ekmeği yumurta ve süt karışımına batırın", "Tavada kızartın"],
        "de": ["Das Brot in die Ei-Milch-Mischung tauchen", "In der Pfanne braten"],
    },
    "Mashed Potatoes": {
        "tr": ["Patatesleri haşlayın", "Süt ve tereyağıyla ezin"],
        "de": ["Die Kartoffeln kochen", "Mit Milch und Butter zerstampfen"],
    },
    "Garlic Roasted Potatoes": {
        "tr": ["Patatesleri dilimleyin", "Sarımsakla birlikte fırında kızartın"],
        "de": ["Die Kartoffeln in Scheiben schneiden", "Mit Knoblauch im Ofen rösten"],
    },
    "Carrot Rice": {
        "tr": ["Soğanı ve havucu kavurun", "Pirinç ve su ekleyip pişirin"],
        "de": ["Zwiebel und Karotte anschwitzen", "Reis und Wasser dazugeben und garen"],
    },
    "Vegetable Soup": {
        "tr": ["Sebzeleri doğrayın", "Suda haşlayın, ardından ezin"],
        "de": ["Das Gemüse klein schneiden", "In Wasser kochen und anschließend zerstampfen"],
    },
    "Cheese Pie": {
        "tr": ["Hamuru hazırlayın", "İç harcı ekleyip fırında pişirin"],
        "de": ["Den Teig zubereiten", "Die Füllung dazugeben und backen"],
    },
    "Chicken Pasta": {
        "tr": ["Tavuğu pişirin", "Makarna ve peynirle birleştirin"],
        "de": ["Das Hähnchen garen", "Mit Nudeln und Käse vermengen"],
    },
    "Eggs with Tomato": {
        "tr": ["Domatesi tavada pişirin", "Yumurtaları kırıp pişirin"],
        "de": ["Die Tomate in der Pfanne garen", "Die Eier aufschlagen und stocken lassen"],
    },
    "Eggs with Onion": {
        "tr": ["Soğanı kavurun", "Yumurtaları ekleyip pişirin"],
        "de": ["Die Zwiebel anschwitzen", "Die Eier dazugeben und garen"],
    },
    "Lentil Soup": {
        "tr": ["Sebzeleri doğrayın", "Mercimekle birlikte haşlayın, ardından blenderdan geçirin"],
        "de": ["Das Gemüse klein schneiden", "Mit den Linsen kochen und anschließend pürieren"],
    },
    "Chicken Vegetable Casserole": {
        "tr": ["Malzemeleri doğrayın", "Güveç kabında fırında pişirin"],
        "de": ["Die Zutaten klein schneiden", "In einer Auflaufform im Ofen backen"],
    },
    # --- Türk (29-52), İngiliz (53-76) ve Alman (77-100) mutfağı ---
    "Ezogelin Soup": {
        "tr": ["Soğanı ve domatesi kavurun", "Mercimek, bulgur, pirinç ve suyu ekleyip yumuşayana kadar pişirin"],
        "de": ["Zwiebel und Tomate anschwitzen", "Linsen, Bulgur, Reis und Wasser dazugeben und weich köcheln lassen"],
    },
    "Lentil Patties": {
        "tr": ["Mercimeği haşlayıp bulguru karıştırın", "Kavrulmuş soğanla yoğurup köfte şekli verin"],
        "de": ["Die Linsen kochen und den Bulgur unterrühren", "Mit angeschwitzter Zwiebel vermengen und zu Bällchen formen"],
    },
    "Turkish Meatballs": {
        "tr": ["Kıymayı rendelenmiş soğan, ekmek ve yumurtayla yoğurun", "Köfte şekli verip tavada pişirin"],
        "de": ["Das Hackfleisch mit geriebener Zwiebel, Brot und Ei verkneten", "Zu Bällchen formen und in der Pfanne braten"],
    },
    "Imam Bayildi": {
        "tr": ["Patlıcanları kızartıp ortalarını yarın", "Kavrulmuş soğan, sarımsak ve domatesle doldurup fırında pişirin"],
        "de": ["Die Auberginen braten und aufschneiden", "Mit angeschwitzter Zwiebel, Knoblauch und Tomate füllen und backen"],
    },
    "Karniyarik": {
        "tr": ["Patlıcanları kızartıp ortalarını yarın", "Soğan ve domatesle pişirilmiş kıymayla doldurup fırında pişirin"],
        "de": ["Die Auberginen braten und aufschneiden", "Mit Hackfleisch, Zwiebel und Tomate füllen und backen"],
    },
    "Turkish Bean Stew": {
        "tr": ["Fasulyeleri bir gece ıslatıp haşlayın", "Kavrulmuş soğan ve domatesi ekleyip kısık ateşte pişirin"],
        "de": ["Die Bohnen über Nacht einweichen und kochen", "Angeschwitzte Zwiebel und Tomate dazugeben und köcheln lassen"],
    },
    "Chickpea Stew": {
        "tr": ["Nohutları ıslatıp haşlayın", "Soğan, domates ve tereyağıyla suyunu çekene kadar pişirin"],
        "de": ["Die Kichererbsen einweichen und kochen", "Mit Zwiebel, Tomate und Butter sämig garen"],
    },
    "Turkish Poached Eggs": {
        "tr": ["Yumurtaları haşlayıp sarımsaklı yoğurdun üzerine koyun", "Üzerine eritilmiş tereyağı gezdirin"],
        "de": ["Die Eier pochieren und auf Knoblauchjoghurt setzen", "Mit geschmolzener Butter beträufeln"],
    },
    "Cacik": {
        "tr": ["Salatalığı rendeleyip sarımsağı ezin", "Yoğurt ve biraz suyla karıştırın"],
        "de": ["Die Gurke reiben und den Knoblauch zerdrücken", "Mit Joghurt und etwas Wasser verrühren"],
    },
    "Bulgur Pilaf": {
        "tr": ["Soğanı ve domatesi tereyağında kavurun", "Bulgur ve suyu ekleyip suyunu çekene kadar pişirin"],
        "de": ["Zwiebel und Tomate in Butter anschwitzen", "Bulgur und Wasser dazugeben und garen, bis es aufgesogen ist"],
    },
    "Turkish Rice Pudding": {
        "tr": ["Pirinci suda yumuşayana kadar pişirin", "Süt ve şekeri ekleyip koyulaşana kadar pişirin, soğutun"],
        "de": ["Den Reis in Wasser weich kochen", "Milch und Zucker dazugeben, sämig köcheln lassen und kühlen"],
    },
    "Stuffed Cabbage Rolls": {
        "tr": ["Lahana yapraklarını haşlayın", "Pirinç, kıyma ve soğanla sarıp kısık ateşte pişirin"],
        "de": ["Die Kohlblätter blanchieren", "Mit Reis, Hackfleisch und Zwiebel aufrollen und schmoren"],
    },
    "Spinach Borek": {
        "tr": ["İnce bir hamur açıp ıspanak ve peynirle doldurun", "Üzerine yumurta sürüp fırında pişirin"],
        "de": ["Einen dünnen Teig ausrollen und mit Spinat und Käse füllen", "Mit Ei bestreichen und backen"],
    },
    "Zucchini Fritters": {
        "tr": ["Kabakları rendeleyip yumurta, un ve peynirle karıştırın", "Kaşıkla tavaya döküp kızartın"],
        "de": ["Die Zucchini reiben und mit Ei, Mehl und Käse vermengen", "Löffelweise in der Pfanne ausbacken"],
    },
    "Fried Eggplant with Tomato Sauce": {
        "tr": ["Patlıcan ve kabak küplerini kızartın", "Üzerine sarımsaklı domates sosu dökün"],
        "de": ["Auberginen- und Zucchiniwürfel braten", "Mit einer Knoblauch-Tomaten-Soße übergießen"],
    },
    "Leeks in Olive Oil": {
        "tr": ["Pırasa ve havucu doğrayıp zeytinyağında kavurun", "Pirinç, su ve limon suyunu ekleyip pişirin"],
        "de": ["Lauch und Karotte schneiden und in Olivenöl anschwitzen", "Reis, Wasser und Zitronensaft dazugeben und köcheln lassen"],
    },
    "Peas with Meat": {
        "tr": ["Eti soğanla kavurun", "Bezelye, havuç, patates ve suyu ekleyip yumuşayana kadar pişirin"],
        "de": ["Das Rindfleisch mit Zwiebel anbraten", "Erbsen, Karotte, Kartoffel und Wasser dazugeben und weich garen"],
    },
    "Spinach with Rice": {
        "tr": ["Soğanı kavurup doğranmış ıspanağı ekleyin", "Pirinç ve su ekleyip pişirin, yoğurtla servis edin"],
        "de": ["Die Zwiebel anschwitzen und den gehackten Spinat dazugeben", "Reis und Wasser einrühren, garen und mit Joghurt servieren"],
    },
    "Tas Kebab": {
        "tr": ["Kuşbaşı eti soğanla kavurun", "Domates, biber ve suyu ekleyip yumuşayana kadar pişirin"],
        "de": ["Die Rindfleischwürfel mit Zwiebel anbraten", "Tomate, Paprika und Wasser dazugeben und weich schmoren"],
    },
    "Yogurt Soup": {
        "tr": ["Pirinci suda haşlayın", "Yoğurt, yumurta ve unu çırpıp tencereye ekleyin, tereyağıyla bitirin"],
        "de": ["Den Reis in Wasser kochen", "Joghurt, Ei und Mehl verquirlen, in den Topf rühren und mit Butter abschließen"],
    },
    "Rice with Chickpeas": {
        "tr": ["Pirinci tereyağında kavurun", "Haşlanmış nohut ve suyu ekleyip suyunu çekene kadar pişirin"],
        "de": ["Den Reis in Butter anschwitzen", "Gekochte Kichererbsen und Wasser dazugeben und garen"],
    },
    "Potato Patties": {
        "tr": ["Haşlanmış patatesleri yumurta, un ve soğanla ezin", "Köfte şekli verip kızartın"],
        "de": ["Gekochte Kartoffeln mit Ei, Mehl und Zwiebel zerdrücken", "Zu Frikadellen formen und braten"],
    },
    "Steamed Fish Stew": {
        "tr": ["Tencereye soğan, biber ve domatesi dizip balığı üzerine koyun", "Limon suyu ekleyip kapağını kapatın ve buğulayın"],
        "de": ["Zwiebel, Paprika und Tomate in eine Pfanne schichten und den Fisch darauflegen", "Zitronensaft dazugeben, zudecken und dünsten"],
    },
    "Turkish Chicken Soup": {
        "tr": ["Tavuğu havuçla haşlayıp didikleyin", "Yumurta, limon ve unla terbiye edin"],
        "de": ["Das Hähnchen mit Karotte kochen und zerpflücken", "Mit Ei, Zitrone und Mehl binden"],
    },
    "Cottage Pie": {
        "tr": ["Kıymayı soğan, havuç ve bezelyeyle pişirin", "Üzerini patates püresiyle kaplayıp fırında pişirin"],
        "de": ["Das Hackfleisch mit Zwiebel, Karotte und Erbsen garen", "Mit Kartoffelpüree bedecken und backen"],
    },
    "Bangers and Mash": {
        "tr": ["Sosisleri kızartıp soğanlı sos hazırlayın", "Süt ve tereyağıyla ezilmiş patatesle servis edin"],
        "de": ["Die Würstchen braten und eine Zwiebelsoße zubereiten", "Mit Kartoffelpüree aus Milch und Butter servieren"],
    },
    "Full English Breakfast": {
        "tr": ["Sosis, mantar, domates ve yumurtaları kızartın", "Sıcak fasulye ve kızarmış ekmekle servis edin"],
        "de": ["Würstchen, Pilze, Tomate und Eier braten", "Mit warmen Bohnen und Toast servieren"],
    },
    "Fish and Chips": {
        "tr": ["Patatesleri çubuk şeklinde kesip kızartın", "Balığı un ve yumurtalı hamura batırıp kızartın"],
        "de": ["Die Kartoffeln in Stäbchen schneiden und frittieren", "Den Fisch in Mehl-Ei-Teig tauchen und frittieren"],
    },
    "Toad in the Hole": {
        "tr": ["Sosisleri fırın kabında kızartın", "Üzerine un, yumurta ve süt hamurunu döküp fırında pişirin"],
        "de": ["Die Würstchen in einer Auflaufform anbraten", "Einen Teig aus Mehl, Ei und Milch darübergießen und backen"],
    },
    "Yorkshire Pudding": {
        "tr": ["Un, yumurta ve sütü çırparak hamur yapın", "Çok sıcak, yağlanmış kalıba döküp kabarana kadar pişirin"],
        "de": ["Mehl, Eier und Milch zu einem Teig verquirlen", "In eine sehr heiße, geölte Form gießen und backen, bis er aufgeht"],
    },
    "Leek and Potato Soup": {
        "tr": ["Pırasa ve soğanı kavurup patates ve su ekleyin", "Pişirip blenderdan geçirin, kremayı karıştırın"],
        "de": ["Lauch und Zwiebel anschwitzen, Kartoffel und Wasser dazugeben", "Köcheln lassen, pürieren und die Sahne einrühren"],
    },
    "Green Pea Soup": {
        "tr": ["Bezelye, soğan ve patatesi suda pişirin", "Pürüzsüz olana kadar blenderdan geçirip kremayı ekleyin"],
        "de": ["Erbsen, Zwiebel und Kartoffel in Wasser kochen", "Fein pürieren und die Sahne dazugeben"],
    },
    "Welsh Rarebit": {
        "tr": ["Tereyağı, un, süt ve peynirle peynir sosu yapın", "Kızarmış ekmeğe sürüp üzeri kızarana kadar fırınlayın"],
        "de": ["Aus Butter, Mehl, Milch und Käse eine Käsesoße kochen", "Auf Toast streichen und goldbraun überbacken"],
    },
    "Scrambled Eggs on Toast": {
        "tr": ["Yumurtaları sütle çırpıp tereyağında yavaşça pişirin", "Tereyağlı kızarmış ekmek üzerinde servis edin"],
        "de": ["Die Eier mit Milch verquirlen und langsam in Butter stocken lassen", "Auf gebuttertem Toast servieren"],
    },
    "Jacket Potato with Beans and Cheese": {
        "tr": ["Patatesi kabuğuyla yumuşayana kadar fırında pişirin", "Ortasını açıp sıcak fasulye ve rendelenmiş peynirle doldurun"],
        "de": ["Die Kartoffel mit Schale weich backen", "Aufschneiden und mit warmen Bohnen und geriebenem Käse füllen"],
    },
    "Beans on Toast": {
        "tr": ["Fasulyeleri tavada ısıtın", "Tereyağlı kızarmış ekmeğin üzerine dökün"],
        "de": ["Die Bohnen in einem Topf erwärmen", "Über gebutterten Toast geben"],
    },
    "Cheese and Onion Pie": {
        "tr": ["Un ve tereyağıyla hamur hazırlayın", "Peynir, soğan ve haşlanmış patatesle doldurup fırında pişirin"],
        "de": ["Aus Mehl und Butter einen Mürbeteig zubereiten", "Mit Käse, Zwiebel und gekochter Kartoffel füllen und backen"],
    },
    "Fish Pie": {
        "tr": ["Balığı sütte haşlayıp bezelyeyle karıştırın", "Üzerini patates püresi ve tereyağıyla kaplayıp fırında pişirin"],
        "de": ["Den Fisch in Milch pochieren und mit Erbsen mischen", "Mit Kartoffelpüree und Butter bedecken und backen"],
    },
    "Chicken and Leek Pie": {
        "tr": ["Tavuk ve pırasayı kremalı sosta pişirin", "Un ve tereyağından yapılan hamurla kapatıp fırında pişirin"],
        "de": ["Hähnchen und Lauch in einer Sahnesoße garen", "Mit einem Teig aus Mehl und Butter abdecken und backen"],
    },
    "Bubble and Squeak": {
        "tr": ["Patates püresini pişmiş lahana ve soğanla karıştırın", "Tereyağında iki tarafı da çıtır olana kadar kızartın"],
        "de": ["Kartoffelpüree mit gekochtem Kohl und Zwiebel mischen", "In Butter von beiden Seiten knusprig braten"],
    },
    "Scones": {
        "tr": ["Tereyağını un ve şekerle ovalayıp süt ekleyin", "Yuvarlak kesip kızarana kadar fırında pişirin"],
        "de": ["Butter mit Mehl und Zucker verreiben, dann Milch dazugeben", "Kreise ausstechen und goldbraun backen"],
    },
    "Apple Crumble": {
        "tr": ["Elmaları dilimleyip biraz şekerle fırın kabına koyun", "Un, tereyağı ve şekerden yapılan kırıntıyla kaplayıp fırında pişirin"],
        "de": ["Die Äpfel in Scheiben mit etwas Zucker in eine Form geben", "Mit Streuseln aus Mehl, Butter und Zucker bedecken und backen"],
    },
    "Banana Bread": {
        "tr": ["Muzları ezip yumurta, tereyağı ve şekerle karıştırın", "Unu ekleyip baton kalıbında fırında pişirin"],
        "de": ["Die Bananen zerdrücken und mit Ei, Butter und Zucker verrühren", "Das Mehl unterheben und in einer Kastenform backen"],
    },
    "Broccoli and Cheese Soup": {
        "tr": ["Brokoli, soğan ve patatesi suda pişirin", "Blenderdan geçirip peyniri çorbada eritin"],
        "de": ["Brokkoli, Zwiebel und Kartoffel in Wasser kochen", "Pürieren und den Käse in der Suppe schmelzen"],
    },
    "Chicken and Mushroom Pie": {
        "tr": ["Tavuk ve mantarları kremalı sosta pişirin", "Hamurla kapatıp fırında pişirin"],
        "de": ["Hähnchen und Pilze in einer Sahnesoße garen", "Mit Teig abdecken und backen"],
    },
    "Kedgeree": {
        "tr": ["Pirinci pişirip haşlanmış balığı didikleyin", "Kavrulmuş soğan, tereyağı ve doğranmış haşlanmış yumurtayla karıştırın"],
        "de": ["Den Reis kochen und den pochierten Fisch zerpflücken", "Mit angeschwitzter Zwiebel, Butter und gehacktem gekochtem Ei vermengen"],
    },
    "Cornish Pasty": {
        "tr": ["Un ve tereyağıyla hamur hazırlayın", "Et, patates ve soğanla doldurup katlayın ve fırında pişirin"],
        "de": ["Aus Mehl und Butter einen Teig zubereiten", "Mit Rindfleisch, Kartoffel und Zwiebel füllen, zuklappen und backen"],
    },
    "Beef Hotpot": {
        "tr": ["Et, soğan ve havucu tencereye dizin", "Üzerini dilimlenmiş patatesle kaplayıp fırında yavaşça pişirin"],
        "de": ["Rindfleisch, Zwiebel und Karotte in einen Topf schichten", "Mit Kartoffelscheiben bedecken und langsam im Ofen garen"],
    },
    "German Potato Salad": {
        "tr": ["Patatesleri haşlayıp dilimleyin", "Soğan, salatalık ve sirkeli sosla karıştırın"],
        "de": ["Die Kartoffeln kochen und in Scheiben schneiden", "Mit Zwiebel, Gurke und einem Essigdressing vermengen"],
    },
    "Potato Pancakes": {
        "tr": ["Patates ve soğanı rendeleyip yumurta ve unla karıştırın", "Yassı şekilde çıtır olana kadar kızartın"],
        "de": ["Kartoffeln und Zwiebel reiben und mit Ei und Mehl vermengen", "Flache Puffer knusprig braten"],
    },
    "Chicken Schnitzel": {
        "tr": ["Tavuğu inceltip un, yumurta ve galeta ununa bulayın", "Kızarana kadar kızartın"],
        "de": ["Das Hähnchen plattieren und in Mehl, Ei und Paniermehl wenden", "Goldbraun braten"],
    },
    "Cheese Spaetzle": {
        "tr": ["Un ve yumurtadan hamur yapıp kaynar suya bastırın", "Peynirle kat kat dizip tereyağında kızartılmış soğanla süsleyin"],
        "de": ["Aus Mehl und Eiern einen Teig machen und ins kochende Wasser drücken", "Mit Käse schichten und mit in Butter gerösteten Zwiebeln belegen"],
    },
    "Bratwurst with Sauerkraut": {
        "tr": ["Sosisleri kızartın", "Soğanla pişirilmiş lahana turşusuyla servis edin"],
        "de": ["Die Bratwürste braten", "Mit Sauerkraut servieren, das mit Zwiebel geschmort wurde"],
    },
    "Farmer's Breakfast": {
        "tr": ["Haşlanmış patates dilimlerini soğan ve sosisle kızartın", "Üzerine çırpılmış yumurta döküp pişirin"],
        "de": ["Gekochte Kartoffelscheiben mit Zwiebel und Wurst braten", "Verquirlte Eier darübergießen und stocken lassen"],
    },
    "German Red Cabbage": {
        "tr": ["Kırmızı lahana, elma ve soğanı doğrayın", "Biraz şeker ve sirkeyle kısık ateşte pişirin"],
        "de": ["Rotkohl, Apfel und Zwiebel schneiden", "Mit etwas Zucker und Essig langsam schmoren"],
    },
    "Goulash Soup": {
        "tr": ["Eti soğanla kavurun", "Biber, patates, domates ve suyu ekleyip kısık ateşte pişirin"],
        "de": ["Das Rindfleisch mit Zwiebel anbraten", "Paprika, Kartoffeln, Tomate und Wasser dazugeben und köcheln lassen"],
    },
    "German Lentil Stew": {
        "tr": ["Mercimeği havuç, patates ve pırasayla pişirin", "Dilimlenmiş sosisi ekleyip kısık ateşte pişirin"],
        "de": ["Die Linsen mit Karotte, Kartoffel und Lauch kochen", "Wurstscheiben dazugeben und köcheln lassen"],
    },
    "Pea Soup with Sausage": {
        "tr": ["Bezelye, patates ve havucu yumuşayana kadar pişirin", "Bir kısmını ezip dilimlenmiş sosisi ekleyin"],
        "de": ["Erbsen, Kartoffel und Karotte weich kochen", "Teilweise pürieren und Wurstscheiben dazugeben"],
    },
    "Tarte Flambee": {
        "tr": ["İnce bir hamur açıp üzerine krema sürün", "Soğanla kaplayıp çok sıcak fırında pişirin"],
        "de": ["Einen dünnen Teig ausrollen und mit Sahne bestreichen", "Mit Zwiebeln belegen und sehr heiß backen"],
    },
    "Apple Pancakes": {
        "tr": ["Un, yumurta ve sütten hamur yapın", "Tavada elma dilimleri ekleyip üzerine şeker serpin"],
        "de": ["Aus Mehl, Eiern und Milch einen Teig machen", "In der Pfanne Apfelscheiben dazugeben und mit Zucker bestreuen"],
    },
    "German Apple Cake": {
        "tr": ["Un, tereyağı, şeker ve yumurtayla kek hamuru yapın", "Üzerine elma dilimleri dizip fırında pişirin"],
        "de": ["Aus Mehl, Butter, Zucker und Eiern einen Rührteig machen", "Mit Apfelscheiben belegen und backen"],
    },
    "Kaiserschmarrn": {
        "tr": ["Tereyağında kalın bir krep pişirin", "Parçalara ayırıp üzerine şeker serpin"],
        "de": ["Einen dicken Pfannkuchen in Butter backen", "In Stücke reißen und mit Zucker bestreuen"],
    },
    "Pan-fried Fish with Butter Potatoes": {
        "tr": ["Patatesleri haşlayıp tereyağıyla harmanlayın", "Balığı kızartıp limonla servis edin"],
        "de": ["Die Kartoffeln kochen und in Butter schwenken", "Den Fisch braten und mit Zitrone servieren"],
    },
    "German Cabbage Rolls": {
        "tr": ["Lahana yapraklarını haşlayıp et, soğan, yumurta ve ekmekle doldurun", "Sarıp kızartın ve kısık ateşte pişirin"],
        "de": ["Kohlblätter blanchieren und mit Rindfleisch, Zwiebel, Ei und Brot füllen", "Aufrollen, anbraten und schmoren"],
    },
    "Meatballs in Cream Sauce": {
        "tr": ["Et, soğan, yumurta ve ekmekten köfte yapıp haşlayın", "Limonlu krema sosu hazırlayıp üzerine dökün"],
        "de": ["Aus Rindfleisch, Zwiebel, Ei und Brot Klopse formen und garziehen lassen", "Eine Sahnesoße mit Zitrone zubereiten und darübergeben"],
    },
    "Frikadellen": {
        "tr": ["Eti soğan, yumurta ve ıslatılmış ekmekle karıştırın", "Yassı köfteler yapıp kızartın"],
        "de": ["Das Rindfleisch mit Zwiebel, Ei und eingeweichtem Brot vermengen", "Flache Frikadellen formen und braten"],
    },
    "Cheese and Leek Soup": {
        "tr": ["Kıymayı soğan ve pırasayla kavurun", "Su ekleyip peyniri eritin ve kremayı karıştırın"],
        "de": ["Das Hackfleisch mit Zwiebel und Lauch anbraten", "Wasser dazugeben, den Käse schmelzen und die Sahne einrühren"],
    },
    "Creamy Mushrooms": {
        "tr": ["Mantarları ve soğanı tereyağında kızartın", "Kremayı ekleyip koyulaşana kadar pişirin"],
        "de": ["Pilze und Zwiebel in Butter braten", "Sahne dazugeben und sämig einkochen"],
    },
    "Peas and Carrots": {
        "tr": ["Havuç ve bezelyeyi az suda pişirin", "Tereyağı ve bir tutam şekerle parlatın"],
        "de": ["Möhren und Erbsen in wenig Wasser garen", "Mit Butter und einer Prise Zucker glasieren"],
    },
    "German Potato Soup": {
        "tr": ["Patates, havuç, pırasa ve soğanı suda pişirin", "Bir kısmını ezip dilimlenmiş sosisi ekleyin"],
        "de": ["Kartoffeln, Karotte, Lauch und Zwiebel in Wasser kochen", "Teilweise zerstampfen und Wurstscheiben dazugeben"],
    },
    "Bread Dumplings": {
        "tr": ["Ekmeği sütte ıslatıp yumurta ve tereyağında kavrulmuş soğanla karıştırın", "Köfte şekli verip suda haşlayın"],
        "de": ["Das Brot in Milch einweichen und mit Ei und in Butter angeschwitzter Zwiebel vermengen", "Zu Knödeln formen und in Wasser garziehen lassen"],
    },
    "Strammer Max": {
        "tr": ["Tereyağında yumurta kızartın", "Tereyağlı bir dilim ekmeğin üzerine koyun"],
        "de": ["Ein Spiegelei in Butter braten", "Auf eine gebutterte Brotscheibe legen"],
    },
}


def translate_steps(recipe_name: str, steps: list[str]) -> list[str]:
    """Tarif adımlarını mevcut dile çevirir; çeviri yoksa veya adım sayısı tutmazsa adımlar aynen döner."""
    translated = RECIPE_STEPS.get(recipe_name or "", {}).get(get_language())
    if not translated or len(translated) != len(steps or []):
        return steps
    return translated


def translate_event_type(event_type: str) -> str:
    """'used'/'wasted' kodunu ekranda gösterilecek metne çevirir."""
    if event_type in ("used", "wasted"):
        return t(f"event_{event_type}")
    return event_type


__all__ = [
    "t", "set_language", "get_language",
    "translate_ingredient", "translate_ingredients",
    "translate_unit", "translate_units", "UNIT_VALUES",
    "translate_reason", "translate_event_type", "REASON_VALUES",
    "translate_source", "ingredient_key", "translate_recipe",
    "translate_steps",
]