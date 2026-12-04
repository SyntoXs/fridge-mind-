# Yapay zekâ kullanım beyanı — 4. kişi (arayüz, entegrasyon ve analiz)

**Hazırlayan:** Murat Eren YUR (4. kişi)
**Tarih:** 3 Aralık 2026

Hocamızın izniyle (yapay zekâ kullanılabilir, ama işin tamamı ona yaptırılmamalı; rapor kullanılan yerleri göstermeli) bu belge, 4. kişinin bölümünde yapay zekânın nerede ve nasıl kullanıldığını anlatır. Diğer ekip üyeleri kendi kullanımlarını en alttaki bölüme ayrıca yazar.

## Kullanılan araç

**Claude Code** (Anthropic): terminalde çalışan bir kodlama asistanı. Proje klasöründe dosyaları okuyabiliyor ve düzenleyebiliyor, testleri çalıştırabiliyor, uygulamayı tarayıcıda açıp deneyebiliyor ve git işlemleri yapabiliyor. Asistanın yazdığı commit'lerin sonunda `Co-Authored-By: Claude` satırı var. 4. kişinin 154 commit'inin 150'sinde (4 Aralık 2026) bu satır bulunuyor (git geçmişinde herkes görebilir).

## Nerede kullanıldı

| Alan | Yapay zekânın yaptığı | Benim yaptığım | Nasıl doğrulandı |
|---|---|---|---|
| Arayüz kodu (`app.py`) | Ekranların, onay formunun, pişirme penceresinin, profil ve karşılama ekranlarının kodunun büyük kısmını yazdı | Ne yapılacağını ve önceliği belirledim, her ekranı uygulamada açıp denedim, değişiklikleri onayladım ya da geri çevirdim | Otomatik arayüz testleri (AppTest) ve tarayıcıda deneme |
| Modüllerim (`analytics.py`, `preferences.py`, `history.py`, `receipt_reader.py`, `translations.py`; `preferences.py` ve `history.py` sonradan 3. kişiye devredildi, bkz. rapor notları §69) | Kodun büyük kısmını yazdı ve kitapçıktaki kurallara uyarladı | Kuralları belirledim ve onayladım (birimlerin toplanmaması, kullanıcı onayı, alerji güvenliği, adın kaydedilmemesi) | Birim testleri |
| Testler | Testlerin büyük kısmını yazdı; bulunan her hata için önce onu yakalayan bir test ekledi | Test sonuçlarını takip ettim | `python -m pytest`: 527 testin hepsi geçiyor |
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

## 3. kişi (tarif motoru, performans ölçümü, pişirme geçmişi ve tercih filtreleri)

**Hazırlayan:** Zeynep İclal ÜLPER (3. kişi)
**Tarih:** 4 Aralık 2026

3. kişinin sorumluluğunda `recipe_engine.py` (tarif sıralama), `benchmark.py` (performans ölçümü), tarif verisi ve 4. kişiden devralınan `history.py` ile `preferences.py` modülleri var. Kullanılan araç **Claude** (Anthropic).

| Alan | Yapay zekânın yaptığı | Benim yaptığım | Nasıl doğrulandı |
|---|---|---|---|
| Tarif sıralama (`recipe_engine.py`) | Kodun büyük kısmını yazdı | Sıralama kurallarını (eksik malzeme sayısı, öncelik puanı, hazırlık süresi, id) ve son kullanma tarihi bonusunu belirledim; sonuçları kontrol ettim | `tests/` altındaki birim testleri |
| Performans ölçümü (`benchmark.py`, `BENCHMARK.md`) | Döngü ve küme (set) karşılaştırmasını, `@timed` dekoratörünü ve `time.perf_counter()` ile 7 ölçümün medyanını kurmada yardım etti | Ölçümü kendi bilgisayarımda çalıştırdım ve çıktıyı kontrol ettim | Komutun tekrar çalıştırılması, sonuçların `BENCHMARK.md` ile karşılaştırılması |
| Belgeler (`RECIPE_ENGINE.md`, `SCORING.md`) | Metinleri taslak olarak yazdı | Okudum, depoya yükledim | Belgelerdeki kurallar kodla ve testlerle karşılaştırıldı |
| Devralınan modüller (`history.py`, `preferences.py`) | Modüllerin nasıl çalıştığını (tek işlemde pişirme ve geri alma, diyet düzeyleri, alerji filtresi) anlatmada yardım etti | Modülleri 4. kişiden devraldım, testlerini çalıştırdım, sunumda anlatacağım | `python -m pytest tests/test_history.py tests/test_preferences.py`: 96 test geçti |
| Sunum | Slaytları ve diyagramları (akış şeması, UML sınıf ve sıralama diyagramı, ER diyagramı) hazırladı | İçeriği ve kendi bölümümü okudum, kontrol ediyorum | Slayttaki bilgiler depodaki kodla karşılaştırıldı |

### Yapay zekânın hataları ve düzeltilmesi

- Yapay zekâ başta `history.py` ve `preferences.py` için sorumluluğu yanlış kişiye yazmıştı; depo ve arkadaşımın söylediği kontrol edilince düzeltildi.

### Kendi sorumluluğum

Kuralların ne olacağına, ölçüm sonuçlarının doğruluğuna ve sunumda anlatılacak içeriğe ben karar verdim ve kontrol ettim. Yapay zekâyı kod, belge ve slayt hazırlamada yardımcı araç olarak kullandım; modüllerin nasıl çalıştığını ve neden öyle tasarlandığını sunumda kendim anlatıyorum.
