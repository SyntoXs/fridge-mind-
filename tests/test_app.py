"""
UI testleri (4.18) — Streamlit AppTest ile dört sekme.

Kişi 1/2/3'ün gerçek modülleri bu branch'te yok; tests/fakes içindeki
sözleşmeye uyan sahte modüller fridgemind.* adıyla kaydedilir. Merge
sonrası aynı senaryolar gerçek modüllerle T01–T16 kapsamında tekrar edilir.
"""

from datetime import date, timedelta
from pathlib import Path

import pytest
import streamlit
from streamlit.testing.v1 import AppTest
from streamlit.runtime.scriptrunner import get_script_run_ctx
from streamlit.testing.v1.element_tree import Radio, Selectbox

from fridgemind import translations
from tests import fakes
from tests.fakes import image_recognition as fake_cv
from tests.fakes import inventory as fake_inv

APP = str(Path(__file__).resolve().parents[1] / "app.py")


_APPTEST_LANGUAGE: dict = {"value": None}


def _index_in_app_language(original):
    """
    Streamlit 1.66 AppTest, radio/selectbox seçimini bulmak için uygulamanın
    format_func'ını (ör. translate_unit) test iş parçacığında çağırır. Orada
    ScriptRunContext olmadığı için st.session_state boştur ve get_language()
    varsayılan "tr" döner; ekran İngilizce iken "adet" aranır ve ValueError
    oluşur. Bu sarmalayıcı, index hesaplanırken uygulama oturumundaki dili
    geçici olarak kullanılabilir yapar. Uygulama kodu değişmez.
    Testlerde değer seçerken ekranda görünen etiket verilir (ör. "liter").
    """
    def index(self):
        try:
            _APPTEST_LANGUAGE["value"] = self.root.session_state["language"]
        except KeyError:
            _APPTEST_LANGUAGE["value"] = None
        try:
            return original.fget(self)
        finally:
            _APPTEST_LANGUAGE["value"] = None
    return property(index)


@pytest.fixture(autouse=True)
def apptest_format_func_shim(monkeypatch):
    real_get_language = translations.get_language

    def get_language():
        if get_script_run_ctx(suppress_warning=True) is None and _APPTEST_LANGUAGE["value"]:
            return _APPTEST_LANGUAGE["value"]
        return real_get_language()

    monkeypatch.setattr(translations, "get_language", get_language)
    monkeypatch.setattr(Radio, "index", _index_in_app_language(Radio.index))
    monkeypatch.setattr(Selectbox, "index", _index_in_app_language(Selectbox.index))


@pytest.fixture(autouse=True)
def fake_modules(tmp_path, monkeypatch):
    fakes.install()
    fakes.reset()
    # Tercihler gerçek SQLite modülüyle çalışır; her test geçici bir veritabanı kullanır.
    from fridgemind import database, history, preferences
    db = tmp_path / "prefs.db"
    database.init_db(db)
    monkeypatch.setattr(preferences, "DB_PATH", db)
    monkeypatch.setattr(history, "DB_PATH", db)
    yield
    fakes.reset()
    fakes.uninstall()


def run_app(lang: str = "en", page: str = "photo") -> AppTest:
    """Dil seçilmiş ve verilen sayfa açık olarak uygulamayı başlatır."""
    at = AppTest.from_file(APP, default_timeout=20)
    at.session_state["language"] = lang
    at.session_state["language_chosen"] = True
    at.session_state["profile_ready"] = True          # profil oluşturma ekranı ayrı testlerde
    at.session_state["page"] = page
    at.run()
    assert not at.exception, at.exception
    return at


def go_to(at: AppTest, page: str) -> AppTest:
    """Sol menüdeki düğmeyle sayfa değiştirir."""
    next(b for b in at.button if b.key == f"nav_{page}").click()
    at.run()
    return at


def texts(elements) -> str:
    return " | ".join(str(e.value) for e in elements)


def button(at: AppTest, key: str):
    return next(b for b in at.button if b.key == key)


# --- Açılış ve boş DB (T02) ---
def test_app_opens_with_four_pages_on_empty_db():
    at = run_app()
    assert [b.key for b in at.button if (b.key or "").startswith("nav_")] == [
        "nav_photo", "nav_inventory", "nav_recipes", "nav_cooked", "nav_preferences", "nav_analytics"]
    info = ""
    for page in ("inventory", "recipes", "analytics"):
        at = go_to(at, page)
        assert not at.exception
        info += texts(at.info)
    assert "Inventory is empty" in info
    assert "Add ingredients to inventory first" in info
    assert "No consumption/waste records yet" in info


# --- İlk açılışta dil seçimi; sol menüyle sayfa değişimi ---
def test_language_must_be_chosen_before_any_page():
    at = AppTest.from_file(APP, default_timeout=20).run()
    assert not at.exception
    assert [b.key for b in at.button] == ["lang_tr", "lang_en", "lang_de"]
    assert not at.text_input and not at.dataframe and not at.header   # hiçbir sayfa yok



def test_welcome_screen_greets_in_each_language_and_lists_features():
    """Dil seçim ekranı: her dil kendi kartında, altında uygulamanın dört özelliği."""
    at = AppTest.from_file(APP, default_timeout=20).run()
    body = texts(at.markdown)
    assert texts(at.subheader).count("Hoş geldin!") == 1
    for hello in ("Welcome!", "Willkommen!"):
        assert hello in texts(at.subheader)
    assert [b.label for b in at.button] == ["Türkçe · Başla", "English · Start", "Deutsch · Los geht's"]
    for feature in ("Fotoğraftan malzeme tanıma", "Market fişi okuma", "100 tarif, 3 mutfak",
                    "Tüketim ve israf analizi"):
        assert feature in body
    assert not at.exception

@pytest.mark.parametrize("code, page_title", [("tr", "Fotoğraf veya fiş yükle"),
                                              ("en", "Upload a photo or receipt"), ("de", "Foto oder Kassenbon hochladen")])
def test_language_button_opens_app_in_that_language(code, page_title):
    at = AppTest.from_file(APP, default_timeout=20).run()
    next(b for b in at.button if b.key == f"lang_{code}").click()
    at.run()
    assert at.session_state["language"] == code
    at.button(key="onboard_skip").click().run()                    # profil ekranı: atla
    assert page_title in texts(at.header)
    assert any(b.key == "nav_photo" for b in at.button)


def test_sidebar_buttons_switch_pages_and_mark_active():
    fake_inv.add_ingredient("egg", 2, "piece")
    at = run_app()
    assert "Upload a photo or receipt" in texts(at.header)
    at = go_to(at, "inventory")
    assert "Inventory" in texts(at.header) and "Upload a photo or receipt" not in texts(at.header)
    active = [b.key for b in at.button if (b.key or "").startswith("nav_") and b.proto.type == "primary"]
    assert active == ["nav_inventory"]
    at = go_to(at, "recipes")
    assert "Recipe suggestions" in texts(at.header)
    at = go_to(at, "analytics")
    assert "Consumption and waste analytics" in texts(at.header)


@pytest.mark.parametrize("lang, title", [("tr", "Envanter"), ("en", "Inventory"), ("de", "Inventar")])
def test_language_switch_does_not_change_stock_keys(lang, title):
    fake_inv.add_ingredient("egg", 2, "piece")
    at = run_app(lang, page="inventory")
    assert title in texts(at.header)
    assert fake_inv.get_ingredients()[0]["name"] == "egg"


# --- 4.3 CV modülü yokken manuel akış çalışır ---
def test_missing_cv_module_shows_error_and_manual_add_still_works():
    fakes.install(include_image=False)
    import sys
    sys.modules["fridgemind.image_recognition"] = None  # import -> ImportError

    try:
        at = run_app()
        assert "Image recognition is unavailable" in texts(at.error)
        at.text_input(key="manual_name_0").input("Tomato")
        at.number_input(key="manual_qty_0").set_value(2.0)
        at.button[0].click()  # form submit butonu
        at.run()
        assert [i["name"] for i in fake_inv.get_ingredients()] == ["tomato"]
        assert "added" in texts(at.success)
    finally:
        sys.modules.pop("fridgemind.image_recognition", None)


# --- Kaynak sütunu çevrilir; veritabanında kod kalır ---
@pytest.mark.parametrize("lang, manual, photo", [
    ("tr", "Manuel", "Fotoğraf"), ("en", "Manual", "Photo"), ("de", "Manuell", "Foto"),
])
def test_inventory_source_column_is_translated(lang, manual, photo):
    fake_inv.add_ingredient("egg", 2, "piece")
    fake_inv.add_ingredient("milk", 1, "l", source="image")
    at = run_app(lang, page="inventory")
    table = next(df.value for df in at.dataframe if len(df.value) == 2)
    assert set(table.iloc[:, -1]) == {manual, photo}
    assert {i["source"] for i in fake_inv.get_ingredients()} == {"manual", "image"}


# --- 4.6 Manuel CRUD (T03, T04) ---
def submit_manual(at: AppTest, name: str) -> AppTest:
    at.text_input(key="manual_name_0").input(name)
    next(b for b in at.button if "FormSubmitter:manual_add" in b.id).click()
    at.run()
    return at



def test_manual_form_is_cleared_after_success_so_second_click_adds_nothing():
    """Dolu kalan formda "Ekle"ye yeniden basınca aynı malzeme ikinci kez ekleniyordu."""
    at = run_app("tr")
    at.number_input(key="manual_qty_0").set_value(2.0)
    at = submit_manual(at, "domates")
    assert [(i["name"], i["quantity"]) for i in fake_inv.get_ingredients()] == [("tomato", 2.0)]
    assert at.text_input(key="manual_name_1").value == ""                 # form boşaldı
    next(b for b in at.button if "FormSubmitter:manual_add" in b.id).click()
    at.run()
    assert [(i["name"], i["quantity"]) for i in fake_inv.get_ingredients()] == [("tomato", 2.0)]
    assert "Malzeme adı boş olamaz." in texts(at.error)


def test_manual_add_keeps_input_when_rejected():
    at = run_app("tr")
    at.number_input(key="manual_qty_0").set_value(0.0)
    at = submit_manual(at, "süt")
    assert at.text_input(key="manual_name_0").value == "süt"              # hatalı girişte yazılan kalır


@pytest.mark.parametrize("name, warned", [("domatez", True), ("domates", False), ("Eggs", False)])
def test_manual_add_warns_when_name_is_in_no_recipe(name, warned):
    """Yazım hatası ("domatez") envantere sessizce giriyor ve hiçbir tarifte kullanılmıyordu."""
    at = submit_manual(run_app("tr"), name)
    assert "eklendi" in texts(at.success)                                  # ekleme engellenmiyor
    assert ("hiçbir tarifte geçmiyor" in texts(at.warning)) == warned
    if warned:
        assert '"domatez"' in texts(at.warning)


def test_photo_row_warns_when_name_is_edited_to_one_in_no_recipe(uploaded):
    at = detect(run_app("tr"))
    k0 = photo_key(b"photo-1", 0)
    assert "hiçbir tarifte geçmiyor" not in " ".join(m.value for m in at.markdown)
    at.text_input(key=f"{k0}_name_tr").input("domatez")
    at.run()
    assert any("hiçbir tarifte geçmiyor" in m.value and "domatez" in m.value for m in at.markdown)

def test_manual_add_empty_name_shows_error():
    at = submit_manual(run_app(), "   ")
    assert "Ingredient name cannot be empty." in texts(at.error)
    assert fake_inv.get_ingredients() == []


def test_manual_add_rejects_zero_quantity():
    """Envanter 0'ı kabul ediyor ama 0'lık satır listede görünmez; "eklendi" denmemeli."""
    at = run_app("tr")
    at.number_input(key="manual_qty_0").set_value(0.0)
    at = submit_manual(at, "süt")
    assert "Miktar sıfırdan büyük olmalı." in texts(at.error)
    assert fake_inv.get_ingredients() == [] and "eklendi" not in texts(at.success)


# --- Malzeme adı seçilen dilde yazılır, veritabanına İngilizce anahtar gider ---
@pytest.mark.parametrize("lang, typed, key", [
    ("tr", "Domates", "tomato"), ("tr", "yumurta", "egg"), ("tr", "süt", "milk"),
    ("tr", "Soğan", "onion"), ("tr", "ISPANAK", "spinach"), ("tr", "İncir", "incir"),
    ("en", "Tomato", "tomato"), ("de", "Tomate", "tomato"), ("de", "ei", "egg"),
    ("de", "Milch", "milk"), ("tr", "kinoa", "kinoa"),
    ("tr", "Kıyma", "beef"), ("tr", "nohut", "chickpea"), ("tr", "Pırasa", "leek"),
    ("de", "Hackfleisch", "beef"), ("de", "Sahne", "cream"), ("en", "ground beef", "beef"),
    # çoğul ve çekimli yazım: ayrı bir "tomaten" kaydı oluşmasın, tariflerle eşleşsin
    ("de", "Tomaten", "tomato"), ("tr", "Tomaten", "tomato"), ("tr", "domatesler", "tomato"),
    ("en", "eggs", "egg"), ("de", "Kartoffeln", "potato"), ("de", "Zwiebeln", "onion"),
    ("de", "Äpfel", "apple"), ("de", "Möhren", "carrot"), ("tr", "soğanlar", "onion"),
    ("en", "pasta", "pasta"), ("tr", "xyzabc", "xyzabc"),
])
def test_manual_add_accepts_name_in_selected_language(lang, typed, key):
    at = submit_manual(run_app(lang), typed)
    assert [i["name"] for i in fake_inv.get_ingredients()] == [key]


@pytest.mark.parametrize("lang, shown", [("en", "tomato"), ("de", "Tomate"), ("tr", "domates")])
def test_legacy_name_saved_in_another_language_is_shown_in_selected_language(lang, shown):
    """Dil özelliğinden önce Türkçe kaydedilmiş bir ad da seçili dilde görünür."""
    from fridgemind import translations
    fake_inv._ingredients[99] = {"id": 99, "name": "domates", "quantity": 1.0, "unit": "kg",
                                 "expiry_date": None, "source": "manual"}
    at = run_app(lang, page="inventory")
    table = next(df.value for df in at.dataframe if len(df.value) == 1)
    assert shown in set(table.iloc[:, 1])
    assert translations.translate_ingredient("ege") == "ege"     # tanınmayan ad olduğu gibi


@pytest.mark.parametrize("lang, example", [("tr", "domates"), ("en", "tomato"), ("de", "tomate")])
def test_name_hint_and_placeholder_in_selected_language(lang, example):
    at = run_app(lang)
    assert example in texts(at.caption)
    assert at.text_input(key="manual_name_0").placeholder == example


def test_photo_rows_show_names_in_selected_language_and_save_keys(uploaded):
    at = detect(run_app("tr"))
    k0, k1 = photo_key(b"photo-1", 0), photo_key(b"photo-1", 1)
    assert at.text_input(key=f"{k0}_name_tr").value == "domates"
    assert at.text_input(key=f"{k1}_name_tr").value == "süt"
    at.number_input(key=f"{k1}_qty_piece").set_value(1.0)
    at.run()
    button(at, "save_confirmed").click()
    at.run()
    assert {i["name"] for i in fake_inv.get_ingredients()} == {"tomato", "milk"}


def item_widget(widgets, base: str, item_id, lang: str | None = None):
    """Envanterdeki malzeme alanı; anahtarın sonunda kaydın hâlinden türeyen bir ek (ve dil) var."""
    prefix = f"{base}_{item_id}_"
    return next(w for w in widgets
                if w.key and w.key.startswith(prefix) and (lang is None or w.key.endswith(f"_{lang}")))


def test_edit_form_shows_translated_name_and_keeps_key():
    item_id = fake_inv.add_ingredient("tomato", 3, "piece")
    at = run_app("tr", page="inventory")
    assert item_widget(at.text_input, "edit_name", item_id, "tr").value == "domates"
    item_widget(at.number_input, "edit_qty", item_id).set_value(5.0)
    next(b for b in at.button if f"edit_form_{item_id}" in b.id).click()
    at.run()
    assert [(i["name"], i["quantity"]) for i in fake_inv.get_ingredients()] == [("tomato", 5.0)]


def test_edit_form_renames_with_name_in_selected_language():
    item_id = fake_inv.add_ingredient("tomato", 3, "piece")
    at = run_app("de", page="inventory")
    item_widget(at.text_input, "edit_name", item_id, "de").input("Kartoffel")
    next(b for b in at.button if f"edit_form_{item_id}" in b.id).click()
    at.run()
    assert [i["name"] for i in fake_inv.get_ingredients()] == ["potato"]


def test_update_and_delete_refresh_table():
    item_id = fake_inv.add_ingredient("tomato", 3, "piece")
    at = run_app(page="inventory")

    item_widget(at.number_input, "edit_qty", item_id).set_value(5.0)
    next(b for b in at.button if f"edit_form_{item_id}" in b.id).click()
    at.run()
    assert fake_inv.get_ingredients()[0]["quantity"] == 5.0
    assert "Updated." in texts(at.success)

    button(at, f"delete_{item_id}").click()
    at.run()
    assert fake_inv.get_ingredients() == []
    assert "Inventory is empty" in texts(at.info)


# --- 4.7 Tüketim (T11) ---
def test_use_ingredient_updates_stock_and_event():
    item_id = fake_inv.add_ingredient("egg", 10, "piece")
    at = run_app(page="inventory")
    item_widget(at.number_input, "use_amount", item_id).set_value(3.0)
    button(at, f"use_btn_{item_id}").click()
    at.run()

    assert fake_inv.get_ingredients()[0]["quantity"] == 7.0
    events = fake_inv.get_events()
    assert [(e["event_type"], e["quantity"]) for e in events] == [("used", 3.0)]
    assert "Use recorded." in texts(at.success)
    at = go_to(at, "analytics")
    assert at.metric[0].value == "1"


def test_use_zero_amount_is_rejected():
    item_id = fake_inv.add_ingredient("egg", 10, "piece")
    at = run_app(page="inventory")
    button(at, f"use_btn_{item_id}").click()
    at.run()
    assert "Quantity must be greater than zero." in texts(at.error)
    assert fake_inv.get_events() == []


# --- 4.8 İsraf (T12) ---
def test_record_waste_with_reason():
    item_id = fake_inv.add_ingredient("milk", 2, "l")
    at = run_app(page="inventory")
    item_widget(at.number_input, "waste_amount", item_id).set_value(0.5)
    at.selectbox(key=f"waste_reason_{item_id}_en").set_value("Expired")
    button(at, f"waste_btn_{item_id}").click()
    at.run()

    assert fake_inv.get_ingredients()[0]["quantity"] == 1.5
    event = fake_inv.get_events()[0]
    assert (event["event_type"], event["quantity"], event["reason"]) == ("wasted", 0.5, "expired")
    assert "Waste recorded." in texts(at.success)


# --- 4.10 / 4.15 Analiz ---
def test_expiring_warning_shown_without_events():
    soon = (date.today() + timedelta(days=1)).isoformat()
    past = (date.today() - timedelta(days=1)).isoformat()
    fake_inv.add_ingredient("milk", 1, "l", expiry_date=soon)
    fake_inv.add_ingredient("egg", 2, "piece", expiry_date=past)
    at = run_app(page="analytics")

    assert "No consumption/waste records yet" in texts(at.info)
    tables = [df.value for df in at.dataframe]
    names = [list(t["Ingredient"]) for t in tables if "Ingredient" in t]
    assert ["milk"] in names  # yaklaşan
    assert ["egg"] in names   # geçmiş


def test_db_error_is_not_shown_as_empty_events():
    fake_inv.FAIL_GET_EVENTS = True
    at = run_app(page="analytics")
    assert "Could not load consumption/waste records" in texts(at.error)
    assert "No consumption/waste records yet" not in texts(at.info)


def test_analytics_units_are_separate_rows():
    l_id = fake_inv.add_ingredient("milk", 2, "l")
    ml_id = fake_inv.add_ingredient("cream", 1000, "ml")
    fake_inv.use_ingredient(l_id, 1)
    fake_inv.use_ingredient(ml_id, 500)
    at = run_app(page="analytics")
    assert not at.exception
    by_ing = [df.value for df in at.dataframe
              if {"Ingredient", "Unit", "Quantity"} <= set(df.value.columns)]
    rows = {(r["Ingredient"], r["Unit"], r["Quantity"])
            for t in by_ing for _, r in t.iterrows()}
    assert ("milk", "liter", "1") in rows                 # miktar yerel biçimli metin (qty_columns)
    assert ("cream", "milliliter", "500") in rows


# --- 4.14 Tarif ayrıntısı ---
def test_recipe_details_show_time_and_steps():
    fake_inv.add_ingredient("egg", 2, "piece")
    fake_inv.add_ingredient("tomato", 2, "piece")
    at = run_app(page="recipes")
    labels = [e.label for e in at.expander]
    assert any("Menemen" in label for label in labels)
    body = texts(at.markdown)
    assert "Preparation time" in body
    assert "1. " in body


# --- Tarih biçimleri, hafta etiketi, boş grafik alanı ---
@pytest.mark.parametrize("lang, full, short, week", [
    ("tr", "30.11.2026", "29 Kas", "23 Kas haftası"),
    ("en", "30 Nov 2026", "29 Nov", "Week of 23 Nov"),
    ("de", "30.11.2026", "29. Nov.", "Woche ab 23. Nov."),
])
def test_date_formats_in_each_language(lang, full, short, week, monkeypatch):
    from fridgemind import translations
    monkeypatch.setattr(translations, "get_language", lambda: lang)
    assert translations.format_date("2026-11-30") == full
    assert translations.format_date_short("2026-11-29") == short
    assert translations.format_week("2026-11-23") == week
    assert translations.format_date(None) is None and translations.format_date("bozuk") == "bozuk"


def test_inventory_and_analytics_tables_show_formatted_dates():
    soon = (date.today() + timedelta(days=1))
    fake_inv.add_ingredient("milk", 1, "l", expiry_date=soon.isoformat())
    at = run_app("tr", page="inventory")
    inv_table = next(df.value for df in at.dataframe if len(df.value) == 1)
    assert soon.strftime("%d.%m.%Y") in set(inv_table.iloc[:, 4])
    at = go_to(at, "analytics")
    assert soon.strftime("%d.%m.%Y") in set(at.dataframe[0].value.iloc[:, 3])


def test_weekly_table_shows_week_label_and_no_waste_caption():
    item_id = fake_inv.add_ingredient("egg", 10, "piece")
    fake_inv.use_ingredient(item_id, 2)
    at = run_app("tr", page="analytics")
    assert "İsraf kaydı yok." in texts(at.caption)        # israf grafiği yerine yazı
    at.get("button_group")[0].set_value("week").run()
    week_cells = set(at.dataframe[-1].value.iloc[:, 0])
    assert all(c.endswith("haftası") for c in week_cells), week_cells


# --- Tercihler sayfası ve tarif süzme ---
PREF_RECIPES = [
    {"id": 1, "name": "Peanut Toast", "ingredients": ["peanut", "bread"], "instructions": ["Toast"],
     "preparation_minutes": 5},
    {"id": 2, "name": "Omelette", "ingredients": ["egg", "milk"], "instructions": ["Cook"],
     "preparation_minutes": 10},
    {"id": 3, "name": "Rice with Mushrooms", "ingredients": ["rice", "mushroom"], "instructions": ["Cook"],
     "preparation_minutes": 20},
    {"id": 4, "name": "Bread with Tomato", "ingredients": ["bread", "tomato"], "instructions": ["Slice"],
     "preparation_minutes": 5},
]


@pytest.fixture
def pref_recipes(monkeypatch):
    monkeypatch.setattr(fakes.recipe_engine, "load_recipes", lambda *a, **k: PREF_RECIPES)
    for name in ("peanut", "bread", "egg", "milk", "rice", "mushroom", "tomato"):
        fake_inv.add_ingredient(name, 1, "piece")


def recipe_titles(at):
    return [e.label.split("   ")[0] for e in at.expander]       # ad, rozet ve eşleşme arasında üç boşluk


def test_preferences_page_saves_diet_and_servings_and_keeps_them():
    from fridgemind import preferences
    at = run_app("tr", page="preferences")
    at.selectbox[0].set_value("vegan")
    at.number_input[0].set_value(4)
    at.button(key="FormSubmitter:preferences_form-Kaydet").click().run()
    assert "Tercihler kaydedildi." in texts(at.success)
    assert (preferences.get_preferences().diet, preferences.get_preferences().servings) == ("vegan", 4)
    again = run_app("tr", page="preferences")              # uygulama yeniden açıldı
    assert again.selectbox[0].value == "vegan" and again.number_input[0].value == 4


def test_preferences_page_adds_and_removes_allergy():
    from fridgemind import preferences
    at = run_app("tr", page="preferences")
    at.text_input(key="pref_new_alerji").set_value("  Fıstık ")
    at.button(key="pref_add_alerji").click().run()
    assert preferences.get_preferences().allergies == {"fıstık"}
    assert at.text_input(key="pref_new_alerji").value == ""
    at.button(key="pref_del_alerji_fıstık").click().run()
    assert preferences.get_preferences().allergies == set()
    at.text_input(key="pref_new_alerji").set_value("Eier")  # Almanca yazılan ad Türkçe görünür
    at.button(key="pref_add_alerji").click().run()
    assert "yumurta" in texts(at.markdown) and "eier" not in texts(at.markdown)
    at.button(key="pref_del_alerji_egg").click().run()
    at.button(key="pref_add_alerji").click().run()          # boş ad: hata, kayıt yok
    assert at.error and preferences.get_preferences().allergies == set()



def test_preference_duplicates_and_allergy_overlap_give_feedback():
    """Aynı ad sessizce yok sayılıyordu; alerjideki ad sevilmeyenlere boşuna ekleniyordu."""
    from fridgemind import preferences
    at = run_app("tr", page="preferences")
    for text in ("Süt", "süt"):                                              # ikincisi: zaten listede
        at.text_input(key="pref_new_alerji").set_value(text)
        at.button(key="pref_add_alerji").click().run()
    assert preferences.get_preferences().allergies == {"milk"}
    assert '"süt" zaten listede.' in texts(at.info)
    assert at.text_input(key="pref_new_alerji").value == ""
    at.text_input(key="pref_new_sevilmeyen").set_value("milk")              # alerjide var: eklenmez
    at.button(key="pref_add_sevilmeyen").click().run()
    assert preferences.get_preferences().dislikes == set()
    assert "alerjilerinde var" in texts(at.info)
    at.text_input(key="pref_new_sevilmeyen").set_value("soğan")             # sevilmeyen → alerji: eklenir
    at.button(key="pref_add_sevilmeyen").click().run()
    at.text_input(key="pref_new_alerji").set_value("soğan")
    at.button(key="pref_add_alerji").click().run()
    prefs = preferences.get_preferences()
    assert "onion" in prefs.allergies and "onion" in prefs.dislikes
    assert not at.exception

def test_preference_warns_when_term_matches_no_recipe(pref_recipes):
    from fridgemind import preferences
    at = run_app("tr", page="preferences")
    at.text_input(key="pref_new_alerji").set_value("yumurtta")              # yazım hatası
    at.button(key="pref_add_alerji").click().run()
    assert preferences.get_preferences().allergies == {"yumurtta"}         # kaydedildi ama uyarı var
    assert "\"yumurtta\" hiçbir tarifte geçmiyor" in texts(at.warning)
    assert "yumurtta :orange[:material/help: tariflerde geçmiyor]" in texts(at.markdown)
    at.text_input(key="pref_new_alerji").set_value("Eier")                 # tariflerde var: uyarı yok
    at.button(key="pref_add_alerji").click().run()
    assert not at.warning
    assert "yumurta :orange" not in texts(at.markdown) and "yumurta" in texts(at.markdown)


@pytest.mark.parametrize("lang, label", [("tr", "süt ürünleri"), ("en", "dairy"), ("de", "Milchprodukte")])
def test_group_preference_is_shown_in_selected_language(pref_recipes, lang, label):
    from fridgemind import preferences
    preferences.add_ingredient("Milchprodukte", "alerji")
    at = run_app(lang, page="preferences")
    labels = [str(m.value) for m in at.markdown]
    assert label in labels and "milchprodukte" not in labels


def test_peanut_allergy_hides_peanut_recipes_even_with_show_disliked(pref_recipes):
    from fridgemind import preferences
    preferences.add_ingredient("fıstık", "alerji")
    preferences.add_ingredient("peanut", "alerji")
    preferences.add_ingredient("mantar", "sevilmeyen")
    at = run_app("tr", page="recipes")
    assert "Peanut Toast" not in recipe_titles(at) and len(recipe_titles(at)) == 2
    assert "Tercihlerine göre 2 tarif gizlendi." in texts(at.info)
    at.checkbox(key="show_disliked").check().run()
    assert "Peanut Toast" not in recipe_titles(at)          # alerji filtresi checkbox'tan etkilenmez
    assert len(recipe_titles(at)) == 3 and "Tercihlerine göre 1 tarif gizlendi." in texts(at.info)


def test_show_disliked_checkbox_only_when_dislikes_exist(pref_recipes):
    at = run_app("en", page="recipes")
    assert not [c for c in at.checkbox if c.key == "show_disliked"] and not at.info


def test_vegan_hides_egg_and_milk_recipes(pref_recipes):
    from fridgemind import preferences
    preferences.save_preferences("vegan", 2)
    at = run_app("en", page="recipes")
    assert "Omelette" not in recipe_titles(at)
    assert "1 recipe hidden based on your preferences." in texts(at.info)


def test_disliked_recipes_return_with_checkbox(pref_recipes):
    from fridgemind import preferences
    preferences.add_ingredient("mantar", "sevilmeyen")
    at = run_app("en", page="recipes")
    assert "Rice with Mushrooms" not in recipe_titles(at)
    at.checkbox(key="show_disliked").check().run()
    assert "Rice with Mushrooms" in recipe_titles(at) and len(recipe_titles(at)) == 4


# --- "Bunu pişirdim", favoriler, Pişirdiklerim ---
COOK_RECIPE = {"id": 25, "name": "Eggs with Tomato", "ingredients": ["egg", "tomato"],
               "instructions": ["Cook"], "preparation_minutes": 10, "servings": 2,
               "quantities": {"egg": {"amount": 2, "unit": "piece"}, "tomato": {"amount": 1, "unit": "piece"}}}


@pytest.fixture
def cook_setup(monkeypatch):
    """Tarif kartı sahte envanterden, pişirme gerçek SQLite (geçici) envanterden okur."""
    import sqlite3
    from fridgemind import history
    monkeypatch.setattr(fakes.recipe_engine, "load_recipes", lambda *a, **k: [COOK_RECIPE])
    fake_inv.add_ingredient("egg", 6, "piece")
    fake_inv.add_ingredient("tomato", 3, "piece")
    conn = sqlite3.connect(history.DB_PATH)
    conn.executemany("INSERT INTO ingredients (name, quantity, unit, created_at) VALUES (?, ?, 'piece', '2026-11-29T10:00:00')",
                     [("egg", 6), ("tomato", 3)])
    conn.commit()
    conn.close()
    return history


def db_eggs(history):
    import sqlite3
    conn = sqlite3.connect(history.DB_PATH)
    n = conn.execute("SELECT SUM(quantity) FROM ingredients WHERE name = 'egg'").fetchone()[0]
    conn.close()
    return n


def click(at, key):
    next(b for b in at.button if b.key == key).click()
    return at.run()


def test_cook_dialog_confirm_deducts_and_undo_restores(cook_setup):
    history = cook_setup
    at = run_app("tr", page="recipes")
    at = click(at, "rec_cook_25")
    assert not at.exception
    assert "Yeterli" in " ".join(str(v) for v in at.dataframe[-1].value.iloc[:, 4])
    at = click(at, "cook_confirm")
    assert db_eggs(history) == 4                                  # 6 yumurta − 2 = 4
    assert any("pişirildi" in str(s.value) for s in at.success)
    at = click(at, "undo_cook")
    assert db_eggs(history) == 6 and history.get_history() == []
    assert any("geri alındı" in str(s.value) for s in at.success)


def test_cook_dialog_shows_shortage_and_cook_anyway(cook_setup):
    import sqlite3
    history = cook_setup
    conn = sqlite3.connect(history.DB_PATH)
    conn.execute("UPDATE ingredients SET quantity = 1 WHERE name = 'egg'")
    conn.commit()
    conn.close()
    at = run_app("tr", page="recipes")
    at = click(at, "rec_cook_25")
    confirm = next(b for b in at.button if b.key == "cook_confirm")
    assert confirm.disabled and "Yetersiz" in " ".join(str(v) for v in at.dataframe[-1].value.iloc[:, 4])
    at = click(at, "cook_anyway")
    assert db_eggs(history) == 0 and len(history.get_history()) == 1


def test_cook_dialog_amounts_use_comma_in_turkish(cook_setup):
    """Pişirme penceresindeki miktarlar uygulamanın geri kalanı gibi virgüllü ("1,5 adet")."""
    import sqlite3
    history = cook_setup
    conn = sqlite3.connect(history.DB_PATH)
    conn.execute("UPDATE ingredients SET quantity = 1.5 WHERE name = 'egg'")
    conn.commit()
    conn.close()
    at = click(run_app("tr", page="recipes"), "rec_cook_25")
    in_stock = [str(v) for v in at.dataframe[-1].value.iloc[:, 2]]
    assert "1,5 adet" in in_stock and not any("1.5" in v for v in in_stock)


def test_favorite_button_and_cooked_page(cook_setup):
    history = cook_setup
    at = run_app("en", page="recipes")
    assert next(b for b in at.button if b.key == "rec_fav_25").label.startswith("☆")
    at = click(at, "rec_fav_25")
    assert history.is_favorite(25)
    assert next(b for b in at.button if b.key == "rec_fav_25").label.startswith("★")
    history.cook_recipe(COOK_RECIPE, 2)
    at = go_to(at, "cooked")
    labels = texts(at.markdown)
    assert "Eggs with Tomato" in labels and "2 servings" in labels
    assert any(b.key == "fav_cook_25" for b in at.button) and any(b.key.startswith("hist_cook_") for b in at.button)
    at = click(at, "fav_del_25")
    assert not history.is_favorite(25) and "No favorite recipes yet" in texts(at.caption)


def test_cooked_page_history_filter(cook_setup):
    import sqlite3
    history = cook_setup
    old = history.cook_recipe(COOK_RECIPE, 2)
    conn = sqlite3.connect(history.DB_PATH)
    conn.execute("UPDATE cooking_history SET cooked_at = '2020-01-01T10:00:00' WHERE id = ?", (old,))
    conn.commit()
    conn.close()
    at = run_app("tr", page="cooked")
    assert any(b.key == f"hist_cook_{old}" for b in at.button)
    at.get("button_group")[0].set_value("7").run()
    assert not any(b.key == f"hist_cook_{old}" for b in at.button)
    assert "Bu dönemde pişirme kaydı yok." in texts(at.caption)


def test_analytics_cooking_section_empty_then_charts(cook_setup):
    history = cook_setup
    at = run_app("tr", page="analytics")
    assert "Henüz pişirme kaydı yok." in texts(at.info)
    history.cook_recipe(COOK_RECIPE, 2)
    at = run_app("tr", page="analytics")
    assert "Henüz pişirme kaydı yok." not in texts(at.info) and not at.exception
    charts = at.get("vega_lite_chart")
    assert len(charts) >= 2



@pytest.mark.parametrize("base, btn", [("use_amount", "use_btn"), ("waste_amount", "waste_btn")])
def test_edit_form_follows_stock_after_use_or_waste(base, btn):
    """Tüketimden sonra düzenleme formunda eski miktar kalıyor, Güncelle tüketimi geri alıyordu."""
    item_id = fake_inv.add_ingredient("tomato", 2.0, "kg")
    at = run_app("tr", page="inventory")
    assert item_widget(at.number_input, "edit_qty", item_id).value == 2.0
    item_widget(at.number_input, base, item_id).set_value(0.5)
    button(at, f"{btn}_{item_id}").click()
    at.run()
    assert fake_inv.get_ingredients()[0]["quantity"] == 1.5
    assert item_widget(at.number_input, "edit_qty", item_id).value == 1.5     # form yeni stoğu gösteriyor
    assert item_widget(at.number_input, base, item_id).value == 0.0           # aynı miktar ikinci kez düşülmesin
    next(b for b in at.button if f"edit_form_{item_id}" in b.id).click()      # hiçbir şey değiştirmeden Güncelle
    at.run()
    assert fake_inv.get_ingredients()[0]["quantity"] == 1.5
    assert not at.exception

# --- Dil değişince seçim kutuları ve ad alanları yeni dilde, seçim korunur ---
def test_inventory_widgets_follow_language_and_keep_selection():
    fake_inv.add_ingredient("butter", 1, "kg")
    item_id = fake_inv.add_ingredient("tomato", 2, "piece")
    at = run_app("tr", page="inventory")
    box = next(s for s in at.selectbox if s.key == "selected_ingredient_tr")
    box.set_value(item_id).run()
    next(s for s in at.selectbox if s.key == f"waste_reason_{item_id}_tr").set_value("Bozuldu").run()
    assert item_widget(at.text_input, "edit_name", item_id, "tr").value == "domates"
    at.sidebar.radio[0].set_value("en").run()
    box = next(s for s in at.selectbox if s.key == "selected_ingredient_en")
    assert box.value == item_id and "tomato" in box.options[box.index]   # seçim korundu, etiket İngilizce
    assert item_widget(at.text_input, "edit_name", item_id, "en").value == "tomato"
    assert next(s for s in at.selectbox if s.key == f"waste_reason_{item_id}_en").value == "spoiled"
    assert not at.exception


def test_inventory_quantity_inputs_show_three_decimals_for_kg_and_step_one_for_pieces():
    """Fişten gelen 1,234 kg düzenleme ve kullanım alanlarında "1.23" görünmesin."""
    kg_id = fake_inv.add_ingredient("tomato", 1.234, "kg")
    piece_id = fake_inv.add_ingredient("egg", 10, "piece")
    at = run_app("tr", page="inventory")
    next(s for s in at.selectbox if s.key == "selected_ingredient_tr").set_value(kg_id).run()
    for base in ("edit_qty", "use_amount", "waste_amount"):
        assert item_widget(at.number_input, base, kg_id).proto.format == "%.3f"
    assert item_widget(at.number_input, "edit_qty", kg_id).value == 1.234
    next(s for s in at.selectbox if s.key == "selected_ingredient_tr").set_value(piece_id).run()
    assert item_widget(at.number_input, "use_amount", piece_id).step == 1.0
    assert item_widget(at.number_input, "edit_qty", piece_id).proto.format == "%.2f"


def test_manual_unit_label_follows_language():
    # Elle ekleme bir st.form: gönderilmemiş seçim sunucuya gitmez; etiket yeni dilde görünür.
    at = run_app("tr", page="photo")
    assert next(s for s in at.selectbox if s.key == "manual_unit_0_tr").options[0] == "adet"
    at.sidebar.radio[0].set_value("de").run()
    box = next(s for s in at.selectbox if s.key == "manual_unit_0_de")
    assert box.options[box.index] == "Stück" and not at.exception


def test_saved_servings_are_default_in_cook_dialog(cook_setup):
    from fridgemind import preferences
    preferences.save_preferences("hepsi", 4)
    at = run_app("tr", page="preferences")
    assert "Bunu pişirdim" in at.number_input[0].help
    at = go_to(at, "recipes")
    at = click(at, "rec_cook_25")
    assert next(n for n in at.number_input if n.key == "cook_servings").value == 4
    assert "4 adet" in " ".join(str(v) for v in at.dataframe[-1].value.iloc[:, 1])   # 2 kişilik 2 yumurta → 4


def test_cooked_page_keeps_history_tab_when_language_changes(cook_setup):
    history = cook_setup
    history.cook_recipe(COOK_RECIPE, 2)
    at = run_app("tr", page="cooked")
    # Sekme tıklaması sekmenin kendi değerini değiştirir; art arda iki değişiklik de tutulmalı
    # (default her çalıştırmada değişseydi ikinci tıklama sıfırlanırdı).
    for label in ("Geçmiş", "Favoriler", "Geçmiş"):
        at.session_state["cooked_tab_tr"] = label
        at.run()
        assert at.session_state["cooked_tab_tr"] == label
    assert at.session_state["cooked_tab__value"] == "history"
    at.sidebar.radio[0].set_value("en").run()
    assert at.session_state["cooked_tab_en"] == "History"        # dil değişince de Geçmiş (History)
    assert at.session_state["cooked_tab__value"] == "history" and not at.exception


# --- Market fişi yükleme ---
RECEIPT_RESULT = {
    "items": [
        {"name": "tomato", "quantity": 1.234, "unit": "kg", "line": "DOMATES KG", "confidence": 1.0},
        {"name": "egg", "quantity": 10, "unit": "piece", "line": "YUMURTA 10LU 54,90", "confidence": 1.0},
        {"name": "milk", "quantity": None, "unit": None, "line": "SUT LT TAM YAGLI", "confidence": 1.0},
    ],
    "unknown": ["DET. SIVI 1,5L 89,90"],
    "lines": [],
    "angle": 0.0,
}


@pytest.fixture
def receipt(monkeypatch):
    from fridgemind import receipt_reader
    calls = []
    holder = {"file": FakeUpload(b"receipt-1", "fis.jpg")}
    monkeypatch.setattr(streamlit, "file_uploader", lambda *a, **k: holder["file"])
    monkeypatch.setattr(receipt_reader, "is_available", lambda: True)

    def fake_read(path):
        calls.append(path)
        return RECEIPT_RESULT
    monkeypatch.setattr(receipt_reader, "read_receipt", fake_read)
    return calls


def read_receipt_in_app(lang="tr"):
    # Sekmelerin ikisi de çalıştığı için fiş bölümü sekme seçmeden de ekranda.
    at = run_app(lang, page="photo")
    button(at, "read_receipt_btn").click()
    at.run()
    assert not at.exception, at.exception
    return at


def test_receipt_items_prefill_units_and_quantities_and_save(receipt):
    import hashlib
    at = read_receipt_in_app("tr")
    assert len(receipt) == 1 and not Path(receipt[0]).exists()         # geçici dosya silindi
    rid = "r_" + hashlib.sha256(b"receipt-1").hexdigest()[:16]
    assert at.selectbox(key=f"{rid}_0_unit_tr").value == "kg"
    assert at.number_input(key=f"{rid}_0_qty_kg").value == 1.234
    assert at.number_input(key=f"{rid}_1_qty_piece").value == 10
    assert at.number_input(key=f"{rid}_2_qty_piece").value == 0         # süt: miktar okunamadı
    assert any("Fiş satırı: DOMATES KG" in str(c.value) for c in at.caption)
    assert any("Tanınmayan satırlar (1)" in e.label for e in at.expander)
    assert button(at, "r_save_confirmed").disabled                        # süt satırı miktarsız
    at.checkbox(key=f"{rid}_2_keep").uncheck().run()
    button(at, "r_save_confirmed").click()
    at.run()
    saved = {(i["name"], i["quantity"], i["unit"]) for i in fake_inv.get_ingredients()}
    assert saved == {("tomato", 1.234, "kg"), ("egg", 10, "piece")}
    # Kaydın hemen ardından yalnız başarı mesajı; "daha önce kaydedildi" ile çelişmiyor.
    assert "malzeme envantere eklendi" in texts(at.success)
    assert "daha önce kaydedildi" not in texts(at.success)
    assert button(at, "r_save_confirmed").disabled
    at.run()                                                            # sonraki etkileşimde kaydedildiği yazar
    assert "daha önce kaydedildi" in texts(at.success)


def test_same_receipt_is_not_saved_twice(receipt):
    import hashlib
    # AppTest segment kontrolünde format_func'ı test iş parçacığında Türkçe çağırır; bu yüzden "tr".
    at = read_receipt_in_app("tr")
    rid = "r_" + hashlib.sha256(b"receipt-1").hexdigest()[:16]
    at.checkbox(key=f"{rid}_2_keep").uncheck().run()
    button(at, "r_save_confirmed").click()
    at.run()
    at = read_receipt_in_app("tr")                                      # yeni oturum, aynı fiş
    assert "Bu fişin malzemeleri daha önce kaydedildi" in texts(at.success)
    assert button(at, "r_save_confirmed").disabled


def test_receipt_section_without_easyocr_shows_install_hint(monkeypatch):
    from fridgemind import receipt_reader
    monkeypatch.setattr(receipt_reader, "is_available", lambda: False)
    at = run_app("tr", page="photo")
    assert any("EasyOCR kurulu değil" in str(w.value) for w in at.warning) and not at.exception


def test_receipt_unreadable_image_message(receipt, monkeypatch):
    from fridgemind import receipt_reader

    def bad(path):
        raise receipt_reader.ReceiptImageError("bozuk")
    monkeypatch.setattr(receipt_reader, "read_receipt", bad)
    at = read_receipt_in_app("tr")
    assert any("Fiş görüntüsü açılamadı" in str(w.value) for w in at.warning)


def test_receipt_result_survives_switching_tabs(receipt):
    import hashlib
    at = read_receipt_in_app("tr")
    rid = "r_" + hashlib.sha256(b"receipt-1").hexdigest()[:16]
    for label in ("Buzdolabı fotoğrafı", "Market fişi"):              # buzdolabı sekmesine geçip geri döndü
        at.session_state["photo_source_tr"] = label
        at.run()
        assert at.session_state["photo_source_tr"] == label
    assert at.session_state["photo_source__value"] == "receipt"
    assert at.selectbox(key=f"{rid}_0_unit_tr").value == "kg"        # okunan fiş hâlâ ekranda
    assert len(receipt) == 1                                          # yeniden okunmadı


def test_empty_fridge_detection_suggests_receipt_tab(uploaded, monkeypatch):
    monkeypatch.setattr(fake_cv, "DETECTIONS", [])
    at = detect(run_app("tr"))
    assert "Fotoğrafta malzeme tespit edilemedi" in texts(at.info)
    assert any("Market fişi" in str(c.value) for c in at.caption)


# --- Envanter: stoktan fazla miktar, ondalık ve tarih biçimi ---
def test_using_more_than_stock_shows_exceeds_stock_message():
    item_id = fake_inv.add_ingredient("milk", 1, "l")
    at = run_app("tr", page="inventory")
    item_widget(at.number_input, "use_amount", item_id).set_value(5.0).run()      # sınır yok: değer kabul edilir
    button(at, f"use_btn_{item_id}").click()
    at.run()
    assert "Miktar mevcut stoktan fazla olamaz." in texts(at.error)
    assert fake_inv.get_ingredients()[0]["quantity"] == 1                   # stok değişmedi
    item_widget(at.number_input, "waste_amount", item_id).set_value(2.0).run()
    button(at, f"waste_btn_{item_id}").click()
    at.run()
    assert "Miktar mevcut stoktan fazla olamaz." in texts(at.error)


@pytest.mark.parametrize("lang, label, date_fmt", [
    ("tr", "#1 muz — 0,5 kilogram", "DD.MM.YYYY"),
    ("de", "#1 Banane — 0,5 Kilogramm", "DD.MM.YYYY"),
    ("en", "#1 banana — 0.5 kilogram", "YYYY/MM/DD"),
])
def test_inventory_decimal_and_date_format_follow_language(lang, label, date_fmt):
    fake_inv.add_ingredient("banana", 0.5, "kg")
    at = run_app(lang, page="inventory")
    box = next(s for s in at.selectbox if s.key == f"selected_ingredient_{lang}")
    assert box.options[0] == label
    edit_date = next(d for d in at.date_input if (d.key or "").startswith("edit_date_"))
    assert edit_date.proto.format == date_fmt


@pytest.mark.parametrize("lang, expected", [("tr", "1,234"), ("de", "1,234"), ("en", "1.234")])
def test_table_quantities_use_local_decimal_separator(lang, expected):
    fake_inv.add_ingredient("tomato", 1.234, "kg")
    at = run_app(lang, page="inventory")
    assert list(at.dataframe[0].value.iloc[:, 2]) == [expected]


@pytest.mark.parametrize("lang, expected", [
    ("tr", ["Tarihi geçti (2 gün önce)", "Bugün son gün", "1 gün kaldı", "5 gün kaldı", ""]),
    ("en", ["Expired (2 days ago)", "Last day today", "1 day left", "5 days left", ""]),
    ("de", ["Abgelaufen (vor 2 Tagen)", "Heute letzter Tag", "Noch 1 Tag", "Noch 5 Tage", ""]),
])
def test_inventory_status_column(lang, expected):
    for name, offset in (("milk", -2), ("egg", 0), ("tomato", 1), ("cheese", 5), ("rice", None)):
        expiry = (date.today() + timedelta(days=offset)).isoformat() if offset is not None else None
        fake_inv.add_ingredient(name, 1, "piece", expiry_date=expiry)
    at = run_app(lang, page="inventory")
    table = at.dataframe[0].value
    status = {"tr": "Durum", "en": "Status", "de": "Status"}[lang]
    by_id = dict(zip(table.iloc[:, 0], table[status]))
    assert [by_id[i] for i in sorted(by_id)] == expected


@pytest.mark.parametrize("lang, expected", [
    ("en", "Another item with the same name, unit and expiry date already exists."),
    ("de", "Es gibt bereits einen Eintrag mit gleichem Namen"),
])
def test_inventory_duplicate_error_is_shown_in_selected_language(lang, expected, monkeypatch):
    from tests.fakes import models as fake_models
    item_id = fake_inv.add_ingredient("tomato", 3, "piece")

    def duplicate(*a, **k):   # 2. kişinin envanter modülünün gerçek (Türkçe) mesajı
        raise fake_models.ValidationError("Aynı isim, birim ve son kullanma tarihine sahip başka bir kayıt var.")
    monkeypatch.setattr(fake_inv, "update_ingredient", duplicate)
    at = run_app(lang, page="inventory")
    next(b for b in at.button if f"edit_form_{item_id}" in b.id).click()
    at.run()
    assert expected in texts(at.error) and "Aynı isim" not in texts(at.error)


# --- Tarif önerileri: özet, filtre, sayfalama, miktarlar, öncelik açıklaması ---
def many_recipes(n):
    """n tarif: hepsinde yumurta var; çift numaralılarda eksik bir malzeme de var."""
    return [{"id": i, "name": f"Recipe {i:02d}", "ingredients": ["egg"] + (["fish"] if i % 2 == 0 else []),
             "instructions": ["Cook"], "preparation_minutes": 10 + i} for i in range(1, n + 1)]


def test_recipe_list_summary_filter_and_show_more(monkeypatch):
    monkeypatch.setattr(fakes.recipe_engine, "load_recipes", lambda *a, **k: many_recipes(25))
    fake_inv.add_ingredient("egg", 6, "piece")
    at = run_app("tr", page="recipes")
    assert "25 tarif bulundu · 13 tanesi için bütün malzemeler var" in texts(at.caption)
    assert len(recipe_titles(at)) == 10                                    # ilk 10 kart
    more = next(b for b in at.button if b.key == "show_more_recipes")
    assert "10 tarif daha" in more.label                                   # bir sonraki grup
    more.click().run()
    assert len(recipe_titles(at)) == 20
    more = next(b for b in at.button if b.key == "show_more_recipes")
    assert "5 tarif daha" in more.label
    more.click().run()
    assert len(recipe_titles(at)) == 25 and not any(b.key == "show_more_recipes" for b in at.button)
    at.get("button_group")[0].set_value("complete").run()                 # yalnız eksiksizler, sayfa başa döner
    assert len(recipe_titles(at)) == 10 and "3 tarif daha" in next(b for b in at.button if b.key == "show_more_recipes").label


def test_recipe_card_lists_scaled_amounts_and_unit_mismatch(cook_setup):
    from fridgemind import preferences
    preferences.save_preferences("hepsi", 4)                               # 2 kişilik tarif → 4 kişi
    fake_inv.reset()
    fake_inv.add_ingredient("egg", 6, "piece")
    fake_inv.add_ingredient("tomato", 2, "kg")                             # tarif adet istiyor
    at = run_app("tr", page="recipes")
    body = texts(at.markdown)
    assert "Malzemeler (4 kişilik)" in body
    assert ":green[:material/check:] 4 adet yumurta" in body
    assert "2 adet domates — birim uyuşmuyor (envanterde kilogram)" in body
    assert any("Eksik ya da yetersiz: domates" in str(w.value) for w in at.warning)
    assert "Tüm malzemeler mevcut!" not in texts(at.success)
    assert "1 tarif bulundu · 0 tanesi için bütün malzemeler var" in texts(at.caption)   # özet de miktara bakıyor
    at.get("button_group")[0].set_value("complete").run()
    assert recipe_titles(at) == [] and "Bu filtreye uyan tarif yok." in texts(at.info)


def test_recipe_cards_sorted_by_quantity_shortages_and_title_shows_status(monkeypatch):
    """Motor yalnız adlara bakar; 2 yumurtayla 4 yumurtalı tarif üstte kalıp "%100" görünmesin."""
    def recipe(rid, name, eggs):
        return {"id": rid, "name": name, "ingredients": ["egg"], "instructions": ["Cook"],
                "preparation_minutes": 10, "servings": 2, "quantities": {"egg": {"amount": eggs, "unit": "piece"}}}
    monkeypatch.setattr(fakes.recipe_engine, "load_recipes",
                        lambda *a, **k: [recipe(1, "Big Omelette", 4), recipe(2, "Small Omelette", 1)])
    fake_inv.add_ingredient("egg", 2, "piece")
    at = run_app("tr", page="recipes")
    labels = [e.label for e in at.expander]
    assert recipe_titles(at) == ["Small Omelette", "Big Omelette"]           # motorda id 1 öndeydi
    assert ":green-badge[:material/check: hepsi var]" in labels[0] and labels[0].endswith(":gray[Eşleşme: %100]")
    assert ":orange-badge[:material/shopping_cart: 1 eksik/yetersiz]" in labels[1]
    assert "2 tarif bulundu · 1 tanesi için bütün malzemeler var" in texts(at.caption)


def test_history_marks_partial_cook_with_not_deducted_ingredients(cook_setup):
    history = cook_setup
    import sqlite3
    conn = sqlite3.connect(history.DB_PATH)
    conn.execute("UPDATE ingredients SET quantity = 1 WHERE name = 'egg'")    # 2 yumurta gerekiyor
    conn.commit()
    conn.close()
    partial = history.cook_recipe(COOK_RECIPE, 2, allow_partial=True)
    conn = sqlite3.connect(history.DB_PATH)
    conn.execute("UPDATE ingredients SET quantity = 6 WHERE name = 'egg'")
    conn.commit()
    conn.close()
    history.cook_recipe(COOK_RECIPE, 2)                                       # tam pişirme
    at = run_app("tr", page="cooked")                                         # iki sekme de çalışır
    body = texts(at.markdown)
    assert body.count("Eksiklere rağmen pişirildi; tam düşülemeyen: yumurta") == 1   # yalnız eksik pişirme
    assert history.get_history_items([partial])[partial] == [{"name": "egg", "amount": 1, "unit": "piece"},
                                                             {"name": "tomato", "amount": 1, "unit": "piece"}]


def test_recipe_card_says_expired_instead_of_unit_mismatch(cook_setup):
    """Tarihi geçmiş domates (adet) için neden "birim uyuşmuyor (envanterde adet)" olmamalı."""
    fake_inv.reset()
    fake_inv.add_ingredient("egg", 6, "piece")
    fake_inv.add_ingredient("tomato", 3, "piece", expiry_date=(date.today() - timedelta(days=2)).isoformat())
    at = run_app("tr", page="recipes")
    body = texts(at.markdown)
    assert "1 adet domates — envanterdekinin tarihi geçmiş" in body
    assert "birim uyuşmuyor" not in body
    en = run_app("en", page="recipes")
    assert "the stock is past its expiry date" in texts(en.markdown)


def test_recipe_card_explains_priority_with_expiring_ingredient(cook_setup):
    fake_inv.reset()
    fake_inv.add_ingredient("egg", 6, "piece")
    fake_inv.add_ingredient("tomato", 3, "piece", expiry_date=(date.today() + timedelta(days=1)).isoformat())
    at = run_app("tr", page="recipes")
    body = texts(at.markdown)
    assert "Yakında dolacak malzemeyi kullanıyor:" in body and "domates (yarın)" in body
    priority = next(c for c in at.caption if "Öncelik puanı" in str(c.value))
    assert "3 gün içinde dolacak" in priority.help
    assert "Tüm malzemeler mevcut!" in texts(at.success)                   # miktarlar da yetiyor


# --- Pişirdiklerim: favori durumu, düşülenler, geçmişte sayfalama ---
def test_favorites_show_whether_recipe_can_be_cooked_now(cook_setup):
    history = cook_setup
    history.toggle_favorite(COOK_RECIPE)
    at = run_app("tr", page="cooked")
    assert ":green[:material/check_circle: Bütün malzemeler var]" in texts(at.markdown)
    fake_inv.reset()
    fake_inv.add_ingredient("egg", 6, "piece")                              # domates yok
    at = run_app("tr", page="cooked")
    assert "Eksik: domates" in texts(at.markdown)


def test_history_rows_show_deducted_items(cook_setup):
    history = cook_setup
    history.cook_recipe(COOK_RECIPE, 2)
    at = run_app("tr", page="cooked")
    assert "Düşülenler: 2 adet yumurta, 1 adet domates" in texts(at.caption)


def test_history_shows_ten_entries_then_show_more(cook_setup):
    history = cook_setup
    import sqlite3
    conn = sqlite3.connect(history.DB_PATH)
    conn.execute("UPDATE ingredients SET quantity = 100")
    conn.commit()
    conn.close()
    for _ in range(12):
        history.cook_recipe(COOK_RECIPE, 2)
    at = run_app("tr", page="cooked")
    assert sum(1 for b in at.button if (b.key or "").startswith("hist_cook_")) == 10
    more = next(b for b in at.button if b.key == "show_more_history")
    assert "2 kayıt daha" in more.label
    more.click().run()
    assert sum(1 for b in at.button if (b.key or "").startswith("hist_cook_")) == 12
    assert not any(b.key == "show_more_history" for b in at.button)


@pytest.mark.parametrize("lang, decimal", [("tr", ","), ("de", ","), ("en", None)])
def test_chart_numbers_use_local_decimal_separator(lang, decimal):
    import json
    item = fake_inv.add_ingredient("flour", 1, "kg")
    fake_inv.use_ingredient(item, 0.45)
    at = run_app(lang, page="analytics")
    specs = [json.loads(c.proto.spec) for c in at.get("vega_lite_chart")]
    assert specs
    for spec in specs:
        locale = spec.get("config", {}).get("locale")
        assert (locale["number"]["decimal"] if locale else None) == decimal


def test_allergen_recipe_is_flagged_in_favorites_history_and_cook_dialog(cook_setup):
    from fridgemind import preferences
    history = cook_setup
    history.toggle_favorite(COOK_RECIPE)                                   # favoriye alerjiden önce eklendi
    history.cook_recipe(COOK_RECIPE, 2)
    preferences.add_ingredient("Eier", "alerji")                           # sonra yumurta alerjisi
    at = run_app("tr", page="cooked")
    body = texts(at.markdown)
    assert "Alerjen içeriyor: yumurta" in body and "Bütün malzemeler var" not in body
    assert body.count("Alerjen içeriyor: yumurta") == 2                    # favori ve geçmiş satırı
    at = click(at, "fav_cook_25")
    assert any("alerjilerinde olan malzeme içeriyor: yumurta" in str(e.value) for e in at.error)
    at = run_app("tr", page="recipes")                                     # tarif sayfasında gizli
    assert recipe_titles(at) == []


# --- Dönemsel grafik: malzeme seçimi ---
def test_period_section_counts_events_by_default_and_quantity_for_one_ingredient():
    egg = fake_inv.add_ingredient("egg", 10, "piece")
    tomato = fake_inv.add_ingredient("tomato", 10, "piece")
    fake_inv.use_ingredient(egg, 3)
    fake_inv.use_ingredient(tomato, 2)
    at = run_app("tr", page="analytics")
    assert any("olay sayısı gösteriliyor" in str(c.value) for c in at.caption)
    table = at.dataframe[-1].value
    assert list(table.columns) == ["Tarih", "Tür", "Olay sayısı"] and list(table.iloc[:, 2]) == [2]
    box = next(s for s in at.selectbox if s.key == "period_ingredient_tr")
    assert box.options[0] == "Tüm malzemeler" and set(box.options[1:]) == {"domates", "yumurta"}
    box.set_value("egg").run()
    table = at.dataframe[-1].value
    assert list(table.columns) == ["Tarih", "Tür", "Miktar"] and list(table.iloc[:, 2]) == ["3"]   # yalnız yumurta
    at.sidebar.radio[0].set_value("en").run()                # dil değişince seçim korunur, etiket yeni dilde
    box = next(s for s in at.selectbox if s.key == "period_ingredient_en")
    assert box.value == "egg" and "egg" in box.options
    assert list(at.dataframe[-1].value.columns) == ["Date", "Type", "Quantity"]


# --- Tarif adları seçilen dilde ---
@pytest.mark.parametrize("lang, expected", [
    ("tr", "Domatesli yumurta"), ("en", "Eggs with Tomato"), ("de", "Eier mit Tomaten"),
])
def test_recipe_names_in_selected_language(lang, expected, monkeypatch):
    # Sahte tarif listesinin adları Türkçe; gerçek data/recipes.json'daki bir adla dene.
    real_style = [{"id": 25, "name": "Eggs with Tomato", "ingredients": ["egg", "tomato"],
                   "instructions": ["Cook"], "preparation_minutes": 10}]
    monkeypatch.setattr(fakes.recipe_engine, "load_recipes", lambda *a, **k: real_style)
    fake_inv.add_ingredient("egg", 2, "piece")
    fake_inv.add_ingredient("tomato", 2, "piece")
    at = run_app(lang, page="recipes")
    assert any(e.label.startswith(expected + "   ") for e in at.expander), [e.label for e in at.expander]


def test_every_real_recipe_has_tr_and_de_name():
    import json
    from fridgemind.translations import RECIPE_NAMES
    names = [r["name"] for r in json.loads((Path(APP).parent / "data" / "recipes.json").read_text(encoding="utf-8"))]
    missing = [n for n in names if not RECIPE_NAMES.get(n, {}).get("tr") or not RECIPE_NAMES.get(n, {}).get("de")]
    assert missing == []


def test_every_real_recipe_has_tr_and_de_steps_matching_count():
    import json
    from fridgemind.translations import RECIPE_STEPS
    recipes = json.loads((Path(APP).parent / "data" / "recipes.json").read_text(encoding="utf-8"))
    bad = [r["name"] for r in recipes
           if any(len(RECIPE_STEPS.get(r["name"], {}).get(lang, [])) != len(r["instructions"]) for lang in ("tr", "de"))]
    assert bad == []


@pytest.mark.parametrize("lang, first_step", [
    ("tr", "1. Domatesi küçük küpler hâlinde doğrayın :gray[(3 dk)]"),
    ("en", "1. Chop the tomato into small cubes :gray[(3 min)]"),
    ("de", "1. Die Tomate in kleine Würfel schneiden :gray[(3 Min.)]"),
])
def test_recipe_steps_in_selected_language_with_minutes(lang, first_step, monkeypatch):
    import json
    real = [r for r in json.loads((Path(APP).parent / "data" / "recipes.json").read_text(encoding="utf-8"))
            if r["name"] == "Eggs with Tomato"]
    monkeypatch.setattr(fakes.recipe_engine, "load_recipes", lambda *a, **k: real)
    fake_inv.add_ingredient("egg", 2, "piece")
    fake_inv.add_ingredient("tomato", 2, "piece")
    at = run_app(lang, page="recipes")
    body = texts(at.markdown)
    assert first_step in body
    assert body.count(":gray[(") == len(real[0]["instructions"])


def test_steps_without_minutes_are_shown_without_times(monkeypatch):
    plain = [{"id": 1, "name": "Brand New Dish", "ingredients": ["egg"], "instructions": ["Cook", "Serve"],
              "preparation_minutes": 5}]
    monkeypatch.setattr(fakes.recipe_engine, "load_recipes", lambda *a, **k: plain)
    fake_inv.add_ingredient("egg", 2, "piece")
    at = run_app(page="recipes")
    assert "1. Cook" in texts(at.markdown) and ":gray[(" not in texts(at.markdown)


def test_steps_fall_back_to_original_when_count_differs():
    from fridgemind.translations import translate_steps
    changed = ["Cook the tomato", "Serve"]                       # tarif sonradan 2 adıma inmiş
    assert translate_steps("Eggs with Tomato", changed) == changed
    assert translate_steps("Brand New Dish", ["Cook"]) == ["Cook"]


def test_unknown_recipe_name_falls_back_to_original():
    from fridgemind.translations import translate_recipe
    assert translate_recipe("Brand New Dish") == "Brand New Dish"


# --- 4.4 / 4.5 Fotoğraf onayı ve rerun (T07, T08) ---
class FakeUpload:
    def __init__(self, content: bytes, name: str):
        self._content = content
        self.name = name

    def getvalue(self) -> bytes:
        return self._content


@pytest.fixture
def uploaded(monkeypatch):
    holder = {"file": FakeUpload(b"photo-1", "fridge.WEBP")}
    monkeypatch.setattr(streamlit, "file_uploader", lambda *a, **k: holder["file"])
    return holder


def detect(at: AppTest) -> AppTest:
    button(at, "detect_btn").click()
    at.run()
    assert not at.exception, at.exception
    return at


def photo_key(content: bytes, i: int) -> str:
    import hashlib
    return f"{hashlib.sha256(content).hexdigest()[:16]}_{i}"


def test_photo_rows_warn_about_weak_classes_and_low_confidence(uploaded, monkeypatch):
    """1. kişinin model raporu: domates/yumurta/havuç/muz zayıf; 0,5 altı güven ayrıca işaretlenir."""
    monkeypatch.setattr(fake_cv, "DETECTIONS", [
        {"name": "tomato", "confidence": 0.85, "source": "image", "detected_count": 1},   # zayıf sınıf
        {"name": "milk", "confidence": 0.34, "source": "image", "detected_count": 1},     # düşük güven
        {"name": "broccoli", "confidence": 0.93, "source": "image", "detected_count": 2}, # uyarı yok
    ])
    at = detect(run_app("tr"))
    body = texts(at.markdown)
    assert body.count("Model bu malzemede sık yanılıyor") == 1
    assert body.count("Düşük güven: model bu tespitten emin değil.") == 1
    assert "Görüntü tanıma modeli bir prototip" in texts(at.caption)
    en = detect(run_app("en"))
    assert "The model often gets this ingredient wrong" in texts(en.markdown)


def test_photo_row_name_edit_survives_language_change(uploaded):
    """Kullanıcının düzelttiği ad (domates → süt) dil değişince tespitteki ada geri dönmemeli."""
    at = detect(run_app("tr"))
    k1 = photo_key(b"photo-1", 1)
    at.text_input(key=f"{k1}_name_tr").set_value("yumurta").run()     # model "süt" demişti
    at.sidebar.radio[0].set_value("en").run()
    assert at.text_input(key=f"{k1}_name_en").value == "egg"
    at.sidebar.radio[0].set_value("de").run()
    assert at.text_input(key=f"{k1}_name_de").value == "Ei"
    button(at, "save_confirmed").click()
    at.run()
    assert {i["name"] for i in fake_inv.get_ingredients()} == {"tomato", "egg"}


def test_photo_confirmation_saves_only_confirmed_rows(uploaded):
    at = detect(run_app())
    assert len(fake_cv.CALLS) == 1
    assert fake_cv.CALLS[0].endswith(".webp")
    assert not Path(fake_cv.CALLS[0]).exists()  # geçici dosya silindi

    k0, k1 = photo_key(b"photo-1", 0), photo_key(b"photo-1", 1)
    # Domates: 3 tespit, kullanıcı 2 adet seçer
    at.number_input(key=f"{k0}_qty_piece").set_value(2.0)
    at.run()
    # Süt: birimi l yapınca miktar önerisi 0 olur; kullanıcı 1.5 girer
    at.selectbox(key=f"{k1}_unit_en").set_value("liter")
    at.run()
    assert at.number_input(key=f"{k1}_qty_l").value == 0.0
    assert len(fake_cv.CALLS) == 1  # widget değişimi inference tekrarlamaz
    at.number_input(key=f"{k1}_qty_l").set_value(1.5)
    at.run()

    button(at, "save_confirmed").click()
    at.run()
    saved = {(i["name"], i["quantity"], i["unit"], i["source"]) for i in fake_inv.get_ingredients()}
    assert saved == {("tomato", 2.0, "piece", "image"), ("milk", 1.5, "l", "image")}

    # Aynı fotoğraf tekrar kaydedilemez. Kaydın hemen ardından yalnız başarı mesajı görünür;
    # sonraki etkileşimde "already saved" yazar.
    assert button(at, "save_confirmed").disabled
    assert "2 ingredients added" in texts(at.success) and "already saved" not in texts(at.success)
    at.run()
    assert button(at, "save_confirmed").disabled
    assert "already saved" in texts(at.success)


def test_photo_unchecked_row_is_not_saved(uploaded):
    at = detect(run_app())
    k1 = photo_key(b"photo-1", 1)
    at.checkbox(key=f"{k1}_keep").uncheck()
    at.run()
    button(at, "save_confirmed").click()
    at.run()
    assert [i["name"] for i in fake_inv.get_ingredients()] == ["tomato"]


def test_new_photo_clears_previous_detections(uploaded):
    at = detect(run_app())
    uploaded["file"] = FakeUpload(b"photo-2", "other.png")
    at.run()
    assert "Press 'Detect'" in texts(at.info)
    assert not any(b.key == "save_confirmed" for b in at.button)


def test_missing_model_shows_error_and_manual_still_available(uploaded):
    fake_cv.RAISE = FileNotFoundError("weights/fridgemind_best.pt")
    at = detect(run_app())
    assert "fridgemind_best.pt" in texts(at.error)
    assert fake_inv.get_ingredients() == []
    at = submit_manual(at, "flour")
    assert [i["name"] for i in fake_inv.get_ingredients()] == ["flour"]


# --- Tespit hatası türüne göre mesaj (kabul testi T06 bulgusu) ---
def test_invalid_image_shows_choose_another_photo(uploaded):
    fake_cv.RAISE = fake_cv.InvalidImageError("The selected file is not a valid image.")
    at = detect(run_app())
    assert "This file is not a valid image" in texts(at.warning)
    assert "Image recognition is unavailable" not in texts(at.info)   # yanıltıcı mesaj yok
    assert "ValueError" not in texts(at.error) + texts(at.warning)      # teknik ad gösterilmez
    at = submit_manual(at, "flour")
    assert [i["name"] for i in fake_inv.get_ingredients()] == ["flour"]


def test_unsupported_format_message(uploaded):
    fake_cv.RAISE = fake_cv.UnsupportedImageFormatError("Unsupported image format.")
    at = detect(run_app())
    assert "jpg, png or webp" in texts(at.warning)


def test_model_not_found_message(uploaded):
    fake_cv.RAISE = fake_cv.ModelNotFoundError("Model file not found: weights/fridgemind_best.pt")
    at = detect(run_app("tr"))
    assert "Görüntü tanıma modeli bulunamadı" in texts(at.error)
    assert "manuel" in texts(at.error)


def test_unexpected_error_still_shows_details(uploaded):
    fake_cv.RAISE = RuntimeError("CUDA çöktü")
    at = detect(run_app())
    assert "RuntimeError: CUDA çöktü" in texts(at.error)
    assert "Image recognition is unavailable" in texts(at.info)


def test_failed_batch_save_keeps_photo_unsaved(uploaded, monkeypatch):
    def boom(confirmed, photo_hash=None):
        raise fakes.models.ValidationError("bad row")

    at = detect(run_app())
    monkeypatch.setattr(fake_inv, "add_confirmed_ingredients", boom)
    button(at, "save_confirmed").click()
    at.run()
    assert "bad row" in texts(at.error)
    assert not button(at, "save_confirmed").disabled
    assert not fake_inv.is_photo_saved(photo_hash(b"photo-1"))


# --- Oturumlar arası tekrar kayıt engeli (photo_uploads, V3 §16) ---
def photo_hash(content: bytes) -> str:
    import hashlib
    return hashlib.sha256(content).hexdigest()


def test_saved_photo_hash_is_sent_to_inventory(uploaded):
    at = detect(run_app())
    button(at, "save_confirmed").click()
    at.run()
    assert fake_inv.is_photo_saved(photo_hash(b"photo-1"))
    assert not fake_inv.is_photo_saved(photo_hash(b"photo-2"))


def test_photo_saved_in_previous_session_is_blocked(uploaded):
    fake_inv.add_confirmed_ingredients([{"name": "egg", "quantity": 4, "unit": "piece"}],
                                       photo_hash=photo_hash(b"photo-1"))
    at = detect(run_app())          # yeni oturum: session_state boş
    assert button(at, "save_confirmed").disabled
    assert "already saved" in texts(at.success)
    assert [(i["name"], i["quantity"]) for i in fake_inv.get_ingredients()] == [("egg", 4.0)]


def test_duplicate_at_save_time_marks_photo_saved(uploaded, monkeypatch):
    """Form açıkken başka bir oturum aynı fotoğrafı kaydederse hiçbir şey eklenmez."""
    at = detect(run_app())
    fake_inv._photos.add(photo_hash(b"photo-1"))          # arada başka oturum kaydetti
    monkeypatch.setattr(fake_inv, "is_photo_saved", lambda h: False)  # ekran bunu henüz görmedi
    button(at, "save_confirmed").click()
    at.run()
    assert not at.exception
    assert fake_inv.get_ingredients() == []
    assert button(at, "save_confirmed").disabled
    assert "already saved" in texts(at.success)
    assert not texts(at.error)


def test_photo_hash_read_error_does_not_crash(uploaded, monkeypatch):
    def broken(_):
        raise RuntimeError("db locked")
    monkeypatch.setattr(fake_inv, "is_photo_saved", broken)
    at = detect(run_app())
    assert not at.exception
    assert not button(at, "save_confirmed").disabled


@pytest.mark.parametrize("lang, match, conf", [("tr", "%100", "%85"), ("en", "100%", "85%"), ("de", "100 %", "85 %")])
def test_percentages_follow_language(lang, match, conf, uploaded, monkeypatch):
    """Türkçede yüzde işareti başta ("%100"), Almancada boşlukla ("100 %"); her yerde "100%" yazıyordu."""
    monkeypatch.setattr(fakes.recipe_engine, "load_recipes", lambda *a, **k: [
        {"id": 1, "name": "Omelette", "ingredients": ["egg"], "instructions": ["Cook"], "preparation_minutes": 10,
         "servings": 2, "quantities": {"egg": {"amount": 2, "unit": "piece"}}}])
    fake_inv.add_ingredient("egg", 4, "piece")
    at = run_app(lang, page="recipes")
    assert f": {match}]" in at.expander[0].label
    monkeypatch.setattr(fake_cv, "DETECTIONS", [
        {"name": "broccoli", "confidence": 0.85, "source": "image", "detected_count": 1}])
    photo = detect(run_app(lang))
    assert f": {conf} · " in texts(photo.caption)


def test_inventory_summary_cards_and_sidebar_status_count_items():
    """Envanter özet kartları ve sol menüdeki "Buzdolabım" kutusu aynı sayıları gösterir."""
    today = date.today()
    fake_inv.add_ingredient("egg", 6, "piece", (today + timedelta(days=2)).isoformat())     # 3 gün içinde
    fake_inv.add_ingredient("milk", 1, "l", (today - timedelta(days=1)).isoformat())        # tarihi geçmiş
    fake_inv.add_ingredient("flour", 1, "kg", (today + timedelta(days=60)).isoformat())
    fake_inv.add_ingredient("tomato", 3, "piece")                                          # tarihsiz
    at = run_app("tr", page="inventory")
    assert [(m.label, m.value) for m in at.metric] == [
        ("Ürün", "4"), ("3 gün içinde dolacak", "1"), ("Tarihi geçmiş", "1"), ("Tarihsiz", "1")]
    sidebar = " ".join(m.value for m in at.sidebar.markdown)
    assert "Buzdolabım" in sidebar and "inventory_2: 4]" in sidebar and "schedule: 1]" in sidebar
    assert "event_busy: 1]" in sidebar


@pytest.mark.parametrize("page, intro", [("photo", "market fişi yükle"), ("inventory", "son kullanma tarihleri"),
                                         ("recipes", "önce eksiği en az"), ("cooked", "pişirme geçmişin"),
                                         ("analytics", "alışkanlıklarının özeti")])
def test_page_header_card_has_title_and_intro(page, intro):
    at = run_app("tr", page=page)
    assert len(at.header) == 1 and intro in texts(at.caption)
    assert not at.exception



def test_profile_name_field_is_limited_to_30_characters():
    at = run_app("tr", page="preferences")
    assert at.text_input(key="profile_name").max_chars == 30     # uzun ad kutuya hiç yazılamaz


def test_avatar_uses_turkish_capital_initial():
    # app.py bir Streamlit betiği; yalnız saf fonksiyonu metinden derleyip deneriz.
    source = Path(APP).read_text(encoding="utf-8")
    start = source.index("def avatar_svg")
    end = source.index("\n\n\ndef ", start)
    scope = {}
    exec(source[start:end], scope)
    assert ">İ</text>" in scope["avatar_svg"]("irem") and ">I</text>" in scope["avatar_svg"]("ılgaz")
    assert ">?</text>" in scope["avatar_svg"]("") and "&lt;" in scope["avatar_svg"]("<b>")


def test_kitchen_report_counts_cooking_favorites_and_recent_waste(cook_setup):
    history = cook_setup
    history.cook_recipe(COOK_RECIPE, 2)
    history.cook_recipe(COOK_RECIPE, 2)
    history.toggle_favorite(COOK_RECIPE)
    milk = fake_inv.add_ingredient("milk", 2, "l")
    fake_inv.record_waste(milk, 0.5, "expired")
    at = run_app("tr", page="preferences")
    stats = {m.label: m.value for m in at.metric}
    assert stats["Pişirilen tarif"] == "2" and stats["Favori tarif"] == "1"
    assert stats["En çok pişirilen: Domatesli yumurta"] == "2 kez" and stats["Son 30 günde israf"] == "1"



# --- Dil seçiminden sonra profil oluşturma ---
def fresh_session(lang="tr") -> AppTest:
    at = AppTest.from_file(APP, default_timeout=20).run()
    next(b for b in at.button if b.key == f"lang_{lang}").click()
    return at.run()


@pytest.mark.parametrize("lang, title", [("tr", "Profilini oluştur"), ("en", "Create your profile"),
                                         ("de", "Profil erstellen")])
def test_profile_setup_comes_right_after_language_choice(lang, title):
    at = fresh_session(lang)
    assert title in texts(at.markdown) and not at.header           # henüz hiçbir sayfa yok
    assert not any((b.key or "").startswith("nav_") for b in at.button)
    assert not at.exception


def allergy_pills(at):
    return next(w for w in at.get("button_group") if w.key == "onboard_allergies")


def test_profile_setup_saves_name_diet_and_allergies_then_opens_app():
    from fridgemind import preferences
    at = fresh_session("tr")
    assert not at.number_input                                     # kişi sayısı profil ekranında yok
    assert [str(o) for o in allergy_pills(at).options] == ["süt ürünleri", "gluten", "yumurta", "balık"]
    at.text_input(key="onboard_name").set_value(" Murat ")
    at.selectbox(key="onboard_diet").set_value("vejetaryen")
    allergy_pills(at).set_value(["gluten", "egg"])
    at.button(key="onboard_save").click().run()
    prefs = preferences.get_preferences()
    assert at.session_state["user_name"] == "Murat" and prefs.diet == "vejetaryen"
    assert prefs.allergies == {"gluten", "egg"} and prefs.servings == preferences.DEFAULT_SERVINGS
    assert "Profilin oluşturuldu. Hoş geldin, Murat!" in texts(at.success)
    assert "Fotoğraf veya fiş yükle" in texts(at.header)
    assert "Merhaba, Murat!" in " ".join(c.value for c in at.sidebar.caption)
    at = go_to(at, "preferences")                                  # sonra Profilim'den değiştirilebilir
    assert at.text_input(key="profile_name").value == "Murat"


def test_profile_setup_requires_name_unless_skipped():
    at = fresh_session("tr")
    at.button(key="onboard_save").click().run()
    assert "Adını yaz ya da" in texts(at.error) and not at.header
    at.button(key="onboard_skip").click().run()
    assert "user_name" not in at.session_state and "Fotoğraf veya fiş yükle" in texts(at.header)



def test_profile_name_updates_greeting_for_this_session_only():
    at = run_app("tr", page="preferences")
    assert "Merhaba!" in texts(at.markdown) and "Profilim" in texts(at.header)
    at.text_input(key="profile_name").set_value("  ırmak ")
    at.button(key="profile_save").click().run()
    assert "Adın güncellendi." in texts(at.success)
    assert "Merhaba, ırmak!" in texts(at.markdown)
    assert "Merhaba, ırmak!" in " ".join(c.value for c in at.sidebar.caption)
    welcome = AppTest.from_file(APP, default_timeout=20).run()            # yeni açılış: ad bilinmiyor
    assert "ırmak" not in texts(welcome.subheader) and "Hoş geldin!" in texts(welcome.subheader)
    assert not at.exception and not welcome.exception


def test_profile_setup_is_asked_again_on_every_launch_with_saved_diet():
    """Ad kaydedilmez: yeni açılışta profil yeniden sorulur; diyet ve alerjiler hazır gelir."""
    from fridgemind import preferences
    preferences.add_ingredient("fıstık", "alerji")                 # ekranda olmayan alerji korunur
    first = fresh_session("tr")
    first.text_input(key="onboard_name").set_value("Murat")
    first.selectbox(key="onboard_diet").set_value("vegan")
    allergy_pills(first).set_value(["dairy", "fish"])
    first.button(key="onboard_save").click().run()
    again = fresh_session("tr")
    assert "Profilini oluştur" in texts(again.markdown)
    assert again.text_input(key="onboard_name").value == ""
    assert again.selectbox(key="onboard_diet").value == "vegan"
    assert list(allergy_pills(again).value) == ["dairy", "fish"]
    allergy_pills(again).set_value(["dairy"])                      # balık seçimi kaldırılırsa silinir
    again.text_input(key="onboard_name").set_value("Murat")
    again.button(key="onboard_save").click().run()
    assert preferences.get_preferences().allergies == {"dairy", "fıstık"}