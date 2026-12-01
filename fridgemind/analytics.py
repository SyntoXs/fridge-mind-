"""
analytics.py — Tüketim/israf istatistikleri ve grafik verileri.
Kişi 4 sorumluluğu.

Ortak veri sözleşmesi (Event, V3):
{
    "id": int,
    "ingredient_id": int | None,
    "ingredient_name": str,
    "event_type": "used" | "wasted",
    "quantity": float,
    "unit": "piece" | "g" | "kg" | "ml" | "l",
    "event_date": "YYYY-MM-DD",
    "reason": str | None
}

Kurallar:
- Farklı birimler asla birbirine eklenmez; toplamlar (isim, birim) anahtarlıdır.
- Grafik fonksiyonları dosya yazmaz; Altair grafiği (alt.Chart) veya veri
  yoksa None döndürür. Streamlit'e bağımlı değildir; renkler ve ekran
  metinleri UI tarafından parametre olarak verilir.
- Veri anahtarları (malzeme, birim, neden kodları) İngilizce kalır; çeviri
  yalnızca ekranda, UI tarafından verilen etiketlerle yapılır.
"""

import math
from collections import defaultdict
from datetime import date, datetime, timedelta
from typing import Callable, Optional

import altair as alt

UNSPECIFIED_REASON = "unspecified"


# ---------------------------------------------------------------------------
# Yardımcılar
# ---------------------------------------------------------------------------
def _parse_date(value) -> Optional[date]:
    """Kesin YYYY-MM-DD biçimindeki string'i date'e çevirir; aksi halde None."""
    if not isinstance(value, str):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


def _quantity(value) -> float:
    """Miktarı float'a çevirir; geçersizse 0.0 döner."""
    if isinstance(value, bool):
        return 0.0
    try:
        q = float(value)
    except (TypeError, ValueError):
        return 0.0
    return q if math.isfinite(q) else 0.0


def _in_stock_with_expiry(ingredients, today: str):
    """
    Stokta (>0) olan ve geçerli son kullanma tarihi bulunan malzemeleri
    (ing, exp_dt, today_dt) olarak üretir. today geçersizse hiçbir şey üretmez.
    """
    today_dt = _parse_date(today)
    if today_dt is None:
        return
    for ing in ingredients or []:
        if _quantity(ing.get("quantity", 0)) <= 0:
            continue
        exp_dt = _parse_date(ing.get("expiry_date"))
        if exp_dt is None:
            continue
        yield ing, exp_dt, today_dt


def _event_key(e: dict) -> tuple[str, str]:
    name = str(e.get("ingredient_name") or "unknown")
    unit = str(e.get("unit") or "piece")
    return name, unit


# ---------------------------------------------------------------------------
# 1) Son kullanma tarihi yaklaşan / geçmiş malzemeler
# ---------------------------------------------------------------------------
def get_expiring_soon(
    ingredients: list[dict],
    today: str,
    days: int = 3,
) -> list[dict]:
    """
    Bugün dahil, today + days dahil aralıkta tarihi dolan ve stokta olan
    malzemeleri döndürür. Geçmiş ürünler burada değil get_expired'dadır.
    expiry_date=None olanlar dahil edilmez.
    """
    result = []
    for ing, exp_dt, today_dt in _in_stock_with_expiry(ingredients, today):
        cutoff = today_dt + timedelta(days=days)
        if today_dt <= exp_dt <= cutoff:
            result.append({**ing, "days_left": (exp_dt - today_dt).days})

    result.sort(key=lambda x: x["days_left"])
    return result


def get_expired(ingredients: list[dict], today: str) -> list[dict]:
    """
    Tarihi bugünden önce dolmuş ve stokta olan malzemeleri döndürür.
    days_expired: kaç gün önce dolduğu (>=1).
    """
    result = []
    for ing, exp_dt, today_dt in _in_stock_with_expiry(ingredients, today):
        if exp_dt < today_dt:
            result.append({**ing, "days_expired": (today_dt - exp_dt).days})

    result.sort(key=lambda x: x["days_expired"], reverse=True)
    return result


# ---------------------------------------------------------------------------
# 2) Tüketim / israf özetleri
# ---------------------------------------------------------------------------
def _summarize(events: list[dict], event_type: str) -> tuple[int, dict, dict, list]:
    selected = [e for e in (events or []) if e.get("event_type") == event_type]
    by_unit: dict[str, float] = defaultdict(float)
    by_ingredient: dict[tuple[str, str], float] = defaultdict(float)
    for e in selected:
        qty = _quantity(e.get("quantity", 0))
        name, unit = _event_key(e)
        by_unit[unit] += qty
        by_ingredient[(name, unit)] += qty
    return len(selected), dict(by_unit), dict(by_ingredient), selected


def summarize_consumption(events: list[dict]) -> dict:
    """
    event_type='used' kayıtlarının özeti.
    total_by_ingredient anahtarı (isim, birim) tuple'ıdır; 1 l ve 500 ml
    ayrı satırlardır. Tuple anahtarlı dict doğrudan JSON'a verilmez.
    """
    total, by_unit, by_ingredient, _ = _summarize(events, "used")
    return {
        "total_events": total,
        "total_by_unit": by_unit,
        "total_by_ingredient": by_ingredient,
    }


def summarize_waste(events: list[dict]) -> dict:
    """event_type='wasted' kayıtlarının özeti (neden bazında olay sayısı dahil)."""
    total, by_unit, by_ingredient, wasted = _summarize(events, "wasted")
    by_reason: dict[str, int] = defaultdict(int)
    for e in wasted:
        by_reason[str(e.get("reason") or UNSPECIFIED_REASON)] += 1
    return {
        "total_events": total,
        "total_by_unit": by_unit,
        "total_by_ingredient": by_ingredient,
        "by_reason": dict(by_reason),
    }


def summary_rows(summary: dict) -> list[dict]:
    """
    total_by_ingredient'i UI/tablo için satır listesine çevirir:
    [{"name", "unit", "quantity"}], birim sonra miktar (azalan) sırasıyla.
    """
    rows = [
        {"name": name, "unit": unit, "quantity": qty}
        for (name, unit), qty in summary.get("total_by_ingredient", {}).items()
    ]
    rows.sort(key=lambda r: (r["unit"], -r["quantity"], r["name"]))
    return rows


# ---------------------------------------------------------------------------
# 3) En çok israf edilen malzemeler (birim bazında)
# ---------------------------------------------------------------------------
def get_top_wasted_ingredients(
    events: list[dict],
    limit: int = 5,
) -> list[dict]:
    """
    Her birim için ayrı ayrı en çok israf edilen 'limit' malzemeyi döndürür.
    Farklı birimler (ör. 500 g ve 2 kg) aynı sıralamada karşılaştırılmaz.
    Dönüş: birim adına göre, birim içinde miktara göre azalan list[dict].
    """
    _, _, totals, _ = _summarize(events, "wasted")

    ranked = []
    for unit in sorted({u for _, u in totals}):
        group = [(k, v) for k, v in totals.items() if k[1] == unit]
        ranked.extend(sorted(group, key=lambda x: (-x[1], x[0][0]))[:limit])

    return [
        {"ingredient_name": name, "unit": unit, "total_wasted": qty}
        for (name, unit), qty in ranked
    ]


# ---------------------------------------------------------------------------
# 4) Dönemsel (günlük / haftalık) özet
# ---------------------------------------------------------------------------
def _period_events(events, period: str, ingredient: Optional[str] = None):
    """(dönem tarihi, olay türü, olay) üretir; geçersiz tarihli ve türdeki olaylar atlanır."""
    if period not in ("day", "week"):
        raise ValueError(f"Geçersiz dönem: {period}")
    wanted = ingredient.strip().lower() if ingredient else None
    for e in events or []:
        if wanted is not None and str(e.get("ingredient_name") or "").strip().lower() != wanted:
            continue
        d = _parse_date(e.get("event_date"))
        event_type = e.get("event_type")
        if d is None or event_type not in ("used", "wasted"):
            continue
        if period == "week":
            d = d - timedelta(days=d.weekday())
        yield d.isoformat(), event_type, e


def period_span(events: list[dict], period: str = "day", ingredient: Optional[str] = None,
                today=None) -> Optional[tuple[str, str]]:
    """
    Dönemsel grafiğin ekseni: ilk kaydın döneminden bugünün dönemine (haftada pazartesi).
    Eksen son kayıtta bitince kullanıcı son günlerde/haftalarda kayıt olmadığını göremiyordu;
    aynı malzemenin birim grafikleri (litre, mililitre) de bu sayede aynı aralığı gösterir.
    Kayıt yoksa None.
    """
    keys = [key for key, _, _ in _period_events(events, period, ingredient)]
    if not keys:
        return None
    end = today or date.today()
    if period == "week":
        end = end - timedelta(days=end.weekday())
    return min(keys), max(max(keys), end.isoformat())


def summarize_by_period(events: list[dict], period: str = "day",
                        ingredient: Optional[str] = None) -> list[dict]:
    """
    Olayları (dönem, olay türü, birim) bazında miktar olarak toplar.
    period="day": event_date; period="week": o haftanın pazartesi tarihi.
    ingredient verilirse yalnız o malzemenin olayları alınır: farklı malzemelerin
    miktarlarını toplamak anlamsız olduğu için arayüz miktarı tek malzeme için gösterir.
    Geçersiz tarihli olaylar atlanır. Dönüş kronolojik sıralıdır:
    [{"date", "type", "unit", "quantity"}]
    """
    totals: dict[tuple[str, str, str], float] = defaultdict(float)
    for d, event_type, e in _period_events(events, period, ingredient):
        unit = str(e.get("unit") or "piece")
        totals[(d, event_type, unit)] += _quantity(e.get("quantity", 0))

    return [
        {"date": d, "type": t, "unit": u, "quantity": q}
        for (d, t, u), q in sorted(totals.items())
    ]


def count_by_period(events: list[dict], period: str = "day") -> list[dict]:
    """
    Olay sayısı (dönem, olay türü) bazında; bütün malzemeler için anlamlı tek ölçü.
    Dönüş kronolojik: [{"date", "type", "count"}]
    """
    counts: dict[tuple[str, str], int] = defaultdict(int)
    for d, event_type, _ in _period_events(events, period):
        counts[(d, event_type)] += 1
    return [{"date": d, "type": t, "count": n} for (d, t), n in sorted(counts.items())]



# ---------------------------------------------------------------------------
# 5) Grafikler — dosya yazmaz, Altair grafiği veya None döndürür
# ---------------------------------------------------------------------------
# Varsayılan renkler açık tema içindir; UI koyu temada kendi renklerini verir.
# Tüketim/israf ikilisi renk körlüğü (protan/deutan/tritan) için doğrulandı.
DEFAULT_COLOR = "#2E7D5B"
DEFAULT_TYPE_COLORS = {"used": "#2E7D5B", "wasted": "#f47230"}
_QTY_FORMAT = ",.2~f"
# Az tarih varken (ör. tek gün) çubuk sayfanın yarısını kaplamasın.
FEW_DATES = 4
MAX_BAR_PX = 48
# Pişirme grafikleri yan yana durur: aynı yükseklik; tarif adları kesilmesin.
COOKING_CHART_HEIGHT = 260
LONG_LABEL_PX = 280


def _identity(x: str) -> str:
    return x


def _bar(**kwargs) -> dict:
    """İnce çubuk, değer ucunda 4px yuvarlatma."""
    return {"cornerRadiusEnd": 4, **kwargs}


def consumption_chart(
    summary: dict,
    unit: str,
    title: str = "Consumption",
    value_label: Optional[str] = None,
    name_label: str = "Ingredient",
    label_fn: Callable[[str], str] = _identity,
    color: str = DEFAULT_COLOR,
) -> Optional[alt.Chart]:
    """Verilen birimdeki malzeme toplamları için yatay çubuk grafik."""
    rows = [
        {"label": label_fn(r["name"]), "quantity": r["quantity"]}
        for r in summary_rows(summary) if r["unit"] == unit
    ]
    if not rows:
        return None

    value_label = value_label or unit
    return (
        alt.Chart(alt.Data(values=rows), title=title)
        .mark_bar(**_bar(color=color))
        .encode(
            y=alt.Y("label:N", sort="-x", title=None),
            x=alt.X("quantity:Q", title=value_label),
            tooltip=[
                alt.Tooltip("label:N", title=name_label),
                alt.Tooltip("quantity:Q", title=value_label, format=_QTY_FORMAT),
            ],
        )
    )


def waste_reason_chart(
    summary: dict,
    title: str = "Waste reasons",
    count_label: str = "Events",
    name_label: str = "Reason",
    label_fn: Callable[[str], str] = _identity,
    color: str = DEFAULT_COLOR,
) -> Optional[alt.Chart]:
    """İsraf nedenleri (olay sayısı) için yatay çubuk grafik."""
    by_reason = summary.get("by_reason", {})
    if not by_reason:
        return None

    rows = [{"label": label_fn(reason), "count": n} for reason, n in by_reason.items()]
    return (
        alt.Chart(alt.Data(values=rows), title=title)
        .mark_bar(**_bar(color=color))
        .encode(
            y=alt.Y("label:N", sort="-x", title=None),
            x=alt.X("count:Q", title=count_label, axis=alt.Axis(tickMinStep=1, format="d")),
            tooltip=[
                alt.Tooltip("label:N", title=name_label),
                alt.Tooltip("count:Q", title=count_label),
            ],
        )
    )


def _date_range(first: str, last: str, step_days: int) -> list[str]:
    """first..last arası ISO tarihler (step_days adımla); tarih geçersizse boş liste."""
    try:
        start, end = date.fromisoformat(first), date.fromisoformat(last)
    except (TypeError, ValueError):
        return []
    days = (end - start).days
    return [(start + timedelta(days=i)).isoformat() for i in range(0, days + 1, step_days)]


def period_chart(
    rows: list[dict],
    unit: str,
    title: str = "",
    type_labels: Optional[dict] = None,
    date_label: str = "Date",
    type_title: str = "Type",
    value_label: Optional[str] = None,
    colors: Optional[dict] = None,
    date_label_fn: Callable[[str], str] = _identity,
    integer_axis: bool = False,
    fill_period: Optional[str] = None,
    span: Optional[tuple[str, str]] = None,
) -> Optional[alt.Chart]:
    """
    integer_axis=True: değer olay sayısıdır, eksen yalnız tam sayı gösterir.
    fill_period="day" ya da "week": ilk ve son kayıt arasındaki kayıtsız günler/haftalar da
    eksende (boş) gösterilir; yoksa "16 Kas haftası"nın yanında "30 Kas haftası" durur ve
    aradaki boş hafta görünmez, zaman ekseni yanıltıcı olur. span=(ilk, son) verilirse eksen bu
    aralığı da kapsar (period_span: ilk kayıttan bugüne).
    summarize_by_period çıktısından tek bir birim için kronolojik,
    used/wasted yan yana çubuk grafik (miktar). date_label_fn ISO tarihi
    ekrandaki etikete çevirir (ör. "23 Kas haftası"); sıra kronolojik kalır.
    Az tarih varken çubuk genişliği sınırlanır.
    """
    rows = [r for r in rows if r["unit"] == unit]
    if not rows:
        return None

    type_labels = type_labels or {}
    colors = {**DEFAULT_TYPE_COLORS, **(colors or {})}
    types = [t for t in ("used", "wasted") if any(r["type"] == t for r in rows)]
    domain = [type_labels.get(t, t) for t in types]
    dates = sorted({r["date"] for r in rows})
    if fill_period in ("day", "week"):
        first, last = dates[0], dates[-1]
        if span:
            first, last = min(first, span[0]), max(last, span[1])
        dates = _date_range(first, last, 7 if fill_period == "week" else 1) or dates
    labels = [date_label_fn(d) for d in dates]
    data = [
        {"date": date_label_fn(r["date"]), "type": type_labels.get(r["type"], r["type"]),
         "quantity": r["quantity"]}
        for r in rows
    ]
    value_label = value_label or unit
    bar = _bar(size=MAX_BAR_PX) if len(dates) <= FEW_DATES else _bar()
    return (
        alt.Chart(alt.Data(values=data), title=title)
        .mark_bar(**bar)
        .encode(
            x=alt.X("date:N", sort=labels, title=None, scale=alt.Scale(domain=labels),
                    axis=alt.Axis(labelAngle=0 if len(dates) <= 6 else -45)),
            xOffset=alt.XOffset("type:N", sort=domain, scale=alt.Scale(paddingInner=0.08)),
            y=alt.Y("quantity:Q", title=value_label,
                    axis=alt.Axis(tickMinStep=1, format="d") if integer_axis else alt.Axis()),
            color=alt.Color(
                "type:N",
                scale=alt.Scale(domain=domain, range=[colors[t] for t in types]),
                legend=alt.Legend(title=None, orient="top"),
            ),
            tooltip=[
                alt.Tooltip("date:N", title=date_label),
                alt.Tooltip("type:N", title=type_title),
                alt.Tooltip("quantity:Q", title=value_label, format=_QTY_FORMAT),
            ],
        )
    )


def most_cooked_chart(
    rows: list,
    title: str = "Most cooked recipes",
    count_label: str = "Times cooked",
    name_label: str = "Recipe",
    label_fn: Callable[[str], str] = _identity,
    color: str = DEFAULT_COLOR,
) -> Optional[alt.Chart]:
    """history.most_cooked() çıktısı [(tarif adı, adet)] için yatay çubuk grafik."""
    if not rows:
        return None
    data = [{"label": label_fn(name), "count": n, "rank": i} for i, (name, n) in enumerate(rows)]
    # Grafik yüksekliği sabit (yanındaki çizgi grafikle aynı). Çubuk kalınlığı piksel olarak sabitlenirse
    # 4-5 tarifte çubuklar üst üste biner; bu yüzden çubuklar arasında boşluk bırakılır ve az tarifte
    # kenar boşluğu büyütülerek tek bir çubuğun bütün alanı kaplaması önlenir.
    outer = min(1.0, max(0.15, (FEW_DATES - len(data)) * 0.4))   # Vega-Lite en fazla 1 kabul ediyor
    return (
        alt.Chart(alt.Data(values=data), title=title, height=COOKING_CHART_HEIGHT)
        .mark_bar(**_bar(color=color))
        .encode(
            # Sıra history.most_cooked'tan gelir (eşitlikte en son pişirilen önde); uzun adlar kesilmez.
            y=alt.Y("label:N", sort=alt.EncodingSortField(field="rank", order="ascending"), title=None,
                    scale=alt.Scale(paddingInner=0.25, paddingOuter=outer),
                    axis=alt.Axis(labelLimit=LONG_LABEL_PX)),
            x=alt.X("count:Q", title=count_label, axis=alt.Axis(tickMinStep=1, format="d")),
            tooltip=[alt.Tooltip("label:N", title=name_label), alt.Tooltip("count:Q", title=count_label)],
        )
    )


def cooks_per_week_chart(
    rows: list,
    title: str = "Cooking per week",
    count_label: str = "Times cooked",
    week_label: str = "Week",
    date_label_fn: Callable[[str], str] = _identity,
    color: str = DEFAULT_COLOR,
) -> Optional[alt.Chart]:
    """
    history.cooks_per_week() çıktısı [(hafta başlangıcı, adet)] için çizgi grafik.
    Boş haftalar 0 olarak çizilir; etiketler kronolojik sırada kalır.
    """
    if not rows:
        return None
    labels = [date_label_fn(week) for week, _ in rows]
    data = [{"week": label, "count": n} for label, (_, n) in zip(labels, rows)]
    return (
        alt.Chart(alt.Data(values=data), title=title, height=COOKING_CHART_HEIGHT)
        .mark_line(color=color, strokeWidth=2, point=alt.OverlayMarkDef(color=color, size=64, filled=True))
        .encode(
            x=alt.X("week:N", sort=labels, title=None, axis=alt.Axis(labelAngle=0 if len(rows) <= 6 else -45)),
            y=alt.Y("count:Q", title=count_label, axis=alt.Axis(tickMinStep=1, format="d"),
                    scale=alt.Scale(domainMin=0)),
            tooltip=[alt.Tooltip("week:N", title=week_label), alt.Tooltip("count:Q", title=count_label)],
        )
    )
