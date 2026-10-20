import streamlit as st
import pandas as pd

st.title("Mutfak Envanteri")
st.write("Buzdolabı ve kilerdeki ürünlerin güncel listesi.")

# Envanter verisinin Session State üzerinden yönetilmesi
if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"Ürün Adı": "Yoğurt", "Miktar": "1 kg", "Kategori": "Süt Ürünleri", "Ekleme Tarihi": "2026-10-12",
         "SKT": "2026-10-20", "Durum": "Acil (0 gün)"},
        {"Ürün Adı": "Domates", "Miktar": "500 g", "Kategori": "Sebze & Meyve", "Ekleme Tarihi": "2026-10-18",
         "SKT": "2026-10-21", "Durum": "Acil (1 gün)"},
        {"Ürün Adı": "Süt (Tam Yağlı)", "Miktar": "1 L", "Kategori": "Süt Ürünleri", "Ekleme Tarihi": "2026-10-15",
         "SKT": "2026-10-22", "Durum": "Acil (2 gün)"},
        {"Ürün Adı": "Salatalık", "Miktar": "300 g", "Kategori": "Sebze & Meyve", "Ekleme Tarihi": "2026-10-17",
         "SKT": "2026-10-23", "Durum": "Acil (3 gün)"},
        {"Ürün Adı": "Tavuk Göğsü", "Miktar": "750 g", "Kategori": "Et & Balık", "Ekleme Tarihi": "2026-10-19",
         "SKT": "2026-10-24", "Durum": "Taze (4 gün)"},
        {"Ürün Adı": "Yumurta (10Lİ)", "Miktar": "10 adet", "Kategori": "Temel Gıda", "Ekleme Tarihi": "2026-10-10",
         "SKT": "2026-10-30", "Durum": "Taze (10 gün)"}
    ])

# --- ÜST FİLTRELEME VE ARAMA ALANI ---
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    search_query = st.text_input("Ürün ara...", placeholder="Ürün adı ara...", label_visibility="collapsed")
with col2:
    selected_category = st.selectbox("Tüm Kategoriler",
                                     ["Tümü", "Süt Ürünleri", "Sebze & Meyve", "Et & Balık", "Temel Gıda"])
with col3:
    sort_by = st.selectbox("Sıralama", ["SKT (En Yakın Tarih)", "Ürün Adı (A-Z)", "Miktar"])

# --- MANUEL ÜRÜN EKLEME ALANI (EXPANDER) ---
with st.expander("+ Manuel Ürün Ekle"):
    with st.form("manual_add_form", clear_on_submit=True):
        f_name = st.text_input("Ürün Adı")
        f_qty = st.text_input("Miktar (Örn: 1 kg, 500 g)")
        f_cat = st.selectbox("Kategori", ["Süt Ürünleri", "Sebze & Meyve", "Et & Balık", "Temel Gıda"])
        f_date = st.date_input("Son Tüketim Tarihi (SKT)")

        submitted = st.form_submit_button("Ürünü Kaydet")
        if submitted and f_name:
            new_row = pd.DataFrame([{
                "Ürün Adı": f_name,
                "Miktar": f_qty,
                "Kategori": f_cat,
                "Ekleme Tarihi": pd.Timestamp.today().strftime("%Y-%m-%d"),
                "SKT": str(f_date),
                "Durum": "Taze"
            }])
            st.session_state.inventory = pd.concat([st.session_state.inventory, new_row], ignore_index=True)
            st.success(f"'{f_name}' envantere eklendi!")
            st.rerun()

# --- VERİ FİLTRELEME MANTIĞI ---
filtered_df = st.session_state.inventory.copy()

if search_query:
    filtered_df = filtered_df[filtered_df["Ürün Adı"].str.contains(search_query, case=False, na=False)]
if selected_category != "Tümü":
    filtered_df = filtered_df[filtered_df["Kategori"] == selected_category]

# --- TABLO GÖSTERİMİ ---
st.dataframe(filtered_df, use_container_width=True, hide_index=True)