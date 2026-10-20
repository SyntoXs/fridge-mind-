import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Sürdürülebilirlik & Karbon Analizi")
st.write("Gıda israfını önleyerek gezegene ve bütçenize sağladığınız fayda istatistikleri.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Aylık CO2 Tasarrufu (kg)")
    months_data = pd.DataFrame({
        "Ay": ["Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim"],
        "Önlenen CO2 Salınımı (kg)": [12, 19, 15, 26, 22, 34]
    })
    fig_line = px.line(
        months_data,
        x="Ay",
        y="Önlenen CO2 Salınımı (kg)",
        markers=True,
        line_shape="spline"
    )
    fig_line.update_traces(line_color="#10b981")
    st.plotly_chart(fig_line, use_container_width=True)

with col2:
    st.subheader("🍕 Kategori Bazlı Gıda Kullanım Dağılımı")
    category_data = pd.DataFrame({
        "Kategori": ["Süt Ürünleri", "Sebze & Meyve", "Et & Balık", "Temel Gıda", "Diğer"],
        "Miktar": [35, 40, 15, 8, 2]
    })
    fig_donut = px.pie(
        category_data,
        names="Kategori",
        values="Miktar",
        hole=0.5,
        color_discrete_sequence=["#10b981", "#059669", "#0284c7", "#f59e0b", "#64748b"]
    )
    st.plotly_chart(fig_donut, use_container_width=True)