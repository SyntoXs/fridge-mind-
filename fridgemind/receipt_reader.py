"""Market fişi okuma (4. kişi; entegrasyonda eklenen ek özellik).

Akış: fotoğrafın eğimi düzeltilir -> EasyOCR yazıyı okur -> parçalar satırlara
birleştirilir -> her satırda ürün adı uygulamanın malzeme anahtarına ("domates" ->
"tomato"), miktar birime (1,234 kg, 10 adet, 1 l, 200 g) çevrilir.

Sonuç doğrudan envantere yazılmaz: arayüz okunan ürünleri fotoğraf onay formuna
koyar, kullanıcı onaylar (projenin "model asla doğrudan stoğa yazmaz" kuralı).

EasyOCR yalnız read_receipt çağrılınca yüklenir; kurulu değilse
ReceiptReaderUnavailableError fırlatılır ve uygulamanın geri kalanı çalışır.
Okuma modelleri ilk kullanımda internetten indirilir (~100 MB, ~/.EasyOCR).
"""
from __future__ import annotations

import difflib
import math
import re
import unicodedata
from functools import lru_cache

OCR_LANGUAGES = ("tr", "en")
MATCH_CUTOFF = 0.75          # bulanık eşleşme eşiği (difflib oranı)
MIN_OCR_WIDTH = 1000         # daha dar fişler OCR öncesi büyütülür (küçük harflerde "1 KG"deki 1 kayboluyor)
MAX_UPSCALE = 4
MIN_FUZZY_LENGTH = 4         # 3 harfli kelimelerde bulanık eşleşme yanlış sonuç verir ("SUT"~"SET")

# Ürün olmayan satırlar
SKIP_WORDS = ("TOPLAM", "KDV", "KREDI", "NAKIT", "FIS NO", "POSET", "PARA USTU", "TARIH", "SAAT",
              "TOPKDV", "IND", "INDIRIM", "BANKA", "KART", "TOTAL", "SUMME", "BAR", "MWST",
              "MARKET", "MARKETLER", "MAGAZA", "MAGAZACILIK", "LTD", "STI", "SAN", "TIC", "VERGI", "VD")
# Fişlerde sık geçen ama malzeme sözlüğünde olmayan adlar
RECEIPT_WORDS = {
    "KASAR": "cheese", "BEYAZ PEYNIR": "cheese", "KIYMA": "beef", "TAVUK": "chicken",
    "BALIK": "fish", "YOGURT": "yogurt", "TEREYAG": "butter", "MAKARNA": "pasta",
}


class ReceiptReaderUnavailableError(RuntimeError):
    """EasyOCR kurulu değil ya da başlatılamadı."""


class ReceiptImageError(ValueError):
    """Fiş görüntüsü açılamadı (bozuk ya da desteklenmeyen dosya)."""


# --------------------------------------------------------------- metin yardımcıları
def fold(text) -> str:
    """Fişler genelde Türkçe karakter kullanmaz: ü→u, ş→s, ı→i; büyük harfe çevrilir."""
    text = str(text or "").replace("İ", "I").replace("ı", "i")
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c)).upper()


@lru_cache(maxsize=1)
def known_names() -> dict:
    """Katlanmış ad → malzeme anahtarı: üç dildeki adlar, eş anlamlılar, fiş kelimeleri."""
    from .translations import INGREDIENT_DICTS, INGREDIENT_SYNONYMS
    names = {}
    for labels in INGREDIENT_DICTS.values():
        for key, label in labels.items():
            names[fold(key)] = key
            names[fold(label)] = key
    for synonyms in INGREDIENT_SYNONYMS.values():
        names.update({fold(s): k for s, k in synonyms.items()})
    names.update(RECEIPT_WORDS)
    return names


def _number(text: str) -> float:
    return float(text.replace(" ", "").replace(",", "."))


# --------------------------------------------------------------- satırlar
def group_lines(fragments) -> list[str]:
    """
    OCR parçalarını [(kutu, metin, güven)] satırlara birleştirir. Kutular düz
    dikdörtgendir; eğim önceden deskew ile düzeltilmiş olmalı. Aynı yükseklikteki
    parçalar (medyan yüksekliğin yarısı tolerans) soldan sağa tek satır olur.
    """
    items = []
    for box, text, _ in fragments:
        ys = [p[1] for p in box]
        items.append({"x": min(p[0] for p in box), "yc": sum(ys) / len(ys), "h": max(ys) - min(ys),
                      "text": str(text).strip()})
    items = [i for i in items if i["text"]]
    if not items:
        return []
    h = sorted(i["h"] for i in items)[len(items) // 2] or 1
    lines: list[dict] = []
    for it in sorted(items, key=lambda i: i["yc"]):
        if lines and abs(it["yc"] - lines[-1]["yc"]) < 0.5 * h:
            lines[-1]["parts"].append(it)
        else:
            lines.append({"yc": it["yc"], "parts": [it]})
    return [" ".join(p["text"] for p in sorted(line["parts"], key=lambda p: p["x"])) for line in lines]


def match_ingredient(line: str):
    """Satırdaki ürün adını malzeme anahtarına çevirir: (anahtar, eşleşme puanı) ya da (None, 0)."""
    names = known_names()
    words = re.findall(r"[A-Z]+", fold(line))
    best = (0.0, None)
    for n in (2, 1):                                   # önce iki kelimelik adlar ("KASAR PEYNIR")
        for i in range(len(words) - n + 1):
            phrase = " ".join(words[i:i + n])
            if phrase in names:
                return names[phrase], 1.0
            if len(phrase) >= MIN_FUZZY_LENGTH:
                close = difflib.get_close_matches(phrase, names, n=1, cutoff=MATCH_CUTOFF)
                if close:
                    score = difflib.SequenceMatcher(None, phrase, close[0]).ratio()
                    if score > best[0]:
                        best = (score, names[close[0]])
    return best[1], round(best[0], 2)


def _fix_digits(text: str) -> str:
    """OCR'ın rakam yerine okuduğu harfler: rakama bitişik O/Q → 0 ("1OLU" → "10LU")."""
    return re.sub(r"(?<=\d)[OQ]|[OQ](?=\d)", "0", text)


# OCR "500 G" satırındaki G'yi 6 okuyabiliyor ("MAKARNA 500 6 18,50"): miktardan sonra gelen ve
# ardından fiyat gelen tek başına 6, gram birimi sayılır.
_G_READ_AS_6 = re.compile(r"(\d)\s+6(?=\s+\d+\s*[,.]\s*\d)")


_WEIGHT_LINE = re.compile(r"^\s*[\d,.\s]*KG\s*X")


def parse_quantity(line: str, next_line: str = ""):
    """
    (miktar, birim) ya da (None, None). Tartılı ürünün miktarı genelde bir alt
    satırdadır ("1,234 KG x 24,90"); başta düşen sıfır tamamlanır (",850" → 0,850).
    """
    text = _G_READ_AS_6.sub(r"\1 G", _fix_digits(fold(f"{line} {next_line}")))
    m = re.search(r"(\d*\s*[,.]\s*\d+)\s*KG\s*X", text)
    if m:
        raw = m.group(1).strip()
        return _number("0" + raw if raw[0] in ",." else raw), "kg"
    count = 1
    m = re.match(r"\s*(\d+)\s*X\s", _fix_digits(fold(line)))   # "2 x KASAR PEYNIR 200 G"
    if m:
        count = int(m.group(1))
    for pattern, unit, cast in ((r"(\d+)\s*LU\b", "piece", int),             # YUMURTA 10LU
                                (r"(\d+(?:[,.]\d+)?)\s*(?:LT|L)\b", "l", _number),
                                (r"(\d+(?:[,.]\d+)?)\s*ML\b", "ml", _number),
                                (r"(\d+)\s*(?:GR|G)\b", "g", int),
                                (r"(\d+(?:[,.]\d+)?)\s*KG\b", "kg", _number)):
        m = re.search(pattern, text)
        if m:
            return round(count * cast(m.group(1)), 3), unit
    return (count, "piece") if count > 1 else (None, None)


def parse_receipt(lines: list[str]) -> dict:
    """
    {"items": [{"name", "quantity", "unit", "line", "confidence"}], "unknown": [satır]}.
    Toplam, KDV, ödeme, poşet ve yalnız miktar/fiyat satırları atlanır; ürün gibi
    görünüp malzemeye çevrilemeyen satırlar "unknown"a gider.
    """
    items, unknown = [], []
    for i, line in enumerate(lines):
        folded = fold(line)
        words = [w for w in re.findall(r"[A-Z]{2,}", folded) if w not in ("KG", "X", "LT", "GR", "ML")]
        if not words or any(re.search(rf"\b{word}\b", folded) for word in SKIP_WORDS):
            continue
        if re.search(r"\d{2}[./]\d{2}[./]\d{2,4}", folded):   # tarih/saat satırı
            continue
        key, score = match_ingredient(line)
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        weight_line = nxt.strip() if _WEIGHT_LINE.match(fold(nxt)) else ""
        quantity, unit = parse_quantity(line, weight_line)
        if key:
            # Tartılı üründe miktar alt satırdan okunur; kullanıcı kontrol edebilsin diye o satır da gösterilir.
            source = f"{line.strip()} / {weight_line}" if weight_line else line.strip()
            items.append({"name": key, "quantity": quantity, "unit": unit, "line": source,
                          "confidence": score})
        else:
            unknown.append(line.strip())
    return {"items": items, "unknown": unknown}


# --------------------------------------------------------------- görüntü ve OCR
def deskew(image):
    """
    Eğimi düzeltilmiş görüntü ve açı. -10..+10 derece denenir; yazı satırları
    yatayken satır toplamlarının varyansı en yüksektir (projeksiyon profili).
    """
    import cv2
    import numpy as np
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if image.ndim == 3 else image
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    scale = 800 / max(binary.shape)
    small = cv2.resize(binary, None, fx=scale, fy=scale) if scale < 1 else binary
    h, w = small.shape
    best_angle, best_score = 0.0, -1.0
    for angle in np.arange(-10, 10.25, 0.25):
        rotation = cv2.getRotationMatrix2D((w / 2, h / 2), float(angle), 1.0)
        rotated = cv2.warpAffine(small, rotation, (w, h), flags=cv2.INTER_NEAREST)
        score = float(np.var(rotated.sum(axis=1)))
        if score > best_score:
            best_angle, best_score = float(angle), score
    H, W = gray.shape
    rotation = cv2.getRotationMatrix2D((W / 2, H / 2), best_angle, 1.0)
    fixed = cv2.warpAffine(image, rotation, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return fixed, best_angle


def upscale_small(image):
    """
    Dar fiş görüntüsünü (genişlik < MIN_OCR_WIDTH) en çok MAX_UPSCALE kat büyütür. Küçük
    görüntüde OCR "1 KG"deki 1'i ve "500 G"deki G'yi kaçırıyor; büyütünce okuyor.
    """
    import cv2
    width = image.shape[1]
    if width >= MIN_OCR_WIDTH:
        return image
    factor = min(MIN_OCR_WIDTH / width, MAX_UPSCALE)
    return cv2.resize(image, None, fx=factor, fy=factor, interpolation=cv2.INTER_CUBIC)


@lru_cache(maxsize=1)
def _reader():
    """EasyOCR okuyucusu bir kez yüklenir ve önbellekte tutulur."""
    try:
        import easyocr
    except Exception as exc:  # ImportError, eksik bağımlılık
        raise ReceiptReaderUnavailableError(f"EasyOCR kullanılamıyor: {exc}") from exc
    try:
        return easyocr.Reader(list(OCR_LANGUAGES), gpu=False, verbose=False)
    except Exception as exc:  # model indirilemedi vb.
        raise ReceiptReaderUnavailableError(f"EasyOCR başlatılamadı: {exc}") from exc


def is_available() -> bool:
    """EasyOCR kurulu mu? (Modeli yüklemeden kontrol eder.)"""
    import importlib.util
    return importlib.util.find_spec("easyocr") is not None


def load_image(image_path):
    """
    Görüntüyü BGR dizisi olarak açar. cv2.imread yerine dosya baytları okunup
    cv2.imdecode ile çözülür: Windows'ta cv2.imread Türkçe karakterli yolları
    ("market_fişi.png", "C:\\Users\\Çağrı\\...") açamıyor ve None döndürüyor.
    (ultralytics yalnız Windows'ta cv2.imread'i kendi sürümüyle değiştirdiği için
    sorun ancak görüntü tanıma modülü yüklenmemişse görünüyordu; bu fonksiyon o yan
    etkiye bağlı değil.) Dosya yoksa, boşsa ya da resim değilse ReceiptImageError.
    """
    import cv2
    import numpy as np
    try:
        data = np.fromfile(str(image_path), dtype=np.uint8)
    except (OSError, ValueError) as exc:
        raise ReceiptImageError(f"Fiş görüntüsü açılamadı: {image_path}") from exc
    if data.size == 0:
        raise ReceiptImageError(f"Fiş görüntüsü boş: {image_path}")
    try:
        image = cv2.imdecode(data, cv2.IMREAD_COLOR)
    except cv2.error as exc:
        raise ReceiptImageError(f"Fiş görüntüsü açılamadı: {image_path}") from exc
    if image is None:
        raise ReceiptImageError(f"Fiş görüntüsü açılamadı: {image_path}")
    return image


def read_receipt(image_path) -> dict:
    """
    Fiş fotoğrafını okur: {"items", "unknown", "lines", "angle"}.
    Görüntü açılamazsa ReceiptImageError, EasyOCR yoksa ReceiptReaderUnavailableError.
    """
    image = upscale_small(load_image(image_path))
    fixed, angle = deskew(image)
    lines = group_lines(_reader().readtext(fixed))
    return {**parse_receipt(lines), "lines": lines, "angle": angle}
