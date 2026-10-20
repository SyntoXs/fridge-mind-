import streamlit as st

st.title("Akıllı Tarif Önerisi")
st.write("Dolabınızda mevcut olan ürünlere göre özel olarak eşleştirilen lezzetli yemekler.")

# Diyet Filtreleri
st.write("**DİYET FİLTRESİ:**")
f_col1, f_col2, f_col3, f_col4, f_col5 = st.columns(5)

diet_filter = "Tümü"
if f_col1.button("Tümü", type="primary"): diet_filter = "Tümü"
if f_col2.button("Vegan"): diet_filter = "Vegan"
if f_col3.button("Vejetaryen"): diet_filter = "Vejetaryen"
if f_col4.button("Glutensiz"): diet_filter = "Glutensiz"
if f_col5.button("Laktozsuz"): diet_filter = "Laktozsuz"

st.markdown("---")

# Tarif Kartları (Grid Yapısı)
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.caption("🟢 %50 Malzeme Eşleşmesi | ⏱️ 15 dk")
        st.subheader("Nefis Menemen")
        st.write("Domates ve biberleri soteleyin, çırpılmış yumurtaları ekleyip hafif sulu kalacak şekilde pişirin.")
        st.markdown("**Malzemeler:** `✓ Domates` `✓ Yumurta` `✕ Biber` `✕ Zeytinyağı`")
        if st.button("🍳 Pişirmeye Başla", key="menemen"):
            st.success("Menemen tarifi başlatıldı!")

    with st.container(border=True):
        st.caption("🟢 %50 Malzeme Eşleşmesi | ⏱️ 10 dk")
        st.subheader("Taze Sebze Salatası")
        st.write("Tüm taze sebzeleri doğrayın, zeytinyağı ve limon sosu ile harmanlayın.")
        st.markdown("**Malzemeler:** `✓ Domates` `✓ Salatalık` `✕ Zeytinyağı` `✕ Limon`")
        if st.button("🍳 Pişirmeye Başla", key="salata"):
            st.success("Salata tarifi başlatıldı!")

with col2:
    with st.container(border=True):
        st.caption("🟢 %75 Malzeme Eşleşmesi | ⏱️ 30 dk")
        st.subheader("Fırında Tavuklu Sebze Sote")
        st.write("Tavuk ve sebzeleri küp küp doğrayın. Baharatlayıp 180 derece fırında 25 dakika pişirin.")
        st.markdown("**Malzemeler:** `✓ Tavuk Göğsü` `✓ Domates` `✓ Salatalık` `✕ Zeytinyağı`")
        if st.button("🍳 Pişirmeye Başla", key="tavuk_sote"):
            st.success("Tavuk Sote tarifi başlatıldı!")

    with st.container(border=True):
        st.caption("🟡 %33 Malzeme Eşleşmesi | ⏱️ 5 dk")
        st.subheader("Pratik Yoğurtlu Kahvaltılık Kase")
        st.write("Süzme yoğurdu kaseye alın, taze meyve ve süzme bal ile tatlandırın.")
        st.markdown("**Malzemeler:** `✓ Yoğurt` `✕ Meyve` `✕ Bal`")
        if st.button("🍳 Pişirmeye Başla", key="yogurt_kase"):
            st.success("Yoğurt kasesi tarifi başlatıldı!")