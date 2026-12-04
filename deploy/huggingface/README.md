---
title: FridgeMind 2.0
emoji: 🥕
colorFrom: yellow
colorTo: red
sdk: docker
app_port: 7860
pinned: false
short_description: Akıllı mutfak asistanı (demo)
---

# FridgeMind 2.0 — çevrimiçi demo

Buzdolabı fotoğrafından malzemeleri tanıyan, envanteri tutan, eldeki malzemelere göre tarif öneren ve tüketim/israf analizi yapan bir Streamlit uygulaması. Dört kişilik bir ekip projesi.

- **Veri:** Uygulama her açılışta örnek verili bir demo veritabanıyla başlar. Yapılan değişiklikler Space yeniden başlayınca silinir; gerçek kullanıcı verisi yoktur.
- **Deneme dosyaları:** `demo/buzdolabi_ornek.jpg` (buzdolabı fotoğrafı) ve `demo/ornek_fis.png` (örnek market fişi) bu Space'in **Files** sekmesinden indirilip uygulamanın Fotoğraf sayfasına yüklenebilir.
- **İlk açılış:** Space bir süre kullanılmazsa uyur; ilk açılış ve ilk fotoğraf tespiti bir-iki dakika sürebilir.

Bu klasör, projenin deposundaki `python scripts/build_space.py` komutuyla hazırlanır; ayrıntılar deponun README'sindedir.
