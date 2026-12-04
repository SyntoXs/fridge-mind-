"""Market fişi okuma (fridgemind/receipt_reader.py) testleri — 4. kişi.

Ayrıştırma testleri OCR'sız çalışır. read_receipt sahte bir OCR okuyucusuyla test
edilir; gerçek EasyOCR testi okuma modelleri bilgisayarda yoksa atlanır.
"""
import math
import sys
from pathlib import Path

import pytest

from fridgemind import receipt_reader as rr

# Örnek fişin OCR'dan sonra satırlara birleştirilmiş hâli (fotoğraflı denemedeki çıktı)
SAMPLE_LINES = [
    "ORNEK MARKET A.S.",
    "FIS NO: 0042 29.11.2026 18:42",
    "DOMATES KG",
    "1,234 KG X 24 , 90 30,73",
    "YUMURTA 10LU 54 , 90",
    "SUT 1 LT TAM YAGLI 32,50",
    "2 X KASAR PEYNIR 200 G 119,80",
    "PATATES KG",
    "2, 000 KG X 14,90 29,80",
    "SOGAN KURU KG",
    ", 850 KG X 12,50 10,63",
    "MUZ",
    "1,100 KG X 59,90 65,89",
    "DET  SIVI 1,5L 89 , 90",
    "POSET 0,50",
    "TOPLAM 434,65",
    "KREDI KARTI 434,65",
]


def test_fold_removes_turkish_characters():
    assert rr.fold("Süt Şişe ığdır İNCİR") == "SUT SISE IGDIR INCIR"
    assert rr.fold(None) == ""


def test_parse_sample_receipt_finds_all_food_items_with_quantities():
    result = rr.parse_receipt(SAMPLE_LINES)
    got = [(i["name"], i["quantity"], i["unit"]) for i in result["items"]]
    assert got == [
        ("tomato", 1.234, "kg"),
        ("egg", 10, "piece"),
        ("milk", 1.0, "l"),
        ("cheese", 400, "g"),       # 2 x 200 G
        ("potato", 2.0, "kg"),
        ("onion", 0.85, "kg"),      # OCR'ın düşürdüğü baştaki 0 tamamlandı
        ("banana", 1.1, "kg"),
    ]
    assert result["unknown"] == ["DET  SIVI 1,5L 89 , 90"]          # gıda dışı ürün
    assert all(i["line"] for i in result["items"])                     # kaynak satır gösterilebilir
    # tartılı üründe miktarın okunduğu alt satır da gösteriliyor
    assert result["items"][0]["line"] == "DOMATES KG / 1,234 KG X 24 , 90 30,73"
    assert result["items"][1]["line"] == "YUMURTA 10LU 54 , 90"


@pytest.mark.parametrize("line, next_line, expected", [
    ("DOMATES KG", "1,234 KG X 24,90", (1.234, "kg")),
    ("SOGAN KG", ", 850 KG X 12,50", (0.85, "kg")),
    ("YUMURTA 30LU", "", (30, "piece")),
    ("SUT 1 LT", "", (1.0, "l")),
    ("AYRAN 1,5L", "", (1.5, "l")),
    ("KREMA 200 ML", "", (200.0, "ml")),
    ("2 X KASAR PEYNIR 200 G", "", (400, "g")),
    ("PIRINC 2 KG", "", (2.0, "kg")),
    ("3 X ELMA", "", (3, "piece")),
    ("EKMEK", "", (None, None)),
    ("YUMURTA 1OLU", "", (10, "piece")),          # OCR sıfırı O okumuş
    ("SOGAN KG", "O,85O KG X 12,5O", (0.85, "kg")),
    ("MAKARNA 500 6 18,50", "", (500, "g")),       # OCR G'yi 6 okumuş
    ("YOGURT 500 6 42, 50", "", (500, "g")),
    ("LIMON 500 6 27 ,50", "", (500, "g")),
    ("EKMEK 6 12,50", "", (None, None)),           # miktarsız 6 gram sayılmaz
])
def test_parse_quantity(line, next_line, expected):
    assert rr.parse_quantity(line, next_line) == expected


def test_match_ingredient_exact_folded_other_language_and_fuzzy():
    assert rr.match_ingredient("SÜT 1 LT") == ("milk", 1.0)          # Türkçe karakterli yazım
    assert rr.match_ingredient("MILCH 3,5%") == ("milk", 1.0)        # Almanca fiş
    assert rr.match_ingredient("KASAR PEYNIR 200 G") == ("cheese", 1.0)
    key, score = rr.match_ingredient("DOMATS KG")                    # OCR harf atlamış
    assert key == "tomato" and 0.75 <= score < 1
    assert rr.match_ingredient("HUZ") == (None, 0)                   # 3 harfte bulanık eşleşme yok
    assert rr.match_ingredient("DETERJAN 1,5L") == (None, 0)


def test_skip_words_match_whole_words_only():
    result = rr.parse_receipt(["BARBUNYA 500 G", "BAR 10,00", "KDV %1 2,30", "VERGI NO 123"])
    assert result["items"] == [] and result["unknown"] == ["BARBUNYA 500 G"]   # BARBUNYA atlanmadı


def test_group_lines_orders_fragments_into_lines():
    def box(x, y, w=80, h=30):
        return [[x, y], [x + w, y], [x + w, y + h], [x, y + h]]
    fragments = [
        (box(400, 102), "54,90", 0.9),
        (box(20, 100), "YUMURTA", 0.9),
        (box(20, 60), "DOMATES", 0.9),
        (box(130, 103), "10LU", 0.9),
        (box(110, 58), "KG", 0.9),
        (box(20, 140), "  ", 0.1),
    ]
    assert rr.group_lines(fragments) == ["DOMATES KG", "YUMURTA 10LU 54,90"]
    assert rr.group_lines([]) == []


def _receipt_image(path, angle=0.0):
    """Satır satır yazılmış basit bir fiş görüntüsü; istenirse eğik."""
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.load_default(size=30)
    lines = ["DOMATES KG", "1,234 KG X 24,90   30,73", "YUMURTA 10LU   54,90", "SUT 1 LT   32,50", "TOPLAM   118,13"]
    img = Image.new("L", (700, 60 + 50 * len(lines)), 250)
    draw = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        draw.text((30, 30 + 50 * i), line, fill=10, font=font)
    if angle:
        img = img.rotate(angle, expand=True, fillcolor=250)
    img.convert("RGB").save(path)
    return path


def test_deskew_finds_rotation_angle(tmp_path):
    # Türkçe karakterli adlar bilerek korunuyor: Windows'ta cv2.imread bunları açamıyordu.
    image = rr.load_image(_receipt_image(tmp_path / "eğik.png", angle=3.0))
    _, angle = rr.deskew(image)
    assert math.isclose(angle, -3.0, abs_tol=0.5)
    _, flat = rr.deskew(rr.load_image(_receipt_image(tmp_path / "düz.png")))
    assert abs(flat) <= 0.5


@pytest.mark.parametrize("folder, name", [
    ("", "receipt.png"),                       # ASCII
    ("", "market_fişi.png"),                   # Türkçe karakterli dosya adı
    ("Çağrı Masaüstü", "alışveriş.png"),       # Türkçe karakterli klasör
])
def test_load_image_reads_ascii_and_turkish_paths(tmp_path, folder, name):
    directory = tmp_path / folder
    directory.mkdir(exist_ok=True)
    image = rr.load_image(_receipt_image(directory / name))
    assert image is not None and image.ndim == 3 and image.shape[2] == 3


@pytest.mark.parametrize("content, error_word", [(b"", "boş"), (b"bu bir resim degil", "açılamadı")])
def test_load_image_rejects_empty_and_corrupt_files(tmp_path, content, error_word):
    path = tmp_path / "bozuk_fiş.jpg"
    path.write_bytes(content)
    with pytest.raises(rr.ReceiptImageError, match=error_word):
        rr.load_image(path)


def test_load_image_rejects_missing_file(tmp_path):
    with pytest.raises(rr.ReceiptImageError):
        rr.load_image(tmp_path / "olmayan_fiş.png")


def test_read_receipt_does_not_depend_on_cv2_imread(tmp_path, monkeypatch):
    """Windows'ta cv2.imread Türkçe yolda None döndürür; fiş okuma yine çalışmalı."""
    import cv2
    real_imread = cv2.imread

    def windows_like_imread(path, *args):
        return None if not str(path).isascii() else real_imread(path, *args)
    monkeypatch.setattr(cv2, "imread", windows_like_imread)
    def box(y):
        return [[20, y], [220, y], [220, y + 30], [20, y + 30]]
    monkeypatch.setattr(rr, "_reader", lambda: FakeReader([(box(60), "YUMURTA 10LU", 0.9)]))
    folder = tmp_path / "Çağrı"
    folder.mkdir()
    result = rr.read_receipt(_receipt_image(folder / "eğik_fiş.png", angle=2.0))
    assert [(i["name"], i["quantity"]) for i in result["items"]] == [("egg", 10)]


@pytest.mark.parametrize("width, expected_width", [(334, 1000), (200, 800), (1000, 1000), (1600, 1600)])
def test_upscale_small_enlarges_only_narrow_images(width, expected_width):
    import numpy as np
    image = np.full((width * 2, width, 3), 255, dtype=np.uint8)
    out = rr.upscale_small(image)
    assert out.shape[1] == expected_width and out.ndim == 3
    assert out.shape[0] == round(width * 2 * expected_width / width)


class FakeReader:
    def __init__(self, fragments):
        self.fragments = fragments
        self.calls = 0

    def readtext(self, image):
        self.calls += 1
        assert image is not None and image.ndim == 3
        return self.fragments


def test_read_receipt_uses_ocr_reader_and_parses(tmp_path, monkeypatch):
    def box(y, x=20):
        return [[x, y], [x + 200, y], [x + 200, y + 30], [x, y + 30]]
    fake = FakeReader([(box(60), "YUMURTA 10LU", 0.9), (box(100), "SUT 1 LT", 0.9), (box(140), "TOPLAM 87,40", 0.9)])
    monkeypatch.setattr(rr, "_reader", lambda: fake)
    result = rr.read_receipt(_receipt_image(tmp_path / "fis.png"))
    assert fake.calls == 1
    assert [(i["name"], i["quantity"], i["unit"]) for i in result["items"]] == [("egg", 10, "piece"), ("milk", 1.0, "l")]
    assert result["lines"] == ["YUMURTA 10LU", "SUT 1 LT", "TOPLAM 87,40"] and "angle" in result


def test_read_receipt_rejects_unreadable_image(tmp_path, monkeypatch):
    monkeypatch.setattr(rr, "_reader", lambda: pytest.fail("OCR çağrılmamalı"))
    bad = tmp_path / "bozuk.jpg"
    bad.write_bytes(b"bu bir resim degil")
    with pytest.raises(rr.ReceiptImageError):
        rr.read_receipt(bad)
    with pytest.raises(rr.ReceiptImageError):
        rr.read_receipt(tmp_path / "yok.png")


def test_missing_easyocr_raises_unavailable(monkeypatch):
    rr._reader.cache_clear()
    monkeypatch.setitem(sys.modules, "easyocr", None)               # import easyocr -> ImportError
    try:
        with pytest.raises(rr.ReceiptReaderUnavailableError):
            rr._reader()
    finally:
        rr._reader.cache_clear()


MODELS = Path.home() / ".EasyOCR" / "model"


@pytest.mark.skipif(not rr.is_available() or not (MODELS / "latin_g2.pth").exists(),
                    reason="EasyOCR kurulu değil ya da okuma modelleri indirilmemiş (~/.EasyOCR/model); "
                           "uygulamada bir kez fiş okutunca modeller iner (~100 MB)")
def test_real_ocr_reads_tilted_receipt(tmp_path):
    result = rr.read_receipt(_receipt_image(tmp_path / "gercek.png", angle=2.0))
    names = {(i["name"], i["quantity"], i["unit"]) for i in result["items"]}
    assert {("tomato", 1.234, "kg"), ("egg", 10, "piece"), ("milk", 1.0, "l")} <= names
