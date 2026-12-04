"""Hugging Face Space klasörünü hazırlar (4. kişi).

Depo ~500 MB (eğitim verisi ve eğitim çıktıları); uygulamanın çalışması için yalnız kod, tarifler,
model ağırlığı (~5 MB), tema dosyaları ve örnek fotoğraflar gerekir. Bu betik yalnız bunları
(Git'te kayıtlı dosyaları, klasördeki güncel hâlleriyle; commit edilmemiş değişiklikler de gider,
bu yüzden yüklemeden önce commit edin) Space için gereken dosyalarla (deploy/huggingface/) birlikte
bir klasöre kopyalar. Gerçek veritabanı (data/fridgemind.db), veri setleri ve testler kopyalanmaz.

Kullanım (proje klasöründe):
    python scripts/build_space.py                 # build/hf_space/ klasörünü hazırlar
    python scripts/build_space.py --out baska/yer
Ardından klasörün içeriği Space'e yüklenir (README, "Çevrimiçi demo").
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEPLOY_DIR = ROOT / "deploy" / "huggingface"
DEFAULT_OUT = ROOT / "build" / "hf_space"

# Space'e giden dosyalar: tek dosyalar ve klasörler (Git'te kayıtlı olanlar)
INCLUDE = [
    "app.py",
    "fridgemind/",
    "data/recipes.json",
    "database/schema.sql",
    "assets/",
    "static/",
    ".streamlit/config.toml",
    "demo/",
]
# Space'te çalışmayan ya da gerekmeyen modül dosyaları (eğitim ve ölçüm araçları)
EXCLUDE = {
    "fridgemind/benchmark.py",
    "fridgemind/count_dataset_classes.py",
}


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z", "--", *INCLUDE], cwd=ROOT, check=True,
                         capture_output=True).stdout
    return sorted(p for p in out.decode().split("\0") if p and p not in EXCLUDE)


def build(out: Path = DEFAULT_OUT) -> list[str]:
    """Space klasörünü baştan kurar; kopyalanan dosyaların göreli yollarını döndürür."""
    out = Path(out).resolve()
    if out == ROOT or ROOT.is_relative_to(out):
        raise ValueError(f"Çıktı klasörü proje klasörünü kapsayamaz: {out}")
    # Proje içinde yalnız build/ altına yazılır; yoksa ör. --out data gerçek veritabanını silerdi
    if out.is_relative_to(ROOT) and not out.is_relative_to(ROOT / "build"):
        raise ValueError(f"Proje içinde çıktı klasörü yalnız build/ altında olabilir: {out}")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    copied = []
    for rel in tracked_files():
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, target)
        copied.append(rel)
    for item in sorted(DEPLOY_DIR.iterdir()):
        shutil.copy2(item, out / item.name)
        copied.append(item.name)
    (out / "data").mkdir(exist_ok=True)
    return copied


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Hugging Face Space klasörünü hazırlar")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="çıktı klasörü (varsayılan build/hf_space)")
    args = parser.parse_args(argv)
    files = build(args.out)
    size = sum((Path(args.out) / f).stat().st_size for f in files)
    print(f"{len(files)} dosya, {size / 1_000_000:.1f} MB → {Path(args.out).resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
