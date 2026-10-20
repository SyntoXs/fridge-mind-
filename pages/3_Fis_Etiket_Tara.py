import streamlit as st
import pandas as pd
from PIL import Image

st.title("Fiş & Etiket Tarayıcı (AI-OCR)")
st.write("Market fişinizi veya gıda ambalajı etiketini yükleyin, otomatik envantere işlensin.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📷 Fiş Yükleme Alanı")
    uploaded_file = st.file_uploader(
        "Görsel seçmek için tıklayın veya sürükleyin (JPG, PNG, WEBP - Max: 5MB)",
        type=["jpg", "jpeg", "png", "webp"]
    )

    st.caption("• Yüklenen fişteki ürün adları ve miktarları AI ile ayrıştırılır.")
    st.caption("• Raf ömürleri otomatik hesaplanarak SKT atanır.")

with col2:
    st.subheader("👁️ OCR Tarama & Önizleme")

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Yüklenen Görsel Önizlemesi", use_container_width=True)

        if st.button("⚡ Metinleri Okut ve Envantere Aktar", type="primary", use_container_width=True):
            st.info("AI Analizi yapılıyor ve metinler ayrıştırılıyor...")

            # Algılanan örnek OCR çıktısı
            ocr_detected_items = [
                {"Ürün Adı": "Kaşar Peyniri", "Miktar": "400 g", "Kategori": "Süt Ürünleri",
                 "Ekleme Tarihi": "2026-10-20", "SKT": "2026-11-04", "Durum": "Taze"},
                {"Ürün Adı": "Elma (Amasya)", "Miktar": "1.5 kg", "Kategori": "Sebze & Meyve",
                 "Ekleme Tarihi": "2026-10-20", "SKT": "2026-10-27", "Durum": "Taze"},
                {"Ürün Adı": "Sızma Zeytinyağı", "Miktar": "1 L", "Kategori": "Sos & Çeşni",
                 "Ekleme Tarihi": "2026-10-20", "SKT": "2027-04-20", "Durum": "Taze"}
            ]

            new_df = pd.DataFrame(ocr_detected_items)
            st.session_state.inventory = pd.concat([st.session_state.inventory, new_df], ignore_index=True)

            st.success("Metin ayrıştırma tamamlandı! Aşağıdaki ürünler envantere eklendi:")
            st.table(new_df[["Ürün Adı", "Miktar", "Kategori", "SKT"]])
    else:
        st.info("Henüz bir fiş yüklenmedi.")