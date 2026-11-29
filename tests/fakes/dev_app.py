"""
Geliştirme başlatıcısı — gerçek Kişi 1/2/3 modülleri bu branch'te yokken
arayüzü sahte (bellek içi) modüllerle açar:

    python -m streamlit run tests/fakes/dev_app.py

Veriler bellek içidir, sunucu kapanınca silinir. Fotoğraf tespiti sabit
örnek çıktıdır; gerçek tespit değildir. Merge sonrası `streamlit run app.py`.
"""

import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tests.fakes import install  # noqa: E402

install()
runpy.run_path(str(ROOT / "app.py"), run_name="__main__")
