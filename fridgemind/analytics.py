"""
analytics.py — Tüketim/israf istatistikleri ve grafik verileri.

Ortak veri sözleşmesi (consumption_events):
{
    "id": int,
    "ingredient_id": int,
    "ingredient_name": str,
    "event_type": "used" | "wasted",
    "quantity": float,
    "unit": str,
    "event_date": "YYYY-MM-DD",
    "reason": str | None
}
"""

from datetime import datetime, timedelta
from collections import defaultdict
from typing import Optional

import matplotlib
matplotlib.use("Agg")  # Streamlit için sunucu modu
import matplotlib.pyplot as plt


# ---------------------------------------------------------------------------
# 1) Son kullanma tarihi yaklaşan malzemeler
# ---------------------------------------------------------------------------
def get_expiring_soon(
    ingredients: list[dict],
    today: str,
    days: int = 3,
) -> list[dict]:
    """
    today tarihinden itibaren 'days' gün içinde son kullanma tarihi dolacak
    (veya bugün dolan) malzemeleri döndürür. expiry_date=None olanlar
    yaklaşan tarihli sayılmaz.
    """
    if not ingredients:
        return []

    try:
        today_dt = datetime.strptime(today, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return []

    cutoff = today_dt + timedelta(days=days)
    result = []

    for ing in ingredients:
        exp = ing.get("expiry_date")
        if not exp:
            continue
        try:
            exp_dt = datetime.strptime(exp, "%Y-%m-%d").date()
        except (ValueError, TypeError):
            continue

        # Geçmiş veya yaklaşan (bugün dahil, cutoff dahil)
        if exp_dt <= cutoff:
            result.append({
                **ing,
                "days_left": (exp_dt - today_dt).days,
            })

    # En yakında dolan önce gelsin
    result.sort(key=lambda x: x["days_left"])
    return result


# ---------------------------------------------------------------------------
# 2) Tüketim özeti
# ---------------------------------------------------------------------------
def summarize_consumption(events: list[dict]) -> dict:
    """
    event_type='used' olan kayıtlar için özet döndürür.
    Farklı birimleri anlamsız biçimde toplamaz.
    """
    used = [e for e in (events or []) if e.get("event_type") == "used"]

    total_events = len(used)
    by_unit: dict[str, float] = defaultdict(float)
    by_ingredient: dict[str, float] = defaultdict(float)

    for e in used:
        qty = float(e.get("quantity", 0.0) or 0.0)
        unit = str(e.get("unit", "piece") or "piece")
        name = str(e.get("ingredient_name", "unknown") or "unknown")
        by_unit[unit] += qty
        by_ingredient[name] += qty

    return {
        "total_events": total_events,
        "total_by_unit": dict(by_unit),
        "total_by_ingredient": dict(by_ingredient),
    }


# ---------------------------------------------------------------------------
# 3) İsraf özeti
# ---------------------------------------------------------------------------
def summarize_waste(events: list[dict]) -> dict:
    """
    event_type='wasted' olan kayıtlar için özet döndürür.
    """
    wasted = [e for e in (events or []) if e.get("event_type") == "wasted"]

    total_events = len(wasted)
    by_unit: dict[str, float] = defaultdict(float)
    by_ingredient: dict[str, float] = defaultdict(float)
    by_reason: dict[str, int] = defaultdict(int)

    for e in wasted:
        qty = float(e.get("quantity", 0.0) or 0.0)
        unit = str(e.get("unit", "piece") or "piece")
        name = str(e.get("ingredient_name", "unknown") or "unknown")
        reason = str(e.get("reason") or "belirtilmedi")
        by_unit[unit] += qty
        by_ingredient[name] += qty
        by_reason[reason] += 1

    return {
        "total_events": total_events,
        "total_by_unit": dict(by_unit),
        "total_by_ingredient": dict(by_ingredient),
        "by_reason": dict(by_reason),
    }


# ---------------------------------------------------------------------------
# 4) En çok israf edilen malzemeler
# ---------------------------------------------------------------------------
def get_top_wasted_ingredients(
    events: list[dict],
    limit: int = 5,
) -> list[dict]:
    """
    İsraf edilen malzemeleri miktar olarak sıralayıp en üst 'limit' kadarını
    döndürür. Farklı birimler yine ayrı tutulur; toplam için 'piece' bazında
    birleştirme yapılmaz.
    """
    wasted = [e for e in (events or []) if e.get("event_type") == "wasted"]

    # (isim, birim) -> toplam miktar
    totals: dict[tuple[str, str], float] = defaultdict(float)
    for e in wasted:
        qty = float(e.get("quantity", 0.0) or 0.0)
        name = str(e.get("ingredient_name", "unknown") or "unknown")
        unit = str(e.get("unit", "piece") or "piece")
        totals[(name, unit)] += qty

    ranked = sorted(totals.items(), key=lambda x: x[1], reverse=True)[:limit]

    return [
        {
            "ingredient_name": name,
            "unit": unit,
            "total_wasted": qty,
        }
        for (name, unit), qty in ranked
    ]


# ---------------------------------------------------------------------------
# 5) Grafik yardımcıları (Kişi 4'ün app.py'de kullanacağı)
# ---------------------------------------------------------------------------
def plot_consumption_by_ingredient(summary: dict) -> str:
    """Tüketim özetinden çubuk grafik üretir, dosya yolunu döndürür."""
    by_ing = summary.get("total_by_ingredient", {})
    if not by_ing:
        return ""

    names = list(by_ing.keys())
    values = list(by_ing.values())

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(names, values, color="#4CAF50")
    ax.set_title("Malzemeye Göre Tüketim")
    ax.set_ylabel("Toplam Miktar")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    path = "data/consumption_plot.png"
    fig.savefig(path, dpi=100)
    plt.close(fig)
    return path


def plot_waste_by_reason(summary: dict) -> str:
    """İsraf özetinden pasta grafik üretir, dosya yolunu döndürür."""
    by_reason = summary.get("by_reason", {})
    if not by_reason:
        return ""

    labels = list(by_reason.keys())
    values = list(by_reason.values())

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=140)
    ax.set_title("İsraf Nedenleri")
    plt.tight_layout()

    path = "data/waste_reason_plot.png"
    fig.savefig(path, dpi=100)
    plt.close(fig)
    return path