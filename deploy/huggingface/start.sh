#!/bin/sh
# FridgeMind 2.0 — Space açılışı (4. kişi).
# Her açılışta örnek verili demo veritabanı sıfırdan kurulur; gerçek kullanıcı verisi yoktur.
set -e
python -c "from fridgemind import demo_data; demo_data.build_demo_database(demo_data.DEMO_DB_PATH)"
export FRIDGEMIND_DB="$PWD/data/demo.db"
# Space sayfası uygulamayı bir iframe içinde gösterir; dosya yükleme bu ayarlar olmadan 403 verir.
exec python -m streamlit run app.py \
    --server.port 7860 \
    --server.address 0.0.0.0 \
    --server.headless true \
    --server.enableXsrfProtection false \
    --server.enableCORS false \
    --browser.gatherUsageStats false
