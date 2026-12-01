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
    "tab_preferences": {"tr": "Profilim", "en": "My profile", "de": "Mein Profil"},
    "preferences_header": {"tr": "Profilim", "en": "My profile", "de": "Mein Profil"},
    "preferences_section": {"tr": "Tercihler", "en": "Preferences", "de": "Vorlieben"},
    "profile_name_label": {"tr": "Adın", "en": "Your name", "de": "Dein Name"},
    "profile_name_hint": {"tr": "Adın yalnız bu oturumda kullanılır ve kaydedilmez; program her açıldığında yeniden sorulur. Giriş ya da şifre yok.",
                          "en": "Your name is used only in this session and is not saved; it is asked again each time the app starts. No login or password.",
                          "de": "Dein Name gilt nur in dieser Sitzung und wird nicht gespeichert; er wird bei jedem Start erneut abgefragt. Keine Anmeldung, kein Passwort."},
    "profile_save": {"tr": "Adı güncelle", "en": "Update name", "de": "Namen ändern"},
    "profile_saved": {"tr": "Adın güncellendi.", "en": "Your name was updated.", "de": "Dein Name wurde geändert."},
    "hello_name": {"tr": "Merhaba, {name}!", "en": "Hello, {name}!", "de": "Hallo, {name}!"},
    "hello_anon": {"tr": "Merhaba!", "en": "Hello!", "de": "Hallo!"},
    "onboard_title": {"tr": "Profilini oluştur", "en": "Create your profile", "de": "Profil erstellen"},
    "onboard_intro": {"tr": "Adını, nasıl beslendiğini ve alerjilerini söyle; uygulama seni adınla karşılasın ve tarifleri buna göre önersin.",
                      "en": "Tell us your name, how you eat and your allergies, so the app greets you by name and suggests matching recipes.",
                      "de": "Sag uns deinen Namen, wie du dich ernährst und deine Allergien, damit die App dich begrüßt und passende Rezepte vorschlägt."},
    "onboard_allergies": {"tr": "Alerjin var mı?", "en": "Any allergies?", "de": "Hast du Allergien?"},
    "onboard_allergies_help": {"tr": "Seçtiklerini içeren tarifler her zaman gizlenir. Başka bir alerjiyi Profilim sayfasından ekleyebilirsin.",
                               "en": "Recipes containing these are always hidden. You can add other allergies on the My profile page.",
                               "de": "Rezepte damit werden immer ausgeblendet. Weitere Allergien kannst du auf der Seite Mein Profil eintragen."},
    "onboard_start": {"tr": "Kaydet ve başla", "en": "Save and start", "de": "Speichern und starten"},
    "onboard_skip": {"tr": "Şimdilik atla", "en": "Skip for now", "de": "Jetzt überspringen"},
    "onboard_later": {"tr": "Adın yalnız bu oturumda kullanılır, kaydedilmez. Diyet ve alerjiler kaydedilir; hepsini ve kişi sayısını sol menüdeki Profilim sayfasından değiştirebilirsin.",
                      "en": "Your name is used only in this session and is not saved. Diet and allergies are saved; you can change them and the number of servings on the My profile page.",
                      "de": "Dein Name gilt nur in dieser Sitzung und wird nicht gespeichert. Ernährung und Allergien werden gespeichert; sie und die Personenzahl lassen sich auf der Seite Mein Profil ändern."},
    "onboard_name_required": {"tr": "Adını yaz ya da \"Şimdilik atla\"ya bas.",
                              "en": "Enter your name or press \"Skip for now\".",
                              "de": "Gib deinen Namen ein oder drücke \"Jetzt überspringen\"."},
    "onboard_done": {"tr": "Profilin oluşturuldu. Hoş geldin, {name}!", "en": "Your profile is ready. Welcome, {name}!",
                     "de": "Dein Profil ist erstellt. Willkommen, {name}!"},
    "kitchen_report": {"tr": "Mutfak karnem", "en": "My kitchen report", "de": "Mein Küchenbericht"},
    "stat_cooked": {"tr": "Pişirilen tarif", "en": "Recipes cooked", "de": "Gekochte Rezepte"},
    "stat_top_recipe": {"tr": "En çok pişirilen", "en": "Cooked most", "de": "Am häufigsten gekocht"},
    "times_n": {"tr": "{n} kez", "en": "{n}×", "de": "{n}-mal"},
    "stat_favorites": {"tr": "Favori tarif", "en": "Favourite recipes", "de": "Lieblingsrezepte"},
    "stat_wasted_30": {"tr": "Son 30 günde israf", "en": "Waste in the last 30 days", "de": "Abfall in den letzten 30 Tagen"},
    "preferences_intro": {
        "tr": "Adın, mutfak özetin ve tarif önerilerini süzen tercihlerin.",
        "en": "Your name, your kitchen summary and the preferences that filter recipe suggestions.",
        "de": "Dein Name, dein Küchenüberblick und die Vorlieben, nach denen Rezepte gefiltert werden.",
    },
    "field_diet": {"tr": "Diyet", "en": "Diet", "de": "Ernährungsweise"},
    "field_servings": {"tr": "Kişi sayısı", "en": "Servings", "de": "Personen"},
    "diet_hepsi": {"tr": "Hepsi", "en": "Everything", "de": "Alles"},
    "diet_vejetaryen": {"tr": "Vejetaryen", "en": "Vegetarian", "de": "Vegetarisch"},
    "diet_vegan": {"tr": "Vegan", "en": "Vegan", "de": "Vegan"},
    "diet_pesketaryen": {"tr": "Pesketaryen", "en": "Pescatarian", "de": "Pescetarisch"},
    "servings_help": {
        "tr": "\"Bunu pişirdim\" penceresi bu kişi sayısıyla açılır; envanterden düşülecek miktarlar buna göre ölçeklenir (tarifler 2 kişiliktir).",
        "en": "The \"I cooked this\" dialog opens with this number of servings; the amounts deducted from the inventory are scaled to it (recipes are for 2).",
        "de": "Der Dialog \"Habe ich gekocht\" öffnet sich mit dieser Personenzahl; die vom Inventar abgezogenen Mengen werden entsprechend skaliert (Rezepte sind für 2 Personen).",
    },
    "save_preferences": {"tr": "Kaydet", "en": "Save", "de": "Speichern"},
    "preferences_saved": {"tr": "Tercihler kaydedildi.", "en": "Preferences saved.",
                          "de": "Vorlieben gespeichert."},
    "allergies_section": {"tr": "Alerjiler", "en": "Allergies", "de": "Allergien"},
    "dislikes_section": {"tr": "Sevmediğim malzemeler", "en": "Disliked ingredients",
                         "de": "Unbeliebte Zutaten"},
    "allergies_help": {
        "tr": "Alerjen içeren tarifler her zaman gizlenir. Gruplar da yazılabilir: \"süt ürünleri\", \"gluten\", \"et\", \"balık\".",
        "en": "Recipes containing an allergen are always hidden. Groups also work: \"dairy\", \"gluten\", \"meat\", \"fish\".",
        "de": "Rezepte mit Allergenen werden immer ausgeblendet. Auch Gruppen sind möglich: \"Milchprodukte\", \"Gluten\", \"Fleisch\", \"Fisch\".",
    },
    "dislikes_help": {
        "tr": "Bu malzemeleri içeren tarifler gizlenir; tarif sayfasından yine gösterebilirsin.",
        "en": "Recipes with these ingredients are hidden; you can still show them on the recipes page.",
        "de": "Rezepte mit diesen Zutaten werden ausgeblendet; auf der Rezeptseite kannst du sie anzeigen.",
    },
    "add_button": {"tr": "Ekle", "en": "Add", "de": "Hinzufügen"},
    "remove_button": {"tr": "Sil", "en": "Remove", "de": "Entfernen"},
    "list_empty": {"tr": "Liste boş.", "en": "The list is empty.", "de": "Die Liste ist leer."},
    "preferences_error": {"tr": "Tercihler okunamadı", "en": "Preferences could not be loaded",
                          "de": "Vorlieben konnten nicht geladen werden"},
    "hidden_by_preferences": {
        "tr": "Tercihlerine göre {n} tarif gizlendi.",
        "en": "{n} recipes hidden based on your preferences.",
        "de": "{n} Rezepte wurden aufgrund deiner Vorlieben ausgeblendet.",
    },
    "hidden_by_preferences_one": {
        "tr": "Tercihlerine göre 1 tarif gizlendi.",
        "en": "1 recipe hidden based on your preferences.",
        "de": "1 Rezept wurde aufgrund deiner Vorlieben ausgeblendet.",
    },
    "show_disliked": {"tr": "Sevmediklerimi de göster", "en": "Also show disliked ingredients",
                      "de": "Unbeliebte Zutaten auch anzeigen"},
    "all_hidden_by_preferences": {
        "tr": "Uygun tariflerin hepsi tercihlerin nedeniyle gizlendi.",
        "en": "All matching recipes are hidden by your preferences.",
        "de": "Alle passenden Rezepte sind durch deine Vorlieben ausgeblendet.",
    },
    "tab_cooked": {"tr": "Pişirdiklerim", "en": "Cooked", "de": "Gekocht"},
    # Sayfa başlığı kartının alt satırı
    "photo_page_intro": {"tr": "Buzdolabı fotoğrafı ya da market fişi yükle; bulunan malzemeleri onaylayıp envantere ekle.",
                         "en": "Upload a fridge photo or a receipt, confirm what was found and add it to your inventory.",
                         "de": "Lade ein Kühlschrankfoto oder einen Kassenbon hoch, bestätige die Funde und füge sie dem Inventar hinzu."},
    "inventory_intro": {"tr": "Elindeki malzemeler, miktarları ve son kullanma tarihleri.",
                        "en": "Your ingredients, their quantities and expiry dates.",
                        "de": "Deine Zutaten mit Mengen und Haltbarkeitsdaten."},
    "recipes_intro": {"tr": "Eldeki malzemelere göre tarifler; önce eksiği en az olanlar.",
                      "en": "Recipes for what you have; those with the fewest missing ingredients first.",
                      "de": "Rezepte für deine Vorräte; die mit den wenigsten fehlenden Zutaten zuerst."},
    "cooked_intro": {"tr": "Favori tariflerin ve pişirme geçmişin.", "en": "Your favourite recipes and cooking history.",
                     "de": "Deine Lieblingsrezepte und dein Kochverlauf."},
    "analytics_intro": {"tr": "Tüketim, israf ve pişirme alışkanlıklarının özeti.",
                        "en": "A summary of your consumption, waste and cooking habits.",
                        "de": "Überblick über Verbrauch, Abfall und Kochgewohnheiten."},
    # Sol menüdeki envanter özeti ve Envanter sayfasındaki özet kartları
    "demo_badge": {"tr": "Demo verisi", "en": "Demo data", "de": "Demodaten"},
    "fridge_status": {"tr": "Buzdolabım", "en": "My fridge", "de": "Mein Kühlschrank"},
    "fridge_status_legend": {"tr": "ürün · 3 günde dolacak · tarihi geçmiş",
                             "en": "items · expiring in 3 days · expired",
                             "de": "Artikel · läuft in 3 Tagen ab · abgelaufen"},
    "kpi_items": {"tr": "Ürün", "en": "Items", "de": "Artikel"},
    "kpi_expiring": {"tr": "3 gün içinde dolacak", "en": "Expiring in 3 days", "de": "Läuft in 3 Tagen ab"},
    "kpi_expired": {"tr": "Tarihi geçmiş", "en": "Expired", "de": "Abgelaufen"},
    "kpi_no_date": {"tr": "Tarihsiz", "en": "No date", "de": "Ohne Datum"},
    "cook_button": {"tr": "Bunu pişirdim", "en": "I cooked this", "de": "Habe ich gekocht"},
    "favorite_add": {"tr": "☆ Favorilere ekle", "en": "☆ Add to favorites", "de": "☆ Zu Favoriten"},
    "favorite_remove": {"tr": "★ Favorilerden çıkar", "en": "★ Remove from favorites", "de": "★ Aus Favoriten entfernen"},
    "cook_dialog_title": {"tr": "Pişirmeyi onayla", "en": "Confirm cooking", "de": "Kochen bestätigen"},
    "cook_dialog_intro": {"tr": "Onaylarsan bu miktarlar envanterden düşülecek.", "en": "If you confirm, these amounts will be deducted from the inventory.", "de": "Wenn du bestätigst, werden diese Mengen vom Inventar abgezogen."},
    "col_required": {"tr": "Gereken", "en": "Required", "de": "Benötigt"},
    "col_in_stock": {"tr": "Envanterde", "en": "In stock", "de": "Vorrätig"},
    "col_to_deduct": {"tr": "Düşülecek", "en": "To deduct", "de": "Wird abgezogen"},
    "col_status": {"tr": "Durum", "en": "Status", "de": "Status"},
    "status_enough": {"tr": "Yeterli", "en": "Enough", "de": "Ausreichend"},
    "status_not_enough": {"tr": "Yetersiz", "en": "Not enough", "de": "Nicht genug"},
    "cook_insufficient": {"tr": "Bazı malzemeler envanterde yetersiz. \"Eksiklere rağmen pişirdim\" ile yalnız eldeki kadarı düşülür.", "en": "Some ingredients are not enough in the inventory. \"I cooked it anyway\" deducts only what is available.", "de": "Einige Zutaten reichen im Inventar nicht. \"Trotzdem gekocht\" zieht nur den vorhandenen Bestand ab."},
    "confirm_button": {"tr": "Onayla", "en": "Confirm", "de": "Bestätigen"},
    "cook_anyway": {"tr": "Eksiklere rağmen pişirdim", "en": "I cooked it anyway", "de": "Trotzdem gekocht"},
    "cancel_button": {"tr": "Vazgeç", "en": "Cancel", "de": "Abbrechen"},
    "cooked_success": {"tr": "\"{name}\" pişirildi; malzemeler envanterden düşüldü.", "en": "\"{name}\" cooked; ingredients were deducted from the inventory.", "de": "\"{name}\" gekocht; die Zutaten wurden vom Inventar abgezogen."},
    "undo_button": {"tr": "Geri al", "en": "Undo", "de": "Rückgängig"},
    "cook_undone": {"tr": "Pişirme geri alındı; malzemeler envantere geri eklendi.", "en": "Cooking undone; ingredients were added back to the inventory.", "de": "Kochen rückgängig gemacht; die Zutaten sind wieder im Inventar."},
    "favorites_tab": {"tr": "Favoriler", "en": "Favorites", "de": "Favoriten"},
    "history_tab": {"tr": "Geçmiş", "en": "History", "de": "Verlauf"},
    "no_favorites": {"tr": "Henüz favori tarif yok. Tarif önerilerinde ☆ ile ekleyebilirsin.", "en": "No favorite recipes yet. Add them with ☆ on the recipes page.", "de": "Noch keine Lieblingsrezepte. Füge sie bei den Rezeptvorschlägen mit ☆ hinzu."},
    "no_history": {"tr": "Bu dönemde pişirme kaydı yok.", "en": "No cooking records in this period.", "de": "Keine Kocheinträge in diesem Zeitraum."},
    "cook_again": {"tr": "Tekrar pişir", "en": "Cook again", "de": "Nochmal kochen"},
    "cook_now": {"tr": "Pişir", "en": "Cook", "de": "Kochen"},
    "remove_favorite": {"tr": "Favoriden çıkar", "en": "Remove", "de": "Entfernen"},
    "history_filter": {"tr": "Dönem", "en": "Period", "de": "Zeitraum"},
    "last_7_days": {"tr": "Son 7 gün", "en": "Last 7 days", "de": "Letzte 7 Tage"},
    "last_30_days": {"tr": "Son 30 gün", "en": "Last 30 days", "de": "Letzte 30 Tage"},
    "all_time": {"tr": "Tümü", "en": "All", "de": "Alle"},
    "servings_n": {"tr": "{n} kişilik", "en": "{n} servings", "de": "{n} Portionen"},
    "cooking_section": {"tr": "Pişirme", "en": "Cooking", "de": "Kochen"},
    "most_cooked_title": {"tr": "En çok pişirilen 5 tarif", "en": "Top 5 cooked recipes", "de": "Die 5 meistgekochten Rezepte"},
    "cooks_per_week_title": {"tr": "Haftalık pişirme sayısı", "en": "Cooking per week", "de": "Kochvorgänge pro Woche"},
    "col_times_cooked": {"tr": "Pişirme sayısı", "en": "Times cooked", "de": "Mal gekocht"},
    "col_week": {"tr": "Hafta", "en": "Week", "de": "Woche"},
    "col_recipe": {"tr": "Tarif", "en": "Recipe", "de": "Rezept"},
    "no_cooking_records": {"tr": "Henüz pişirme kaydı yok.", "en": "No cooking records yet.", "de": "Noch keine Kocheinträge."},
    "recipe_not_found": {"tr": "Bu tarif artık tarif listesinde yok.", "en": "This recipe is no longer in the recipe list.", "de": "Dieses Rezept ist nicht mehr in der Rezeptliste."},
    "history_error": {"tr": "Pişirme geçmişi okunamadı", "en": "Cooking history could not be loaded", "de": "Kochverlauf konnte nicht geladen werden"},
    "all_ingredients": {"tr": "Tüm malzemeler", "en": "All ingredients", "de": "Alle Zutaten"},
    "period_count_hint": {
        "tr": "Farklı malzemelerin miktarları toplanamayacağı için olay sayısı gösteriliyor. Miktarı görmek için bir malzeme seç.",
        "en": "Quantities of different ingredients can't be added up, so the number of events is shown. Pick an ingredient to see its quantity.",
        "de": "Mengen verschiedener Zutaten lassen sich nicht addieren, daher wird die Anzahl der Ereignisse angezeigt. Wähle eine Zutat, um ihre Menge zu sehen.",
    },
    "photo_page_header": {"tr": "Fotoğraf veya fiş yükle", "en": "Upload a photo or receipt",
                          "de": "Foto oder Kassenbon hochladen"},
    "no_detection_receipt_hint": {
        "tr": "Market fişi yüklediysen \"Market fişi\" sekmesini kullan; bu sekme buzdolabı fotoğrafındaki ürünleri tanır.",
        "en": "If you uploaded a grocery receipt, use the \"Grocery receipt\" tab; this tab recognizes items in a fridge photo.",
        "de": "Wenn du einen Kassenbon hochgeladen hast, nutze den Tab \"Kassenbon\"; dieser Tab erkennt Lebensmittel auf einem Kühlschrankfoto.",
    },
    "source_fridge": {"tr": "Buzdolabı fotoğrafı", "en": "Fridge photo", "de": "Kühlschrankfoto"},
    "source_receipt": {"tr": "Market fişi", "en": "Grocery receipt", "de": "Kassenbon"},
    "receipt_uploader_label": {"tr": "Market fişinin fotoğrafını yükle", "en": "Upload a photo of your grocery receipt", "de": "Foto des Kassenbons hochladen"},
    "btn_read_receipt": {"tr": "Fişi oku", "en": "Read receipt", "de": "Kassenbon lesen"},
    "receipt_reading": {"tr": "Fiş okunuyor… İlk kullanımda okuma modeli indirilebilir.", "en": "Reading the receipt… The reading model may be downloaded on first use.", "de": "Kassenbon wird gelesen… Beim ersten Mal wird ggf. das Lesemodell heruntergeladen."},
    "receipt_found_header": {"tr": "Fişte bulunan malzemeler", "en": "Ingredients found on the receipt", "de": "Auf dem Kassenbon gefundene Zutaten"},
    "receipt_hint": {"tr": "Miktar ve birimler fişten okundu; kontrol edip gerekirse düzelt. Envantere yalnız onayladıkların eklenir.", "en": "Quantities and units were read from the receipt; check and correct them if needed. Only the ones you confirm are added to the inventory.", "de": "Mengen und Einheiten wurden vom Kassenbon gelesen; prüfe und korrigiere sie bei Bedarf. Nur bestätigte Zutaten werden ins Inventar übernommen."},
    "receipt_line": {"tr": "Fiş satırı", "en": "Receipt line", "de": "Bonzeile"},
    "match_score": {"tr": "Eşleşme", "en": "Match", "de": "Übereinstimmung"},
    "receipt_unknown": {"tr": "Tanınmayan satırlar", "en": "Unrecognized lines", "de": "Nicht erkannte Zeilen"},
    "receipt_unknown_hint": {"tr": "Bu satırlar bilinen bir malzemeyle eşleşmedi (gıda dışı ürün, kısaltma ya da okunamayan yazı olabilir). Gerekirse aşağıdan elle ekleyebilirsin.", "en": "These lines did not match a known ingredient (non-food item, abbreviation or unreadable text). You can add them manually below if needed.", "de": "Diese Zeilen passten zu keiner bekannten Zutat (Non-Food, Abkürzung oder unleserlich). Bei Bedarf unten manuell hinzufügen."},
    "receipt_no_items": {"tr": "Fişte tanınan bir malzeme bulunamadı. Fotoğrafın net ve fişin düz olduğundan emin ol ya da malzemeleri elle ekle.", "en": "No known ingredients were found on the receipt. Make sure the photo is sharp and the receipt is flat, or add the ingredients manually.", "de": "Auf dem Kassenbon wurde keine bekannte Zutat gefunden. Achte auf ein scharfes Foto und einen glatten Bon oder füge die Zutaten manuell hinzu."},
    "receipt_unavailable": {"tr": "Fiş okuma kullanılamıyor: EasyOCR kurulu değil. Kurmak için: python -m pip install -r requirements.txt", "en": "Receipt reading is unavailable: EasyOCR is not installed. To install: python -m pip install -r requirements.txt", "de": "Kassenbon-Lesen ist nicht verfügbar: EasyOCR ist nicht installiert. Installation: python -m pip install -r requirements.txt"},
    "receipt_image_error": {"tr": "Fiş görüntüsü açılamadı. Lütfen başka bir fotoğraf seç.", "en": "The receipt image could not be opened. Please choose another photo.", "de": "Das Bild des Kassenbons konnte nicht geöffnet werden. Bitte wähle ein anderes Foto."},
    "receipt_read_first": {"tr": "Fişteki malzemeleri görmek için \"Fişi oku\"ya bas.", "en": "Press \"Read receipt\" to see the ingredients on the receipt.", "de": "Drücke \"Kassenbon lesen\", um die Zutaten zu sehen."},
    "receipt_already_saved": {"tr": "Bu fişin malzemeleri daha önce kaydedildi; aynı fiş ikinci kez eklenmez.", "en": "This receipt's ingredients were already saved; the same receipt is not added twice.", "de": "Die Zutaten dieses Kassenbons wurden bereits gespeichert; derselbe Bon wird nicht doppelt hinzugefügt."},
    "col_status_expiry": {"tr": "Durum", "en": "Status", "de": "Status"},
    "status_expired": {"tr": "Tarihi geçti ({n} gün önce)", "en": "Expired ({n} days ago)", "de": "Abgelaufen (vor {n} Tagen)"},
    "status_expired_one": {"tr": "Tarihi geçti (1 gün önce)", "en": "Expired (1 day ago)", "de": "Abgelaufen (vor 1 Tag)"},
    "status_today": {"tr": "Bugün son gün", "en": "Last day today", "de": "Heute letzter Tag"},
    "status_days_left": {"tr": "{n} gün kaldı", "en": "{n} days left", "de": "Noch {n} Tage"},
    "status_days_left_one": {"tr": "1 gün kaldı", "en": "1 day left", "de": "Noch 1 Tag"},
    "error_duplicate_item": {"tr": "Aynı ad, birim ve son kullanma tarihine sahip başka bir kayıt var. Miktarı o kayıtta güncelleyebilirsin.", "en": "Another item with the same name, unit and expiry date already exists. You can update the quantity on that item.", "de": "Es gibt bereits einen Eintrag mit gleichem Namen, gleicher Einheit und gleichem Ablaufdatum. Du kannst die Menge dort ändern."},
    "error_invalid_date": {"tr": "Geçersiz tarih.", "en": "Invalid date.", "de": "Ungültiges Datum."},
    "error_invalid_unit": {"tr": "Geçersiz birim.", "en": "Invalid unit.", "de": "Ungültige Einheit."},
    "card_all_available": {"tr": "hepsi var", "en": "all in stock", "de": "alles vorrätig"},
    "card_short": {"tr": "{n} eksik/yetersiz", "en": "{n} missing/short", "de": "{n} fehlt/zu wenig"},
    "cooked_partial": {"tr": "Eksiklere rağmen pişirildi; tam düşülemeyen: {items}",
                       "en": "Cooked despite missing items; not fully deducted: {items}",
                       "de": "Trotz fehlender Zutaten gekocht; nicht vollständig abgezogen: {items}"},
    "pref_no_match": {"tr": "\"{name}\" hiçbir tarifte geçmiyor; bu adla gizlenecek tarif yok. Yazımı kontrol et (ör. \"yumurta\", \"süt ürünleri\", \"gluten\").",
                      "en": "\"{name}\" does not appear in any recipe, so no recipe is hidden for it. Check the spelling (e.g. \"egg\", \"dairy\", \"gluten\").",
                      "de": "\"{name}\" kommt in keinem Rezept vor, daher wird kein Rezept ausgeblendet. Schreibweise prüfen (z. B. \"Ei\", \"Milchprodukte\", \"Gluten\")."},
    "pref_not_in_recipes": {"tr": "tariflerde geçmiyor", "en": "not in any recipe", "de": "in keinem Rezept"},
    "pref_already_listed": {"tr": "\"{name}\" zaten listede.", "en": "\"{name}\" is already on the list.",
                            "de": "\"{name}\" ist bereits in der Liste."},
    "pref_already_allergy": {"tr": "\"{name}\" alerjilerinde var; bu tarifler zaten her zaman gizleniyor.",
                             "en": "\"{name}\" is in your allergies; those recipes are always hidden already.",
                             "de": "\"{name}\" steht bei deinen Allergien; diese Rezepte sind bereits immer ausgeblendet."},
    "stock_not_in_recipes": {"tr": "\"{name}\" hiçbir tarifte geçmiyor; tarif önerilerinde kullanılmayacak. Yazımı kontrol et (ör. \"domates\").",
                             "en": "\"{name}\" does not appear in any recipe, so recipe suggestions will not use it. Check the spelling (e.g. \"tomato\").",
                             "de": "\"{name}\" kommt in keinem Rezept vor und wird für Rezeptvorschläge nicht verwendet. Schreibweise prüfen (z. B. \"Tomate\")."},
    "stock_expired": {"tr": "envanterdekinin tarihi geçmiş", "en": "the stock is past its expiry date",
                      "de": "der Vorrat ist abgelaufen"},
    "recipes_summary": {"tr": "{total} tarif bulundu · {complete} tanesi için bütün malzemeler var", "en": "{total} recipes found · {complete} with all ingredients", "de": "{total} Rezepte gefunden · {complete} mit allen Zutaten"},
    "recipe_filter": {"tr": "Göster", "en": "Show", "de": "Anzeigen"},
    "recipe_filter_all": {"tr": "Hepsi", "en": "All", "de": "Alle"},
    "recipe_filter_complete": {"tr": "Eksiksiz", "en": "Complete", "de": "Vollständig"},
    "recipe_filter_max1": {"tr": "En fazla 1 eksik", "en": "At most 1 missing", "de": "Höchstens 1 fehlt"},
    "recipe_filter_empty": {"tr": "Bu filtreye uyan tarif yok.", "en": "No recipes match this filter.", "de": "Keine Rezepte für diesen Filter."},
    "show_more": {"tr": "Daha fazla göster ({n} tarif daha)", "en": "Show more ({n} more recipes)", "de": "Mehr anzeigen ({n} weitere Rezepte)"},
    "ingredients_for": {"tr": "Malzemeler ({n} kişilik)", "en": "Ingredients ({n} servings)", "de": "Zutaten ({n} Personen)"},
    "have_only": {"tr": "envanterde {amount}", "en": "in stock: {amount}", "de": "vorrätig: {amount}"},
    "unit_mismatch": {"tr": "birim uyuşmuyor (envanterde {units})", "en": "unit mismatch (in inventory: {units})", "de": "Einheit passt nicht (im Inventar: {units})"},
    "not_in_stock": {"tr": "envanterde yok", "en": "not in stock", "de": "nicht vorrätig"},
    "some_insufficient": {"tr": "Eksik ya da yetersiz: {items}", "en": "Missing or not enough: {items}", "de": "Fehlt oder reicht nicht: {items}"},
    "uses_expiring": {"tr": "Yakında dolacak malzemeyi kullanıyor:", "en": "Uses ingredients expiring soon:", "de": "Verwendet bald ablaufende Zutaten:"},
    "day_today": {"tr": "bugün", "en": "today", "de": "heute"},
    "day_tomorrow": {"tr": "yarın", "en": "tomorrow", "de": "morgen"},
    "day_in_n": {"tr": "{n} gün içinde", "en": "in {n} days", "de": "in {n} Tagen"},
    "priority_help": {"tr": "Sıralama: önce eksiği en az olan tarif; eşitlikte öncelik puanı (eşleşme oranı + 0,1 × 3 gün içinde dolacak eşleşen malzeme sayısı); sonra kısa hazırlama süresi.", "en": "Ranking: fewest missing ingredients first; ties by priority score (match ratio + 0.1 × matched ingredients expiring within 3 days); then shorter preparation time.", "de": "Reihenfolge: zuerst die wenigsten fehlenden Zutaten; bei Gleichstand Prioritätswert (Übereinstimmung + 0,1 × passende Zutaten, die in 3 Tagen ablaufen); dann kürzere Zubereitungszeit."},
    "fav_ready": {"tr": "Bütün malzemeler var", "en": "All ingredients available", "de": "Alle Zutaten vorrätig"},
    "fav_missing": {"tr": "Eksik: {items}", "en": "Missing: {items}", "de": "Fehlt: {items}"},
    "deducted": {"tr": "Düşülenler: {items}", "en": "Deducted: {items}", "de": "Abgezogen: {items}"},
    "nothing_deducted": {"tr": "Envanterden bir şey düşülmedi", "en": "Nothing was deducted from the inventory", "de": "Nichts wurde vom Inventar abgezogen"},
    "show_more_history": {"tr": "Daha fazla göster ({n} kayıt daha)", "en": "Show more ({n} more entries)", "de": "Mehr anzeigen ({n} weitere Einträge)"},
    "allergen_contains": {"tr": "Alerjen içeriyor: {items}", "en": "Contains allergens: {items}", "de": "Enthält Allergene: {items}"},
    "allergen_dialog_warning": {"tr": "Dikkat: bu tarif alerjilerinde olan malzeme içeriyor: {items}. Bu yüzden tarif önerilerinde gizleniyor.", "en": "Warning: this recipe contains ingredients from your allergies: {items}. That is why it is hidden from recipe suggestions.", "de": "Achtung: Dieses Rezept enthält Zutaten aus deinen Allergien: {items}. Deshalb wird es bei den Rezeptvorschlägen ausgeblendet."},
    "week_of": {
        "tr": "{date} haftası",
        "en": "Week of {date}",
        "de": "Woche ab {date}",
    },
    "no_consumption_record": {
        "tr": "Tüketim kaydı yok.",
        "en": "No consumption records.",
        "de": "Keine Verbrauchseinträge.",
    },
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
    "model_limits_hint": {
        "tr": "Görüntü tanıma modeli bir prototip: bazı ürünleri hiç bulamayabilir ya da başka bir ürünle karıştırabilir. Her satırı fotoğrafla karşılaştır; listede olmayanları aşağıdan elle ya da \"Market fişi\" sekmesinden ekle.",
        "en": "The image recognition model is a prototype: it may miss some items or confuse them with others. Check each row against the photo; add missing items manually below or via the \"Grocery receipt\" tab.",
        "de": "Das Bilderkennungsmodell ist ein Prototyp: Es kann manche Lebensmittel übersehen oder verwechseln. Prüfe jede Zeile anhand des Fotos; fehlende Zutaten unten manuell oder über den Tab \"Kassenbon\" hinzufügen.",
    },
    "weak_class_warning": {
        "tr": "Model bu malzemede sık yanılıyor; fotoğrafla karşılaştırıp adını kontrol et.",
        "en": "The model often gets this ingredient wrong; compare with the photo and check the name.",
        "de": "Das Modell irrt sich bei dieser Zutat oft; mit dem Foto vergleichen und den Namen prüfen.",
    },
    "low_confidence_warning": {
        "tr": "Düşük güven: model bu tespitten emin değil.",
        "en": "Low confidence: the model is unsure about this detection.",
        "de": "Geringe Sicherheit: Das Modell ist bei dieser Erkennung unsicher.",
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
    "de": {"hackfleisch": "beef", "bohne": "bean", "erbse": "pea", "äpfel": "apple", "möhre": "carrot",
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
    found = _lookup_ingredient(folded, lang)
    if found:
        return found
    # Çoğul ve çekimli yazım: "Tomaten" → "Tomate", "domatesler" → "domates", "eggs" → "egg".
    # Ek yalnız kalan kök bilinen bir adsa atılır (yanlış eşleşme olmasın).
    for suffix in _PLURAL_SUFFIXES:
        stem = folded[: -len(suffix)]
        if folded.endswith(suffix) and len(stem) >= 2:
            found = _lookup_ingredient(stem, lang)
            if found:
                return found
    return folded


_PLURAL_SUFFIXES = ("ler", "lar", "es", "en", "er", "s", "n", "e")


def _lookup_ingredient(folded: str, lang: str):
    order = [lang] + [code for code in ("en", "tr", "de") if code != lang]
    for code in order:
        for key, label in INGREDIENT_DICTS[code].items():
            if _fold(label, code) == folded or _fold(label, lang) == folded:
                return key
        synonym = INGREDIENT_SYNONYMS.get(code, {}).get(folded)
        if synonym:
            return synonym
    return None


# Tercihlerdeki grup anahtarlarının ekrandaki adları (preferences.GROUP_KEYS)
PREFERENCE_GROUP_LABELS = {
    "meat": {"tr": "et", "en": "meat", "de": "Fleisch"},
    "dairy": {"tr": "süt ürünleri", "en": "dairy", "de": "Milchprodukte"},
    "gluten": {"tr": "gluten", "en": "gluten", "de": "Gluten"},
    "fish": {"tr": "balık", "en": "fish", "de": "Fisch"},
}


def translate_preference(name: str) -> str:
    """Tercih listesindeki ad: grup anahtarı ("dairy") ya da malzeme; seçili dilde."""
    labels = PREFERENCE_GROUP_LABELS.get(name)
    if labels:
        return labels.get(get_language(), labels["en"])
    return translate_ingredient(name)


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
        "tr": ["Biberleri ve domatesleri küçük parçalar hâlinde doğrayın", "Biberleri orta ateşte biraz yağda yumuşayana kadar soteleyin", "Domatesleri ekleyip suyunu çekene kadar pişirin", "Yumurtaları kırın, hafifçe karıştırıp tam kıvamını alana kadar pişirin"],
        "de": ["Paprika und Tomaten klein schneiden", "Die Paprika bei mittlerer Hitze in etwas Öl weich dünsten", "Die Tomaten dazugeben und garen, bis der Saft eingekocht ist", "Die Eier hineinschlagen, vorsichtig rühren und garen, bis sie gerade gestockt sind"],
    },
    "Omelette": {
        "tr": ["Yumurtaları ve sütü bir tutam tuzla çırpın", "Tavada biraz yağı orta ateşte ısıtın", "Karışımı dökün ve alt kısmı pişene kadar bekleyin", "Omleti katlayıp bir iki dakika daha pişirin"],
        "de": ["Eier und Milch mit einer Prise Salz verquirlen", "Etwas Öl in einer Pfanne bei mittlerer Hitze erhitzen", "Die Mischung hineingießen und garen, bis die Unterseite gestockt ist", "Das Omelett zusammenklappen und noch ein bis zwei Minuten garen"],
    },
    "Cheese Omelette": {
        "tr": ["Yumurtaları bir tutam tuzla çırpın, peyniri rendeleyin", "Yumurtaları orta ateşte ısınmış yağlı tavaya dökün", "Peyniri bir yarısına serpip omleti katlayın", "Peynir eriyene kadar pişirin"],
        "de": ["Die Eier mit einer Prise Salz verquirlen und den Käse reiben", "Die Eier in eine heiße, geölte Pfanne bei mittlerer Hitze gießen", "Den Käse auf eine Hälfte streuen und das Omelett zusammenklappen", "Garen, bis der Käse geschmolzen ist"],
    },
    "Tomato Pasta": {
        "tr": ["Makarnayı tuzlu suda diri kalacak şekilde haşlayıp süzün", "Doğranmış soğanı yağda yumuşayana kadar kavurun", "Doğranmış domatesleri ekleyip sos kıvamına gelene kadar pişirin", "Makarnayı sosla karıştırıp servis edin"],
        "de": ["Die Nudeln in Salzwasser bissfest kochen und abgießen", "Die gehackte Zwiebel in Öl weich dünsten", "Die gehackten Tomaten dazugeben und zu einer Soße einköcheln", "Die Nudeln mit der Soße vermengen und servieren"],
    },
    "Cheesy Pasta": {
        "tr": ["Makarnayı tuzlu suda diri kalacak şekilde haşlayıp süzün", "Sütü kısık ateşte ılıtın", "Rendelenmiş peyniri ekleyip sos pürüzsüz olana kadar karıştırın", "Makarnayı sosla birleştirip sıcak servis edin"],
        "de": ["Die Nudeln in Salzwasser bissfest kochen und abgießen", "Die Milch bei schwacher Hitze erwärmen", "Den geriebenen Käse einrühren, bis die Soße glatt ist", "Die Nudeln mit der Soße vermengen und heiß servieren"],
    },
    "Roasted Potatoes with Onion": {
        "tr": ["Fırını 200 °C'ye ısıtın", "Patatesleri elma dilimi, soğanı halka şeklinde doğrayın", "Fırın tepsisinde yağ ve tuzla harmanlayın", "Yarısında bir kez çevirerek altın rengi olana kadar fırında pişirin"],
        "de": ["Den Ofen auf 200 °C vorheizen", "Die Kartoffeln in Spalten und die Zwiebel in Ringe schneiden", "Auf einem Backblech mit Öl und Salz vermengen", "Goldbraun rösten und nach der Hälfte der Zeit einmal wenden"],
    },
    "Potato Omelette": {
        "tr": ["Patatesleri soyup ince dilimleyin, soğanı doğrayın", "Patates ve soğanı orta ateşte yağda yumuşayana kadar kızartın", "Yumurtaları tuzla çırpıp patateslerin üzerine dökün", "Kısık ateşte pişene kadar bekleyin, çevirip öbür tarafını da pişirin"],
        "de": ["Die Kartoffeln schälen und dünn schneiden, die Zwiebel hacken", "Kartoffeln und Zwiebel bei mittlerer Hitze in Öl weich braten", "Die Eier mit Salz verquirlen und über die Kartoffeln gießen", "Bei schwacher Hitze stocken lassen, wenden und die andere Seite garen"],
    },
    "Buttered Rice": {
        "tr": ["Pirinci soğuk suyun altında suyu duru akana kadar yıkayın", "Pirinci eritilmiş tereyağında birkaç dakika kavurun", "Sıcak su ve tuz ekleyip kapağını kapatın, kısık ateşte pişirin", "Ocağı kapatıp kapağı kapalı dinlendirin"],
        "de": ["Den Reis unter kaltem Wasser waschen, bis das Wasser klar ist", "Den Reis einige Minuten in geschmolzener Butter anschwitzen", "Heißes Wasser und Salz dazugeben, zudecken und bei schwacher Hitze garen", "Vom Herd nehmen und zugedeckt ruhen lassen"],
    },
    "Chicken Rice": {
        "tr": ["Tavuğu tuzlu suda iyice pişene kadar haşlayın", "Tavuğu didikleyin, suyunu ayırın", "Pirinci tereyağında kavurup tavuk suyunu ekleyin, kısık ateşte pişirin", "Tavuğu ekleyip karıştırın ve kapağı kapalı dinlendirin"],
        "de": ["Das Hähnchen in Salzwasser durchgaren", "Das Hähnchen zerpflücken und die Brühe aufbewahren", "Den Reis in Butter anschwitzen, die Brühe dazugeben und bei schwacher Hitze garen", "Das Hähnchen unterrühren und zugedeckt ruhen lassen"],
    },
    "Chicken Saute": {
        "tr": ["Tavuğu küp küp, biberleri ve soğanı ince doğrayın", "Tavuğu yüksek ateşte yağda kızartın", "Soğan ve biberleri ekleyip yumuşayana kadar pişirin", "Tuzla tatlandırıp birkaç dakika daha pişirin"],
        "de": ["Das Hähnchen würfeln, Paprika und Zwiebel in Streifen schneiden", "Das Hähnchen bei starker Hitze in Öl anbraten", "Zwiebel und Paprika dazugeben und weich garen", "Mit Salz würzen und noch einige Minuten garen"],
    },
    "Tomato Soup": {
        "tr": ["Tereyağını eritip doğranmış soğanı kavurun", "Unu ekleyip bir dakika kavurun", "Doğranmış domatesleri ve suyu ekleyip kısık ateşte pişirin", "Pürüzsüz olana kadar blenderdan geçirip tuzla tatlandırın"],
        "de": ["Die Butter schmelzen und die gehackte Zwiebel anschwitzen", "Das Mehl einrühren und eine Minute anschwitzen", "Gehackte Tomaten und Wasser dazugeben und köcheln lassen", "Fein pürieren und mit Salz abschmecken"],
    },
    "Mushroom Omelette": {
        "tr": ["Mantarları dilimleyin, yumurtaları tuzla çırpın", "Mantarları yağda altın rengi olana kadar soteleyin", "Yumurtaları mantarların üzerine dökün, peyniri ekleyin", "Kısık ateşte pişene kadar bekleyip katlayın"],
        "de": ["Die Pilze in Scheiben schneiden und die Eier mit Salz verquirlen", "Die Pilze in Öl goldbraun braten", "Die Eier über die Pilze gießen und den Käse dazugeben", "Bei schwacher Hitze stocken lassen und zusammenklappen"],
    },
    "Vegetable Pasta": {
        "tr": ["Makarnayı tuzlu suda diri kalacak şekilde haşlayıp süzün", "Biberleri, domatesleri ve sarımsağı doğrayın", "Sebzeleri ve sarımsağı yağda yumuşayana kadar soteleyin", "Makarnayı sebzelerle karıştırıp servis edin"],
        "de": ["Die Nudeln in Salzwasser bissfest kochen und abgießen", "Paprika, Tomaten und Knoblauch hacken", "Das Gemüse mit dem Knoblauch in Öl weich dünsten", "Die Nudeln mit dem Gemüse vermengen und servieren"],
    },
    "Garlic Butter Pasta": {
        "tr": ["Makarnayı tuzlu suda diri kalacak şekilde haşlayıp süzün", "Sarımsağı ince ince doğrayın", "Sarımsağı kısık ateşte tereyağında rengi dönmeden pişirin", "Makarnayı sarımsaklı tereyağıyla harmanlayıp servis edin"],
        "de": ["Die Nudeln in Salzwasser bissfest kochen und abgießen", "Den Knoblauch fein hacken", "Den Knoblauch bei schwacher Hitze in Butter dünsten, ohne dass er braun wird", "Die Nudeln in der Knoblauchbutter schwenken und servieren"],
    },
    "Crepes": {
        "tr": ["Un, yumurta ve sütü çırparak akışkan, pürüzsüz bir hamur yapın", "Hamuru dinlendirin", "Sıcak yağlı tavaya ince bir kat dökün, her yüzünü yaklaşık bir dakika pişirin"],
        "de": ["Mehl, Eier und Milch zu einem glatten, dünnflüssigen Teig verquirlen", "Den Teig ruhen lassen", "Eine dünne Schicht in eine heiße, geölte Pfanne geben und pro Seite etwa eine Minute backen"],
    },
    "Pancakes": {
        "tr": ["Un, yumurta, süt ve eritilmiş tereyağını karıştırıp koyu bir hamur yapın", "Hamuru dinlendirin", "Orta ateşte tavada küçük parçalar hâlinde, her yüzü 2 dakika pişirin"],
        "de": ["Mehl, Eier, Milch und geschmolzene Butter zu einem dickflüssigen Teig verrühren", "Den Teig ruhen lassen", "Kleine Portionen bei mittlerer Hitze in der Pfanne backen, 2 Minuten pro Seite"],
    },
    "Cheese Toast": {
        "tr": ["Peyniri iki dilim ekmeğin arasına koyun", "Ekmeklerin dış yüzüne tereyağı sürün", "Orta ateşte tavada, her yüzü 3 dakika, peynir eriyene kadar kızartın"],
        "de": ["Den Käse zwischen zwei Brotscheiben legen", "Die Außenseiten des Brotes mit Butter bestreichen", "In der Pfanne bei mittlerer Hitze 3 Minuten pro Seite rösten, bis der Käse schmilzt"],
    },
    "French Toast": {
        "tr": ["Yumurtaları ve sütü geniş bir kapta çırpın", "Her ekmek dilimini iki yüzüyle karışıma batırın", "Orta ateşte yağda, her yüzü yaklaşık 2 dakika, altın rengi olana kadar kızartın"],
        "de": ["Eier und Milch in einer flachen Schale verquirlen", "Jede Brotscheibe von beiden Seiten in die Mischung tauchen", "Bei mittlerer Hitze in Öl goldbraun braten, etwa 2 Minuten pro Seite"],
    },
    "Mashed Potatoes": {
        "tr": ["Patatesleri soyup parçalara bölün", "Tuzlu suda yumuşayana kadar haşlayıp süzün", "Sütü tereyağıyla birlikte ılıtın", "Patatesleri süt ve tereyağıyla pürüzsüz olana kadar ezin"],
        "de": ["Die Kartoffeln schälen und in Stücke schneiden", "In Salzwasser weich kochen und abgießen", "Die Milch mit der Butter erwärmen", "Die Kartoffeln mit Milch und Butter glatt stampfen"],
    },
    "Garlic Roasted Potatoes": {
        "tr": ["Fırını 200 °C'ye ısıtın", "Patatesleri dilimleyin, sarımsağı ezin", "Patatesleri yağ, sarımsak ve tuzla harmanlayın", "Bir kez çevirerek çıtır ve altın rengi olana kadar fırında pişirin"],
        "de": ["Den Ofen auf 200 °C vorheizen", "Die Kartoffeln in Scheiben schneiden und den Knoblauch zerdrücken", "Die Kartoffeln mit Öl, Knoblauch und Salz vermengen", "Knusprig und goldbraun rösten, dabei einmal wenden"],
    },
    "Carrot Rice": {
        "tr": ["Pirinci yıkayın, havucu rendeleyin, soğanı doğrayın", "Soğanı ve havucu yağda yumuşayana kadar kavurun", "Pirinci, sıcak suyu ve tuzu ekleyin, kapağı kapatıp kısık ateşte pişirin", "Servis etmeden önce kapağı kapalı dinlendirin"],
        "de": ["Den Reis waschen, die Karotte reiben und die Zwiebel hacken", "Zwiebel und Karotte in Öl weich dünsten", "Reis, heißes Wasser und Salz dazugeben, zudecken und bei schwacher Hitze garen", "Vor dem Servieren zugedeckt ruhen lassen"],
    },
    "Vegetable Soup": {
        "tr": ["Havuç, patates ve soğanı soyup doğrayın", "Soğanı biraz yağda kavurun", "Sebzeleri ve suyu ekleyip yumuşayana kadar kısık ateşte pişirin", "Ezin ya da blenderdan geçirip tuzla tatlandırın"],
        "de": ["Karotten, Kartoffeln und Zwiebel schälen und würfeln", "Die Zwiebel in etwas Öl anschwitzen", "Gemüse und Wasser dazugeben und weich köcheln lassen", "Zerstampfen oder pürieren und mit Salz abschmecken"],
    },
    "Cheese Pie": {
        "tr": ["Un, bir yumurta, süt ve biraz yağla yumuşak bir hamur yapın", "Fırını 180 °C'ye ısıtın, peyniri kalan yumurtayla karıştırın", "Hamuru açıp iç harcı yayın ve böreği şekillendirin", "Altın rengi olana kadar fırında pişirin"],
        "de": ["Aus Mehl, einem Ei, Milch und etwas Öl einen weichen Teig kneten", "Den Ofen auf 180 °C vorheizen und den Käse mit dem restlichen Ei vermengen", "Den Teig ausrollen, die Füllung verteilen und die Pastete formen", "Goldbraun backen"],
    },
    "Chicken Pasta": {
        "tr": ["Tavuğu şeritler hâlinde doğrayın", "Tavuğu orta-yüksek ateşte yağda iyice pişene kadar kızartın", "Makarnayı tuzlu suda diri kalacak şekilde haşlayıp süzün", "Makarna, tavuk ve rendelenmiş peyniri birleştirip ılık servis edin"],
        "de": ["Das Hähnchen in Streifen schneiden", "Das Hähnchen bei mittlerer bis starker Hitze in Öl durchbraten", "Die Nudeln in Salzwasser bissfest kochen und abgießen", "Nudeln, Hähnchen und geriebenen Käse vermengen und warm servieren"],
    },
    "Eggs with Tomato": {
        "tr": ["Domatesi küçük küpler hâlinde doğrayın", "Domatesi biraz yağda yumuşayana kadar pişirin", "Yumurtaları kırın ve kısık ateşte pişene kadar bekleyin"],
        "de": ["Die Tomate in kleine Würfel schneiden", "Die Tomate in etwas Öl weich garen", "Die Eier aufschlagen und bei schwacher Hitze stocken lassen"],
    },
    "Eggs with Onion": {
        "tr": ["Soğanı ince ince doğrayın", "Soğanı kısık ateşte yağda altın rengi olana kadar pişirin", "Yumurtaları ekleyip karıştırın ve pişene kadar bekleyin"],
        "de": ["Die Zwiebel in dünne Ringe schneiden", "Die Zwiebel bei schwacher Hitze in Öl goldbraun dünsten", "Die Eier dazugeben, umrühren und stocken lassen"],
    },
    "Lentil Soup": {
        "tr": ["Mercimeği yıkayın, soğan, havuç ve patatesi doğrayın", "Soğanı biraz yağda kavurun", "Mercimeği, sebzeleri ve suyu ekleyip yumuşayana kadar kısık ateşte pişirin", "Pürüzsüz olana kadar blenderdan geçirip tuzla tatlandırın"],
        "de": ["Die Linsen waschen, Zwiebel, Karotte und Kartoffel würfeln", "Die Zwiebel in etwas Öl anschwitzen", "Linsen, Gemüse und Wasser dazugeben und weich köcheln lassen", "Fein pürieren und mit Salz abschmecken"],
    },
    "Chicken Vegetable Casserole": {
        "tr": ["Tavuk, patates, havuç ve soğanı parçalara bölün", "Fırını 190 °C'ye ısıtın", "Hepsini yağ, tuz ve biraz suyla güveç kabına koyun", "Kapağı kapalı pişirin, son 10 dakikada kapağı açın"],
        "de": ["Hähnchen, Kartoffeln, Karotten und Zwiebel in Stücke schneiden", "Den Ofen auf 190 °C vorheizen", "Alles mit Öl, Salz und etwas Wasser in eine Auflaufform geben", "Zugedeckt backen und für die letzten 10 Minuten aufdecken"],
    },
    "Ezogelin Soup": {
        "tr": ["Mercimek, bulgur ve pirinci yıkayın; soğanı doğrayın", "Soğanı yağda kavurun, ardından doğranmış domatesi ekleyin", "Mercimek, bulgur, pirinç ve sıcak suyu ekleyip yumuşayana kadar kısık ateşte pişirin", "Tuz ve kuru nane ile tatlandırıp servis edin"],
        "de": ["Linsen, Bulgur und Reis waschen, die Zwiebel hacken", "Die Zwiebel in Öl anschwitzen, dann die gehackte Tomate einrühren", "Linsen, Bulgur, Reis und heißes Wasser dazugeben und weich köcheln lassen", "Mit Salz und getrockneter Minze würzen und servieren"],
    },
    "Lentil Patties": {
        "tr": ["Mercimeği suda yumuşayıp suyunu çekene kadar haşlayın", "Bulguru ekleyip karıştırın, ocaktan alıp kapağı kapalı şişmeye bırakın", "Doğranmış soğanı yağda kavurun", "Hepsini tuzla yoğurup küçük köfteler yapın"],
        "de": ["Die Linsen in Wasser kochen, bis sie weich sind und das Wasser aufgesogen ist", "Den Bulgur einrühren, vom Herd nehmen und zugedeckt quellen lassen", "Die gehackte Zwiebel in Öl anschwitzen", "Alles mit Salz verkneten und zu kleinen Bällchen formen"],
    },
    "Turkish Meatballs": {
        "tr": ["Soğanı rendeleyin, ekmeği suda ıslatıp sıkın", "Kıymayı soğan, ekmek, yumurta ve tuzla yoğurun", "Küçük, yassı köfteler yapıp dinlendirin", "Sıcak tavada her yüzü yaklaşık 4 dakika pişirin"],
        "de": ["Die Zwiebel reiben, das Brot in Wasser einweichen und ausdrücken", "Das Hackfleisch mit Zwiebel, Brot, Ei und Salz verkneten", "Kleine flache Bällchen formen und ruhen lassen", "In einer heißen Pfanne etwa 4 Minuten pro Seite braten"],
    },
    "Imam Bayildi": {
        "tr": ["Patlıcanları alacalı soyup boyuna yarın ve tuzlayın", "Patlıcanları yağda yumuşayana kadar kızartın", "Doğranmış soğan, sarımsak ve domatesi pişirip iç harç yapın", "Patlıcanları doldurup biraz suyla 180 °C fırında pişirin"],
        "de": ["Die Auberginen streifig schälen, längs einschneiden und salzen", "Die Auberginen in Öl weich braten", "Zwiebelringe, Knoblauch und gehackte Tomate zu einer Füllung garen", "Die Auberginen füllen und mit etwas Wasser bei 180 °C backen"],
    },
    "Karniyarik": {
        "tr": ["Patlıcanları alacalı soyup yumuşayana kadar kızartın", "Kıymayı doğranmış soğan ve domatesle pişirin", "Patlıcanların ortasını yarıp kıymayla doldurun", "Biraz su ekleyip 180 °C fırında pişirin"],
        "de": ["Die Auberginen streifig schälen und weich braten", "Das Hackfleisch mit gehackter Zwiebel und Tomate garen", "Die Auberginen aufschneiden und mit dem Fleisch füllen", "Etwas Wasser dazugeben und bei 180 °C backen"],
    },
    "Turkish Bean Stew": {
        "tr": ["Bir gece önceden ıslatılmış fasulyeleri süzün", "Fasulyeleri temiz suda neredeyse yumuşayana kadar haşlayın", "Soğanı yağda kavurup doğranmış domatesi ekleyin", "Fasulyeleri haşlama suyunun bir kısmıyla ekleyip kıvam alana kadar kısık ateşte pişirin"],
        "de": ["Die über Nacht eingeweichten Bohnen abgießen", "Die Bohnen in frischem Wasser fast weich kochen", "Die Zwiebel in Öl anschwitzen und die gehackte Tomate dazugeben", "Die Bohnen mit etwas Kochwasser dazugeben und sämig köcheln lassen"],
    },
    "Chickpea Stew": {
        "tr": ["Bir gece önceden ıslatılmış nohutları süzün", "Nohutları yumuşayana kadar haşlayın", "Soğanı tereyağında kavurup doğranmış domatesi ekleyin", "Nohutları biraz suyla ekleyip koyulaşana kadar pişirin"],
        "de": ["Die über Nacht eingeweichten Kichererbsen abgießen", "Die Kichererbsen weich kochen", "Die Zwiebel in Butter anschwitzen und die gehackte Tomate dazugeben", "Die Kichererbsen mit etwas Wasser dazugeben und sämig köcheln lassen"],
    },
    "Turkish Poached Eggs": {
        "tr": ["Yoğurdu ezilmiş sarımsakla karıştırıp tabağa yayın", "Bir miktar sirke eklenmiş suyu hafif kaynama noktasına getirin", "Yumurtaları tek tek suya kırıp poşe edin", "Yumurtaları yoğurdun üzerine koyun, pul biberle eritilmiş tereyağını gezdirin"],
        "de": ["Den Joghurt mit zerdrücktem Knoblauch verrühren und auf einem Teller verteilen", "Wasser mit einem Schuss Essig zum leichten Sieden bringen", "Die Eier einzeln pochieren", "Die Eier auf den Joghurt setzen und mit Paprikabutter beträufeln"],
    },
    "Cacik": {
        "tr": ["Salatalığı soyup rendeleyin ya da ince doğrayın", "Sarımsağı bir tutam tuzla ezin", "Yoğurdu biraz soğuk su, salatalık ve sarımsakla karıştırın", "Üzerine kuru nane serpip soğuk servis edin"],
        "de": ["Die Gurke schälen und reiben oder fein hacken", "Den Knoblauch mit einer Prise Salz zerdrücken", "Den Joghurt mit etwas kaltem Wasser, Gurke und Knoblauch verrühren", "Mit getrockneter Minze bestreuen und gekühlt servieren"],
    },
    "Bulgur Pilaf": {
        "tr": ["Soğanı ve domatesi doğrayın", "Soğanı tereyağında kavurun, ardından domatesi ekleyin", "Bulguru, sıcak suyu ve tuzu ekleyin, kapağı kapatıp kısık ateşte pişirin", "Kapağı kapalı dinlendirin"],
        "de": ["Zwiebel und Tomate hacken", "Die Zwiebel in Butter anschwitzen, dann die Tomate dazugeben", "Bulgur, heißes Wasser und Salz dazugeben, zudecken und bei schwacher Hitze garen", "Zugedeckt ruhen lassen"],
    },
    "Turkish Rice Pudding": {
        "tr": ["Yıkanmış pirinci az suda yumuşayana kadar pişirin", "Sütü ekleyip sık sık karıştırarak kısık ateşte pişirin", "Şekeri ekleyip koyulaşana kadar pişirin", "Kaselere paylaştırıp servis etmeden önce soğutun"],
        "de": ["Den gewaschenen Reis in wenig Wasser weich kochen", "Die Milch dazugeben und unter häufigem Rühren köcheln lassen", "Den Zucker einrühren und sämig kochen", "In Schälchen füllen und vor dem Servieren kühlen"],
    },
    "Stuffed Cabbage Rolls": {
        "tr": ["Lahana yapraklarını ayırıp kaynar suda haşlayın", "Kıyma, yıkanmış pirinç, doğranmış soğan ve tuzu karıştırın", "Her yaprağa harç koyup sıkıca sarın", "Tencereye dizip su ekleyin, kapağı kapalı kısık ateşte pişirin"],
        "de": ["Die Kohlblätter ablösen und in kochendem Wasser blanchieren", "Hackfleisch, gewaschenen Reis, gehackte Zwiebel und Salz vermengen", "Füllung auf jedes Blatt geben und fest aufrollen", "In einen Topf schichten, Wasser angießen und zugedeckt bei schwacher Hitze schmoren"],
    },
    "Spinach Borek": {
        "tr": ["Un, su ve biraz yağla yumuşak bir hamur yapın", "Doğranmış ıspanağı ufalanmış peynirle karıştırın; fırını 190 °C'ye ısıtın", "Hamuru ince açıp tepside harçla kat kat dizin", "Üzerine çırpılmış yumurta sürüp altın rengi olana kadar pişirin"],
        "de": ["Aus Mehl, Wasser und etwas Öl einen weichen Teig kneten", "Gehackten Spinat mit zerbröseltem Käse vermengen, den Ofen auf 190 °C vorheizen", "Den Teig dünn ausrollen und mit der Füllung in einer Form schichten", "Mit verquirltem Ei bestreichen und goldbraun backen"],
    },
    "Zucchini Fritters": {
        "tr": ["Kabakları rendeleyip tuzlayın ve suyunu sıkın", "Yumurta, un ve ufalanmış peynirle karıştırın", "Kaşıkla sıcak yağa dökün, her yüzünü yaklaşık 3 dakika kızartın", "Kâğıt havluda yağını alıp yoğurtla servis edin"],
        "de": ["Die Zucchini reiben, salzen und das Wasser ausdrücken", "Mit Eiern, Mehl und zerbröseltem Käse vermengen", "Löffelweise in heißem Öl etwa 3 Minuten pro Seite ausbacken", "Auf Küchenpapier abtropfen lassen und mit Joghurt servieren"],
    },
    "Fried Eggplant with Tomato Sauce": {
        "tr": ["Patlıcan ve kabağı küp doğrayıp tuzlayın", "Küpleri yağda altın rengi olana kadar kızartıp süzün", "Doğranmış domatesi ezilmiş sarımsakla pişirip sos yapın", "Sosu sebzelerin üzerine döküp ılık ya da soğuk servis edin"],
        "de": ["Aubergine und Zucchini würfeln und salzen", "Die Würfel in Öl goldbraun braten und abtropfen lassen", "Gehackte Tomate mit zerdrücktem Knoblauch zu einer Soße kochen", "Die Soße über das Gemüse geben und warm oder kalt servieren"],
    },
    "Leeks in Olive Oil": {
        "tr": ["Pırasa ve havucu doğrayın", "Orta ateşte zeytinyağında kavurun", "Biraz pirinç, su ve tuz ekleyip kapağı kapalı kısık ateşte pişirin", "Üzerine limon sıkıp servis etmeden önce soğumaya bırakın"],
        "de": ["Lauch und Karotte schneiden", "Bei mittlerer Hitze in Olivenöl anschwitzen", "Etwas Reis, Wasser und Salz dazugeben und zugedeckt köcheln lassen", "Mit Zitronensaft beträufeln und vor dem Servieren abkühlen lassen"],
    },
    "Peas with Meat": {
        "tr": ["Eti küçük küp doğrayın; soğan, havuç ve patatesi doğrayın", "Eti soğanla birlikte biraz yağda kavurun", "Bezelye, havuç, patates ve sıcak suyu ekleyip yumuşayana kadar pişirin"],
        "de": ["Das Rindfleisch klein würfeln, Zwiebel, Karotte und Kartoffel schneiden", "Das Rindfleisch mit der Zwiebel in etwas Öl anbraten", "Erbsen, Karotte, Kartoffel und heißes Wasser dazugeben und weich garen"],
    },
    "Spinach with Rice": {
        "tr": ["Ispanağı yıkayıp doğrayın, soğanı doğrayın", "Soğanı yağda kavurup ıspanağı söner kadar pişirin", "Bir avuç pirinç ve biraz su ekleyip kapağı kapalı pişirin", "Sarımsaklı yoğurtla servis edin"],
        "de": ["Den Spinat waschen und hacken, die Zwiebel hacken", "Die Zwiebel in Öl anschwitzen und den Spinat zusammenfallen lassen", "Eine Handvoll Reis und etwas Wasser dazugeben und zugedeckt garen", "Mit Knoblauchjoghurt servieren"],
    },
    "Tas Kebab": {
        "tr": ["Eti kuşbaşı doğrayın; soğan, domates ve biberi doğrayın", "Eti tencerede kavurun, ardından soğanı ekleyin", "Domates, biber ve sıcak suyu ekleyip kısık ateşte yumuşayana kadar pişirin"],
        "de": ["Das Rindfleisch würfeln, Zwiebel, Tomate und Paprika schneiden", "Das Rindfleisch im Topf anbraten, dann die Zwiebel dazugeben", "Tomate, Paprika und heißes Wasser dazugeben und bei schwacher Hitze weich schmoren"],
    },
    "Yogurt Soup": {
        "tr": ["Yıkanmış pirinci suda yumuşayana kadar pişirin", "Yoğurt, yumurta ve unu pürüzsüz olana kadar çırpın", "Bir kepçe sıcak çorbayla ılıtın, tencereye ekleyip fokurdatmadan pişirin", "Kuru naneyle eritilmiş tereyağı gezdirin"],
        "de": ["Den gewaschenen Reis in Wasser weich kochen", "Joghurt, Ei und Mehl glatt verquirlen", "Mit einer Kelle heißer Suppe temperieren, in den Topf rühren und sanft köcheln lassen", "Mit in Butter geschmolzener getrockneter Minze abschließen"],
    },
    "Rice with Chickpeas": {
        "tr": ["Pirinci yıkayın", "Pirinci tereyağında kavurun", "Haşlanmış nohut, sıcak su ve tuzu ekleyip kapağı kapalı kısık ateşte pişirin", "Kapağı kapalı dinlendirin"],
        "de": ["Den Reis waschen", "Den Reis in Butter anschwitzen", "Gekochte Kichererbsen, heißes Wasser und Salz dazugeben, zudecken und bei schwacher Hitze garen", "Zugedeckt ruhen lassen"],
    },
    "Potato Patties": {
        "tr": ["Patatesleri yumuşayana kadar haşlayıp soyun", "Yumurta, un, rendelenmiş soğan ve tuzla ezin", "Küçük köfteler yapın", "Yağda iki yüzü de altın rengi olana kadar kızartın"],
        "de": ["Die Kartoffeln weich kochen und schälen", "Mit Ei, Mehl, geriebener Zwiebel und Salz zerdrücken", "Zu kleinen Frikadellen formen", "In Öl von beiden Seiten goldbraun braten"],
    },
    "Steamed Fish Stew": {
        "tr": ["Soğan, biber ve domatesi doğrayın", "Sebzeleri geniş bir tencereye dizip balığı üzerine koyun", "Limon suyu, biraz yağ ve tuz ekleyin", "Kapağı kapatıp balık kolayca ayrılana kadar kısık ateşte buğulayın"],
        "de": ["Zwiebel, Paprika und Tomate in Scheiben schneiden", "Das Gemüse in eine breite Pfanne schichten und den Fisch darauflegen", "Zitronensaft, etwas Öl und Salz dazugeben", "Zudecken und bei schwacher Hitze dünsten, bis der Fisch zerfällt"],
    },
    "Turkish Chicken Soup": {
        "tr": ["Tavuğu havuçla birlikte tuzlu suda haşlayın", "Tavuğu didikleyin, havucu doğrayın, tencereye geri koyun", "Yumurta, limon suyu ve unu biraz soğuk suyla çırpın", "Sıcak suyla ılıtıp tencereye ekleyin ve hafif ateşte pişirin"],
        "de": ["Das Hähnchen mit der Karotte in Salzwasser kochen", "Das Hähnchen zerpflücken, die Karotte würfeln und in die Brühe zurückgeben", "Ei, Zitronensaft und Mehl mit etwas kaltem Wasser verquirlen", "Mit heißer Brühe temperieren, in den Topf rühren und sanft köcheln lassen"],
    },
    "Cottage Pie": {
        "tr": ["Soyulmuş patatesleri yumuşayana kadar haşlayıp ezin", "Kıymayı soğan ve havuçla kavurun, ardından bezelyeyi ve biraz suyu ekleyin", "Kıymayı fırın kabına yayıp üzerini püreyle kaplayın; fırını 200 °C'ye ısıtın", "Üzeri altın rengi olana kadar fırında pişirin"],
        "de": ["Die geschälten Kartoffeln weich kochen und zerstampfen", "Das Hackfleisch mit Zwiebel und Karotte anbraten, dann Erbsen und etwas Wasser dazugeben", "Das Fleisch in eine Auflaufform geben und mit dem Püree bedecken, den Ofen auf 200 °C vorheizen", "Backen, bis die Oberfläche goldbraun ist"],
    },
    "Bangers and Mash": {
        "tr": ["Soyulmuş patatesleri yumuşayana kadar haşlayın", "Sosisleri orta ateşte her yanı kızarana kadar pişirin", "Doğranmış soğanı aynı tavada yumuşatıp sos için biraz su ekleyin", "Patatesleri süt ve tereyağıyla ezip sosis ve sosla servis edin"],
        "de": ["Die geschälten Kartoffeln weich kochen", "Die Würstchen bei mittlerer Hitze rundum braun braten", "Die Zwiebelringe in der Pfanne weich garen und für die Soße etwas Wasser angießen", "Die Kartoffeln mit Milch und Butter stampfen und mit Würstchen und Soße servieren"],
    },
    "Full English Breakfast": {
        "tr": ["Sosisleri orta ateşte iyice pişene kadar kızartın", "İkiye bölünmüş domatesi ve dilimlenmiş mantarları aynı tavada kızartın", "Fasulyeleri küçük bir tencerede ısıtın", "Yumurtaları kızartıp ekmeği kızartın, hepsini birlikte servis edin"],
        "de": ["Die Würstchen bei mittlerer Hitze durchbraten", "Die halbierte Tomate und die Pilzscheiben in derselben Pfanne braten", "Die Bohnen in einem kleinen Topf erwärmen", "Die Eier braten, das Brot toasten und alles zusammen servieren"],
    },
    "Fish and Chips": {
        "tr": ["Patatesleri kalın çubuklar hâlinde kesip kurulayın", "Patatesleri sıcak yağda altın rengi ve çıtır olana kadar kızartın", "Un, yumurta ve soğuk suyu çırparak hamur yapın", "Balığı hamura batırıp altın rengi olana kadar 6-8 dakika kızartın"],
        "de": ["Die Kartoffeln in dicke Stäbchen schneiden und trocknen", "Die Pommes in heißem Fett goldbraun und knusprig frittieren", "Mehl, Ei und kaltes Wasser zu einem Ausbackteig verquirlen", "Den Fisch durch den Teig ziehen und 6 bis 8 Minuten goldbraun ausbacken"],
    },
    "Toad in the Hole": {
        "tr": ["Un, yumurta ve sütü pürüzsüz bir hamur olacak şekilde çırpıp dinlendirin", "Sosisleri yağlanmış fırın kabında 220 °C fırında kızartın", "Hamuru sıcak sosislerin etrafına döküp kabarıp kızarana kadar pişirin"],
        "de": ["Mehl, Eier und Milch glatt verquirlen und ruhen lassen", "Die Würstchen in einer geölten Form im Ofen bei 220 °C anbräunen", "Den Teig um die heißen Würstchen gießen und backen, bis er aufgegangen und goldbraun ist"],
    },
    "Yorkshire Pudding": {
        "tr": ["Un, yumurta ve sütü pürüzsüz bir hamur olacak şekilde çırpın", "Muffin kalıbında biraz yağı 220 °C fırında kızdırın", "Hamuru sıcak kalıba döküp fırın kapağını açmadan pişirin"],
        "de": ["Mehl, Eier und Milch zu einem glatten Teig verquirlen", "Etwas Öl in einer Muffinform im Ofen bei 220 °C erhitzen", "Den Teig in die heiße Form gießen und backen, ohne den Ofen zu öffnen"],
    },
    "Leek and Potato Soup": {
        "tr": ["Pırasa ve soğanı doğrayın; patatesleri soyup küp küp kesin", "Pırasa ve soğanı biraz yağda yumuşayana kadar kavurun", "Patatesleri ve suyu ekleyip yumuşayana kadar kısık ateşte pişirin", "Blenderdan geçirin, kremayı karıştırıp tuzla tatlandırın"],
        "de": ["Lauch und Zwiebel schneiden, die Kartoffeln schälen und würfeln", "Lauch und Zwiebel in etwas Öl weich dünsten", "Kartoffeln und Wasser dazugeben und weich köcheln lassen", "Pürieren, die Sahne einrühren und mit Salz abschmecken"],
    },
    "Green Pea Soup": {
        "tr": ["Soğanı doğrayın, patatesi küp küp kesin", "Soğanı biraz yağda kavurun", "Patates, bezelye ve suyu ekleyip yumuşayana kadar kısık ateşte pişirin", "Pürüzsüz olana kadar blenderdan geçirip kremayı karıştırın"],
        "de": ["Die Zwiebel hacken und die Kartoffel würfeln", "Die Zwiebel in etwas Öl anschwitzen", "Kartoffel, Erbsen und Wasser dazugeben und weich köcheln lassen", "Fein pürieren und die Sahne einrühren"],
    },
    "Welsh Rarebit": {
        "tr": ["Tereyağını eritip unu ekleyin", "Sütü ekleyip karıştırarak koyulaşana kadar pişirin, rendelenmiş peyniri eritin", "Ekmeğin bir yüzünü kızartın", "Peynir sosunu kızarmamış yüze sürüp fokurdayana kadar ızgarada pişirin"],
        "de": ["Die Butter schmelzen und das Mehl einrühren", "Die Milch dazugeben und unter Rühren eindicken, den geriebenen Käse darin schmelzen", "Das Brot auf einer Seite toasten", "Die Käsesoße auf die ungetoastete Seite streichen und überbacken, bis sie Blasen wirft"],
    },
    "Scrambled Eggs on Toast": {
        "tr": ["Yumurtaları süt ve bir tutam tuzla çırpın", "Ekmeği kızartıp tereyağı sürün", "Yumurtaları kısık ateşte tereyağında yavaşça karıştırarak kremamsı kıvama gelene kadar pişirin", "Yumurtaları ekmeğin üzerine koyup hemen servis edin"],
        "de": ["Die Eier mit Milch und einer Prise Salz verquirlen", "Das Brot toasten und mit Butter bestreichen", "Die Eier bei schwacher Hitze in Butter unter langsamem Rühren cremig stocken lassen", "Die Eier auf den Toast geben und sofort servieren"],
    },
    "Jacket Potato with Beans and Cheese": {
        "tr": ["Fırını 200 °C'ye ısıtın, patatesi çatalla delin", "Patatesi kabuğuyla içi yumuşayana kadar fırında pişirin", "Fasulyeleri küçük bir tencerede ısıtın", "Patatesi yarıp fasulyeyle doldurun, üzerine rendelenmiş peynir koyun"],
        "de": ["Den Ofen auf 200 °C vorheizen und die Kartoffel mit einer Gabel einstechen", "Die Kartoffel mit Schale backen, bis sie innen weich ist", "Die Bohnen in einem kleinen Topf erwärmen", "Die Kartoffel aufschneiden, mit Bohnen füllen und mit geriebenem Käse bestreuen"],
    },
    "Beans on Toast": {
        "tr": ["Fasulyeleri küçük bir tencerede karıştırarak ısıtın", "Ekmeği kızartıp tereyağı sürün", "Fasulyeleri kızarmış ekmeğin üzerine dökün"],
        "de": ["Die Bohnen in einem kleinen Topf unter Rühren erwärmen", "Das Brot toasten und mit Butter bestreichen", "Die Bohnen über den Toast geben"],
    },
    "Cheese and Onion Pie": {
        "tr": ["Tereyağını unla ovalayın, biraz soğuk su ekleyip hamuru buzdolabında dinlendirin", "Küp doğranmış patatesi haşlayın, doğranmış soğanı yumuşatın", "Kalıbı hamurla kaplayın, patates, soğan ve rendelenmiş peynirle doldurup kapatın; fırını 190 °C'ye ısıtın", "Altın rengi olana kadar fırında pişirin"],
        "de": ["Butter mit Mehl verreiben, etwas kaltes Wasser zugeben und den Teig kühlen", "Die Kartoffelwürfel kochen und die Zwiebelringe weich dünsten", "Eine Form mit Teig auslegen, mit Kartoffel, Zwiebel und geriebenem Käse füllen und abdecken; den Ofen auf 190 °C vorheizen", "Goldbraun backen"],
    },
    "Fish Pie": {
        "tr": ["Soyulmuş patatesleri haşlayıp tereyağıyla ezin", "Balığı sütte haşlayıp didikleyin", "Balığı bezelye ve sütün bir kısmıyla fırın kabında karıştırın", "Üzerini püreyle kaplayıp 200 °C fırında altın rengi olana kadar pişirin"],
        "de": ["Die geschälten Kartoffeln kochen und mit Butter zerstampfen", "Den Fisch in Milch pochieren und zerpflücken", "Den Fisch mit den Erbsen und etwas Milch in einer Auflaufform mischen", "Mit dem Püree bedecken und bei 200 °C goldbraun backen"],
    },
    "Chicken and Leek Pie": {
        "tr": ["Un, tereyağı ve soğuk suyla hamur yapıp buzdolabında dinlendirin", "Küp doğranmış tavuk ve pırasayı tereyağında pişirin", "Bir kaşık un ve kremayı ekleyip koyu bir sos yapın", "İç harcı kaba koyup hamurla kapatın ve 200 °C fırında pişirin"],
        "de": ["Aus Mehl, Butter und kaltem Wasser einen Teig machen und kühlen", "Hähnchenwürfel und Lauchringe in Butter garen", "Einen Löffel Mehl und die Sahne einrühren, bis eine dicke Soße entsteht", "Die Füllung in eine Form geben, mit Teig abdecken und bei 200 °C backen"],
    },
    "Bubble and Squeak": {
        "tr": ["Lahanayı ince doğrayın, soğanı doğrayın", "Lahana ve soğanı tereyağında yumuşatın", "Artan patates püresiyle karıştırın", "Tavaya bastırıp çıtırlaşana kadar kızartın, çevirip öbür yüzünü de çıtırlatın"],
        "de": ["Den Kohl fein schneiden und die Zwiebel hacken", "Kohl und Zwiebel in Butter weich dünsten", "Mit übrig gebliebenem Kartoffelpüree vermengen", "In die Pfanne drücken und knusprig braten, dann wenden und die andere Seite bräunen"],
    },
    "Scones": {
        "tr": ["Fırını 220 °C'ye ısıtın", "Tereyağını un ve şekerle kum gibi olana kadar ovalayın", "Sütü ekleyip yumuşak bir hamur toplayın ve yuvarlak kesin", "Kabarıp altın rengi olana kadar fırında pişirin"],
        "de": ["Den Ofen auf 220 °C vorheizen", "Butter mit Mehl und Zucker krümelig verreiben", "Die Milch dazugeben, zu einem weichen Teig verbinden und Kreise ausstechen", "Backen, bis sie aufgegangen und goldbraun sind"],
    },
    "Apple Crumble": {
        "tr": ["Fırını 190 °C'ye ısıtın", "Elmaları soyup dilimleyin, biraz şekerle fırın kabına koyun", "Tereyağını un ve şekerle ufalanana kadar ovalayıp elmaların üzerine serpin", "Altın rengi olup kenarları fokurdayana kadar fırında pişirin"],
        "de": ["Den Ofen auf 190 °C vorheizen", "Die Äpfel schälen, in Scheiben schneiden und mit etwas Zucker in eine Form geben", "Butter mit Mehl und Zucker zu Streuseln verreiben und über die Äpfel streuen", "Backen, bis die Streusel goldbraun sind und es blubbert"],
    },
    "Banana Bread": {
        "tr": ["Fırını 175 °C'ye ısıtın, baton kalıbına yağlı kâğıt serin", "Muzları ezip eritilmiş tereyağı, şeker ve yumurtayla çırpın", "Unu ekleyip yalnızca karışana kadar karıştırın", "Kürdan temiz çıkana kadar fırında pişirin"],
        "de": ["Den Ofen auf 175 °C vorheizen und eine Kastenform auslegen", "Die Bananen zerdrücken und mit geschmolzener Butter, Zucker und Ei verrühren", "Das Mehl unterheben, bis es gerade vermischt ist", "Backen, bis ein Holzstäbchen sauber herauskommt"],
    },
    "Broccoli and Cheese Soup": {
        "tr": ["Soğan, patates ve brokoliyi doğrayın", "Soğanı biraz yağda kavurun", "Patates, brokoli ve suyu ekleyip yumuşayana kadar kısık ateşte pişirin", "Blenderdan geçirip rendelenmiş peyniri eriyene kadar karıştırın"],
        "de": ["Zwiebel, Kartoffel und Brokkoli schneiden", "Die Zwiebel in etwas Öl anschwitzen", "Kartoffel, Brokkoli und Wasser dazugeben und weich köcheln lassen", "Pürieren und den geriebenen Käse einrühren, bis er geschmolzen ist"],
    },
    "Chicken and Mushroom Pie": {
        "tr": ["Un, tereyağı ve soğuk suyla hamur yapıp buzdolabında dinlendirin", "Küp doğranmış tavuk ve dilimlenmiş mantarları tereyağında pişirin", "Bir kaşık un ve kremayı ekleyip koyu bir sos yapın", "İç harcı kaba koyup hamurla kapatın ve 200 °C fırında pişirin"],
        "de": ["Aus Mehl, Butter und kaltem Wasser einen Teig machen und kühlen", "Hähnchenwürfel und Pilzscheiben in Butter garen", "Einen Löffel Mehl und die Sahne einrühren, bis eine dicke Soße entsteht", "Die Füllung in eine Form geben, mit Teig abdecken und bei 200 °C backen"],
    },
    "Kedgeree": {
        "tr": ["Pirinci tuzlu suda haşlayıp süzün", "Balığı haşlayın, yumurtaları katı pişirin", "Doğranmış soğanı tereyağında yumuşatın", "Pirinci, didiklenmiş balığı ve dörde bölünmüş yumurtaları soğanla karıştırıp ılık servis edin"],
        "de": ["Den Reis in Salzwasser kochen und abgießen", "Den Fisch pochieren und die Eier hart kochen", "Die gehackte Zwiebel in Butter weich dünsten", "Reis, zerpflückten Fisch und geviertelte Eier unter die Zwiebel heben und warm servieren"],
    },
    "Cornish Pasty": {
        "tr": ["Un, tereyağı ve soğuk suyla hamur yapıp buzdolabında dinlendirin", "Eti, patatesi ve soğanı ince doğrayıp tuz ve karabiberle tatlandırın", "Hamuru yuvarlak açın, harcı koyup katlayın ve kenarlarını kıvırın", "190 °C fırında altın rengi olana kadar pişirin"],
        "de": ["Aus Mehl, Butter und kaltem Wasser einen Teig machen und kühlen", "Rindfleisch, Kartoffel und Zwiebel fein würfeln und mit Salz und Pfeffer würzen", "Teigkreise ausrollen, Füllung daraufgeben, zuklappen und die Ränder zusammendrücken", "Bei 190 °C goldbraun backen"],
    },
    "Beef Hotpot": {
        "tr": ["Eti iri parçalar hâlinde kesin; soğan, havuç ve patatesi dilimleyin", "Eti güveç tenceresinde kızartın", "Soğan, havuç ve suyu ekleyin, üzerini birbirinin üstüne gelen patates dilimleriyle kaplayın", "170 °C fırında kapağı kapalı pişirin, patateslerin kızarması için son 20 dakikada kapağı açın"],
        "de": ["Das Rindfleisch in Stücke schneiden, Zwiebel, Karotte und Kartoffeln in Scheiben schneiden", "Das Rindfleisch in einem Schmortopf anbraten", "Zwiebel, Karotte und Wasser dazugeben und mit überlappenden Kartoffelscheiben bedecken", "Zugedeckt bei 170 °C garen und für die letzten 20 Minuten aufdecken, damit die Kartoffeln bräunen"],
    },
    "German Potato Salad": {
        "tr": ["Patatesleri kabuklarıyla tam yumuşayana kadar haşlayın", "Ilıkken soyup dilimleyin", "Sirke, yağ, biraz ılık su, tuz ve ince doğranmış soğanı karıştırın", "Patateslerin üzerine dökün, dilimlenmiş salatalığı ekleyin ve servis etmeden önce sosu çekmesini bekleyin"],
        "de": ["Die Kartoffeln mit Schale gerade weich kochen", "Noch warm pellen und in Scheiben schneiden", "Essig, Öl, etwas warmes Wasser, Salz und fein gehackte Zwiebel verrühren", "Über die Kartoffeln gießen, Gurkenscheiben dazugeben und vor dem Servieren durchziehen lassen"],
    },
    "Potato Pancakes": {
        "tr": ["Patates ve soğanı soyup rendeleyin, suyunu sıkın", "Yumurta, un ve tuzla karıştırın", "Yassı parçalar hâlinde sıcak yağda her yüzü yaklaşık 3 dakika çıtır olana kadar kızartın", "Kâğıt havluda yağını alıp elma püresiyle servis edin"],
        "de": ["Kartoffeln und Zwiebel schälen, reiben und die Flüssigkeit ausdrücken", "Mit Ei, Mehl und Salz vermengen", "Flache Portionen in heißem Öl etwa 3 Minuten pro Seite knusprig braten", "Auf Küchenpapier abtropfen lassen und mit Apfelmus servieren"],
    },
    "Chicken Schnitzel": {
        "tr": ["Tavuk göğsünü iki streç film arasında inceltin", "Önce una, sonra çırpılmış yumurtaya, ardından galeta ununa bulayın", "Bol sıcak yağda her yüzü yaklaşık 4 dakika altın rengi olana kadar kızartın", "Yağını süzüp bir dilim limonla servis edin"],
        "de": ["Die Hähnchenbrust zwischen zwei Lagen Frischhaltefolie plattieren", "Zuerst in Mehl, dann in verquirltem Ei und zuletzt in Paniermehl wenden", "In reichlich heißem Öl etwa 4 Minuten pro Seite goldbraun braten", "Abtropfen lassen und mit einer Zitronenscheibe servieren"],
    },
    "Cheese Spaetzle": {
        "tr": ["Un, yumurta, tuz ve biraz suyu çırparak koyu, yapışkan bir hamur yapın", "Hamuru şpetzle aletiyle kaynar tuzlu suya bastırın, yüzeye çıkınca alın", "Doğranmış soğanı tereyağında altın rengi olana kadar kızartın", "Şpetzleyi rendelenmiş peynirle kat kat dizin, peynir eriyince üzerine soğanları koyun"],
        "de": ["Mehl, Eier, Salz und etwas Wasser zu einem zähen, klebrigen Teig schlagen", "Den Teig mit einem Spätzlehobel in kochendes Salzwasser drücken und herausnehmen, sobald sie oben schwimmen", "Die Zwiebelringe in Butter goldbraun rösten", "Die Spätzle mit geriebenem Käse schichten, schmelzen lassen und mit den Zwiebeln belegen"],
    },
    "Bratwurst with Sauerkraut": {
        "tr": ["Soğanı doğrayıp biraz yağda yumuşatın", "Lahana turşusunu ve biraz suyu ekleyip kısık ateşte pişirin", "Sosisleri orta ateşte kızarana kadar pişirin"],
        "de": ["Die Zwiebel in Ringe schneiden und in etwas Öl weich dünsten", "Das Sauerkraut und etwas Wasser dazugeben und köcheln lassen", "Die Bratwürste bei mittlerer Hitze braun braten"],
    },
    "Farmer's Breakfast": {
        "tr": ["Patatesleri haşlayıp soğutun ve dilimleyin", "Patatesleri doğranmış soğan ve dilimlenmiş sosisle altın rengi olana kadar kızartın", "Çırpılmış yumurtaları üzerine döküp kısık ateşte pişene kadar bekleyin"],
        "de": ["Die Kartoffeln kochen, abkühlen lassen und in Scheiben schneiden", "Die Kartoffeln mit gehackter Zwiebel und Wurstscheiben goldbraun braten", "Die verquirlten Eier darübergießen und bei schwacher Hitze stocken lassen"],
    },
    "German Red Cabbage": {
        "tr": ["Kırmızı lahanayı ince doğrayın, elma ve soğanı dilimleyin", "Soğanı biraz yağda yumuşatın", "Lahana, elma, şeker, bir miktar sirke ve suyu ekleyip kapağı kapalı kısık ateşte pişirin"],
        "de": ["Den Rotkohl fein hobeln, Apfel und Zwiebel in Scheiben schneiden", "Die Zwiebel in etwas Öl weich dünsten", "Kohl, Apfel, Zucker, einen Schuss Essig und Wasser dazugeben und zugedeckt bei schwacher Hitze schmoren"],
    },
    "Goulash Soup": {
        "tr": ["Eti küçük küp doğrayın; soğan, biber, patates ve domatesi doğrayın", "Eti soğanla kavurup tatlı toz biber ekleyin", "Domatesi ve suyu ekleyip kapağı kapalı kısık ateşte pişirin", "Biberi ve patatesi ekleyip hepsi yumuşayana kadar pişirin"],
        "de": ["Das Rindfleisch klein würfeln, Zwiebel, Paprika, Kartoffel und Tomate schneiden", "Das Rindfleisch mit der Zwiebel anbraten und Paprikapulver dazugeben", "Tomate und Wasser dazugeben und zugedeckt köcheln lassen", "Paprika und Kartoffel dazugeben und garen, bis alles weich ist"],
    },
    "German Lentil Stew": {
        "tr": ["Mercimeği yıkayın; havuç ve patatesi küp küp kesin, pırasayı doğrayın", "Pırasa ve havucu biraz yağda yumuşatın", "Mercimek, patates ve suyu ekleyip yumuşayana kadar kısık ateşte pişirin", "Dilimlenmiş sosisi ekleyip ısıtın, bir miktar sirkeyle tatlandırın"],
        "de": ["Die Linsen waschen, Karotte und Kartoffel würfeln und den Lauch in Ringe schneiden", "Lauch und Karotte in etwas Öl anschwitzen", "Linsen, Kartoffel und Wasser dazugeben und weich köcheln lassen", "Die Wurstscheiben dazugeben, erhitzen und mit einem Schuss Essig abschmecken"],
    },
    "Pea Soup with Sausage": {
        "tr": ["Patatesi ve havucu küp küp kesin", "Bezelye, patates ve havucu suda iyice yumuşayana kadar pişirin", "Çorbanın bir kısmını blenderdan geçirerek koyulaştırın", "Dilimlenmiş sosisi ekleyip ısıtın"],
        "de": ["Kartoffel und Karotte würfeln", "Erbsen, Kartoffel und Karotte in Wasser sehr weich kochen", "Einen Teil der Suppe pürieren, um sie anzudicken", "Die Wurstscheiben dazugeben und erhitzen"],
    },
    "Tarte Flambee": {
        "tr": ["Un, su, biraz yağ ve tuzu yoğurup pürüzsüz bir hamur yapın", "Fırını en yüksek dereceye ayarlayın, soğanı ince doğrayın", "Hamuru çok ince açıp kremayı sürün, üzerine soğanı serpin", "Kenarları çıtır ve kahverengi olana kadar pişirin"],
        "de": ["Mehl, Wasser, etwas Öl und Salz zu einem glatten Teig kneten", "Den Ofen auf höchste Stufe vorheizen und die Zwiebel in dünne Ringe schneiden", "Den Teig sehr dünn ausrollen, mit Sahne bestreichen und die Zwiebeln darauf verteilen", "Backen, bis die Ränder knusprig und braun sind"],
    },
    "Apple Pancakes": {
        "tr": ["Un, yumurta ve sütü çırparak hamur yapın", "Elmayı soyup çekirdeğini çıkarın ve ince dilimleyin", "Elma dilimlerini tereyağlı tavaya dizip hamuru dökün, iki yüzünü de altın rengi olana kadar pişirin", "Üzerine şeker serpip servis edin"],
        "de": ["Mehl, Eier und Milch zu einem Teig verquirlen", "Den Apfel schälen, entkernen und in dünne Scheiben schneiden", "Apfelscheiben in eine gebutterte Pfanne legen, den Teig darübergießen und beide Seiten goldbraun backen", "Mit Zucker bestreuen und servieren"],
    },
    "German Apple Cake": {
        "tr": ["Fırını 180 °C'ye ısıtın, kek kalıbını yağlayın", "Tereyağı ve şekeri çırpın, yumurtaları ekleyin, ardından unu karıştırın", "Hamuru kalıba yayın, elma dilimlerini üzerine bastırın", "Altın rengi olup kürdan temiz çıkana kadar fırında pişirin"],
        "de": ["Den Ofen auf 180 °C vorheizen und eine Springform buttern", "Butter und Zucker schaumig schlagen, die Eier dazugeben und das Mehl unterheben", "Den Teig in der Form verteilen und die Apfelscheiben hineindrücken", "Goldbraun backen, bis ein Holzstäbchen sauber herauskommt"],
    },
    "Kaiserschmarrn": {
        "tr": ["Un, yumurta sarısı, süt ve biraz şekeri çırpın; yumurta akını sertleşene kadar çırpıp karıştırın", "Tereyağlı tavaya döküp alt kısmı kızarınca çevirin", "İki çatalla parçalara ayırın, biraz şeker ve tereyağıyla karamelize edin", "Üzerine şeker serpip ılık servis edin"],
        "de": ["Mehl, Eigelb, Milch und etwas Zucker verrühren, das Eiweiß steif schlagen und unterheben", "In eine gebutterte Pfanne gießen, backen, bis die Unterseite goldbraun ist, und wenden", "Mit zwei Gabeln in Stücke reißen und mit etwas Zucker und Butter karamellisieren", "Mit Zucker bestäuben und warm servieren"],
    },
    "Pan-fried Fish with Butter Potatoes": {
        "tr": ["Soyulmuş patatesleri tuzlu suda yumuşayana kadar haşlayın", "Süzülmüş patatesleri eritilmiş tereyağıyla harmanlayın", "Balığı tatlandırıp tereyağında her yüzü 3-4 dakika kızartın", "Limon dilimleriyle servis edin"],
        "de": ["Die geschälten Kartoffeln in Salzwasser weich kochen", "Die abgegossenen Kartoffeln in geschmolzener Butter schwenken", "Den Fisch würzen und in Butter etwa 3 bis 4 Minuten pro Seite braten", "Mit Zitronenspalten servieren"],
    },
    "German Cabbage Rolls": {
        "tr": ["Büyük lahana yapraklarını kaynar suda haşlayın", "Kıymayı doğranmış soğan, yumurta, ıslatılmış ekmek ve tuzla karıştırın", "Harcı yapraklara sarıp iple bağlayın ya da kürdanla tutturun", "Sarmaları tencerede kızartıp su ekleyin ve kapağı kapalı pişirin"],
        "de": ["Die großen Kohlblätter in kochendem Wasser blanchieren", "Das Hackfleisch mit gehackter Zwiebel, Ei, eingeweichtem Brot und Salz vermengen", "Die Füllung in die Blätter wickeln und zubinden oder feststecken", "Die Rouladen im Topf anbraten, Wasser angießen und zugedeckt schmoren"],
    },
    "Meatballs in Cream Sauce": {
        "tr": ["Kıymayı doğranmış soğan, yumurta, ıslatılmış ekmek ve tuzla karıştırıp top şeklinde yuvarlayın", "Köfteleri tuzlu suda hafif ateşte haşlayın, suyunu ayırın", "Suyun bir kısmı ve kremayla sos yapın, ardından limon suyu ekleyin", "Köfteleri sosta ısıtıp patatesle servis edin"],
        "de": ["Hackfleisch mit gehackter Zwiebel, Ei, eingeweichtem Brot und Salz vermengen und zu Klößen formen", "Die Klopse in Salzwasser sanft garziehen lassen und die Brühe aufbewahren", "Aus etwas Brühe und der Sahne eine Soße kochen und mit Zitronensaft abschmecken", "Die Klopse in der Soße erwärmen und mit Kartoffeln servieren"],
    },
    "Frikadellen": {
        "tr": ["Ekmeği suda ıslatıp sıkın, soğanı ince doğrayın", "Kıymayı ekmek, soğan, yumurta ve tuzla yoğurun", "Yassı köfteler yapın", "Orta ateşte her yüzü 6-7 dakika, iyice pişene kadar kızartın"],
        "de": ["Das Brot in Wasser einweichen und ausdrücken, die Zwiebel fein hacken", "Das Hackfleisch mit Brot, Zwiebel, Ei und Salz verkneten", "Zu flachen Frikadellen formen", "Bei mittlerer Hitze etwa 6 bis 7 Minuten pro Seite durchbraten"],
    },
    "Cheese and Leek Soup": {
        "tr": ["Pırasayı ve soğanı doğrayın", "Kıymayı kavurun, ardından pırasa ve soğanı ekleyip yumuşatın", "Su ekleyip kısık ateşte pişirin", "Rendelenmiş peyniri eritip kremayı karıştırın"],
        "de": ["Den Lauch in Ringe schneiden und die Zwiebel hacken", "Das Hackfleisch anbraten, dann Lauch und Zwiebel dazugeben und weich dünsten", "Wasser angießen und köcheln lassen", "Den geriebenen Käse darin schmelzen und die Sahne einrühren"],
    },
    "Creamy Mushrooms": {
        "tr": ["Mantarları dilimleyin, soğanı doğrayın", "Mantar ve soğanı tereyağında altın rengi olana kadar kızartın", "Kremayı ekleyip koyulaşana kadar pişirin, ardından tatlandırın"],
        "de": ["Die Pilze in Scheiben schneiden und die Zwiebel hacken", "Pilze und Zwiebel in Butter goldbraun braten", "Die Sahne angießen, sämig einkochen und abschmecken"],
    },
    "Peas and Carrots": {
        "tr": ["Havuçları soyup küp küp kesin", "Havuçları az tuzlu suda pişirin, son 5 dakikada bezelyeyi ekleyin", "Süzüp tereyağı ve bir tutam şekerle harmanlayın"],
        "de": ["Die Möhren schälen und würfeln", "Die Möhren in wenig Salzwasser garen und die Erbsen für die letzten 5 Minuten dazugeben", "Abgießen und mit Butter und einer Prise Zucker schwenken"],
    },
    "German Potato Soup": {
        "tr": ["Patates ve havucu soyup küp küp kesin; pırasa ve soğanı doğrayın", "Soğan ve pırasayı biraz yağda yumuşatın", "Patates, havuç ve suyu ekleyip yumuşayana kadar kısık ateşte pişirin", "Çorbanın bir kısmını ezip dilimlenmiş sosisi içinde ısıtın"],
        "de": ["Kartoffeln und Karotte schälen und würfeln, Lauch und Zwiebel schneiden", "Zwiebel und Lauch in etwas Öl anschwitzen", "Kartoffeln, Karotte und Wasser dazugeben und weich köcheln lassen", "Einen Teil der Suppe zerstampfen und die Wurstscheiben darin erhitzen"],
    },
    "Bread Dumplings": {
        "tr": ["Bayat ekmeği küp küp kesip ılık sütte ıslatın", "Doğranmış soğanı tereyağında yumuşatın", "Ekmeği soğan, yumurta ve tuzla karıştırıp ıslak elle top şeklinde yuvarlayın", "Tuzlu suda kaynatmadan hafif ateşte pişirin"],
        "de": ["Altbackenes Brot würfeln und in warmer Milch einweichen", "Die gehackte Zwiebel in Butter weich dünsten", "Das Brot mit Zwiebel, Ei und Salz vermengen und mit nassen Händen zu Knödeln formen", "In Salzwasser sanft garziehen lassen, ohne dass es kocht"],
    },
    "Strammer Max": {
        "tr": ["Bir dilim ekmeğe tereyağı sürün", "Yumurtayı tereyağında akı pişip sarısı akışkan kalacak şekilde kızartın", "Yumurtayı ekmeğin üzerine koyup hemen servis edin"],
        "de": ["Eine Brotscheibe mit Butter bestreichen", "Ein Spiegelei in Butter braten, bis das Eiweiß gestockt und das Eigelb noch weich ist", "Das Ei auf das Brot legen und sofort servieren"],
    },
}


def translate_steps(recipe_name: str, steps: list[str]) -> list[str]:
    """Tarif adımlarını mevcut dile çevirir; çeviri yoksa veya adım sayısı tutmazsa adımlar aynen döner."""
    translated = RECIPE_STEPS.get(recipe_name or "", {}).get(get_language())
    if not translated or len(translated) != len(steps or []):
        return steps
    return translated


# Tarih biçimleri (veri ISO "YYYY-MM-DD" kalır; yalnız ekranda biçimlenir).
MONTHS_SHORT = {
    "tr": ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "de": ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sept.", "Okt.", "Nov.", "Dez."],
}


def _split_iso(value):
    try:
        y, m, d = (int(x) for x in str(value)[:10].split("-"))
        if not (1 <= m <= 12 and 1 <= d <= 31):
            raise ValueError
        return y, m, d
    except (TypeError, ValueError):
        return None


def format_date(value) -> str:
    """'2026-11-30' → TR/DE '30.11.2026', EN '30 Nov 2026'; geçersizse aynen döner."""
    parts = _split_iso(value)
    if not parts:
        return value
    y, m, d = parts
    if get_language() == "en":
        return f"{d} {MONTHS_SHORT['en'][m - 1]} {y}"
    return f"{d:02d}.{m:02d}.{y}"


def format_date_short(value) -> str:
    """Grafik ekseni için kısa tarih: TR '29 Kas', EN '29 Nov', DE '29. Nov.'."""
    parts = _split_iso(value)
    if not parts:
        return value
    _, m, d = parts
    lang = get_language()
    month = MONTHS_SHORT.get(lang, MONTHS_SHORT["en"])[m - 1]
    return f"{d}. {month}" if lang == "de" else f"{d} {month}"


def format_week(value) -> str:
    """Haftanın başlangıç (pazartesi) tarihinden hafta etiketi: '23 Kas haftası'."""
    return t("week_of").format(date=format_date_short(value))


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
    "translate_steps", "format_date", "format_date_short", "format_week",
]