"""
app.py — FridgeMind 2.0 Streamlit Arayüzü (Çok Dilli)
Kişi 4 sorumluluğu: diğer modüllerin fonksiyonlarını çağırır,
iç mantığı kopyalamaz.
"""

import os
import sys
import tempfile
from datetime import date

import streamlit as st

# Proje kökünü sys.path'e ekle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Çeviri modülü
from fridgemind.translations import (
    t,
    set_language,
    get_language,
    translate_ingredient,
    translate_ingredients,
    translate_unit,
    UNIT_VALUES,
)

# ---------------------------------------------------------------------------
# Modül importları
# ---------------------------------------------------------------------------
try:
    from fridgemind.inventory import (
        init_db,
        add_ingredient,
        get_ingredients,
        update_ingredient,
        delete_ingredient,
    )
except ImportError:
    st.error(t("inventory_module_missing"))
    st.stop()

try:
    from fridgemind.recipe_engine import recommend_recipes
except ImportError:
    recommend_recipes = None

try:
    from fridgemind.image_recognition import detect_ingredients
except ImportError:
    detect_ingredients = None

from fridgemind.analytics import (
    get_expiring_soon,
    summarize_consumption,
    summarize_waste,
    get_top_wasted_ingredients,
    plot_consumption_by_ingredient,
    plot_waste_by_reason,
)


# ---------------------------------------------------------------------------
# Dil seçimi — EN BAŞTA (session_state'e kaydedilir)
# ---------------------------------------------------------------------------
if "language" not in st.session_state:
    st.session_state["language"] = "tr"


# ---------------------------------------------------------------------------
# Sayfa ayarları
# ---------------------------------------------------------------------------
st.set_page_config(page_title="FridgeMind 2.0", layout="wide")
st.title(t("app_title"))
st.caption(t("app_subtitle"))

# Sidebar — Dil seçici
with st.sidebar:
    st.header(t("language_label"))
    lang = st.radio(
        "Language",
        options=["tr", "en", "de"],
        index=["tr", "en", "de"].index(get_language()),
        format_func=lambda x: {"tr": "🇹🇷 Türkçe", "en": "🇬🇧 English", "de": "🇩🇪 Deutsch"}[x],
        horizontal=True,
        label_visibility="collapsed",
    )
    if lang != get_language():
        set_language(lang)
        st.rerun()

# Veri tabanını başlat
init_db()

# Sekmeler
tab_photo, tab_inventory, tab_recipes, tab_analytics = st.tabs([
    t("tab_photo"),
    t("tab_inventory"),
    t("tab_recipes"),
    t("tab_analytics"),
])


# ===========================================================================
# SEKME 1: Fotoğraf yükleme ve tespit
# ===========================================================================
with tab_photo:
    st.header(t("photo_header"))

    uploaded_file = st.file_uploader(
        t("photo_uploader_label"),
        type=["jpg", "jpeg", "png"],
    )

    detections: list[dict] = []
    confirmed_names: list[str] = []

    if uploaded_file is not None and detect_ingredients is not None:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
            tmp.write(uploaded_file.read())
            image_path = tmp.name

        try:
            detections = detect_ingredients(image_path)
        except Exception as e:
            st.error(f"{t('image_error')}: {e}")
            detections = []
        finally:
            try:
                os.unlink(image_path)
            except OSError:
                pass

        if detections:
            st.subheader(t("detected_header"))
            confirmed_names = []
            for i, det in enumerate(detections):
                col1 = st.columns(1)[0]
                with col1:
                    keep = st.checkbox(
                        f"{translate_ingredient(det.get('name', '?'))} "
                        f"(güven: {det.get('confidence', 'N/A')})",
                        value=True,
                        key=f"det_{i}",
                    )
                if keep:
                    confirmed_names.append(det["name"])

            if st.button(t("btn_add_confirmed")):
                added = 0
                for name in confirmed_names:
                    add_ingredient(
                        name=name,
                        quantity=1.0,
                        unit="piece",
                        expiry_date=None,
                        source="image",
                    )
                    added += 1
                st.success(f"{added} {t('success_added')}")
        else:
            st.info(t("no_detection"))

    elif detect_ingredients is None:
        st.warning(t("image_module_not_ready"))

    # Manuel ekleme
    st.subheader(t("manual_add_header"))
    with st.form("manual_add"):
        # Etiket + hint yan yana
        st.markdown(f"**{t('field_name')}**")
        st.caption(t("field_name_hint"))
        m_name = st.text_input(
            "name_input",
            label_visibility="collapsed",
            placeholder=t("field_name_placeholder"),
        )
        m_qty = st.number_input(t("field_quantity"), min_value=0.0, value=1.0, step=0.5)
        from fridgemind.translations import translate_unit, UNIT_VALUES

        m_unit = st.selectbox(
            t("field_unit"),
            options=UNIT_VALUES,
            format_func=lambda x: translate_unit(x),
        )
        m_date = st.date_input(t("field_date"), value=None)
        submitted = st.form_submit_button(t("btn_add"))
        if submitted and m_name.strip():
            add_ingredient(
                name=m_name.strip().lower(),
                quantity=float(m_qty),
                unit=m_unit,
                expiry_date=m_date.isoformat() if m_date else None,
                source="manual",
            )
            st.success(f"{translate_ingredient(m_name.strip().lower())} {t('success_added_manual')}")


# ===========================================================================
# SEKME 2: Envanter
# ===========================================================================
with tab_inventory:
    st.header(t("inventory_header"))

    ingredients = get_ingredients()

    if not ingredients:
        st.info(t("inventory_empty"))
    else:
        # Tabloyu çevirilmiş olarak göster
        display_ingredients = []
        for ing in ingredients:
            display_ingredients.append({
                t("col_id"): ing["id"],
                t("col_name"): translate_ingredient(ing["name"]),
                t("col_qty"): ing["quantity"],
                t("col_unit"): translate_unit(ing["unit"]),
                t("col_expiry"): ing.get("expiry_date") or t("not_specified"),
                t("col_source"): ing.get("source", "manual"),
            })

        st.dataframe(display_ingredients, use_container_width=True)

        st.subheader(t("edit_header"))
        ing_ids = [ing["id"] for ing in ingredients]
        selected_id = st.selectbox(t("select_ingredient"), ing_ids)

        if selected_id:
            selected = next((i for i in ingredients if i["id"] == selected_id), None)
            if selected:
                with st.form("edit_form"):
                    new_qty = st.number_input(
                        t("field_new_qty"),
                        value=float(selected["quantity"]),
                        min_value=0.0,
                    )
                    new_unit = st.selectbox(
                        t("field_new_unit"),
                        options=UNIT_VALUES,
                        index=UNIT_VALUES.index(selected["unit"]),
                        format_func=lambda x: translate_unit(x),
                    )
                    new_date = st.date_input(
                        t("field_new_date"),
                        value=date.fromisoformat(selected["expiry_date"]) if selected.get("expiry_date") else None,
                    )
                    if st.form_submit_button(t("btn_update")):
                        update_ingredient(
                            selected_id,
                            quantity=new_qty,
                            unit=new_unit,
                            expiry_date=new_date.isoformat() if new_date else None,
                        )
                        st.success(t("success_updated"))

                if st.button(t("btn_delete"), type="secondary"):
                    delete_ingredient(selected_id)
                    st.success(t("success_deleted"))
                    st.rerun()


# ===========================================================================
# SEKME 3: Tarif Önerileri
# ===========================================================================
with tab_recipes:
    st.header(t("recipes_header"))

    ingredients = get_ingredients()

    if recommend_recipes is None:
        st.warning(t("recipe_module_not_ready"))
    elif not ingredients:
        st.info(t("add_ingredients_first"))
    else:
        import json
        recipes_path = "data/recipes.json"
        if not os.path.exists(recipes_path):
            st.error(t("recipes_file_missing"))
        else:
            with open(recipes_path, "r", encoding="utf-8") as f:
                recipes = json.load(f)

            today_str = date.today().isoformat()
            matches = recommend_recipes(recipes, ingredients, today_str)

            if not matches:
                st.info(t("no_matches"))
            else:
                for m in matches:
                    matched_tr = translate_ingredients(m["matched_ingredients"])
                    missing_tr = translate_ingredients(m["missing_ingredients"])

                    with st.expander(
                        f"🍽️ {m['recipe_name']} — {t('matched_ingredients').split()[0] if get_language() == 'tr' else 'Match'}: "
                        f"{m['match_ratio']:.0%}"
                    ):
                        st.write(f"**{t('priority_score')}:** {m['priority_score']:.2f}")

                        if matched_tr:
                            st.write(f"**{t('matched_ingredients')}:** {', '.join(matched_tr)}")
                        else:
                            st.write(f"**{t('matched_ingredients')}:** {t('none')}")

                        if missing_tr:
                            st.warning(f"**{t('missing_ingredients')}:** {', '.join(missing_tr)}")
                        else:
                            st.success(f"✅ {t('all_available')}")


# ===========================================================================
# SEKME 4: Analiz
# ===========================================================================
with tab_analytics:
    st.header(t("analytics_header"))

    from fridgemind.database import get_db_connection

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM consumption_events ORDER BY event_date DESC")
        columns = [desc[0] for desc in cursor.description] if cursor.description else []
        events = [dict(zip(columns, row)) for row in cursor.fetchall()]
    except Exception:
        events = []
    finally:
        conn.close()

    if not events:
        st.info(t("no_events"))
    else:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader(t("consumption_summary"))
            cons_summary = summarize_consumption(events)
            st.metric(t("total_consumption_events"), cons_summary["total_events"])
            if cons_summary["total_by_ingredient"]:
                st.write(f"**{t('by_ingredient')}:**")
                # Malzeme isimlerini çevir
                translated = {
                    translate_ingredient(k): v
                    for k, v in cons_summary["total_by_ingredient"].items()
                }
                st.json(translated)

        with col2:
            st.subheader(t("waste_summary"))
            waste_summary = summarize_waste(events)
            st.metric(t("total_waste_events"), waste_summary["total_events"])
            if waste_summary["total_by_ingredient"]:
                st.write(f"**{t('by_ingredient')}:**")
                translated = {
                    translate_ingredient(k): v
                    for k, v in waste_summary["total_by_ingredient"].items()
                }
                st.json(translated)

        st.subheader(t("top_wasted_header"))
        top_wasted = get_top_wasted_ingredients(events, limit=5)
        if top_wasted:
            display_wasted = []
            for item in top_wasted:
                display_wasted.append({
                    t("col_name"): translate_ingredient(item["ingredient_name"]),
                    t("col_unit"): translate_unit(item["unit"]),
                    t("col_total_wasted"): item["total_wasted"],
                })
            st.dataframe(display_wasted, use_container_width=True)
        else:
            st.info(t("no_waste_record"))

        st.subheader(t("expiring_soon_header"))
        expiring = get_expiring_soon(ingredients, date.today().isoformat(), days=3)
        if expiring:
            display_expiring = []
            for item in expiring:
                display_expiring.append({
                    t("col_name"): translate_ingredient(item["name"]),
                    t("col_qty"): item["quantity"],
                    t("col_unit"): translate_unit(item["unit"]),
                    t("col_expiry"): item.get("expiry_date", t("not_specified")),
                    t("col_days_left"): item["days_left"],
                })
            st.dataframe(display_expiring, use_container_width=True)
        else:
            st.success(t("no_expiring"))

        # Grafikler
        st.subheader(t("charts_header"))
        g1, g2 = st.columns(2)
        with g1:
            path = plot_consumption_by_ingredient(cons_summary)
            if path and os.path.exists(path):
                st.image(path, caption=t("consumption_chart_caption"))
        with g2:
            path = plot_waste_by_reason(waste_summary)
            if path and os.path.exists(path):
                st.image(path, caption=t("waste_chart_caption"))