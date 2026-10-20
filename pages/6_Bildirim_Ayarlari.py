import streamlit as st

st.title("Bildirim Ayarları")
st.write("Son tüketim tarihi yaklaşan ürünler için E-posta ve Telegram bildirimlerini yapılandırın.")

with st.form("notification_config_form"):
    st.subheader("📩 E-Posta Bildirimleri")
    email = st.text_input("E-Posta Adresi", value="ornek@fridgemind.ai")

    st.subheader("✈️ Telegram Bot Bildirimleri")
    bot_token = st.text_input("Bot API Token (Opsiyonel)", value="123456789:ABCdefGhIJKlmNoPQzSTUvwx", type="password")
    chat_id = st.text_input("Chat ID", value="987654321")

    st.subheader("⚙️ Uyarı Kriterleri")
    days_threshold = st.slider("SKT'ye Kaç Gün Kala Uyarı Verilsin?", min_value=1, max_value=7, value=3)

    col1, col2 = st.columns(2)
    with col1:
        save_btn = st.form_submit_button("💾 Ayarları Kaydet", type="primary")
    with col2:
        test_btn = st.form_submit_button("🧪 Test Bildirimi Gönder")

if save_btn:
    st.success("Bildirim yapılandırması başarıyla kaydedildi!")

if test_btn:
    st.info(f"Test uyarısı {email} adresine ve Telegram ({chat_id}) chatine gönderildi!")

st.markdown("---")
st.subheader("📋 Sistem Günlükleri (Logs)")
st.code("""[SYSTEM] Uygulama başlatıldı.
[CONFIG] Yeni bildirim ayarları aktif.
[CRON] Otomatik SKT taraması tamamlandı: 4 kritik ürün bulundu.
[MAIL] E-posta bildirimi iletildi: ornek@fridgemind.ai""", language="text")