"""
app.py — FridgeMind 2.0 Streamlit Arayüzü (Çok Dilli)
Kişi 4 sorumluluğu: diğer modüllerin public fonksiyonlarını çağırır,
iç mantığı kopyalamaz ve SQL çalıştırmaz (V3 §01, §14).
"""

import hashlib
import logging
import os
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

import streamlit as st

# 4.3 — st.set_page_config ilk Streamlit çağrısıdır.
st.set_page_config(page_title="FridgeMind 2.0", page_icon="assets/icon.svg", layout="wide")
st.logo("assets/logo.svg", size="large", icon_image="assets/icon.svg")

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from fridgemind.translations import (  # noqa: E402
    REASON_VALUES,
    UNIT_VALUES,
    get_language,
    set_language,
    t,
    translate_event_type,
    ingredient_key,
    format_date,
    format_date_short,
    format_week,
    translate_ingredient,
    translate_ingredients,
    translate_preference,
    translate_reason,
    translate_recipe,
    translate_source,
    translate_steps,
    translate_unit,
)

# 4.2 — Ortak API (Kişi 2 ve Kişi 3). Eksikse uygulama açılmamalı: hata görünür.
from fridgemind.inventory import (  # noqa: E402
    add_confirmed_ingredients,
    add_ingredient,
    delete_ingredient,
    get_events,
    get_ingredients,
    init_db,
    is_photo_saved,
    record_waste,
    update_ingredient,
    use_ingredient,
)
from fridgemind.recipe_engine import load_recipes, recommend_recipes  # noqa: E402
from fridgemind import preferences as prefs_store  # noqa: E402
from fridgemind import history as cook_store  # noqa: E402
from fridgemind import receipt_reader  # noqa: E402
from fridgemind import demo_data  # noqa: E402

# Sunum demosu: FRIDGEMIND_DB verilmişse (scripts/demo.py) bütün modüller o dosyayı kullanır;
# gerçek veritabanına dokunulmaz.
DEMO_DB = os.environ.get(demo_data.ENV_VAR)
if DEMO_DB:
    demo_data.use_database(DEMO_DB)

try:
    from fridgemind.models import DuplicatePhotoError, ValidationError  # Kişi 2
except ImportError:  # pragma: no cover - models her zaman Kişi 2'den gelir
    ValidationError = ValueError

    class DuplicatePhotoError(ValueError):
        """Yedek: gerçek sınıf Kişi 2'nin models.py dosyasındadır."""

# Kullanıcı girdisi kaynaklı beklenen hatalar (V3: geçersiz veri ValidationError,
# record_waste başarısızlıkta istisna).
INPUT_ERRORS = (ValidationError, ValueError, KeyError)

# 4.3 — Gerçek CV modülü. Bağımlılık (ultralytics/torch) eksikse yalnız
# fotoğraf sekmesi açıklayıcı hata gösterir; manuel giriş ve tarifler çalışır.
try:
    from fridgemind.image_recognition import detect_ingredients
    CV_IMPORT_ERROR = None
except Exception as exc:  # ImportError, OSError (torch DLL) vb.
    detect_ingredients = None
    CV_IMPORT_ERROR = exc

# Kişi 1'in hata türleri: kullanıcıya doğru mesajı göstermek için. Eski bir
# modülde yoksa beklenmeyen hata gibi gösterilir.
try:
    from fridgemind.image_recognition import (
        InvalidImageError,
        ModelNotFoundError,
        UnsupportedImageFormatError,
    )
except Exception:
    InvalidImageError = ModelNotFoundError = UnsupportedImageFormatError = None

from fridgemind.analytics import (  # noqa: E402
    get_expired,
    get_expiring_soon,
    get_top_wasted_ingredients,
    consumption_chart,
    cooks_per_week_chart,
    most_cooked_chart,
    period_chart,
    period_span,
    waste_reason_chart,
    summarize_by_period,
    count_by_period,
    summarize_consumption,
    summarize_waste,
    summary_rows,
)

logger = logging.getLogger("fridgemind.app")

PHOTO_TYPES = ["jpg", "jpeg", "png", "webp"]


# ---------------------------------------------------------------------------
# Yardımcılar
# ---------------------------------------------------------------------------
def flash_and_rerun(message: str) -> None:
    """Başarı mesajını bir sonraki çalıştırmada göstermek üzere saklar."""
    st.session_state["flash"] = message
    st.rerun()


# Grafik renkleri temanın ana rengine bağlı (.streamlit/config.toml).
# Tüketim/israf ikilisi iki temada da renk körlüğü için doğrulandı.
CHART_COLORS = {
    "light": {"main": "#C2410C", "used": "#2E7D5B", "wasted": "#f47230"},
    "dark": {"main": "#F97316", "used": "#4CB685", "wasted": "#e76624"},
}


def chart_colors() -> dict:
    theme_type = getattr(st.context.theme, "type", None) or "light"
    return CHART_COLORS.get(theme_type, CHART_COLORS["light"])


def chart_locale() -> dict:
    """
    Grafik eksenleri ve ipuçlarındaki sayı biçimi tablolarla aynı olsun: Türkçe ve
    Almancada ondalık virgül, binlik nokta ("0,45", "1.234"); İngilizcede varsayılan.
    """
    if get_language() == "en":
        return {}
    return {"number": {"decimal": ",", "thousands": ".", "grouping": [3], "currency": ["", ""]}}


def show_chart(chart, alt_text: str) -> None:
    """4.16 — Altair grafiğini temaya uygun gösterir; veri yoksa bir şey çizmez."""
    if chart is None:
        return
    locale = chart_locale()
    if locale:
        chart = chart.configure(locale=locale)
    st.altair_chart(chart, width="stretch", alt=alt_text)


def fmt_qty(value) -> str:
    """Miktar metni; Türkçe ve Almancada ondalık ayırıcı virgül ("0,5"), İngilizcede nokta."""
    text = f"{float(value):g}"
    return text if get_language() == "en" else text.replace(".", ",")


def fmt_pct(ratio) -> str:
    """Yüzde metni dile göre: Türkçe "%85", İngilizce "85%", Almanca "85 %"."""
    n = f"{float(ratio) * 100:.0f}"
    return {"tr": f"%{n}", "de": f"{n} %"}.get(get_language(), f"{n}%")


def expiry_status(expiry, today=None) -> str:
    """Envanter tablosundaki Durum: tarihi geçti / bugün son gün / N gün kaldı; tarih yoksa boş."""
    expiry_date = safe_date(expiry)
    if expiry_date is None:
        return ""
    days = (expiry_date - (today or date.today())).days
    if days < 0:
        return t("status_expired_one") if days == -1 else t("status_expired").format(n=-days)
    if days == 0:
        return t("status_today")
    return t("status_days_left_one") if days == 1 else t("status_days_left").format(n=days)


# Envanter modülünün (2. kişi) hata mesajları Türkçe; arayüz bilinenleri seçili dile çevirir.
# Modüle dokunulmaz; tanınmayan mesaj olduğu gibi gösterilir.
KNOWN_INVENTORY_ERRORS = (
    ("Aynı isim, birim ve son kullanma tarihine sahip", "error_duplicate_item"),
    ("Yetersiz stok", "error_exceeds_stock"),
    ("Geçersiz miktar", "error_invalid_quantity"),
    ("Malzeme adı boş olamaz", "error_empty_name"),
    ("Tarih", "error_invalid_date"),
    ("Geçersiz birim", "error_invalid_unit"),
)


def explain_error(exc) -> str:
    """Envanterin Türkçe hata mesajını seçili dildeki karşılığına çevirir."""
    message = str(exc)
    for marker, key in KNOWN_INVENTORY_ERRORS:
        if message.startswith(marker) or marker in message:
            return t(key)
    return message


def qty_columns() -> dict:
    """
    Tablolarda miktar sütunları: değerler fmt_qty ile metin (yerel ondalık: "0,5"),
    sayılar gibi sağa yaslı. Not: metin sütunu olduğu için tabloda bu sütuna göre
    sıralama metin sıralamasıdır.
    """
    right = st.column_config.TextColumn(alignment="right")
    return {t("col_qty"): right, t("col_total_wasted"): right}


def date_format() -> str:
    """Tarih alanlarının biçimi tablolardakiyle aynı olsun: TR/DE 27.11.2026, EN 2026/11/27."""
    return "YYYY/MM/DD" if get_language() == "en" else "DD.MM.YYYY"


def ingredient_label(ing: dict) -> str:
    return (
        f"#{ing['id']} {translate_ingredient(ing['name'])} — "
        f"{fmt_qty(ing['quantity'])} {translate_unit(ing['unit'])}"
    )


def safe_date(value):
    try:
        return date.fromisoformat(value) if value else None
    except (TypeError, ValueError):
        return None


def summary_table(summary: dict) -> list[dict]:
    """4.11 — (isim, birim) anahtarlı özeti tablo satırlarına çevirir."""
    return [
        {
            t("col_name"): translate_ingredient(r["name"]),
            t("col_unit"): translate_unit(r["unit"]),
            t("col_qty"): fmt_qty(r["quantity"]),
        }
        for r in summary_rows(summary)
    ]


def units_of(rows: list[dict], key: str = "unit") -> list[str]:
    return sorted({r[key] for r in rows})


# ---------------------------------------------------------------------------
# Dil seçimi ve başlık
# ---------------------------------------------------------------------------
if "language" not in st.session_state:
    st.session_state["language"] = "tr"

ALL_INGREDIENTS = "__all__"   # Dönemsel grafikte "Tüm malzemeler" seçeneği
LANGUAGE_LABELS = {"tr": "🇹🇷 Türkçe", "en": "🇬🇧 English", "de": "🇩🇪 Deutsch"}
# Sol menüdeki sayfalar: (anahtar, ikon, çeviri anahtarı)
PAGES = [
    ("photo", ":material/photo_camera:", "tab_photo"),
    ("inventory", ":material/inventory_2:", "tab_inventory"),
    ("recipes", ":material/menu_book:", "tab_recipes"),
    ("cooked", ":material/skillet:", "tab_cooked"),
    ("preferences", ":material/person:", "tab_preferences"),
    ("analytics", ":material/insights:", "tab_analytics"),
]


def choose_language(code: str) -> None:
    set_language(code)
    st.session_state["language_chosen"] = True


def lang_key(base: str) -> str:
    """
    Ekranda çeviri gösteren widget'ların anahtarı dile bağlıdır: aynı anahtarla dil
    değişince eski dildeki etiket ya da ad ekranda kalıyordu ("#5 tereyağı" İngilizcede).
    """
    return f"{base}_{get_language()}"


def remembered_index(base: str, options: list, default_index: int = 0) -> int:
    """Dil değişince yeni anahtarlı kutu önceki seçimle açılsın (değerler dilden bağımsız)."""
    previous = st.session_state.get(f"{base}__value")
    return options.index(previous) if previous in options else default_index


def remember(base: str, value):
    st.session_state[f"{base}__value"] = value
    return value


def remembered_tabs(base: str, labels: dict):
    """
    Seçili sekmesi oturumda dilden bağımsız hatırlanan st.tabs. labels: {kimlik: etiket}.
    Sekmeler etiketle saklandığı için anahtar dile bağlıdır; yeni dildeki sekme önceki
    seçimle açılır. default bir anahtar için ilk oluşturulduğunda bir kez belirlenir ve
    sabit kalır: default her çalıştırmada değişirse Streamlit sekmeyi yeni bileşen sayar
    ve kullanıcının tıklamasını sıfırlar. (sekme kapları, seçili kimlik) döner.
    """
    key = lang_key(base)
    ids = list(labels)
    default = st.session_state.setdefault(
        f"{key}__default", labels.get(st.session_state.get(f"{base}__value"), labels[ids[0]]))
    tabs = st.tabs([labels[i] for i in ids], default=default, key=key, on_change="rerun")
    current = st.session_state.get(key, default)
    selected = next((i for i in ids if labels[i] == current), ids[0])
    remember(base, selected)
    return tabs, selected


def go_to(page_key: str) -> None:
    st.session_state["page"] = page_key
    st.session_state.pop("cook_target", None)


# İlk açılış: dil seçilmeden diğer ekranlar gösterilmez.
def session_name() -> str:
    """Bu oturumda profil ekranında girilen ad; veritabanına yazılmaz, her açılışta yeniden sorulur."""
    return st.session_state.get("user_name", "")


WELCOME = {   # dil seçilmeden önce: her kart kendi dilinde
    "tr": ("🇹🇷", "Türkçe", "Hoş geldin!", "Buzdolabındakini israf etme, akıllıca pişir.", "Başla"),
    "en": ("🇬🇧", "English", "Welcome!", "Waste less, cook smarter with what you have.", "Start"),
    "de": ("🇩🇪", "Deutsch", "Willkommen!", "Weniger verschwenden, klüger kochen.", "Los geht's"),
}
FEATURES = [   # (ikon, Türkçe, İngilizce)
    (":material/photo_camera:", "Fotoğraftan malzeme tanıma", "Ingredients from a photo"),
    (":material/receipt_long:", "Market fişi okuma", "Receipt scanning"),
    (":material/menu_book:", "100 tarif, 3 mutfak", "100 recipes, 3 cuisines"),
    (":material/insights:", "Tüketim ve israf analizi", "Consumption and waste insights"),
]

if not st.session_state.get("language_chosen"):
    with st.container(horizontal_alignment="center"):
        st.image("assets/logo.svg", width=480)
        # Başlıklar anchor=False: başlığın sağındaki gizli bağlantı simgesine yer ayrılınca metin
        # kartın ortasından ~12 px sola kayıyordu.
        st.subheader(":gray[Akıllı mutfak asistanı · Smart kitchen assistant · Intelligenter Küchenassistent]",
                     anchor=False, text_alignment="center")
    st.space("small")
    st.markdown("**Dil seçin · Choose your language · Sprache wählen**", text_alignment="center")
    for column, code in zip(st.columns(3), ["tr", "en", "de"]):
        flag, name, hello, tagline, start = WELCOME[code]
        with column.container(border=True, height="stretch", horizontal_alignment="center"):
            st.title(flag, anchor=False, text_alignment="center")
            st.subheader(hello, anchor=False, text_alignment="center")
            st.markdown(f":gray[{tagline}]", text_alignment="center")
            st.space("stretch")            # butonlar her kartta aynı hizada, en altta
            st.button(f"{name} · {start}", key=f"lang_{code}", on_click=choose_language, args=(code,),
                      type="primary", width="stretch", icon=":material/arrow_forward:", icon_position="right")
    st.space("medium")
    for column, (icon, tr_text, en_text) in zip(st.columns(4), FEATURES):
        with column.container(border=True, height="stretch", horizontal=True, vertical_alignment="center"):
            st.markdown(f"### :orange[{icon}]", width="content")
            with st.container(gap=None):
                st.markdown(f"**{tr_text}**")
                st.caption(en_text)
    st.space("small")
    st.caption("FridgeMind 2.0 · YOLO11 · EasyOCR · SQLite · Streamlit", text_alignment="center")
    st.stop()


def finish_onboarding(skip: bool = False) -> None:
    """
    Profil oluşturma ekranı: ad yalnız bu oturum için tutulur (veritabanına yazılmaz); diyet ve
    sık alerjiler kalıcı kaydedilir (kişi sayısı her yemekte değişebilir, Profilim'de kalır).
    Atlanırsa hiçbir şey değişmez.
    """
    if not skip:
        try:
            name = prefs_store.clean_display_name(st.session_state.get("onboard_name", ""))
        except prefs_store.PreferenceError as exc:
            st.session_state["onboard_error"] = str(exc)
            return
        if not name:
            st.session_state["onboard_error"] = t("onboard_name_required")
            return
        try:
            init_db()
            current = prefs_store.get_preferences()
            prefs_store.save_preferences(st.session_state.get("onboard_diet", prefs_store.DEFAULT_DIET),
                                         current.servings)
            chosen = set(st.session_state.get("onboard_allergies") or [])
            for key in COMMON_ALLERGIES:       # yalnız ekrandaki seçenekler; diğer alerjilere dokunulmaz
                if key in chosen and key not in current.allergies:
                    prefs_store.add_ingredient(key, "alerji")
                elif key not in chosen and key in current.allergies:
                    prefs_store.remove_ingredient(key, "alerji")
        except Exception as exc:          # geçersiz değer ya da veritabanı hatası: ekranda kalınır
            logger.exception("Profil kaydedilemedi")
            st.session_state["onboard_error"] = f"{t('error_save')}: {exc}"
            return
        st.session_state["user_name"] = name
        st.session_state["flash"] = t("onboard_done").format(name=name)
    st.session_state["profile_ready"] = True


# Profil ekranında tek dokunuşla seçilen sık alerjiler (hepsi tariflerde geçiyor).
COMMON_ALLERGIES = ["dairy", "gluten", "egg", "fish"]


def onboarding_defaults() -> tuple[str, list[str]]:
    """Profil ekranındaki diyet ve alerjiler: kayıtlı tercihler (yoksa varsayılanlar)."""
    try:
        init_db()
        prefs = prefs_store.get_preferences()
        return prefs.diet, [k for k in COMMON_ALLERGIES if k in prefs.allergies]
    except Exception:
        return prefs_store.DEFAULT_DIET, []


# Dil seçildikten sonra her açılışta önce profil sorulur (sonra Profilim sayfasından değiştirilebilir).
if not st.session_state.get("profile_ready"):
    default_diet, default_allergies = onboarding_defaults()
    st.space("large")
    _, middle, _ = st.columns([1, 2, 1])
    with middle.container(border=True):
        with st.container(horizontal=True, vertical_alignment="center"):
            st.image("assets/icon.svg", width=64)
            st.markdown(f"## {t('onboard_title')}")
        st.caption(t("onboard_intro"))
        error = st.session_state.pop("onboard_error", None)
        if error:
            st.error(error, icon=":material/error:")
        with st.form("onboarding", border=False):
            st.text_input(t("profile_name_label"), max_chars=prefs_store.MAX_NAME_LENGTH, key="onboard_name",
                          placeholder="Murat")
            st.selectbox(t("field_diet"), options=list(prefs_store.DIETS), format_func=lambda d: t(f"diet_{d}"),
                         index=list(prefs_store.DIETS).index(default_diet), key="onboard_diet")
            st.pills(t("onboard_allergies"), options=COMMON_ALLERGIES, selection_mode="multi",
                     default=default_allergies, format_func=translate_preference, key="onboard_allergies",
                     help=t("onboard_allergies_help"))
            with st.container(horizontal=True):
                st.form_submit_button(t("onboard_start"), key="onboard_save", type="primary",
                                      icon=":material/arrow_forward:", icon_position="right",
                                      on_click=finish_onboarding)
                st.form_submit_button(t("onboard_skip"), key="onboard_skip", type="tertiary",
                                      on_click=finish_onboarding, kwargs={"skip": True})
        st.caption(t("onboard_later"))
    st.stop()

if st.session_state.get("page") not in {key for key, _, _ in PAGES}:
    st.session_state["page"] = "photo"
page = st.session_state["page"]

def page_header(title_key: str, icon: str, intro_key: str) -> None:
    """Sayfa başlığı kartı: büyük başlık ve bir satırlık açıklama (logo sol menüde)."""
    with st.container(border=True):
        st.header(t(title_key), icon=icon)
        st.caption(t(intro_key))


def render_fridge_status() -> None:
    """Sol menüde envanterin kısa durumu: ürün, 3 günde dolacak, tarihi geçmiş."""
    if inventory_error is not None:
        return
    counts = inventory_counts(ingredients)
    with st.container(border=True):
        st.markdown(f"**{t('fridge_status')}**")
        st.markdown(f":green-badge[:material/inventory_2: {counts['items']}] "
                    f":orange-badge[:material/schedule: {counts['expiring']}] "
                    f":red-badge[:material/event_busy: {counts['expired']}]")
        st.caption(t("fridge_status_legend"))


def inventory_counts(items: list[dict], today=None) -> dict:
    """Ürün sayısı, 3 gün içinde dolacak, tarihi geçmiş ve tarihsiz ürün sayısı."""
    today = today or date.today()
    days = [(d - today).days for d in (safe_date(i.get("expiry_date")) for i in items) if d is not None]
    return {"items": len(items), "expiring": sum(1 for n in days if 0 <= n <= 3),
            "expired": sum(1 for n in days if n < 0), "no_date": len(items) - len(days)}


with st.sidebar:
    greeting_slot = st.container()        # profil adı veritabanı kurulduktan sonra okunur
    for key, icon, label_key in PAGES:
        st.button(t(label_key), key=f"nav_{key}", icon=icon, on_click=go_to, args=(key,),
                  type="primary" if page == key else "tertiary", width="stretch")
    status_slot = st.container()          # envanter okunduktan sonra doldurulur
    st.space("small")
    st.markdown(f"**{t('language_label')}**")
    lang = st.radio(
        "Language",
        options=["tr", "en", "de"],
        index=["tr", "en", "de"].index(get_language()),
        format_func=lambda x: LANGUAGE_LABELS[x],
        label_visibility="collapsed",
    )
    if lang != get_language():
        set_language(lang)
        st.rerun()

flash = st.session_state.pop("flash", None)
flash_warning = st.session_state.pop("flash_warning", None)
# Az önce kaydedilen fotoğraf/fiş: başarı mesajı zaten görünüyor, "daha önce kaydedildi" yazılmaz.
just_saved_photo = st.session_state.pop("just_saved_photo", None)
if flash:
    st.success(flash, icon=":material/check_circle:")
if flash_warning:
    st.warning(flash_warning, icon=":material/warning:")

# Veri tabanı ve envanter — hata boş envanter gibi gösterilmez.
inventory_error = None
try:
    init_db()
    ingredients = get_ingredients()
except Exception as exc:
    logger.exception("Envanter okunamadı")
    inventory_error = exc
    ingredients = []


with greeting_slot:
    _name = session_name()
    st.caption(t("hello_name").format(name=_name) if _name else t("app_subtitle"))
    if DEMO_DB:
        st.badge(t("demo_badge"), icon=":material/science:", color="violet")
with status_slot:
    render_fridge_status()


def inventory_failed() -> bool:
    if inventory_error is not None:
        st.error(f"{t('error_inventory_load')}: {inventory_error}")
        return True
    return False




# ===========================================================================
# SEKME 1: Fotoğraf yükleme, tespit ve onay (4.4, 4.5)
# ===========================================================================
# 1. kişinin model raporu (README_CV.md, ortak test seti): V2'de bu sınıfların mAP@50 değeri çok düşük
# (domates %0,98, yumurta %2,83, havuç %18,2, muz %29,6); manuel testte domates havuç olarak algılandı.
WEAK_DETECTION_CLASSES = {"tomato", "egg", "carrot", "banana"}
LOW_CONFIDENCE = 0.5   # model eşiği 0,25; 0,5'in altındaki tespitler kullanıcıya ayrıca işaretlenir


def in_any_recipe(name: str) -> bool:
    """
    Envantere girecek ad bir tarifte geçiyor mu? Tarif motoru adları birebir eşleştirir:
    "domatez" gibi yazım hatası envantere sessizce giriyor ve hiçbir tarifte kullanılmıyordu.
    Tarifler okunamazsa uyarı gösterilmez (True).
    """
    try:
        return name in {i for r in load_recipes() for i in (r.get("ingredients") or [])}
    except Exception:
        logger.exception("Tarifler okunamadı")
        return True


def detection_warnings(det: dict) -> list[str]:
    """Tespit satırı için kontrol uyarıları: zayıf sınıf ve düşük güven."""
    warnings = []
    if det.get("name") in WEAK_DETECTION_CLASSES:
        warnings.append(t("weak_class_warning"))
    confidence = det.get("confidence")
    if isinstance(confidence, (int, float)) and confidence < LOW_CONFIDENCE:
        warnings.append(t("low_confidence_warning"))
    return warnings


def render_confirmation(detections: list[dict], photo_id: str, already_saved: bool,
                        from_receipt: bool = False) -> None:
    """
    4.4 — Her tespit için onay, isim, birim, miktar ve tarih. from_receipt=True ise
    satırlar fişten gelir: birim ve miktar fişten önerilir, altında fiş satırı yazar.
    """
    if from_receipt:
        st.subheader(t("receipt_found_header"), icon=":material/receipt_long:")
        if already_saved and photo_id != just_saved_photo:
            st.success(t("receipt_already_saved"), icon=":material/task_alt:")
        st.caption(t("receipt_hint"))
    else:
        st.subheader(t("detected_header"), icon=":material/center_focus_strong:")
        if already_saved and photo_id != just_saved_photo:
            st.success(t("photo_already_saved"), icon=":material/task_alt:")
        st.caption(t("detected_count_hint"))
        st.caption(t("model_limits_hint"))

    confirmed: list[dict] = []
    errors: list[str] = []
    prefix = "r_" if from_receipt else ""   # iki sekme aynı anda ekranda: anahtarlar ayrı
    for i, det in enumerate(detections):
        key = f"{prefix}{photo_id[:16]}_{i}"
        with st.container(border=True):
            cols = st.columns([1.3, 3, 2, 2, 3])   # ilk sütun: "Confirm"/"Bestätigen" kesilmesin
            keep = cols[0].checkbox(t("confirm_item"), value=True, key=f"{key}_keep")
            # Ad alanı dile bağlı anahtarla çizilir; kullanıcının düzenlediği ad dil değişince
            # kaybolmasın diye anahtar (ör. "tomato") saklanır ve yeni dilde gösterilir.
            edited = st.session_state.get(f"{key}_name_value")
            name = cols[1].text_input(t("field_name"),
                                      value=translate_ingredient(det.get("name", "") if edited is None else edited),
                                      key=lang_key(f"{key}_name"))
            st.session_state[f"{key}_name_value"] = ingredient_key(name)
            read_unit = det.get("unit") if det.get("unit") in UNIT_VALUES else "piece"
            unit = remember(f"{key}_unit", cols[2].selectbox(
                t("field_unit"), UNIT_VALUES,
                index=remembered_index(f"{key}_unit", UNIT_VALUES, UNIT_VALUES.index(read_unit)),
                format_func=translate_unit, key=lang_key(f"{key}_unit")))
            # Fişten okunan miktar yalnız okunan birimde önerilir; fotoğrafta detected_count
            # yalnız 'piece' için öneridir. Başka birimde kullanıcı miktarı açıkça girer
            # (otomatik "3 litre" oluşmaz).
            if det.get("quantity") and unit == det.get("unit"):
                suggested = float(det["quantity"])
            elif unit == "piece" and not from_receipt:
                suggested = float(det.get("detected_count") or 0)
            else:
                suggested = 0.0
            qty = cols[3].number_input(t("field_quantity"), min_value=0.0, value=suggested,
                                       step=1.0 if unit == "piece" else 0.1,
                                       # kg ve l'de 3 ondalık: fişteki 1,234 kg "1,23" görünmesin
                                       format="%.3f" if unit in ("kg", "l") else "%.2f",
                                       key=f"{key}_qty_{unit}")
            expiry = cols[4].date_input(t("field_date"), value=None, format=date_format(), key=f"{key}_date")

            confidence = det.get("confidence")
            conf_text = fmt_pct(confidence) if isinstance(confidence, (int, float)) else "—"
            if from_receipt:
                st.caption(f"{t('receipt_line')}: {det.get('line', '—')} · {t('match_score')}: {conf_text}")
            else:
                st.caption(
                    f"{t('confidence')}: {conf_text} · "
                    f"{t('detected_count')}: {det.get('detected_count', '—')}"
                )
                for warning in detection_warnings(det):
                    st.markdown(f":orange[:material/warning: {warning}]")
            clean = ingredient_key(name)
            if keep and clean and not in_any_recipe(clean):
                st.markdown(f":orange[:material/warning: {t('stock_not_in_recipes').format(name=name.strip())}]")

        if not keep:
            continue
        clean_name = ingredient_key(name)
        row = f"{t('error_item_row')} {i + 1}"
        if not clean_name:
            errors.append(f"{row}: {t('error_empty_name')}")
        elif qty <= 0:
            errors.append(f"{row}: {t('error_invalid_quantity')}")
        else:
            confirmed.append({
                "name": clean_name,
                "quantity": float(qty),
                "unit": unit,
                "expiry_date": expiry.isoformat() if expiry else None,
            })

    for message in errors:
        st.warning(message, icon=":material/warning:")

    disabled = already_saved or not confirmed or bool(errors)
    if st.button(t("btn_add_confirmed"), disabled=disabled, key=f"{prefix}save_confirmed",
                 type="primary", icon=":material/add_task:"):
        try:
            ids = add_confirmed_ingredients(confirmed, photo_hash=photo_id)
        except DuplicatePhotoError:
            # Bu fotoğraf başka bir oturumda kaydedilmiş; hiçbir malzeme eklenmedi.
            mark_photo_saved(photo_id)
            st.rerun()
        except INPUT_ERRORS as exc:
            # Başarısız kayıtta fotoğraf "kaydedildi" işaretlenmez.
            st.error(f"{t('error_save')}: {explain_error(exc)}")
        else:
            mark_photo_saved(photo_id)
            st.session_state["just_saved_photo"] = photo_id
            flash_and_rerun(f"{len(ids)} {t('success_added')}")


def mark_photo_saved(photo_id: str) -> None:
    saved = set(st.session_state.get("saved_photo_ids", set()))
    saved.add(photo_id)
    st.session_state["saved_photo_ids"] = saved


def photo_already_saved(photo_id: str) -> bool:
    """
    Bu oturumda veya daha önce (veritabanındaki fotoğraf özetiyle) kaydedildi mi?
    Veritabanı okunamazsa False döner; kayıt sırasında add_confirmed_ingredients
    aynı kontrolü tek transaction içinde yeniden yapar.
    """
    if photo_id in st.session_state.get("saved_photo_ids", set()):
        return True
    try:
        return is_photo_saved(photo_id)
    except Exception:
        logger.exception("Fotoğraf özeti okunamadı")
        return False


def detect_error_kind(exc: Exception) -> str:
    """Tespit hatasını kullanıcıya gösterilecek mesaj türüne çevirir."""
    def is_a(cls) -> bool:
        return cls is not None and isinstance(exc, cls)

    if is_a(UnsupportedImageFormatError):
        return "unsupported_format"
    if is_a(InvalidImageError):
        return "invalid_image"
    if is_a(ModelNotFoundError):
        return "model_missing"
    return "other"


def show_detect_error(error: dict) -> None:
    """Dosya sorunu kullanıcıya 'başka fotoğraf seçin' olarak; yalnız gerçekten
    kullanılamıyorsa 'görüntü tanıma kullanılamıyor' olarak gösterilir."""
    kind = error["kind"]
    if kind == "invalid_image":
        st.warning(t("error_invalid_image"), icon=":material/broken_image:")
    elif kind == "unsupported_format":
        st.warning(t("error_unsupported_format"), icon=":material/broken_image:")
    elif kind == "model_missing":
        st.error(t("error_model_missing"), icon=":material/error:")
    else:
        st.error(f"{t('image_error')}: {error['detail']}", icon=":material/error:")
        st.info(t("image_module_unavailable"), icon=":material/edit_note:")


def render_photo_section() -> None:
    """4.5 — Inference yalnız 'Tespit et' ile çalışır, sonuç session_state'te."""
    uploaded_file = st.file_uploader(t("photo_uploader_label"), type=PHOTO_TYPES, key="photo_uploader")
    if uploaded_file is None:
        return

    content = uploaded_file.getvalue()
    photo_id = hashlib.sha256(content).hexdigest()
    if st.session_state.get("photo_id") != photo_id:
        # Yeni fotoğraf: eski tespit ve hata taşınmaz.
        st.session_state.update(photo_id=photo_id, detections=None, detect_error=None)

    if st.button(t("btn_detect"), key="detect_btn", type="primary",
                 icon=":material/image_search:"):
        image_path = None
        try:
            suffix = Path(uploaded_file.name).suffix.lower() or ".jpg"
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                image_path = tmp.name
                tmp.write(content)
            st.session_state["detections"] = detect_ingredients(image_path)
            st.session_state["detect_error"] = None
        except Exception as exc:  # model yok, bozuk dosya vb.
            logger.exception("Görüntü tanıma hatası")
            st.session_state["detections"] = None
            st.session_state["detect_error"] = {
                "kind": detect_error_kind(exc),
                "detail": f"{type(exc).__name__}: {exc}",
            }
        finally:
            if image_path:
                Path(image_path).unlink(missing_ok=True)

    if st.session_state.get("detect_error"):
        show_detect_error(st.session_state["detect_error"])
        return

    detections = st.session_state.get("detections")
    if detections is None:
        st.info(t("detect_first"), icon=":material/touch_app:")
    elif not detections:
        st.info(t("no_detection"), icon=":material/search_off:")
        st.caption(t("no_detection_receipt_hint"))
    else:
        render_confirmation(detections, photo_id, photo_already_saved(photo_id))


def render_receipt_section() -> None:
    """
    Market fişi: OCR yalnız "Fişi oku" ile çalışır, sonuç session_state'te. Okunan
    ürünler fotoğraf onay formuna gelir; aynı fiş ikinci kez kaydedilmez (fotoğraf özeti).
    """
    if not receipt_reader.is_available():
        st.warning(t("receipt_unavailable"), icon=":material/receipt_long:")
        return
    uploaded_file = st.file_uploader(t("receipt_uploader_label"), type=PHOTO_TYPES, key="receipt_uploader")
    if uploaded_file is None:
        return
    content = uploaded_file.getvalue()
    receipt_id = hashlib.sha256(content).hexdigest()
    if st.session_state.get("receipt_id") != receipt_id:
        st.session_state.update(receipt_id=receipt_id, receipt_result=None, receipt_error=None)

    if st.button(t("btn_read_receipt"), key="read_receipt_btn", type="primary", icon=":material/document_scanner:"):
        image_path = None
        try:
            suffix = Path(uploaded_file.name).suffix.lower() or ".jpg"
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                image_path = tmp.name
                tmp.write(content)
            with st.spinner(t("receipt_reading")):
                st.session_state["receipt_result"] = receipt_reader.read_receipt(image_path)
            st.session_state["receipt_error"] = None
        except receipt_reader.ReceiptImageError:
            st.session_state.update(receipt_result=None, receipt_error="image")
        except receipt_reader.ReceiptReaderUnavailableError as exc:
            logger.exception("Fiş okuma kullanılamıyor")
            st.session_state.update(receipt_result=None, receipt_error=f"unavailable: {exc}")
        except Exception as exc:
            logger.exception("Fiş okuma hatası")
            st.session_state.update(receipt_result=None, receipt_error=f"{type(exc).__name__}: {exc}")
        finally:
            if image_path:
                Path(image_path).unlink(missing_ok=True)

    error = st.session_state.get("receipt_error")
    if error == "image":
        st.warning(t("receipt_image_error"), icon=":material/broken_image:")
        return
    if error:
        st.error(f"{t('receipt_unavailable') if error.startswith('unavailable') else t('image_error')}: {error}",
                 icon=":material/error:")
        return

    result = st.session_state.get("receipt_result")
    if result is None:
        st.info(t("receipt_read_first"), icon=":material/touch_app:")
        return
    if result["items"]:
        render_confirmation(result["items"], receipt_id, photo_already_saved(receipt_id), from_receipt=True)
    else:
        st.info(t("receipt_no_items"), icon=":material/search_off:")
    if result["unknown"]:
        with st.expander(f"{t('receipt_unknown')} ({len(result['unknown'])})", icon=":material/help:"):
            st.caption(t("receipt_unknown_hint"))
            for line in result["unknown"]:
                st.markdown(f"- `{line}`")


if page == "photo":
    page_header("photo_page_header", ":material/photo_camera:", "photo_page_intro")

    # Sekmeler: iki bölüm de çalışır, bu yüzden sekme değiştirince yüklenen dosya ve
    # okunan sonuç kaybolmaz. Seçili sekme dilden bağımsız hatırlanır (Pişirdiklerim gibi).
    (fridge_tab, receipt_tab), _ = remembered_tabs(
        "photo_source", {"fridge": t("source_fridge"), "receipt": t("source_receipt")})
    with fridge_tab:
        if detect_ingredients is None:
            st.error(
                f"{t('image_module_unavailable')} "
                f"({type(CV_IMPORT_ERROR).__name__}: {CV_IMPORT_ERROR})",
                icon=":material/error:",
            )
        else:
            render_photo_section()
    with receipt_tab:
        render_receipt_section()

    # 4.6 — Manuel ekleme
    st.subheader(t("manual_add_header"), icon=":material/edit_note:")
    # Başarılı eklemeden sonra form boşalır (anahtarlar yenilenir): dolu kalan formda "Ekle"ye
    # yeniden basınca aynı malzeme ikinci kez ekleniyordu. Hatalı girişte yazılanlar kalır.
    rev = st.session_state.setdefault("manual_rev", 0)
    with st.form("manual_add"):
        st.markdown(f"**{t('field_name')}**")
        st.caption(t("field_name_hint"))
        m_name = st.text_input(
            "name_input",
            label_visibility="collapsed",
            placeholder=t("field_name_placeholder"),
            key=f"manual_name_{rev}",
        )
        m_qty = st.number_input(t("field_quantity"), min_value=0.0, value=1.0, step=0.5,
                                key=f"manual_qty_{rev}")
        m_unit = remember("manual_unit", st.selectbox(
            t("field_unit"), options=UNIT_VALUES, index=remembered_index("manual_unit", UNIT_VALUES),
            format_func=translate_unit, key=lang_key(f"manual_unit_{rev}")))
        m_date = st.date_input(t("field_date"), value=None, format=date_format(), key=f"manual_date_{rev}")
        submitted = st.form_submit_button(t("btn_add"), type="primary", icon=":material/add:")

    if submitted:
        clean_name = ingredient_key(m_name)
        if not clean_name:
            st.error(t("error_empty_name"))
        elif m_qty <= 0:
            # Envanter 0 miktarı kabul ediyor ama 0'lık satır listede görünmez: "eklendi" denip hiçbir şey görünmesin.
            st.error(t("error_invalid_quantity"))
        else:
            try:
                add_ingredient(
                    name=clean_name,
                    quantity=float(m_qty),
                    unit=m_unit,
                    expiry_date=m_date.isoformat() if m_date else None,
                    source="manual",
                )
            except INPUT_ERRORS as exc:
                st.error(f"{t('error_save')}: {explain_error(exc)}")
            else:
                st.session_state["manual_rev"] = rev + 1
                if not in_any_recipe(clean_name):
                    st.session_state["flash_warning"] = t("stock_not_in_recipes").format(name=m_name.strip())
                flash_and_rerun(f"{translate_ingredient(clean_name)} {t('success_added_manual')}")


# ===========================================================================
# SEKME 2: Envanter — CRUD (4.6), tüketim (4.7), israf (4.8)
# ===========================================================================
def qty_input_options(unit: str) -> dict:
    """
    Miktar alanının biçimi ve adımı. kg ve l'de 3 ondalık: fişten gelen 1,234 kg alanda "1.23"
    görünmesin (değer korunuyordu ama kullanıcı yanlış girdiğini sanıyordu). Adette adım 1.
    """
    if unit in ("kg", "l"):
        return {"format": "%.3f", "step": 0.1}
    return {"format": "%.2f", "step": 1.0 if unit == "piece" else 10.0 if unit in ("g", "ml") else 0.1}


def item_version(selected: dict) -> str:
    """
    Malzemenin kayıtlı hâlinden türeyen anahtar eki. Anahtarlı widget'lar value değişse de eski
    değerini korur: tüketimden sonra düzenleme formunda eski miktar kalıyor, "Güncelle"ye basılınca
    tüketim sessizce geri alınıyordu. Kayıt değişince ek değişir ve alanlar yeni değerle açılır.
    """
    return "|".join(str(selected.get(k)) for k in ("name", "quantity", "unit", "expiry_date"))


def render_edit(selected: dict) -> None:
    sid = selected["id"]
    ver = item_version(selected)
    unit_index = UNIT_VALUES.index(selected["unit"]) if selected["unit"] in UNIT_VALUES else 0
    with st.form(f"edit_form_{sid}"):
        new_name = st.text_input(t("field_name"), value=translate_ingredient(selected["name"]),
                                 key=lang_key(f"edit_name_{sid}_{ver}"))
        new_qty = st.number_input(t("field_new_qty"), value=float(selected["quantity"]),
                                  min_value=0.0, key=f"edit_qty_{sid}_{ver}", **qty_input_options(selected["unit"]))
        new_unit = remember(f"edit_unit_{sid}_{ver}", st.selectbox(
            t("field_new_unit"), options=UNIT_VALUES,
            index=remembered_index(f"edit_unit_{sid}_{ver}", UNIT_VALUES, unit_index),
            format_func=translate_unit, key=lang_key(f"edit_unit_{sid}_{ver}")))
        new_date = st.date_input(t("field_new_date"), value=safe_date(selected.get("expiry_date")), format=date_format(),
                                 key=f"edit_date_{sid}_{ver}")
        update_clicked = st.form_submit_button(t("btn_update"), type="primary", icon=":material/save:")

    if update_clicked:
        clean_name = ingredient_key(new_name)
        if not clean_name:
            st.error(t("error_empty_name"))
        else:
            try:
                ok = update_ingredient(
                    sid,
                    name=clean_name,
                    quantity=float(new_qty),
                    unit=new_unit,
                    expiry_date=new_date.isoformat() if new_date else None,
                )
            except INPUT_ERRORS as exc:
                st.error(f"{t('error_save')}: {explain_error(exc)}")
            else:
                if ok:
                    flash_and_rerun(t("success_updated"))
                else:
                    st.error(t("error_not_found"))

    if st.button(t("btn_delete"), type="secondary", key=f"delete_{sid}", icon=":material/delete:"):
        if delete_ingredient(sid):
            flash_and_rerun(t("success_deleted"))
        else:
            st.error(t("error_not_found"))


def render_use_and_waste(selected: dict) -> None:
    sid = selected["id"]
    ver = item_version(selected)          # işlemden sonra miktar alanları 0'a dönsün
    stock = float(selected["quantity"])
    unit_text = translate_unit(selected["unit"])
    st.caption(f"{t('current_stock')}: {fmt_qty(stock)} {unit_text}")
    if stock <= 0:
        st.info(t("no_stock"), icon=":material/remove_shopping_cart:")
        return

    col_use, col_waste = st.columns(2)

    with col_use.container(border=True):
        st.subheader(t("use_header"), icon=":material/restaurant:")
        # max_value verilmez: stoktan büyük değer tarayıcıda reddedilip alan 0'da kalıyor ve
        # kullanıcı yanlış mesaj ("sıfırdan büyük olmalı") görüyordu; sınır aşağıda kontrol edilir.
        use_amount = st.number_input(f"{t('field_use_amount')} ({unit_text})",
                                     min_value=0.0, value=0.0, key=f"use_amount_{sid}_{ver}",
                                     **qty_input_options(selected["unit"]))
        if st.button(t("btn_use"), key=f"use_btn_{sid}", icon=":material/check:"):
            if use_amount <= 0:
                st.error(t("error_invalid_quantity"))
            elif use_amount > stock:
                st.error(t("error_exceeds_stock"))
            else:
                try:
                    ok = use_ingredient(sid, use_amount)
                except INPUT_ERRORS as exc:
                    st.error(f"{t('error_save')}: {explain_error(exc)}")
                else:
                    if ok:
                        flash_and_rerun(t("success_used"))
                    else:
                        st.error(t("error_not_found"))

    with col_waste.container(border=True):
        st.subheader(t("waste_header"), icon=":material/delete_sweep:")
        waste_amount = st.number_input(f"{t('field_waste_amount')} ({unit_text})",
                                       min_value=0.0, value=0.0, key=f"waste_amount_{sid}_{ver}",
                                       **qty_input_options(selected["unit"]))
        reason = remember(f"waste_reason_{sid}", st.selectbox(
            t("field_reason"), REASON_VALUES, index=remembered_index(f"waste_reason_{sid}", REASON_VALUES),
            format_func=translate_reason, key=lang_key(f"waste_reason_{sid}")))
        if st.button(t("btn_waste"), key=f"waste_btn_{sid}", icon=":material/delete_sweep:"):
            if waste_amount <= 0:
                st.error(t("error_invalid_quantity"))
            elif waste_amount > stock:
                st.error(t("error_exceeds_stock"))
            else:
                # record_waste başarıda None döndürür, başarısızlıkta istisna atar.
                try:
                    record_waste(sid, waste_amount, reason)
                except INPUT_ERRORS as exc:
                    st.error(f"{t('error_save')}: {explain_error(exc)}")
                else:
                    flash_and_rerun(t("success_wasted"))


if page == "inventory":
    page_header("inventory_header", ":material/inventory_2:", "inventory_intro")

    if inventory_failed():
        pass
    elif not ingredients:
        st.info(t("inventory_empty"), icon=":material/kitchen:")
    else:
        import pandas as pd
        counts = inventory_counts(ingredients)
        for column, (label, key) in zip(st.columns(4), [("kpi_items", "items"), ("kpi_expiring", "expiring"),
                                                         ("kpi_expired", "expired"), ("kpi_no_date", "no_date")]):
            column.metric(t(label), counts[key], border=True)
        inventory_rows = pd.DataFrame([
            {
                t("col_id"): ing["id"],
                t("col_name"): translate_ingredient(ing["name"]),
                t("col_qty"): fmt_qty(ing["quantity"]),
                t("col_unit"): translate_unit(ing["unit"]),
                t("col_expiry"): format_date(ing.get("expiry_date")) or t("not_specified"),
                t("col_status_expiry"): expiry_status(ing.get("expiry_date")),
                t("col_source"): translate_source(ing.get("source") or "manual"),
            }
            for ing in ingredients
        ])
        # Durum hücresi: tarihi geçmiş kırmızı, 3 gün içinde dolacak turuncu (metin de durumu söylüyor).
        urgency = {}
        for i, ing in enumerate(ingredients):
            expiry = safe_date(ing.get("expiry_date"))
            if expiry is not None:
                days = (expiry - date.today()).days
                urgency[i] = "color: #c62828; font-weight: 600" if days < 0 else (
                    "color: #b45309; font-weight: 600" if days <= 3 else "")
        status_col = t("col_status_expiry")
        st.dataframe(
            inventory_rows.style.apply(
                lambda col: [urgency.get(i, "") for i in range(len(col))], subset=[status_col]),
            width="stretch",
            hide_index=True,
            column_config=qty_columns(),
        )

        by_id = {ing["id"]: ing for ing in ingredients}
        st.subheader(t("edit_header"), icon=":material/edit:")
        selected_id = remember("selected_ingredient", st.selectbox(
            t("select_ingredient"),
            list(by_id),
            index=remembered_index("selected_ingredient", list(by_id)),
            format_func=lambda i: ingredient_label(by_id[i]),
            key=lang_key("selected_ingredient"),
        ))
        if selected_id in by_id:
            render_edit(by_id[selected_id])
            render_use_and_waste(by_id[selected_id])


# ===========================================================================
# "Bunu pişirdim", favoriler ve geri alma
# ===========================================================================
def default_servings() -> int:
    try:
        return prefs_store.get_preferences().servings
    except Exception:
        logger.exception("Tercihler okunamadı")
        return prefs_store.DEFAULT_SERVINGS


def recipe_allergens(recipe: dict) -> list[str]:
    """
    Tarifteki alerjen malzemeler (Tercihler'deki alerjilere göre). Tarif sayfası bu
    tarifleri gizler; favoriler, geçmiş ve pişirme penceresi bununla uyarı gösterir.
    """
    try:
        prefs = prefs_store.get_preferences()
    except Exception:
        logger.exception("Tercihler okunamadı")
        return []
    return prefs_store.allergens_in(recipe, prefs)


def favorite_ids() -> set:
    try:
        return {f["recipe_id"] for f in cook_store.get_favorites()}
    except Exception:
        logger.exception("Favoriler okunamadı")
        return set()


def toggle_favorite_cb(recipe_id, recipe_name) -> None:
    cook_store.toggle_favorite({"id": recipe_id, "name": recipe_name})


def undo_last_cook() -> None:
    last = st.session_state.pop("last_cook", None)
    if last:
        cook_store.undo_cook(last["history_id"])
        st.session_state["flash"] = t("cook_undone")


def render_last_cook() -> None:
    """Bu oturumdaki son pişirmenin mesajı ve "Geri al" butonu."""
    last = st.session_state.get("last_cook")
    if not last:
        return
    with st.container(horizontal=True, vertical_alignment="center"):
        st.success(t("cooked_success").format(name=translate_recipe(last["name"])), icon=":material/skillet:")
        st.button(t("undo_button"), key="undo_cook", icon=":material/undo:", on_click=undo_last_cook)


def _amount_text(value, unit) -> str:
    return f"{fmt_qty(value)} {translate_unit(unit)}"   # TR/DE virgüllü ("0,75 litre")


def cook_dialog_body(recipe: dict, servings_default: int) -> None:
    st.markdown(f"**{translate_recipe(recipe['name'])}**")
    allergens = recipe_allergens(recipe)
    if allergens:
        st.error(t("allergen_dialog_warning").format(items=", ".join(translate_ingredients(allergens))),
                 icon=":material/warning:")
    servings = st.number_input(t("field_servings"), min_value=prefs_store.MIN_SERVINGS,
                               max_value=prefs_store.MAX_SERVINGS, value=servings_default, step=1,
                               key="cook_servings")
    try:
        preview = cook_store.preview_cooking(recipe, int(servings))
    except cook_store.ValidationError as exc:
        st.error(str(exc), icon=":material/error:")
        return
    st.caption(t("cook_dialog_intro"))
    rows = [{
        t("col_name"): translate_ingredient(p["ad"]),
        t("col_required"): _amount_text(p["gereken"], p["birim"]),
        t("col_in_stock"): _amount_text(p["envanterde_olan"], p["birim"]),
        t("col_to_deduct"): _amount_text(p["düşülecek"], p["birim"]),
        t("col_status"): t("status_not_enough") if p["yetersiz_mi"] else t("status_enough"),
    } for p in preview]
    short = [p["yetersiz_mi"] for p in preview]
    import pandas as pd
    styled = pd.DataFrame(rows).style.apply(
        lambda row: ["color: #c62828; font-weight: 600" if short[row.name] else "" for _ in row], axis=1)
    st.dataframe(styled, hide_index=True,
            column_config=qty_columns(), width="stretch")
    insufficient = any(short)
    if insufficient:
        st.error(t("cook_insufficient"), icon=":material/warning:")
    with st.container(horizontal=True):
        confirm = st.button(t("confirm_button"), key="cook_confirm", type="primary", icon=":material/check:",
                            disabled=insufficient)
        anyway = insufficient and st.button(t("cook_anyway"), key="cook_anyway", icon=":material/skillet:")
    if confirm or anyway:
        try:
            history_id = cook_store.cook_recipe(recipe, int(servings), allow_partial=bool(anyway))
        except cook_store.InsufficientIngredientsError as exc:
            st.error(f"{t('cook_insufficient')} ({', '.join(translate_ingredient(m['name']) for m in exc.missing)})")
            return
        st.session_state["last_cook"] = {"history_id": history_id, "name": recipe["name"]}
        st.session_state.pop("cook_target", None)
        st.rerun()


def request_cook(recipe_id, servings=None) -> None:
    """Onay penceresini açar; pencere kapatılana ya da pişirme onaylanana kadar açık kalır."""
    st.session_state["cook_target"] = {"recipe_id": str(recipe_id), "servings": servings}


def close_cook_dialog() -> None:
    st.session_state.pop("cook_target", None)


def render_cook_dialog(recipes_by_key: dict) -> None:
    target = st.session_state.get("cook_target")
    if not target:
        return
    recipe = recipes_by_key.get(target["recipe_id"])
    if recipe is None:
        close_cook_dialog()
        return
    st.dialog(t("cook_dialog_title"), width="large", on_dismiss=close_cook_dialog)(cook_dialog_body)(
        recipe, target["servings"] or default_servings())


def render_recipe_actions(recipe: dict, favorites: set, key_prefix: str) -> None:
    rid = str(recipe["id"])
    with st.container(horizontal=True):
        st.button(t("cook_button"), key=f"{key_prefix}_cook_{rid}", icon=":material/skillet:", type="primary",
                  on_click=request_cook, args=(rid,))
        st.button(t("favorite_remove") if rid in favorites else t("favorite_add"), key=f"{key_prefix}_fav_{rid}",
                  on_click=toggle_favorite_cb, args=(rid, recipe["name"]))


RECIPES_PAGE_SIZE = 10   # tarif sayfası ilk 10 kartı gösterir; "Daha fazla göster" 10'ar ekler
HISTORY_PAGE_SIZE = 10   # Pişirdiklerim > Geçmiş için aynı


def reset_history_limit() -> None:
    st.session_state["history_limit"] = HISTORY_PAGE_SIZE


def show_more_history() -> None:
    st.session_state["history_limit"] = st.session_state.get("history_limit", HISTORY_PAGE_SIZE) + HISTORY_PAGE_SIZE


def name_shortages(recipe: dict, stock: list) -> dict:
    """Tarif motorundaki gibi yalnız adlara bakan eksikler (miktarsız tarifler için yedek)."""
    available = {i["name"] for i in stock if float(i.get("quantity") or 0) > 0}
    return {"missing_ingredients": [n for n in recipe.get("ingredients", []) if n not in available]}


def reset_recipe_limit() -> None:
    st.session_state["recipes_limit"] = RECIPES_PAGE_SIZE


def show_more_recipes() -> None:
    st.session_state["recipes_limit"] = st.session_state.get("recipes_limit", RECIPES_PAGE_SIZE) + RECIPES_PAGE_SIZE


def day_text(days: int) -> str:
    if days == 0:
        return t("day_today")
    return t("day_tomorrow") if days == 1 else t("day_in_n").format(n=days)


def expiring_matches(match: dict, stock: list, within: int = 3) -> list[str]:
    """Tarifin eşleşen malzemelerinden 3 gün içinde dolacak olanlar: ["domates (yarın)", ...]."""
    today = date.today()
    soonest = {}
    for ing in stock:
        expiry = safe_date(ing.get("expiry_date"))
        if expiry is None or float(ing.get("quantity") or 0) <= 0:
            continue
        days = (expiry - today).days
        if ing["name"] in match["matched_ingredients"] and 0 <= days <= within:
            soonest[ing["name"]] = min(days, soonest.get(ing["name"], days))
    return [f"{translate_ingredient(n)} ({day_text(d)})" for n, d in sorted(soonest.items(), key=lambda x: x[1])]


def recipe_shortages(recipe, match: dict, stock: list, servings: int) -> list[str]:
    """
    Eksik ya da yetersiz malzemeler (anahtarlar). Karttaki listeyle aynı miktar hesabı;
    tarifte miktar yoksa tarif motorunun yalnız adlara bakan sonucu kullanılır.
    Özet ve filtre bunu kullanır: "eksiksiz" denen tarifin kartı "yetersiz" demesin.
    """
    if recipe is not None:
        try:
            return [p["ad"] for p in cook_store.preview_with_stock(recipe, servings, stock) if p["yetersiz_mi"]]
        except cook_store.ValidationError:
            pass
    return list(match["missing_ingredients"])


def render_recipe_ingredients(recipe: dict, match: dict, stock: list, servings: int) -> None:
    """
    Kişi sayısına göre ölçeklenmiş malzeme listesi; her satırda var mı, yetersiz mi.
    Hesap "Bunu pişirdim" penceresiyle aynı (history.preview_with_stock): kart "hepsi var"
    deyip pencere "yetersiz" demesin. Tarifte miktar yoksa yalnız adlar gösterilir.
    """
    try:
        preview = cook_store.preview_with_stock(recipe, servings, stock)
    except cook_store.ValidationError:
        preview = None
    if preview is None:
        matched_tr = translate_ingredients(match["matched_ingredients"])
        missing_tr = translate_ingredients(match["missing_ingredients"])
        st.write(f"**{t('matched_ingredients')}:** {', '.join(matched_tr) if matched_tr else t('none')}")
        if missing_tr:
            st.warning(f"**{t('missing_ingredients')}:** {', '.join(missing_tr)}", icon=":material/shopping_cart:")
        else:
            st.success(t("all_available"), icon=":material/check_circle:")
        return
    # Neden metni için stok: tarihi geçmiş satırlar ayrı tutulur. Tarif motoru ve pişirme onları
    # kullanmaz; birim kontrolüne katılırsa "birim uyuşmuyor (envanterde adet)" gibi yanlış neden çıkıyordu.
    today = date.today()
    units_in_stock, expired_names = {}, set()
    for ing in stock:
        if float(ing.get("quantity") or 0) <= 0:
            continue
        expiry = safe_date(ing.get("expiry_date"))
        if expiry is not None and expiry < today:
            expired_names.add(ing["name"])
        else:
            units_in_stock.setdefault(ing["name"], set()).add(ing["unit"])
    st.markdown(f"**{t('ingredients_for').format(n=servings)}**")
    short = []
    for p in preview:
        line = f"{fmt_qty(p['gereken'])} {translate_unit(p['birim'])} {translate_ingredient(p['ad'])}"
        if not p["yetersiz_mi"]:
            st.markdown(f":green[:material/check:] {line}")
            continue
        short.append(translate_ingredient(p["ad"]))
        if p["envanterde_olan"] > 0:
            reason = t("have_only").format(amount=f"{fmt_qty(p['envanterde_olan'])} {translate_unit(p['birim'])}")
        elif p["ad"] in expired_names and not units_in_stock.get(p["ad"]):
            reason = t("stock_expired")
        elif units_in_stock.get(p["ad"]):
            reason = t("unit_mismatch").format(units=", ".join(translate_unit(u) for u in sorted(units_in_stock[p["ad"]])))
        else:
            reason = t("not_in_stock")
        st.markdown(f":red[:material/close: {line} — {reason}]")
    if short:
        st.warning(t("some_insufficient").format(items=", ".join(short)), icon=":material/shopping_cart:")
    else:
        st.success(t("all_available"), icon=":material/check_circle:")


# ===========================================================================
# SEKME 3: Tarif Önerileri (4.14)
# ===========================================================================
if page == "recipes":
    page_header("recipes_header", ":material/menu_book:", "recipes_intro")
    render_last_cook()

    if inventory_failed():
        pass
    elif not ingredients:
        st.info(t("add_ingredients_first"), icon=":material/kitchen:")
    else:
        try:
            recipes = load_recipes()
            matches = recommend_recipes(recipes, ingredients, date.today().isoformat())
        except (OSError, ValueError, TypeError, KeyError) as exc:
            logger.exception("Tarifler yüklenemedi")
            st.error(f"{t('recipes_load_error')}: {exc}")
            matches = None

        hidden = 0
        if matches:
            recipes_by_id = {r["id"]: r for r in recipes}
            favorites = favorite_ids()
            try:
                user_prefs = prefs_store.get_preferences()
            except Exception as exc:
                logger.exception("Tercihler okunamadı")
                st.warning(f"{t('preferences_error')}: {exc}", icon=":material/tune:")
                user_prefs = prefs_store.Preferences()
            # Kutu yalnız sevilmeyen malzeme varken anlamlı; alerji filtresini hiç etkilemez.
            show_disliked = bool(user_prefs.dislikes) and st.checkbox(t("show_disliked"), key="show_disliked")
            candidates = [recipes_by_id[m["recipe_id"]] for m in matches if m["recipe_id"] in recipes_by_id]
            visible, hidden = prefs_store.filter_recipes(candidates, user_prefs, include_disliked=show_disliked)
            visible_ids = {r["id"] for r in visible}
            matches = [m for m in matches if m["recipe_id"] in visible_ids]
            if hidden:
                message = t("hidden_by_preferences_one") if hidden == 1 else t("hidden_by_preferences").format(n=hidden)
                st.info(message, icon=":material/filter_alt:")

        if matches is not None and not matches:
            if hidden:
                st.caption(t("all_hidden_by_preferences"))
            else:
                st.info(t("no_matches"), icon=":material/search_off:")
        elif matches:
            render_cook_dialog({str(r["id"]): r for r in recipes})
            servings = default_servings()
            # 1) Özet, filtre ve sayfalama: 100 tarifte uzun liste olmasın.
            shortages = {m["recipe_id"]: recipe_shortages(recipes_by_id.get(m["recipe_id"]), m, ingredients, servings)
                         for m in matches}
            # Tarif motoru yalnız adlara bakar: 2 yumurta varken 3 yumurtalı tarif "eksiksiz" sayılır ve üstte
            # kalır. Kartlar miktara göre eksik sayısıyla yeniden sıralanır; eşitlikte motorun sırası
            # (öncelik puanı, süre, id) korunur (sorted kararlıdır).
            matches = sorted(matches, key=lambda m: len(shortages[m["recipe_id"]]))
            complete = sum(1 for m in matches if not shortages[m["recipe_id"]])
            st.caption(t("recipes_summary").format(total=len(matches), complete=complete))
            choice = st.segmented_control(
                t("recipe_filter"), options=["all", "complete", "max1"], default="all", required=True,
                format_func=lambda o: t(f"recipe_filter_{o}"), key="recipe_filter", on_change=reset_recipe_limit)
            if choice == "complete":
                matches = [m for m in matches if not shortages[m["recipe_id"]]]
            elif choice == "max1":
                matches = [m for m in matches if len(shortages[m["recipe_id"]]) <= 1]
            limit = st.session_state.get("recipes_limit", RECIPES_PAGE_SIZE)
            if not matches:
                st.info(t("recipe_filter_empty"), icon=":material/filter_alt_off:")
            for m in matches[:limit]:
                n_short = len(shortages[m["recipe_id"]])
                status = (f":green-badge[:material/check: {t('card_all_available')}]" if not n_short
                          else f":orange-badge[:material/shopping_cart: {t('card_short').format(n=n_short)}]")
                with st.expander(f"{translate_recipe(m['recipe_name'])}   {status} "
                                 f":gray[{t('match')}: {fmt_pct(m['match_ratio'])}]",
                                 icon=":material/restaurant_menu:"):
                    # 3) Öncelik puanının nedeni: yakında dolacak eşleşen malzemeler.
                    expiring = expiring_matches(m, ingredients)
                    if expiring:
                        st.markdown(f":orange[:material/schedule: **{t('uses_expiring')}**] {', '.join(expiring)}")
                    st.caption(f"{t('priority_score')}: {fmt_qty(round(m['priority_score'], 2))}",
                               help=t("priority_help"))

                    recipe = recipes_by_id.get(m["recipe_id"])
                    if recipe is None:
                        st.caption(t("recipe_details_missing"))
                        continue
                    # 2) Kişi sayısına göre miktarlar ve envanterde var mı.
                    render_recipe_ingredients(recipe, m, ingredients, servings)
                    render_recipe_actions(recipe, favorites, "rec")
                    st.write(
                        f"**{t('preparation_time')}:** "
                        f"{recipe.get('preparation_minutes', '—')} {t('minutes_short')}"
                    )
                    st.markdown(f"**{t('instructions')}:**")
                    steps = translate_steps(recipe.get("name", ""), recipe.get("instructions", []))
                    step_minutes = recipe.get("step_minutes") or []
                    has_minutes = len(step_minutes) == len(steps)
                    for n, step in enumerate(steps, start=1):
                        if has_minutes:
                            st.markdown(f"{n}. {step} :gray[({step_minutes[n - 1]} {t('minutes_short')})]")
                        else:
                            st.markdown(f"{n}. {step}")
            if len(matches) > limit:
                st.button(t("show_more").format(n=min(RECIPES_PAGE_SIZE, len(matches) - limit)),
                          key="show_more_recipes", icon=":material/expand_more:", on_click=show_more_recipes)


# ===========================================================================
# Tercihler: diyet, kişi sayısı, alerjiler, sevilmeyen malzemeler
# ===========================================================================
def add_preference_item(kind: str) -> None:
    """Ekle butonu ya da Enter (form). Alan her durumda boşalır."""
    text = st.session_state.get(f"pref_new_{kind}", "")
    st.session_state[f"pref_new_{kind}"] = ""
    try:
        term = prefs_store.canonical_term(text)
    except prefs_store.PreferenceError:
        st.session_state["pref_error"] = t("error_empty_name")
        return
    current = prefs_store.get_preferences()
    same, allergies = (current.allergies if kind == "alerji" else current.dislikes), current.allergies
    # Önceden aynı ad sessizce yok sayılıyordu; kullanıcı eklendiğini sanıyordu.
    if term in same:
        st.session_state["pref_info"] = t("pref_already_listed").format(name=translate_preference(term))
        return
    if kind == "sevilmeyen" and term in allergies:
        # Alerjen tarif zaten her zaman gizli; sevilmeyenlere eklemek hiçbir şey değiştirmez.
        st.session_state["pref_info"] = t("pref_already_allergy").format(name=translate_preference(term))
        return
    try:
        prefs_store.add_ingredient(text, kind)
    except prefs_store.PreferenceError:
        st.session_state["pref_error"] = t("error_empty_name")
        return
    if not term_in_recipes(term):
        # Yazım hatası ya da tariflerde olmayan malzeme: süzme bu adla hiçbir tarifi gizlemez.
        st.session_state["pref_warning"] = t("pref_no_match").format(name=translate_preference(term))


def term_in_recipes(term: str) -> bool:
    """Tarifler okunamazsa uyarı gösterilmez (True): yanlış "eşleşmiyor" uyarısı verilmesin."""
    try:
        return prefs_store.matches_any_recipe(term, load_recipes())
    except Exception:
        logger.exception("Tarifler okunamadı")
        return True


def remove_preference_item(name: str, kind: str) -> None:
    prefs_store.remove_ingredient(name, kind)


def render_preference_list(kind: str, items: set, title_key: str, help_key: str, icon: str) -> None:
    with st.container(border=True):
        st.subheader(t(title_key), icon=icon)
        st.caption(t(help_key))
        # Form: Enter da ekler (önceden yalnız butonla ekleniyordu, Enter'da hiçbir şey olmuyordu).
        with st.form(f"pref_form_{kind}", border=False):
            with st.container(horizontal=True, vertical_alignment="bottom"):
                st.text_input(t("field_name"), key=f"pref_new_{kind}")
                st.form_submit_button(t("add_button"), key=f"pref_add_{kind}", icon=":material/add:",
                                      on_click=add_preference_item, args=(kind,))
        if not items:
            st.caption(t("list_empty"))
        for name in sorted(items):
            with st.container(horizontal=True, vertical_alignment="center"):
                label = translate_preference(name)
                if not term_in_recipes(name):
                    label += f" :orange[:material/help: {t('pref_not_in_recipes')}]"
                st.markdown(label)
                st.button(t("remove_button"), key=f"pref_del_{kind}_{name}", icon=":material/delete:",
                          type="tertiary", on_click=remove_preference_item, args=(name, kind))


def avatar_svg(name: str) -> str:
    """Adın baş harfiyle yuvarlak avatar; ad yoksa "?"."""
    import html
    first = name[:1]
    initial = {"i": "İ", "ı": "I"}.get(first, first.upper())
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">'
            '<circle cx="48" cy="48" r="46" fill="#C2410C"/>'
            '<text x="48" y="62" text-anchor="middle" font-family="Georgia, serif" font-size="42" '
            f'font-weight="700" fill="#FFFBF5">{html.escape(initial) or "?"}</text></svg>')


def kitchen_stats(today=None) -> dict:
    """Profildeki "Mutfak karnem": pişirme geçmişi, favoriler ve son 30 günün israf olayları."""
    today = today or date.today()
    top = cook_store.most_cooked(1)
    cutoff = (today - timedelta(days=30)).isoformat()
    wasted = sum(1 for e in get_events()
                 if e.get("event_type") == "wasted" and str(e.get("event_date") or "")[:10] >= cutoff)
    return {"cooked": len(cook_store.get_history(None)), "top": top[0][0] if top else None,
            "top_count": top[0][1] if top else 0,
            "favorites": len(cook_store.get_favorites()), "wasted_30": wasted}


def save_profile_name() -> None:
    try:
        st.session_state["user_name"] = prefs_store.clean_display_name(st.session_state.get("profile_name", ""))
    except prefs_store.PreferenceError as exc:
        st.session_state["pref_error"] = str(exc)
    else:
        st.session_state["flash"] = t("profile_saved")


def render_profile() -> None:
    """Profil kartı (avatar, karşılama, ad) ve "Mutfak karnem" özet kartları."""
    try:
        name = session_name()
        stats = kitchen_stats()
    except Exception as exc:
        logger.exception("Profil okunamadı")
        st.error(f"{t('preferences_error')}: {exc}", icon=":material/error:")
        return
    with st.container(border=True, horizontal=True, vertical_alignment="center", gap="large"):
        st.image(avatar_svg(name), width=96)
        with st.container():
            st.markdown(f"### {t('hello_name').format(name=name) if name else t('hello_anon')}")
            with st.form("profile_form", border=False):
                with st.container(horizontal=True, vertical_alignment="bottom"):
                    st.text_input(t("profile_name_label"), value=name, max_chars=prefs_store.MAX_NAME_LENGTH,
                                  key="profile_name")
                    st.form_submit_button(t("profile_save"), key="profile_save", icon=":material/save:",
                                          on_click=save_profile_name)
            st.caption(t("profile_name_hint"))
    st.subheader(t("kitchen_report"), icon=":material/emoji_events:")
    # Tarif adı büyük değer olarak kartta kesiliyordu ("Menem…"): ad başlıkta, değer kaç kez pişirildiği.
    top_label = (f"{t('stat_top_recipe')}: {translate_recipe(stats['top'])}" if stats["top"]
                 else t("stat_top_recipe"))
    top_value = t("times_n").format(n=stats["top_count"]) if stats["top"] else "—"
    for column, (label, value) in zip(st.columns(4), [(t("stat_cooked"), stats["cooked"]), (top_label, top_value),
                                                       (t("stat_favorites"), stats["favorites"]),
                                                       (t("stat_wasted_30"), stats["wasted_30"])]):
        column.metric(label, value, border=True)


if page == "preferences":
    page_header("preferences_header", ":material/person:", "preferences_intro")
    render_profile()
    try:
        current = prefs_store.get_preferences()
    except Exception as exc:
        logger.exception("Tercihler okunamadı")
        st.error(f"{t('preferences_error')}: {exc}", icon=":material/error:")
        current = None

    if current is not None:
        error = st.session_state.pop("pref_error", None)
        if error:
            st.error(error, icon=":material/error:")
        warning = st.session_state.pop("pref_warning", None)
        if warning:
            st.warning(warning, icon=":material/help:")
        info = st.session_state.pop("pref_info", None)
        if info:
            st.info(info, icon=":material/info:")
        st.subheader(t("preferences_section"), icon=":material/tune:")
        with st.form("preferences_form", border=True):
            diet = st.selectbox(t("field_diet"), options=list(prefs_store.DIETS),
                                index=list(prefs_store.DIETS).index(current.diet),
                                format_func=lambda d: t(f"diet_{d}"))
            servings = st.number_input(t("field_servings"), min_value=prefs_store.MIN_SERVINGS,
                                       max_value=prefs_store.MAX_SERVINGS, value=current.servings, step=1,
                                       help=t("servings_help"))
            if st.form_submit_button(t("save_preferences"), icon=":material/save:", type="primary"):
                try:
                    prefs_store.save_preferences(diet, int(servings))
                    st.success(t("preferences_saved"), icon=":material/check_circle:")
                except prefs_store.PreferenceError as exc:
                    st.error(str(exc), icon=":material/error:")

        render_preference_list("alerji", current.allergies, "allergies_section", "allergies_help",
                               ":material/warning:")
        render_preference_list("sevilmeyen", current.dislikes, "dislikes_section", "dislikes_help",
                               ":material/thumb_down:")


# ===========================================================================
# SEKME 4: Analiz (4.10–4.16)
# ===========================================================================
def render_date_warnings() -> None:
    """4.10 — Olaylardan bağımsız; envanterden hesaplanır."""
    today = date.today().isoformat()

    st.subheader(t("expiring_soon_header"), icon=":material/schedule:")
    expiring = get_expiring_soon(ingredients, today, days=3)
    if expiring:
        st.dataframe(
            [
                {
                    t("col_name"): translate_ingredient(item["name"]),
                    t("col_qty"): fmt_qty(item["quantity"]),
                    t("col_unit"): translate_unit(item["unit"]),
                    t("col_expiry"): format_date(item["expiry_date"]),
                    t("col_days_left"): item["days_left"],
                }
                for item in expiring
            ],
            width="stretch",
            hide_index=True,
            column_config=qty_columns(),
        )
    else:
        st.success(t("no_expiring"), icon=":material/check_circle:")

    st.subheader(t("expired_header"), icon=":material/event_busy:")
    expired = get_expired(ingredients, today)
    if expired:
        st.dataframe(
            [
                {
                    t("col_name"): translate_ingredient(item["name"]),
                    t("col_qty"): fmt_qty(item["quantity"]),
                    t("col_unit"): translate_unit(item["unit"]),
                    t("col_expiry"): format_date(item["expiry_date"]),
                    t("col_days_expired"): item["days_expired"],
                }
                for item in expired
            ],
            width="stretch",
            hide_index=True,
            column_config=qty_columns(),
        )
    else:
        st.success(t("no_expired"), icon=":material/check_circle:")


def render_event_analytics(events: list[dict]) -> None:
    cons_summary = summarize_consumption(events)
    waste_summary = summarize_waste(events)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader(t("consumption_summary"), icon=":material/restaurant:")
        st.metric(t("total_consumption_events"), cons_summary["total_events"], border=True)
        if cons_summary["total_by_ingredient"]:
            st.write(f"**{t('by_ingredient')}:**")
            st.dataframe(summary_table(cons_summary), width="stretch", hide_index=True, column_config=qty_columns())
    with col2:
        st.subheader(t("waste_summary"), icon=":material/delete_sweep:")
        st.metric(t("total_waste_events"), waste_summary["total_events"], border=True)
        if waste_summary["total_by_ingredient"]:
            st.write(f"**{t('by_ingredient')}:**")
            st.dataframe(summary_table(waste_summary), width="stretch", hide_index=True, column_config=qty_columns())

    # 4.12 — Top 5, birim bazında
    st.subheader(t("top_wasted_header"), icon=":material/leaderboard:")
    top_wasted = get_top_wasted_ingredients(events, limit=5)
    if not top_wasted:
        st.caption(t("no_waste_record"))
    for unit in units_of(top_wasted):
        st.markdown(f"**{t('unit_section')}: {translate_unit(unit)}**")
        st.dataframe(
            [
                {
                    t("col_name"): translate_ingredient(item["ingredient_name"]),
                    t("col_total_wasted"): fmt_qty(item["total_wasted"]),
                }
                for item in top_wasted if item["unit"] == unit
            ],
            width="stretch",
            hide_index=True,
            column_config=qty_columns(),
        )

    # 4.16 — Grafikler bellekte; tüketim grafikleri birim bazında ayrı
    st.subheader(t("charts_header"), icon=":material/bar_chart:")
    colors = chart_colors()
    g1, g2 = st.columns(2)
    with g1:
        for unit in units_of(summary_rows(cons_summary)):
            title = f"{t('consumption_chart_title')} ({translate_unit(unit)})"
            show_chart(consumption_chart(
                cons_summary,
                unit,
                title=title,
                value_label=translate_unit(unit),
                name_label=t("col_name"),
                label_fn=translate_ingredient,
                color=colors["main"],
            ), alt_text=title)
        if not summary_rows(cons_summary):
            st.markdown(f"**{t('consumption_chart_title')}**")
            st.caption(t("no_consumption_record"))
    with g2:
        waste_chart = waste_reason_chart(
            waste_summary,
            title=t("waste_chart_caption"),
            count_label=t("col_event_count"),
            name_label=t("field_reason"),
            label_fn=translate_reason,
            color=colors["main"],
        )
        if waste_chart is None:
            st.markdown(f"**{t('waste_chart_caption')}**")
            st.caption(t("no_waste_record"))
        else:
            show_chart(waste_chart, alt_text=t("waste_chart_caption"))

    # 4.13 — Dönemsel grafik. Farklı malzemelerin miktarları toplanmaz: "Tüm malzemeler"de
    # olay sayısı, tek malzeme seçilince o malzemenin miktarı (her birim ayrı) gösterilir.
    st.subheader(t("period_header"), icon=":material/calendar_month:")
    ingredient_names = sorted({str(e.get("ingredient_name")) for e in events if e.get("ingredient_name")},
                              key=lambda n: translate_ingredient(n).casefold())
    with st.container(horizontal=True, vertical_alignment="bottom"):
        period = st.segmented_control(
            t("period"),
            options=["day", "week"],
            default="day",
            required=True,
            format_func=lambda p: t(f"period_{p}"),
            key="period",
        )
        options = [ALL_INGREDIENTS] + ingredient_names
        chosen = remember("period_ingredient", st.selectbox(
            t("col_name"),
            options=options,
            index=remembered_index("period_ingredient", options),
            format_func=lambda n: t("all_ingredients") if n == ALL_INGREDIENTS else translate_ingredient(n),
            key=lang_key("period_ingredient"),
            width=280,
        ))
    type_labels = {"used": t("event_used"), "wasted": t("event_wasted")}
    date_text = format_week if period == "week" else format_date_short

    def period_date(iso):
        return format_week(iso) if period == "week" else format_date(iso)

    if chosen == ALL_INGREDIENTS or chosen not in ingredient_names:
        st.caption(t("period_count_hint"))
        count_rows = count_by_period(events, period)
        title = f"{t(f'period_{period}')} ({t('col_event_count')})"
        show_chart(period_chart(
            [{"date": r["date"], "type": r["type"], "unit": "events", "quantity": r["count"]} for r in count_rows],
            "events",
            title=title,
            type_labels=type_labels,
            date_label=t("col_date"),
            type_title=t("col_type"),
            value_label=t("col_event_count"),
            colors={"used": colors["used"], "wasted": colors["wasted"]},
            date_label_fn=date_text,
            integer_axis=True,
            fill_period=period,
            span=period_span(events, period),
        ), alt_text=title)
        st.dataframe(
            [{t("col_date"): period_date(r["date"]), t("col_type"): translate_event_type(r["type"]),
              t("col_event_count"): r["count"]} for r in count_rows],
            width="stretch",
            hide_index=True,
            column_config=qty_columns(),
        )
    else:
        period_rows = summarize_by_period(events, period, ingredient=chosen)
        span = period_span(events, period, ingredient=chosen)     # birim grafikleri aynı aralıkta
        for unit in units_of(period_rows):
            title = f"{t(f'period_{period}')} — {translate_ingredient(chosen)} ({translate_unit(unit)})"
            show_chart(period_chart(
                period_rows,
                unit,
                title=title,
                type_labels=type_labels,
                date_label=t("col_date"),
                type_title=t("col_type"),
                value_label=translate_unit(unit),
                colors={"used": colors["used"], "wasted": colors["wasted"]},
                date_label_fn=date_text,
                fill_period=period,
                span=span,
            ), alt_text=title)
            st.dataframe(
                [{t("col_date"): period_date(r["date"]), t("col_type"): translate_event_type(r["type"]),
                  t("col_qty"): fmt_qty(r["quantity"])} for r in period_rows if r["unit"] == unit],
                width="stretch",
                hide_index=True,
            column_config=qty_columns(),
            )


if page == "analytics":
    page_header("analytics_header", ":material/insights:", "analytics_intro")

    if not inventory_failed():
        render_date_warnings()

    # 4.15 — SQL yok; get_events() hatası boş olay gibi gösterilmez.
    try:
        events = get_events()
    except Exception as exc:
        logger.exception("Olaylar okunamadı")
        st.error(f"{t('error_events_load')}: {exc}", icon=":material/error:")
        events = None

    if events is not None and not events:
        st.info(t("no_events"), icon=":material/history:")
    elif events:
        render_event_analytics(events)


    # Pişirme geçmişinden: en çok pişirilen tarifler ve haftalık pişirme sayısı
    st.subheader(t("cooking_section"), icon=":material/skillet:")
    try:
        top_cooked = cook_store.most_cooked(5)
        weekly_cooks = cook_store.cooks_per_week(8)
    except Exception as exc:
        logger.exception("Pişirme geçmişi okunamadı")
        st.error(f"{t('history_error')}: {exc}", icon=":material/error:")
        top_cooked = None
    if top_cooked is not None and not top_cooked:
        st.info(t("no_cooking_records"), icon=":material/skillet:")
    elif top_cooked:
        colors = chart_colors()
        c1, c2 = st.columns(2)
        with c1:
            show_chart(most_cooked_chart(top_cooked, title=t("most_cooked_title"), count_label=t("col_times_cooked"),
                                         name_label=t("col_recipe"), label_fn=translate_recipe,
                                         color=colors["main"]), alt_text=t("most_cooked_title"))
        with c2:
            show_chart(cooks_per_week_chart(weekly_cooks, title=t("cooks_per_week_title"),
                                            count_label=t("col_times_cooked"), week_label=t("col_week"),
                                            date_label_fn=format_date_short, color=colors["main"]),
                       alt_text=t("cooks_per_week_title"))


# ===========================================================================
# Pişirdiklerim: favoriler ve geçmiş
# ===========================================================================
if page == "cooked":
    page_header("tab_cooked", ":material/skillet:", "cooked_intro")
    render_last_cook()
    try:
        all_recipes = {str(r["id"]): r for r in load_recipes()}
        favorites_list = cook_store.get_favorites()
        servings_now = default_servings()
    except Exception as exc:
        logger.exception("Pişirdiklerim okunamadı")
        st.error(f"{t('history_error')}: {exc}", icon=":material/error:")
        all_recipes, favorites_list = None, []

    if all_recipes is not None:
        # Seçili sekme oturumda dilden bağımsız tutulur: "Tekrar pişir"den sonra ve dil
        # değişince de aynı sekmede kalınır (sekme durumu etiketle saklandığı için ayrıca hatırlanır).
        (fav_tab, hist_tab), _ = remembered_tabs(
            "cooked_tab", {"favorites": t("favorites_tab"), "history": t("history_tab")})
        with fav_tab:
            if not favorites_list:
                st.caption(t("no_favorites"))
            for fav in favorites_list:
                recipe = all_recipes.get(fav["recipe_id"])
                # Sabit sütunlar: butonlar her satırda aynı hizada durur.
                with st.container(border=True):
                    name_col, cook_col, del_col = st.columns([3, 1.2, 1.4], vertical_alignment="center")
                    name_col.markdown(f"**{translate_recipe(fav['recipe_name'])}**")
                    allergens = recipe_allergens(recipe) if recipe is not None else []
                    if allergens:
                        # Alerjen her şeyden önce gelir: tarif sayfasında bu tarif gizli.
                        name_col.markdown(":red[:material/warning: **"
                                          + t("allergen_contains").format(items=", ".join(translate_ingredients(allergens)))
                                          + "**]")
                    elif recipe is not None:
                        # Şimdi pişirilebilir mi? Tarif kartlarıyla ve pişirme penceresiyle aynı hesap.
                        short = recipe_shortages(recipe, name_shortages(recipe, ingredients), ingredients, servings_now)
                        if short:
                            name_col.markdown(":orange[:material/shopping_cart: "
                                              + t("fav_missing").format(items=", ".join(translate_ingredients(short)))
                                              + "]")
                        else:
                            name_col.markdown(f":green[:material/check_circle: {t('fav_ready')}]")
                    if recipe is None:
                        cook_col.caption(t("recipe_not_found"))
                    else:
                        cook_col.button(t("cook_now"), key=f"fav_cook_{fav['recipe_id']}", icon=":material/skillet:",
                                        type="primary", width="stretch", on_click=request_cook,
                                        args=(fav["recipe_id"],))
                    del_col.button(t("remove_favorite"), key=f"fav_del_{fav['recipe_id']}", icon=":material/star:",
                                   type="tertiary", on_click=toggle_favorite_cb,
                                   args=(fav["recipe_id"], fav["recipe_name"]))
        with hist_tab:
            choice = st.segmented_control(t("history_filter"), options=["7", "30", "all"], default="all",
                                          required=True, key="history_days", on_change=reset_history_limit,
                                          format_func=lambda o: {"7": t("last_7_days"), "30": t("last_30_days"),
                                                                 "all": t("all_time")}[o])
            entries = cook_store.get_history(None if choice == "all" else int(choice))
            if not entries:
                st.caption(t("no_history"))
            history_limit = st.session_state.get("history_limit", HISTORY_PAGE_SIZE)
            shown_entries = entries[:history_limit]
            deducted = cook_store.get_history_items([e["id"] for e in shown_entries])
            for entry in shown_entries:
                recipe = all_recipes.get(entry["recipe_id"])
                with st.container(border=True):
                    date_col, name_col, serv_col, cook_col = st.columns([1.4, 2.6, 1, 1.4],
                                                                        vertical_alignment="center")
                    date_col.markdown(f"{format_date(entry['cooked_at'][:10])} {entry['cooked_at'][11:16]}")
                    name_col.markdown(f"**{translate_recipe(entry['recipe_name'])}**")
                    serv_col.markdown(t("servings_n").format(n=entry["servings"]))
                    if recipe is None:
                        cook_col.caption(t("recipe_not_found"))
                    else:
                        cook_col.button(t("cook_again"), key=f"hist_cook_{entry['id']}", icon=":material/replay:",
                                        width="stretch", on_click=request_cook,
                                        args=(entry["recipe_id"], entry["servings"]))
                    allergens = recipe_allergens(recipe) if recipe is not None else []
                    if allergens:
                        st.markdown(":red[:material/warning: "
                                    + t("allergen_contains").format(items=", ".join(translate_ingredients(allergens)))
                                    + "]")
                    items = deducted.get(entry["id"], [])
                    partial = cook_store.not_deducted(recipe, entry["servings"], items) if recipe is not None else []
                    if partial:
                        st.markdown(":orange[:material/shopping_cart: "
                                    + t("cooked_partial").format(items=", ".join(translate_ingredients(partial)))
                                    + "]")
                    st.caption(t("deducted").format(items=", ".join(
                        f"{fmt_qty(i['amount'])} {translate_unit(i['unit'])} {translate_ingredient(i['name'])}"
                        for i in items)) if items else t("nothing_deducted"))
            if len(entries) > history_limit:
                st.button(t("show_more_history").format(n=min(HISTORY_PAGE_SIZE, len(entries) - history_limit)),
                          key="show_more_history", icon=":material/expand_more:", on_click=show_more_history)
        render_cook_dialog(all_recipes)
