import streamlit as st
import pandas as pd

# Sayfa Başlığı ve Düzeni
st.set_page_config(
    page_title="FridgeMind - Yönetici Paneli",
    page_icon="🍃",
    layout="wide"
)

st.title("Yönetici Paneli")
st.write("Gıda israfını önleyin, bütçenizi ve doğayı koruyun.")

# Örnek Envanter Verisi (Session State ile kalıcı hale getiriyoruz)
if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"Ürün Adı": "Süt (Tam Yağlı)", "Miktar": "1 L", "Kategori": "Süt Ürünleri", "SKT": "2026-10-22",
         "Durum": "Acil (2 gün)"},
        {"Ürün Adı": "Domates", "Miktar": "500 g", "Kategori": "Sebze & Meyve", "SKT": "2026-10-21",
         "Durum": "Acil (1 gün)"},
        {"Ürün Adı": "Yoğurt", "Miktar": "1 kg", "Kategori": "Süt Ürünleri", "SKT": "2026-10-20",
         "Durum": "Acil (0 gün)"},
        {"Ürün Adı": "Salatalık", "Miktar": "300 g", "Kategori": "Sebze & Meyve", "SKT": "2026-10-23",
         "Durum": "Acil (3 gün)"}
    ])

# --- ÜST METRİK KARTLARI ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="TOPLAM ÜRÜN", value=len(st.session_state.inventory), delta="Aktif envanter takibi")
with col2:
    st.metric(label="SKT YAKLAŞAN", value="4", delta="3 gün içinde tüketilmeli", delta_color="inverse")
with col3:
    st.metric(label="TASARRUF EDİLEN CO2", value="8.9 kg", delta="Tahmini karbon tasarrufu")
with col4:
    st.metric(label="ÖNLENEN İSRAF MALİYETİ", value="498 TL", delta="Bütçe dostu korunan değer")

st.markdown("---")

# --- ORTA KISIM: ACİL TÜKETİLMESİ GEREKENLER & AI ŞEF ÖNERİSİ ---
left_col, right_col = st.columns([2, 1])

with left_col:
    st.subheader("Acil Tüketilmesi Gerekenler")
    # Tabloyu göster
    st.dataframe(st.session_state.inventory, use_container_width=True)

with right_col:
    st.subheader("AI Şef Önerisi")
    # AI Şef Kartı tasarımı
    with st.container():
        st.markdown("### Nefis Menemen")
        st.write("Domates ve biberleri soteleyin, çırpılmış yumurtaları ekleyip hafif sulu kalacak şekilde pişirin.")
        st.success("Vejetaryen | Glutensiz")

        if st.button("Tarifleri İncele"):
            st.info("Tarifler sayfasına yönlendiriliyorsunuz...")
            st.info("Tarifler sayfasına yönlendiriliyorsunuz...")