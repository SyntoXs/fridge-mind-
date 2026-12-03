# Yapay zekâ kullanım beyanı — 4. kişi (arayüz, entegrasyon ve analiz)

**Hazırlayan:** Murat Eren YUR (4. kişi)
**Tarih:** 3 Aralık 2026

Hocamızın izniyle (yapay zekâ kullanılabilir, ama işin tamamı ona yaptırılmamalı; rapor kullanılan yerleri göstermeli) bu belge, 4. kişinin bölümünde yapay zekânın nerede ve nasıl kullanıldığını anlatır. Diğer ekip üyeleri kendi kullanımlarını en alttaki bölüme ayrıca yazar.

## Kullanılan araç

**Claude Code** (Anthropic): terminalde çalışan bir kodlama asistanı. Proje klasöründe dosyaları okuyabiliyor ve düzenleyebiliyor, testleri çalıştırabiliyor, uygulamayı tarayıcıda açıp deneyebiliyor ve git işlemleri yapabiliyor. Asistanın yazdığı commit'lerin sonunda `Co-Authored-By: Claude` satırı var. 4. kişinin 150 commit'inin 146'sında bu satır bulunuyor (git geçmişinde herkes görebilir).

## Nerede kullanıldı

| Alan | Yapay zekânın yaptığı | Benim yaptığım | Nasıl doğrulandı |
|---|---|---|---|
| Arayüz kodu (`app.py`) | Ekranların, onay formunun, pişirme penceresinin, profil ve karşılama ekranlarının kodunun büyük kısmını yazdı | Ne yapılacağını ve önceliği belirledim, her ekranı uygulamada açıp denedim, değişiklikleri onayladım ya da geri çevirdim | Otomatik arayüz testleri (AppTest) ve tarayıcıda deneme |
| Modüllerim (`analytics.py`, `preferences.py`, `history.py`, `receipt_reader.py`, `translations.py`; `preferences.py` ve `history.py` sonradan 3. kişiye devredildi, bkz. rapor notları §69) | Kodun büyük kısmını yazdı ve kitapçıktaki kurallara uyarladı | Kuralları belirledim ve onayladım (birimlerin toplanmaması, kullanıcı onayı, alerji güvenliği, adın kaydedilmemesi) | Birim testleri |
| Testler | Testlerin büyük kısmını yazdı; bulunan her hata için önce onu yakalayan bir test ekledi | Test sonuçlarını takip ettim | `python -m pytest`: 517 testin hepsi geçiyor |
| Sayfa kontrolleri ve hata bulma | Her sayfayı uygulamanın ayrı bir kopyasında tarayıcıda otomatik denedi; bulduğu hataları raporladı ve düzeltti (ör. tüketimden sonra formda eski miktarın kalması) | Hangi sayfanın kontrol edileceğini ben istedim; düzeltmeleri kendi uygulamamda denedim | Testler ve tarayıcıda yeniden deneme |
| Entegrasyon ve ortam | Branch'leri birleştirmede, sürüm çakışmalarını (Pillow, watchdog, opencv) çözmede ve README'yi yazmada yardım etti | Birleştirmeyi ve GitHub'a göndermeyi ben istedim; ekip arkadaşlarıyla koordinasyonu ben yaptım | Depo sıfırdan kurulup testler çalıştırıldı |
| Tasarım | Renk, yazı tipi ve karşılama ekranı için deneme sürümleri hazırladı | Seçenekler arasından seçimi ben yaptım ("Sıcak mutfak" teması, Fraunces başlıklar); profilin her açılışta sorulmasını ve kişi sayısı yerine alerjilerin sorulmasını ben istedim | Tarayıcıda açık ve koyu modda deneme |
| Belgeler | `docs/rapor_notlari.md` bölümlerini, README eklerini, sunum slaytlarını ve çalışma notlarını yazdı | İçeriği okudum, eksik ya da yanlış gördüğüm yerleri düzelttirdim | Belgelerdeki sayılar testlerle ve git geçmişiyle karşılaştırıldı |

## Yapay zekânın hataları ve düzeltilmesi

Asistanın önerileri her zaman doğru değildi; bu yüzden her değişiklik test edildi ve uygulamada denendi. Örnekler:

- Bir güncellemeden sonra "sayfayı yenilemen yeterli" dedi, ama uygulama yeniden başlatılmadığı için açılırken hata verdi. Sorun fark edilince uygulama yeniden başlatıldı ve bundan sonra her modül değişikliğinde yeniden başlatma kuralı uygulandı.
- Profil sayfasında en çok pişirilen tarifin adı kartta kesiliyordu ("Menem…"). Tarayıcı kontrolünde görüldü ve düzeltildi.
- Karşılama ekranındaki kartların hizası bozuktu; benim fark etmemle düzeltildi.

## Kendi sorumluluğum

Görevlerin tanımı, hangi işin ne zaman yapılacağı, tasarım ve davranış kararları, ekip koordinasyonu ve sonuçların doğruluğunun kontrolü benim sorumluluğumdadır. Yapay zekâ kodu yazmada ve kontrol etmede bir araç olarak kullanıldı; uygulamanın nasıl çalıştığını ve kararların nedenlerini sunumda kendim anlatıyorum.

## Diğer ekip üyeleri

Her ekip üyesi kendi bölümünde yapay zekâ kullandıysa nerede ve nasıl kullandığını buraya ya da kendi belgesine yazar.

- 1. kişi (görüntü tanıma): [kendi beyanı]
- 2. kişi (envanter): [kendi beyanı]
- 3. kişi (tarif motoru; devraldığı `history.py` ve `preferences.py`'de yapacağı değişiklikler dahil): [kendi beyanı]
