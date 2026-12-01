"""Sunum demosu: örnek verili veritabanını kurar ve uygulamayı onunla başlatır (4. kişi).

Kullanım (proje klasöründe, sanal ortam etkinken):
    python scripts/demo.py            # demo verisini her seferinde sıfırdan kurar
    python scripts/demo.py --keep     # önceki demo verisini korur (demoda yapılanlar kalır)
    python scripts/demo.py --port 8502

Demo verisi data/demo.db dosyasındadır (Git'e eklenmez); gerçek veritabanına (data/fridgemind.db)
dokunulmaz. Tarihler bugüne göre hesaplanır. Kapatmak için terminalde Ctrl+C.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fridgemind import demo_data  # noqa: E402


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="FridgeMind sunum demosu")
    parser.add_argument("--keep", action="store_true", help="var olan demo verisini koru")
    parser.add_argument("--port", type=int, default=8501, help="uygulamanın portu (varsayılan 8501)")
    args = parser.parse_args(argv)

    path = demo_data.DEMO_DB_PATH
    if args.keep and path.exists():
        print(f"Demo verisi korunuyor: {path}", flush=True)
    else:
        demo_data.build_demo_database(path)
        print(f"Demo verisi hazırlandı: {path}", flush=True)
    env = {**os.environ, demo_data.ENV_VAR: str(path)}
    command = [sys.executable, "-m", "streamlit", "run", str(ROOT / "app.py"), "--server.port", str(args.port)]
    print(f"Uygulama açılıyor: http://localhost:{args.port}  (kapatmak için Ctrl+C)", flush=True)
    return subprocess.call(command, cwd=ROOT, env=env)


if __name__ == "__main__":
    raise SystemExit(main())
