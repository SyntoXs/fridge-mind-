# FridgeMind 2.0 — Hugging Face Spaces (Docker) görüntüsü (4. kişi).
# Bu dosya `python scripts/build_space.py` ile hazırlanan klasörde kökte durur.
FROM python:3.13-slim

# OpenCV'nin (ultralytics ve easyocr) Linux'ta istediği sistem kütüphaneleri
RUN apt-get update \
    && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Hugging Face Spaces uygulamayı 1000 numaralı kullanıcıyla çalıştırır
RUN useradd -m -u 1000 user
USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH \
    PYTHONUNBUFFERED=1 \
    YOLO_CONFIG_DIR=/tmp/Ultralytics \
    MPLCONFIGDIR=/tmp/matplotlib
WORKDIR /home/user/app

# PyTorch'un yalnız işlemci (CPU) sürümü: GPU sürümü birkaç GB tutar, Space'te GPU yok
COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir --user torch==2.15.0 torchvision==0.29.1 \
        --index-url https://download.pytorch.org/whl/cpu \
    && pip install --no-cache-dir --user -r requirements.txt

# Fiş okuma modelleri (~100 MB) görüntü kurulurken indirilir; ilk fiş beklemesin
RUN python -c "import easyocr; easyocr.Reader(['tr', 'en'], gpu=False, verbose=False)"

COPY --chown=user . .
EXPOSE 7860
CMD ["sh", "start.sh"]
