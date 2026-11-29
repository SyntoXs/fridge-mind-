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


def translate_ingredient(name: str) -> str:
    """Malzeme adını mevcut dile çevirir."""
    if not name:
        return name
    lang = get_language()
    dictionary = INGREDIENT_DICTS.get(lang, INGREDIENT_EN)
    return dictionary.get(name.lower().strip(), name)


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