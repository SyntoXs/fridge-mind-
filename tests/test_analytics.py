"""analytics modülü testleri (V3 sözleşmesi)"""

from datetime import date, timedelta

import pytest
import altair as alt

from fridgemind.analytics import (
    get_expired,
    get_expiring_soon,
    get_top_wasted_ingredients,
    consumption_chart,
    period_chart,
    waste_reason_chart,
    summarize_by_period,
    summarize_consumption,
    summarize_waste,
    summary_rows,
)

TODAY = date.today().isoformat()


def day(offset: int) -> str:
    return (date.today() + timedelta(days=offset)).isoformat()


def ing(name, expiry, quantity=1.0, unit="piece"):
    return {"name": name, "quantity": quantity, "unit": unit, "expiry_date": expiry}


# --- 4.9 get_expiring_soon / get_expired ---
def test_expiring_soon_returns_empty_for_empty_list():
    assert get_expiring_soon([], TODAY) == []


def test_expiring_soon_ignores_none_expiry():
    assert get_expiring_soon([ing("egg", None)], TODAY, days=3) == []


def test_expiring_soon_catches_near_expiry():
    result = get_expiring_soon([ing("milk", day(2))], TODAY, days=3)
    assert [r["name"] for r in result] == ["milk"]
    assert result[0]["days_left"] == 2


def test_expiring_soon_ignores_far_expiry():
    assert get_expiring_soon([ing("cheese", day(30))], TODAY, days=3) == []


def test_expiring_soon_window_today_to_plus_three():
    items = [ing("past", day(-1)), ing("today", day(0)),
             ing("plus3", day(3)), ing("plus4", day(4))]
    names = [r["name"] for r in get_expiring_soon(items, TODAY, days=3)]
    assert names == ["today", "plus3"]


def test_expiring_soon_excludes_zero_stock():
    assert get_expiring_soon([ing("egg", day(1), quantity=0)], TODAY) == []


def test_expiring_soon_invalid_today_or_dates():
    assert get_expiring_soon([ing("egg", day(1))], "not-a-date") == []
    assert get_expiring_soon([ing("egg", "2026/01/01"), ing("x", 20260101)], TODAY) == []


def test_expired_only_past_items():
    items = [ing("past", day(-2)), ing("today", day(0)), ing("none", None)]
    result = get_expired(items, TODAY)
    assert [r["name"] for r in result] == ["past"]
    assert result[0]["days_expired"] == 2


def test_expired_excludes_zero_stock():
    assert get_expired([ing("egg", day(-1), quantity=0)], TODAY) == []


# --- 4.11 summarize_consumption / summarize_waste ---
def test_summarize_consumption_empty():
    s = summarize_consumption([])
    assert s["total_events"] == 0
    assert s["total_by_ingredient"] == {}


def test_summarize_consumption_counts_used_only():
    events = [
        {"event_type": "used", "ingredient_name": "egg", "quantity": 2, "unit": "piece"},
        {"event_type": "wasted", "ingredient_name": "egg", "quantity": 1, "unit": "piece"},
    ]
    s = summarize_consumption(events)
    assert s["total_events"] == 1
    assert s["total_by_ingredient"][("egg", "piece")] == 2.0


def test_summarize_consumption_keeps_units_separate():
    events = [
        {"event_type": "used", "ingredient_name": "milk", "quantity": 1, "unit": "l"},
        {"event_type": "used", "ingredient_name": "milk", "quantity": 500, "unit": "ml"},
    ]
    s = summarize_consumption(events)
    assert s["total_by_ingredient"] == {("milk", "l"): 1.0, ("milk", "ml"): 500.0}
    assert s["total_by_unit"] == {"l": 1.0, "ml": 500.0}
    assert 501.0 not in s["total_by_ingredient"].values()


def test_summary_rows_flatten_tuple_keys():
    s = summarize_consumption([
        {"event_type": "used", "ingredient_name": "milk", "quantity": 1, "unit": "l"},
        {"event_type": "used", "ingredient_name": "milk", "quantity": 500, "unit": "ml"},
    ])
    assert summary_rows(s) == [
        {"name": "milk", "unit": "l", "quantity": 1.0},
        {"name": "milk", "unit": "ml", "quantity": 500.0},
    ]


def test_summarize_waste_empty():
    assert summarize_waste([])["total_events"] == 0


def test_summarize_waste_groups_by_reason():
    events = [
        {"event_type": "wasted", "ingredient_name": "milk", "quantity": 1, "unit": "l", "reason": "expired"},
        {"event_type": "wasted", "ingredient_name": "bread", "quantity": 1, "unit": "piece", "reason": "expired"},
        {"event_type": "wasted", "ingredient_name": "cheese", "quantity": 1, "unit": "g", "reason": "spoiled"},
        {"event_type": "wasted", "ingredient_name": "cheese", "quantity": 1, "unit": "g", "reason": None},
    ]
    s = summarize_waste(events)
    assert s["total_events"] == 4
    assert s["by_reason"] == {"expired": 2, "spoiled": 1, "unspecified": 1}
    assert s["total_by_ingredient"][("cheese", "g")] == 2.0


def test_summaries_ignore_invalid_quantities():
    events = [
        {"event_type": "used", "ingredient_name": "egg", "quantity": "abc", "unit": "piece"},
        {"event_type": "used", "ingredient_name": "egg", "quantity": float("nan"), "unit": "piece"},
        {"event_type": "used", "ingredient_name": "egg", "quantity": 2, "unit": "piece"},
    ]
    assert summarize_consumption(events)["total_by_ingredient"][("egg", "piece")] == 2.0


# --- 4.12 get_top_wasted_ingredients ---
def test_top_wasted_empty():
    assert get_top_wasted_ingredients([]) == []


def test_top_wasted_ranking_per_unit():
    events = [
        {"event_type": "wasted", "ingredient_name": "milk", "quantity": 3, "unit": "l"},
        {"event_type": "wasted", "ingredient_name": "egg", "quantity": 5, "unit": "piece"},
        {"event_type": "wasted", "ingredient_name": "bread", "quantity": 1, "unit": "piece"},
        {"event_type": "wasted", "ingredient_name": "apple", "quantity": 0.5, "unit": "piece"},
    ]
    top = get_top_wasted_ingredients(events, limit=2)
    assert [(t["unit"], t["ingredient_name"]) for t in top] == [
        ("l", "milk"), ("piece", "egg"), ("piece", "bread"),
    ]


def test_top_wasted_does_not_compare_different_units():
    events = [
        {"event_type": "wasted", "ingredient_name": "flour", "quantity": 500, "unit": "g"},
        {"event_type": "wasted", "ingredient_name": "rice", "quantity": 2, "unit": "kg"},
    ]
    top = get_top_wasted_ingredients(events, limit=1)
    assert {(t["ingredient_name"], t["unit"]) for t in top} == {("flour", "g"), ("rice", "kg")}


def test_top_wasted_at_most_limit_per_unit():
    events = [
        {"event_type": "wasted", "ingredient_name": f"item{i}", "quantity": i + 1, "unit": "g"}
        for i in range(8)
    ]
    top = get_top_wasted_ingredients(events, limit=5)
    assert len(top) == 5
    assert top[0]["ingredient_name"] == "item7"


# --- 4.13 summarize_by_period ---
def test_period_daily_chronological_and_by_type():
    events = [
        {"event_type": "wasted", "ingredient_name": "milk", "quantity": 0.5, "unit": "l", "event_date": "2026-11-28"},
        {"event_type": "used", "ingredient_name": "egg", "quantity": 3, "unit": "piece", "event_date": "2026-11-28"},
        {"event_type": "used", "ingredient_name": "egg", "quantity": 2, "unit": "piece", "event_date": "2026-11-27"},
        {"event_type": "used", "ingredient_name": "egg", "quantity": 1, "unit": "piece", "event_date": "2026-11-27"},
        {"event_type": "used", "ingredient_name": "egg", "quantity": 1, "unit": "piece", "event_date": "bad"},
    ]
    assert summarize_by_period(events, "day") == [
        {"date": "2026-11-27", "type": "used", "unit": "piece", "quantity": 3.0},
        {"date": "2026-11-28", "type": "used", "unit": "piece", "quantity": 3.0},
        {"date": "2026-11-28", "type": "wasted", "unit": "l", "quantity": 0.5},
    ]


def test_period_weekly_groups_by_monday():
    events = [
        {"event_type": "used", "ingredient_name": "egg", "quantity": 1, "unit": "piece", "event_date": "2026-11-23"},
        {"event_type": "used", "ingredient_name": "egg", "quantity": 2, "unit": "piece", "event_date": "2026-11-29"},
        {"event_type": "used", "ingredient_name": "egg", "quantity": 4, "unit": "piece", "event_date": "2026-11-30"},
    ]
    rows = summarize_by_period(events, "week")
    assert [(r["date"], r["quantity"]) for r in rows] == [("2026-11-23", 3.0), ("2026-11-30", 4.0)]


def test_period_invalid():
    with pytest.raises(ValueError):
        summarize_by_period([], "month")


# --- 4.16 grafikler: Altair grafiği veya None, dosya yazmaz ---
def test_charts_return_none_for_empty_data():
    assert consumption_chart(summarize_consumption([]), "piece") is None
    assert waste_reason_chart(summarize_waste([])) is None
    assert period_chart([], "piece") is None


def _chart_events():
    return [
        {"event_type": "used", "ingredient_name": "egg", "quantity": 3, "unit": "piece", "event_date": TODAY},
        {"event_type": "used", "ingredient_name": "milk", "quantity": 1, "unit": "l", "event_date": TODAY},
        {"event_type": "wasted", "ingredient_name": "milk", "quantity": 0.5, "unit": "l",
         "event_date": TODAY, "reason": "expired"},
    ]


def test_charts_return_altair_without_files(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    events = _chart_events()
    charts = [
        consumption_chart(summarize_consumption(events), "piece"),
        waste_reason_chart(summarize_waste(events)),
        period_chart(summarize_by_period(events), "l"),
    ]
    assert all(isinstance(c, alt.Chart) for c in charts)
    for c in charts:
        c.to_dict()  # geçerli Vega-Lite şeması üretir
    assert consumption_chart(summarize_consumption(events), "kg") is None
    assert list(tmp_path.iterdir()) == []


def test_consumption_chart_keeps_units_separate_and_translates():
    events = _chart_events()
    spec = consumption_chart(summarize_consumption(events), "l",
                             label_fn=lambda n: n.upper(), color="#123456").to_dict()
    assert spec["data"]["values"] == [{"label": "MILK", "quantity": 1.0}]
    assert spec["mark"]["color"] == "#123456"


def test_waste_reason_chart_counts_by_reason():
    spec = waste_reason_chart(summarize_waste(_chart_events()),
                              label_fn={"expired": "Süresi geçti"}.get).to_dict()
    assert spec["data"]["values"] == [{"label": "Süresi geçti", "count": 1}]


def test_period_chart_colors_follow_type_not_order():
    rows = summarize_by_period(_chart_events())
    labels = {"used": "Tüketildi", "wasted": "İsraf"}
    spec = period_chart(rows, "l", type_labels=labels,
                        colors={"used": "#00aa00", "wasted": "#ff8800"}).to_dict()
    scale = spec["encoding"]["color"]["scale"]
    assert scale["domain"] == ["Tüketildi", "İsraf"]
    assert scale["range"] == ["#00aa00", "#ff8800"]
    # Yalnız israf varsa israf yine turuncu kalır (renk sıraya göre kaymaz)
    only_waste = [r for r in rows if r["type"] == "wasted"]
    spec = period_chart(only_waste, "l", type_labels=labels,
                        colors={"used": "#00aa00", "wasted": "#ff8800"}).to_dict()
    assert spec["encoding"]["color"]["scale"]["range"] == ["#ff8800"]


def test_period_chart_labels_keep_chronological_order_and_cap_bar_width():
    rows = [{"date": d, "type": "used", "unit": "l", "quantity": 1.0}
            for d in ("2026-12-01", "2026-11-29", "2026-11-30")]
    labels = {"2026-11-29": "29 Kas", "2026-11-30": "30 Kas", "2026-12-01": "1 Ara"}
    spec = period_chart(rows, "l", date_label_fn=labels.get).to_dict()
    assert spec["encoding"]["x"]["sort"] == ["29 Kas", "30 Kas", "1 Ara"]   # alfabetik değil
    assert {v["date"] for v in spec["data"]["values"]} == {"29 Kas", "30 Kas", "1 Ara"}
    assert spec["mark"]["size"] == 48                                       # az tarih: sınırlı
    many = [{"date": f"2026-11-{d:02d}", "type": "used", "unit": "l", "quantity": 1.0} for d in range(1, 11)]
    assert "size" not in period_chart(many, "l").to_dict()["mark"]


def test_most_cooked_chart_and_empty():
    from fridgemind.analytics import most_cooked_chart
    assert most_cooked_chart([]) is None
    spec = most_cooked_chart([("Omelette", 3), ("Menemen", 1)], label_fn=str.upper).to_dict()
    assert {v["label"] for v in spec["data"]["values"]} == {"OMELETTE", "MENEMEN"}
    assert spec["encoding"]["y"]["sort"] == {"field": "rank", "order": "ascending"}
    assert [v["label"] for v in sorted(spec["data"]["values"], key=lambda v: v["rank"])] == ["OMELETTE", "MENEMEN"]
    assert spec["height"] == 260 and "size" not in spec["mark"]
    assert spec["encoding"]["y"]["axis"]["labelLimit"] == 280


def test_most_cooked_chart_bars_never_overlap():
    """Sabit piksel kalınlık 4-5 tarifte çubukları üst üste bindiriyordu; artık aralarında boşluk var."""
    from fridgemind.analytics import most_cooked_chart
    for n in range(1, 6):
        spec = most_cooked_chart([(f"Tarif {i}", 5 - i) for i in range(n)]).to_dict()
        scale = spec["encoding"]["y"]["scale"]
        assert "size" not in spec["mark"] and scale["paddingInner"] > 0
        assert scale["paddingOuter"] >= 0.15
    one = most_cooked_chart([("Menemen", 2)]).to_dict()["encoding"]["y"]["scale"]["paddingOuter"]
    five = most_cooked_chart([(f"T{i}", 1) for i in range(5)]).to_dict()["encoding"]["y"]["scale"]["paddingOuter"]
    assert one > five                       # tek tarifte çubuk bütün alanı kaplamıyor


def test_cooks_per_week_chart_keeps_chronological_labels_and_zero_weeks():
    from fridgemind.analytics import cooks_per_week_chart
    assert cooks_per_week_chart([]) is None
    rows = [("2026-11-09", 0), ("2026-11-16", 2), ("2026-11-23", 1)]
    labels = {"2026-11-09": "9 Kas", "2026-11-16": "16 Kas", "2026-11-23": "23 Kas"}
    spec = cooks_per_week_chart(rows, date_label_fn=labels.get).to_dict()
    assert spec["encoding"]["x"]["sort"] == ["9 Kas", "16 Kas", "23 Kas"]
    assert [v["count"] for v in spec["data"]["values"]] == [0, 2, 1]
    assert spec["mark"]["type"] == "line"


# --- Dönemsel grafik: malzeme seçimi ve olay sayısı ---
PERIOD_EVENTS = [
    {"ingredient_name": "egg", "event_type": "used", "quantity": 3, "unit": "piece", "event_date": "2026-11-29"},
    {"ingredient_name": "tomato", "event_type": "used", "quantity": 2, "unit": "piece", "event_date": "2026-11-29"},
    {"ingredient_name": "Egg", "event_type": "wasted", "quantity": 1, "unit": "piece", "event_date": "2026-11-24"},
    {"ingredient_name": "milk", "event_type": "used", "quantity": 0.5, "unit": "l", "event_date": "2026-11-29"},
    {"ingredient_name": "milk", "event_type": "used", "quantity": 200, "unit": "ml", "event_date": "2026-11-28"},
]


def test_summarize_by_period_for_one_ingredient_does_not_mix_ingredients():
    from fridgemind.analytics import summarize_by_period
    egg = summarize_by_period(PERIOD_EVENTS, "week", ingredient="egg")
    assert egg == [{"date": "2026-11-23", "type": "used", "unit": "piece", "quantity": 3},
                   {"date": "2026-11-23", "type": "wasted", "unit": "piece", "quantity": 1}]
    milk = summarize_by_period(PERIOD_EVENTS, "day", ingredient="milk")
    assert {(r["date"], r["unit"]) for r in milk} == {("2026-11-28", "ml"), ("2026-11-29", "l")}   # birimler ayrı
    assert summarize_by_period(PERIOD_EVENTS, "day", ingredient="banana") == []
    everything = summarize_by_period(PERIOD_EVENTS, "day")
    assert {"date": "2026-11-29", "type": "used", "unit": "piece", "quantity": 5} in everything   # eski davranış


def test_count_by_period_counts_events_of_all_ingredients():
    from fridgemind.analytics import count_by_period
    assert count_by_period(PERIOD_EVENTS, "day") == [
        {"date": "2026-11-24", "type": "wasted", "count": 1},
        {"date": "2026-11-28", "type": "used", "count": 1},
        {"date": "2026-11-29", "type": "used", "count": 3},
    ]
    assert count_by_period(PERIOD_EVENTS, "week") == [
        {"date": "2026-11-23", "type": "used", "count": 4},
        {"date": "2026-11-23", "type": "wasted", "count": 1},
    ]
    with pytest.raises(ValueError):
        count_by_period(PERIOD_EVENTS, "month")


def test_period_chart_integer_axis_for_counts():
    rows = [{"date": "2026-11-29", "type": "used", "unit": "events", "quantity": 3}]
    axis = period_chart(rows, "events", integer_axis=True).to_dict()["encoding"]["y"]["axis"]
    assert axis["tickMinStep"] == 1 and axis["format"] == "d"


def test_period_chart_fills_empty_days_and_weeks_on_axis():
    """Kayıtsız dönem eksende görünmeli: 16 Kas haftasının yanında 30 Kas haftası durmasın."""
    from fridgemind.analytics import period_chart
    rows = [{"date": "2026-11-16", "type": "used", "unit": "l", "quantity": 0.5},
            {"date": "2026-11-30", "type": "used", "unit": "l", "quantity": 1.0}]
    weekly = period_chart(rows, "l", fill_period="week").to_dict()
    assert weekly["encoding"]["x"]["scale"]["domain"] == ["2026-11-16", "2026-11-23", "2026-11-30"]
    assert len(weekly["data"]["values"]) == 2                       # boş hafta veri değil, yalnız eksende
    daily = period_chart([dict(r, date=d) for r, d in zip(rows, ("2026-11-06", "2026-11-09"))], "l",
                         fill_period="day", date_label_fn=lambda d: d[-2:]).to_dict()
    assert daily["encoding"]["x"]["scale"]["domain"] == ["06", "07", "08", "09"]
    plain = period_chart(rows, "l").to_dict()                       # fill_period yoksa eski davranış
    assert plain["encoding"]["x"]["scale"]["domain"] == ["2026-11-16", "2026-11-30"]


def test_period_span_runs_from_first_record_to_today():
    """Eksen son kayıtta bitmemeli: son günlerde/haftalarda kayıt olmadığı görünsün."""
    from fridgemind.analytics import period_span
    events = [{"ingredient_name": "milk", "event_type": "used", "quantity": 1, "unit": "l", "event_date": "2026-11-11"},
              {"ingredient_name": "milk", "event_type": "used", "quantity": 200, "unit": "ml", "event_date": "2026-11-28"},
              {"ingredient_name": "egg", "event_type": "wasted", "quantity": 2, "unit": "piece", "event_date": "2026-11-20"}]
    today = date(2026, 12, 1)                                           # salı
    assert period_span(events, "day", today=today) == ("2026-11-11", "2026-12-01")
    assert period_span(events, "week", today=today) == ("2026-11-09", "2026-11-30")
    assert period_span(events, "day", ingredient="egg", today=today) == ("2026-11-20", "2026-12-01")
    assert period_span([], "day", today=today) is None
    assert period_span(events, "day", today=date(2026, 11, 1)) == ("2026-11-11", "2026-11-28")   # gelecekteki kayıt


def test_period_chart_span_gives_unit_charts_the_same_axis():
    """Aynı malzemenin litre ve mililitre grafikleri aynı tarih aralığını göstermeli."""
    rows = [{"date": "2026-11-23", "type": "used", "unit": "ml", "quantity": 200}]
    spec = period_chart(rows, "ml", fill_period="week", span=("2026-11-09", "2026-11-30")).to_dict()
    assert spec["encoding"]["x"]["scale"]["domain"] == ["2026-11-09", "2026-11-16", "2026-11-23", "2026-11-30"]
    assert len(spec["data"]["values"]) == 1
