"""Tercihler modülü (fridgemind/preferences.py) testleri — 4. kişi."""

import sqlite3

import pytest

from fridgemind import database, preferences
from fridgemind.models import ValidationError
from fridgemind.preferences import Preferences, filter_recipes, scale_servings


@pytest.fixture
def db(tmp_path, monkeypatch):
    path = tmp_path / "fridgemind.db"
    database.init_db(path)
    monkeypatch.setattr(preferences, "DB_PATH", path)
    return path


def recipe(rid, *ingredients, **extra):
    return {"id": rid, "name": f"r{rid}", "ingredients": list(ingredients), **extra}


# ------------------------------------------------------------- şema ve init_db
def test_init_db_adds_preference_tables_to_existing_db_without_losing_data(tmp_path):
    path = tmp_path / "old.db"
    database.init_db(path)
    conn = sqlite3.connect(path)
    conn.execute("DROP TABLE user_preferences")
    conn.execute("DROP TABLE preference_ingredients")
    conn.execute("INSERT INTO ingredients (name, quantity, unit, created_at) "
                 "VALUES ('egg', 3, 'piece', '2026-11-29T10:00:00')")
    conn.commit()
    conn.close()

    database.init_db(path)            # eski veritabanı yeni tabloları alır
    database.init_db(path)            # tekrar çağırmak zararsız
    conn = sqlite3.connect(path)
    tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert {"user_preferences", "preference_ingredients", "photo_uploads"} <= tables
    assert conn.execute("SELECT name, quantity FROM ingredients").fetchall() == [("egg", 3)]
    conn.close()


def test_schema_checks_reject_invalid_rows(db):
    conn = sqlite3.connect(db)
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO user_preferences (id, diet, servings) VALUES (2, 'hepsi', 2)")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO user_preferences (id, diet, servings) VALUES (1, 'keto', 2)")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO preference_ingredients (name, kind) VALUES ('x', 'favori')")
    conn.close()


# ------------------------------------------------------------- okuma ve kaydetme
def test_defaults_when_nothing_saved(db):
    assert preferences.get_preferences() == Preferences("hepsi", 2, set(), set())


def test_save_and_read_back_persists_across_connections(db):
    preferences.save_preferences("vegan", 4)
    preferences.save_preferences("pesketaryen", 6)          # güncelleme, ikinci satır yok
    preferences.add_ingredient("Fıstık", "alerji")
    preferences.add_ingredient("mantar", "sevilmeyen")
    prefs = preferences.get_preferences()                    # yeni bağlantı = uygulama yeniden açıldı
    assert (prefs.diet, prefs.servings) == ("pesketaryen", 6)
    assert prefs.allergies == {"fıstık"} and prefs.dislikes == {"mushroom"}   # tanınan ad anahtara çevrilir
    conn = sqlite3.connect(db)
    assert conn.execute("SELECT COUNT(*) FROM user_preferences").fetchone()[0] == 1
    conn.close()


@pytest.mark.parametrize("diet, servings", [
    ("keto", 2), ("", 2), (None, 2), ("Vegan", 2),
    ("hepsi", 0), ("hepsi", 13), ("hepsi", 2.5), ("hepsi", "2"), ("hepsi", True),
])
def test_invalid_diet_or_servings_raise_validation_error(db, diet, servings):
    with pytest.raises(ValidationError):
        preferences.save_preferences(diet, servings)
    assert preferences.get_preferences().diet == "hepsi"


def test_preference_error_is_a_validation_error_not_plain_value_error():
    assert issubclass(preferences.PreferenceError, ValidationError)


@pytest.mark.parametrize("name, kind", [("", "alerji"), ("   ", "alerji"), (None, "alerji"),
                                        ("süt", "favori"), ("süt", "")])
def test_add_ingredient_rejects_empty_name_or_bad_kind(db, name, kind):
    with pytest.raises(ValidationError):
        preferences.add_ingredient(name, kind)


def test_adding_same_ingredient_twice_is_silently_ignored(db):
    preferences.add_ingredient("süt", "alerji")
    preferences.add_ingredient("  SÜT ", "alerji")
    preferences.add_ingredient("Milch", "alerji")            # aynı malzeme başka dilde
    preferences.add_ingredient("süt", "sevilmeyen")         # farklı tür ayrı kayıt
    prefs = preferences.get_preferences()
    assert prefs.allergies == {"milk"} and prefs.dislikes == {"milk"}


def test_canonical_term_keeps_unknown_and_category_words():
    assert preferences.canonical_term("Eier") == "egg"
    assert preferences.canonical_term(" Fıstık ") == "fıstık"
    assert preferences.canonical_term("et") == "meat"                 # grup: tek anahtar
    assert preferences.canonical_term("Fleisch") == "meat"
    assert preferences.canonical_term("Yumurtalar") == "egg"


def test_group_names_in_any_language_are_stored_once(db):
    for word in ("süt ürünleri", "dairy", "Milchprodukte", "laktoz"):
        preferences.add_ingredient(word, "alerji")
    preferences.add_ingredient("et", "sevilmeyen")
    preferences.add_ingredient("Fleisch", "sevilmeyen")
    prefs = preferences.get_preferences()
    assert prefs.allergies == {"dairy"} and prefs.dislikes == {"meat"}


def test_legacy_group_rows_are_read_and_removed_with_new_key(db):
    """Önceden "et" ve "süt ürünleri" olarak kaydedilmiş satırlar güncel anahtarla görünür ve silinir."""
    import sqlite3
    conn = sqlite3.connect(db)
    conn.executemany("INSERT INTO preference_ingredients (name, kind) VALUES (?, ?)",
                     [("et", "sevilmeyen"), ("süt ürünleri", "alerji"), ("dairy", "alerji")])
    conn.commit()
    conn.close()
    prefs = preferences.get_preferences()
    assert prefs.dislikes == {"meat"} and prefs.allergies == {"dairy"}
    visible, hidden = filter_recipes([recipe(1, "beef"), recipe(2, "cheese"), recipe(3, "rice")], prefs)
    assert [r["id"] for r in visible] == [3] and hidden == 2
    assert preferences.remove_ingredient("dairy", "alerji") is True         # iki eski satır da gider
    assert preferences.remove_ingredient("meat", "sevilmeyen") is True
    assert preferences.get_preferences().allergies == set() == preferences.get_preferences().dislikes


def test_remove_ingredient_in_another_language(db):
    preferences.add_ingredient("Eier", "alerji")
    assert preferences.remove_ingredient("yumurta", "alerji") is True
    assert preferences.get_preferences().allergies == set()


def test_remove_ingredient(db):
    preferences.add_ingredient("ırmık", "sevilmeyen")
    assert preferences.remove_ingredient("IRMIK", "sevilmeyen") is True
    assert preferences.remove_ingredient("ırmık", "sevilmeyen") is False
    assert preferences.get_preferences().dislikes == set()
    with pytest.raises(ValidationError):
        preferences.remove_ingredient("", "alerji")
    with pytest.raises(ValidationError):
        preferences.remove_ingredient("süt", "x")


# ------------------------------------------------------------- normalize_term
def test_normalize_term_turkish_case_and_spaces():
    assert preferences.normalize_term("  IRMIK ") == "ırmık"
    assert preferences.normalize_term("İNCİR") == "incir"
    assert preferences.normalize_term("Tavuk   Göğsü") == "tavuk göğsü"
    assert preferences.normalize_term(None) == ""


def test_turkish_uppercase_allergy_matches_lowercase_ingredient():
    prefs = Preferences(allergies={"IRMIK"})
    visible, hidden = filter_recipes([recipe(1, "ırmık", "milk"), recipe(2, "rice")], prefs)
    assert [r["id"] for r in visible] == [2] and hidden == 1


# ------------------------------------------------------------- filter_recipes
RECIPES = [
    recipe(1, "peanut", "sugar"),
    recipe(2, "fıstık ezmesi", "bread"),
    recipe(3, "mushroom", "rice"),
    recipe(4, "tomato", "rice"),
]


def test_allergen_recipe_is_always_hidden_even_with_include_disliked():
    prefs = Preferences(allergies={"fıstık", "peanut"})
    for include in (False, True):
        visible, hidden = filter_recipes(RECIPES, prefs, include_disliked=include)
        assert [r["id"] for r in visible] == [3, 4] and hidden == 2


def test_allergy_written_in_another_language_matches_recipe_key():
    prefs = Preferences(allergies={"Yumurta"})          # tarifte İngilizce anahtar: egg
    visible, hidden = filter_recipes([recipe(1, "egg", "flour"), recipe(2, "rice")], prefs)
    assert [r["id"] for r in visible] == [2] and hidden == 1


def test_include_disliked_shows_disliked_recipes_again():
    prefs = Preferences(dislikes={"mantar"})            # "mushroom" = mantar
    visible, hidden = filter_recipes(RECIPES, prefs)
    assert 3 not in [r["id"] for r in visible] and hidden == 1
    visible, hidden = filter_recipes(RECIPES, prefs, include_disliked=True)
    assert [r["id"] for r in visible] == [1, 2, 3, 4] and hidden == 0


DIET_RECIPES = [
    recipe(1, "chicken", "rice"),       # et
    recipe(2, "fish", "lemon"),         # balık
    recipe(3, "egg", "milk"),           # hayvansal
    recipe(4, "tomato", "pasta"),       # bitkisel
    recipe(5, "tavuk göğsü", "pirinç"), # Türkçe, çok kelimeli et
]


@pytest.mark.parametrize("diet, expected", [
    ("hepsi", [1, 2, 3, 4, 5]),
    ("pesketaryen", [2, 3, 4]),
    ("vejetaryen", [3, 4]),
    ("vegan", [4]),
])
def test_diet_filters(diet, expected):
    visible, hidden = filter_recipes(DIET_RECIPES, Preferences(diet=diet))
    assert [r["id"] for r in visible] == expected
    assert hidden == len(DIET_RECIPES) - len(expected)


def test_vegan_hides_egg_and_milk_recipes_in_real_recipe_data():
    from fridgemind.recipe_engine import load_recipes
    recipes = load_recipes()
    visible, hidden = filter_recipes(recipes, Preferences(diet="vegan"))
    animal = {"egg", "milk", "cheese", "butter", "yogurt", "cream", "chicken", "beef", "sausage", "fish"}
    assert hidden > 0 and visible
    assert not any(animal & set(r["ingredients"]) for r in visible)


def test_diet_tag_in_recipe_data_wins_over_keywords():
    tagged = recipe(1, "tofu", "meat substitute", diet="vegan")   # "meat" geçse de etiket vegan
    assert preferences.recipe_diet(tagged) == "vegan"
    assert filter_recipes([tagged], Preferences(diet="vegan")) == ([tagged], 0)


def test_no_false_word_matches():
    # "domates" içinde "et", "balkabağı" içinde "bal" var ama kelime olarak değil.
    plants = [recipe(1, "domates", "biber"), recipe(2, "balkabağı"), recipe(3, "eggplant")]
    assert preferences.recipe_diet(plants[0]) == "vegan"
    visible, hidden = filter_recipes(plants, Preferences(diet="vegan"))
    assert len(visible) == 3 and hidden == 0
    visible, _ = filter_recipes(plants, Preferences(allergies={"egg"}))   # eggplant ≠ egg
    assert len(visible) == 3


def test_multi_word_term_matches_consecutive_words_only():
    prefs = Preferences(dislikes={"tavuk göğsü"})
    visible, _ = filter_recipes([recipe(1, "tavuk göğsü"), recipe(2, "tavuk but")], prefs)
    assert [r["id"] for r in visible] == [2]


# ------------------------------------------------------------- scale_servings
def test_scale_servings_scales_quantities_proportionally():
    base = recipe(1, "rice", "milk", servings=2, quantities={"rice": 200, "milk": 0.5})
    scaled = scale_servings(base, 3)
    assert scaled["servings"] == 3 and scaled["quantities"] == {"rice": 300, "milk": 0.75}
    assert base["quantities"] == {"rice": 200, "milk": 0.5}       # orijinal değişmez


def test_scale_servings_returns_recipe_unchanged_without_quantity_info():
    plain = recipe(1, "rice")
    assert scale_servings(plain, 4) is plain
    no_qty = recipe(2, "rice", servings=2)
    assert scale_servings(no_qty, 4) is no_qty
    with pytest.raises(ValidationError):
        scale_servings(plain, 0)


# ------------------------------------------------------------- çoğul, çekim ve genel adlar
@pytest.mark.parametrize("term, key", [
    ("Eggs", "egg"), ("Eier", "egg"), ("Yumurtalar", "egg"), ("Tomaten", "tomato"), ("domatesler", "tomato"),
    ("mushrooms", "mushroom"), ("Pilze", "mushroom"), ("Champignons", "mushroom"), ("Äpfel", "apple"),
])
def test_plural_and_inflected_allergy_still_hides_recipe(term, key):
    visible, hidden = filter_recipes([recipe(1, key, "rice"), recipe(2, "rice")], Preferences(allergies={term}))
    assert [r["id"] for r in visible] == [2] and hidden == 1


def test_general_meat_word_hides_all_meat_but_not_tomato():
    recipes = [recipe(1, "beef"), recipe(2, "chicken"), recipe(3, "sausage"), recipe(4, "tomato")]
    for word in ("et", "Fleisch", "meat"):
        visible, hidden = filter_recipes(recipes, Preferences(dislikes={word}))
        assert [r["id"] for r in visible] == [4] and hidden == 3


@pytest.mark.parametrize("word", ["süt ürünleri", "Süt Ürünleri", "laktoz", "dairy", "Milchprodukte", "Laktose"])
def test_dairy_group_allergy_hides_all_dairy_recipes(word):
    recipes = [recipe(1, "milk"), recipe(2, "cheese"), recipe(3, "butter"), recipe(4, "cream"),
               recipe(5, "yogurt"), recipe(6, "egg", "tomato")]
    visible, hidden = filter_recipes(recipes, Preferences(allergies={word}))
    assert [r["id"] for r in visible] == [6] and hidden == 5
    assert preferences.canonical_term(word) == "dairy"                         # tek grup anahtarı


def test_gluten_group_allergy_hides_flour_bread_pasta_bulgur():
    recipes = [recipe(1, "flour"), recipe(2, "bread"), recipe(3, "pasta"), recipe(4, "bulgur"), recipe(5, "rice")]
    visible, hidden = filter_recipes(recipes, Preferences(allergies={"Gluten"}))
    assert [r["id"] for r in visible] == [5] and hidden == 4
    assert preferences.allergens_in(recipe(9, "flour", "milk"), Preferences(allergies={"gluten"})) == ["flour"]


def test_matches_any_recipe_flags_typos_and_absent_ingredients():
    recipes = [recipe(1, "egg", "milk"), recipe(2, "flour")]
    assert preferences.matches_any_recipe("egg", recipes)
    assert preferences.matches_any_recipe(preferences.canonical_term("Eier"), recipes)
    assert preferences.matches_any_recipe("süt ürünleri", recipes) and preferences.matches_any_recipe("gluten", recipes)
    assert not preferences.matches_any_recipe("yumurtta", recipes)              # yazım hatası
    assert not preferences.matches_any_recipe("fıstık", recipes)                # tariflerde yok
    assert not preferences.matches_any_recipe("egg", [])


def test_suffix_is_only_stripped_when_stem_is_a_known_ingredient():
    assert preferences.term_keys("nuts") == set()
    assert preferences.term_keys("balkabağı") == set()


def test_scale_servings_keeps_units_of_structured_quantities():
    base = recipe(1, "egg", "milk", servings=2,
                  quantities={"egg": {"amount": 2, "unit": "piece"}, "milk": {"amount": 200, "unit": "ml"}})
    scaled = scale_servings(base, 3)
    assert scaled["quantities"] == {"egg": {"amount": 3, "unit": "piece"}, "milk": {"amount": 300, "unit": "ml"}}
    assert base["quantities"]["egg"]["amount"] == 2


@pytest.mark.parametrize("servings, eggs, milk", [(1, 2, 50.0), (3, 5, 150.0), (4, 6, 200.0), (5, 8, 250.0), (12, 18, 600.0)])
def test_scale_servings_rounds_pieces_to_whole_numbers(servings, eggs, milk):
    """Yarım yumurta olmaz: adet yarım yukarı yuvarlanır (en az 1); diğer birimler orantılı kalır."""
    base = recipe(1, "egg", "milk", servings=2,
                  quantities={"egg": {"amount": 3, "unit": "piece"}, "milk": {"amount": 100, "unit": "ml"}})
    scaled = scale_servings(base, servings)["quantities"]
    assert scaled["egg"]["amount"] == eggs and isinstance(scaled["egg"]["amount"], int)
    assert scaled["milk"]["amount"] == milk
    one = recipe(2, "egg", servings=2, quantities={"egg": {"amount": 1, "unit": "piece"}})
    assert scale_servings(one, 1)["quantities"]["egg"]["amount"] == 1       # 0,5 → en az 1


def test_allergens_in_lists_matching_ingredients_like_filter_recipes():
    dish = recipe(1, "egg", "tomato", "pepper")
    assert preferences.allergens_in(dish, Preferences(allergies={"Eier"})) == ["egg"]       # başka dil, çoğul
    assert preferences.allergens_in(dish, Preferences(allergies={"domates", "Biber"})) == ["tomato", "pepper"]
    assert preferences.allergens_in(dish, Preferences(dislikes={"egg"})) == []             # sevilmeyen alerji değil
    assert preferences.allergens_in(dish, Preferences()) == []


# ------------------------------------------------------------- profil adı
def test_display_name_is_saved_trimmed_and_can_be_cleared(db):
    assert preferences.get_display_name() == ""
    assert preferences.save_display_name("  Murat   Eren ") == "Murat Eren"
    assert preferences.get_display_name() == "Murat Eren"
    preferences.save_display_name("")                      # boş ad: ad silinir
    assert preferences.get_display_name() == ""


@pytest.mark.parametrize("bad", ["x" * 31, None, 42])
def test_display_name_rejects_too_long_or_non_text(db, bad):
    with pytest.raises(preferences.PreferenceError):
        preferences.save_display_name(bad)
    assert preferences.get_display_name() == ""


def test_init_db_adds_profile_table_to_existing_db(tmp_path, monkeypatch):
    import sqlite3
    path = tmp_path / "eski.db"
    database.init_db(path)
    conn = sqlite3.connect(path)
    conn.execute("DROP TABLE user_profile")                 # profilden önceki bir veritabanı
    conn.close()
    database.init_db(path)                                  # tablo eklenir, diğer veri durur
    monkeypatch.setattr(preferences, "DB_PATH", path)
    preferences.save_display_name("Ayşe")
    assert preferences.get_display_name() == "Ayşe"
