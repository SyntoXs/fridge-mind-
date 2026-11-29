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
from streamlit.runtime.scriptrunner import ScriptRunnerEvent
from streamlit.testing.v1.element_tree import Radio, Selectbox
from streamlit.testing.v1.local_script_runner import LocalScriptRunner

from tests import fakes
from tests.fakes import image_recognition as fake_cv
from tests.fakes import inventory as fake_inv

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def _index_with_format_func(original):
    """
    AppTest (Streamlit 1.32) format_func kullanan radio/selectbox'larda ham
    değeri biçimlendirilmiş etiketler içinde arar ve ValueError verir. Bu
    durumda ham değer widget'ın kendi serializer'ı ile index'e çevrilir.
    Testlerde değer seçerken ekranda görünen etiket verilir (ör. "liter").
    """
    def index(self):
        try:
            return original.fget(self)
        except ValueError:
            wstates = self.root.session_state._state._new_widget_state
            meta = wstates.widget_metadata.get(self.id)
            return meta.serializer(self.value) if meta else self.proto.default
    return property(index)


@pytest.fixture(autouse=True)
def apptest_format_func_shim(monkeypatch):
    monkeypatch.setattr(Radio, "index", _index_with_format_func(Radio.index))
    monkeypatch.setattr(Selectbox, "index", _index_with_format_func(Selectbox.index))


@pytest.fixture(autouse=True)
def apptest_rerun_shim(monkeypatch):
    """
    Gerçek ScriptRunner st.rerun() sonrası buton tetiklerini sıfırlar;
    AppTest 1.32'nin LocalScriptRunner'ı sıfırlamaz ve "buton -> st.rerun"
    deseni sonsuz döngüye girer. Gerçek davranışı burada taklit ediyoruz.
    """
    original = LocalScriptRunner._on_script_finished

    def on_finished(self, ctx, event, premature_stop):
        if event == ScriptRunnerEvent.SCRIPT_STOPPED_FOR_RERUN:
            self._session_state._state._reset_triggers()
        original(self, ctx, event, premature_stop)

    monkeypatch.setattr(LocalScriptRunner, "_on_script_finished", on_finished)


@pytest.fixture(autouse=True)
def fake_modules():
    fakes.install()
    fakes.reset()
    yield
    fakes.reset()
    fakes.uninstall()


def run_app(lang: str = "en") -> AppTest:
    at = AppTest.from_file(APP, default_timeout=20)
    at.session_state["language"] = lang
    at.run()
    assert not at.exception, at.exception
    return at


def texts(elements) -> str:
    return " | ".join(str(e.value) for e in elements)


def button(at: AppTest, key: str):
    return next(b for b in at.button if b.key == key)


# --- Açılış ve boş DB (T02) ---
def test_app_opens_with_four_tabs_on_empty_db():
    at = run_app()
    assert len(at.tabs) == 4
    info = texts(at.info)
    assert "Inventory is empty" in info
    assert "Add ingredients to inventory first" in info
    assert "No consumption/waste records yet" in info


@pytest.mark.parametrize("lang, title", [("tr", "Envanter"), ("en", "Inventory"), ("de", "Inventar")])
def test_language_switch_does_not_change_stock_keys(lang, title):
    fake_inv.add_ingredient("egg", 2, "piece")
    at = run_app(lang)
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
        at.text_input(key="manual_name").input("Tomato")
        at.number_input(key="manual_qty").set_value(2.0)
        at.button[0].click()  # form submit butonu
        at.run()
        assert [i["name"] for i in fake_inv.get_ingredients()] == ["tomato"]
        assert "added" in texts(at.success)
    finally:
        sys.modules.pop("fridgemind.image_recognition", None)


# --- 4.6 Manuel CRUD (T03, T04) ---
def submit_manual(at: AppTest, name: str) -> AppTest:
    at.text_input(key="manual_name").input(name)
    next(b for b in at.button if "FormSubmitter:manual_add" in b.id).click()
    at.run()
    return at


def test_manual_add_empty_name_shows_error():
    at = submit_manual(run_app(), "   ")
    assert "Ingredient name cannot be empty." in texts(at.error)
    assert fake_inv.get_ingredients() == []


def test_update_and_delete_refresh_table():
    item_id = fake_inv.add_ingredient("tomato", 3, "piece")
    at = run_app()

    at.number_input(key=f"edit_qty_{item_id}").set_value(5.0)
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
    at = run_app()
    at.number_input(key=f"use_amount_{item_id}").set_value(3.0)
    button(at, f"use_btn_{item_id}").click()
    at.run()

    assert fake_inv.get_ingredients()[0]["quantity"] == 7.0
    events = fake_inv.get_events()
    assert [(e["event_type"], e["quantity"]) for e in events] == [("used", 3.0)]
    assert "Use recorded." in texts(at.success)
    assert at.metric[0].value == "1"


def test_use_zero_amount_is_rejected():
    item_id = fake_inv.add_ingredient("egg", 10, "piece")
    at = run_app()
    button(at, f"use_btn_{item_id}").click()
    at.run()
    assert "Quantity must be greater than zero." in texts(at.error)
    assert fake_inv.get_events() == []


# --- 4.8 İsraf (T12) ---
def test_record_waste_with_reason():
    item_id = fake_inv.add_ingredient("milk", 2, "l")
    at = run_app()
    at.number_input(key=f"waste_amount_{item_id}").set_value(0.5)
    at.selectbox(key=f"waste_reason_{item_id}").set_value("Expired")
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
    at = run_app()

    assert "No consumption/waste records yet" in texts(at.info)
    tables = [df.value for df in at.dataframe]
    names = [list(t["Ingredient"]) for t in tables if "Ingredient" in t]
    assert ["milk"] in names  # yaklaşan
    assert ["egg"] in names   # geçmiş


def test_db_error_is_not_shown_as_empty_events():
    fake_inv.FAIL_GET_EVENTS = True
    at = run_app()
    assert "Could not load consumption/waste records" in texts(at.error)
    assert "No consumption/waste records yet" not in texts(at.info)


def test_analytics_units_are_separate_rows():
    l_id = fake_inv.add_ingredient("milk", 2, "l")
    ml_id = fake_inv.add_ingredient("cream", 1000, "ml")
    fake_inv.use_ingredient(l_id, 1)
    fake_inv.use_ingredient(ml_id, 500)
    at = run_app()
    assert not at.exception
    by_ing = [df.value for df in at.dataframe
              if {"Ingredient", "Unit", "Quantity"} <= set(df.value.columns)]
    rows = {(r["Ingredient"], r["Unit"], r["Quantity"])
            for t in by_ing for _, r in t.iterrows()}
    assert ("milk", "liter", 1.0) in rows
    assert ("cream", "milliliter", 500.0) in rows


# --- 4.14 Tarif ayrıntısı ---
def test_recipe_details_show_time_and_steps():
    fake_inv.add_ingredient("egg", 2, "piece")
    fake_inv.add_ingredient("tomato", 2, "piece")
    at = run_app()
    labels = [e.label for e in at.expander]
    assert any("Menemen" in label for label in labels)
    body = texts(at.markdown)
    assert "Preparation time" in body
    assert "1. " in body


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
    at.selectbox(key=f"{k1}_unit").set_value("liter")
    at.run()
    assert at.number_input(key=f"{k1}_qty_l").value == 0.0
    assert len(fake_cv.CALLS) == 1  # widget değişimi inference tekrarlamaz
    at.number_input(key=f"{k1}_qty_l").set_value(1.5)
    at.run()

    button(at, "save_confirmed").click()
    at.run()
    saved = {(i["name"], i["quantity"], i["unit"], i["source"]) for i in fake_inv.get_ingredients()}
    assert saved == {("tomato", 2.0, "piece", "image"), ("milk", 1.5, "l", "image")}

    # Aynı fotoğraf tekrar kaydedilemez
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
    fake_cv.RAISE = FileNotFoundError("models/fridgemind_best.pt")
    at = detect(run_app())
    assert "fridgemind_best.pt" in texts(at.error)
    assert fake_inv.get_ingredients() == []
    at = submit_manual(at, "flour")
    assert [i["name"] for i in fake_inv.get_ingredients()] == ["flour"]


def test_failed_batch_save_keeps_photo_unsaved(uploaded, monkeypatch):
    def boom(confirmed):
        raise fakes.models.ValidationError("bad row")

    at = detect(run_app())
    monkeypatch.setattr(fake_inv, "add_confirmed_ingredients", boom)
    button(at, "save_confirmed").click()
    at.run()
    assert "bad row" in texts(at.error)
    assert not button(at, "save_confirmed").disabled
