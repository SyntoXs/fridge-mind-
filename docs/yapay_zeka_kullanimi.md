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

- 1. kişi (görüntü tanıma): Beyanı aşağıda yer almaktadır.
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



## 1. kişi (Machine Learning, Computer Vision ve görüntü tanıma)

**Hazırlayan:** Ece ALANKAYA (1. kişi)
**Tarih:** 4 Aralık 2026

1. kişinin sorumluluğunda `image_recognition.py`, `ingredient_counter.py`, `ingredient_filter.py` modülleri, nitelikli veri setlerinin araştırılması ve hazırlanması, YOLO11n modelinin eğitilmesi, makine öğrenmesi performans analizleri, veri görselleştirme ve görüntü tanıma modülünün entegrasyona hazırlanması bulunmaktadır.

### Kullanılan yapay zekâ aracı

**ChatGPT (OpenAI):** Teknik araştırma, Python kod geliştirme, hata ayıklama, model eğitiminin planlanması, performans analizi, test hazırlama ve dokümantasyon süreçlerinde yardımcı araç olarak kullanıldı. Proje geliştirme sürecinde başka bir üretken yapay zekâ aracı kullanılmadı.

Geliştirme süreci boyunca yapay zekâya yapılacak işlemler, araştırılacak konular, karşılaştırılacak sonuçlar ve geliştirme hedefleri tarafımdan belirtildi. Süreç, yapay zekânın bağımsız kararlarıyla değil, benim yönlendirmelerim, araştırmalarım ve kontrollerim doğrultusunda ilerledi.

### Bireysel öğrenme ve teknik araştırma

Proje sürecinde yalnızca üretken yapay zekâdan yararlanmadım. YouTube üzerindeki eğitim videoları aracılığıyla YOLO nesne tespit modeli, veri etiketleme, bounding box, model eğitimi, fine-tuning ve tahmin süreçleri üzerine bireysel öğrenme gerçekleştirdim.

Machine Learning ve Computer Vision alanlarında araştırmalar yaparak öğrendiğim bilgileri FridgeMind projesinin gereksinimlerine uyarladım. Yapay zekâyı bu öğrenme sürecini desteklemek, teknik problemleri çözmek ve belirlediğim geliştirme hedeflerini uygulamak amacıyla kullandım.

### Nerede kullanıldı

| Alan | Yapay zekânın yaptığı | Benim yaptığım | Nasıl doğrulandı |
|---|---|---|---|
| Teknik araştırma ve bireysel öğrenme | YOLO, nesne tespiti ve makine öğrenmesi kavramlarının açıklanmasına yardımcı oldu. | YouTube eğitimleri üzerinden YOLO'yu öğrendim, teknik araştırmalar yaptım ve öğrendiğim bilgileri projeye uyarladım. | Öğrenilen yöntemler gerçek model eğitiminde ve tahmin işlemlerinde uygulandı. |
| Veri seti araştırması ve seçimi | Veri seti değerlendirme kriterleri ve uygun veri kaynakları konusunda öneriler sundu. | Projeye uygun, nitelikli ve etiketlenmiş veri setlerini araştırdım. Görüntü kalitesi, sınıf çeşitliliği ve proje gereksinimlerine uygunluk açısından değerlendirmeler yaptım. | Görüntüler, etiketler ve sınıf dağılımları incelendi. |
| Veri etiği, telif hakları ve lisanslama | Veri seti lisansları ve kullanım koşulları hakkında açıklamalar sundu. | Kullanılan veri setlerinin lisanslarını ve kullanım haklarını araştırdım. Veri sahiplerinin fikrî mülkiyet haklarına, telif haklarına ve akademik etik ilkelerine dikkat ettim. | Veri setlerinin kaynakları ve yayımlanan lisans bilgileri incelendi. |
| Veri seti hazırlama | Veri setlerinin birleştirilmesi, sınıf dağılımlarının hesaplanması ve düzenlenmesi için Python kodları hazırlamada yardımcı oldu. | Veri setlerini seçtim, dosyaları kendi bilgisayarımda düzenledim, sınıf dengesizliğini değerlendirdim ve veri setinin geliştirilmesi sürecini yönettim. | Görüntü ve etiket sayıları, sınıf dağılımları ve YAML dosyaları kontrol edildi. |
| Machine Learning ve model eğitimi | YOLO11n eğitim komutları, hiperparametreler ve fine-tuning konusunda teknik destek sağladı. | V1 ve V2 modellerini kendi bilgisayarımda eğittim, eğitim süreçlerini takip ettim ve model ağırlıklarını kontrol ettim. | Eğitim kayıtları, `results.csv` dosyaları ve model ağırlıkları incelendi. |
| Model iyileştirme | Sınıf dengesizliği ve düşük performans gösteren sınıfların değerlendirilmesine yardımcı oldu. | İlk modelin sonuçlarını inceledim, veri setinin geliştirilmesi ve ikinci modelin eğitilmesi sürecini yönettim. | V1 ve V2 modellerinin eğitim ve test sonuçları karşılaştırıldı. |
| Model performans analizi | Precision, recall, mAP50, mAP50-95 ve confusion matrix sonuçlarının yorumlanmasına yardımcı oldu. | İki modeli ortak test veri setinde değerlendirdim, performans farklılıklarını inceledim ve final modelinin seçiminde bu sonuçları dikkate aldım. | 348 görüntü ve 1.076 etiketli nesne içeren ortak test veri seti kullanıldı. |
| Python ile veri analizi ve görselleştirme | Grafiklerin oluşturulması için Python kodları hazırladı ve teknik düzenlemelerde yardımcı oldu. | Model sonuçlarının Python ile analiz edilmesi ve grafikleştirilmesi fikri bana aittir. Hangi metriklerin karşılaştırılacağına, hangi grafiklerin hazırlanacağına ve grafiklerin nasıl sunulacağına ben karar verdim. Yapay zekâyı bu kararlar doğrultusunda yönlendirdim. | Grafiklerdeki değerler gerçek eğitim kayıtları, sınıf dağılımları ve model test sonuçlarıyla karşılaştırıldı. |
| Görüntü tanıma (`image_recognition.py`) | Python kodlarının geliştirilmesinde, YOLO entegrasyonunda, lazy loading, caching, thread safety ve hata yönetimi mekanizmalarında yardımcı oldu. | Modülün geliştirme sürecini yönlendirdim, önerilen kodları kendi geliştirme ortamımda uyguladım ve çalıştırarak sonuçlarını kontrol ettim. | Birim testleri ve gerçek modelle yapılan görüntü tespit testleri. |
| Malzeme sayma (`ingredient_counter.py`) | Bounding box doğrulama, IoU hesaplama, tekrar eden tespitlerin kaldırılması ve gruplandırma kodlarının hazırlanmasına yardımcı oldu. | Sayma ve gruplandırma mantığını inceledim, farklı senaryoları çalıştırdım ve sonuçları değerlendirdim. | Geçersiz koordinat, örtüşen kutu, tekrar eden tespit ve güven skoru testleri. |
| Malzeme filtreleme (`ingredient_filter.py`) | Desteklenen ve desteklenmeyen malzemelerin ayrılması için kod geliştirmeye yardımcı oldu. | Desteklenen malzeme sınıflarını ve filtreleme sonuçlarını kontrol ettim. | Filtreleme modülünün birim testleri. |
| Yazılım testleri | Birim testlerinin hazırlanmasında, sınır durumlarının belirlenmesinde ve hata ayıklamada yardımcı oldu. | Testleri kendi bilgisayarımda çalıştırdım, hata çıktılarını inceledim ve düzeltmelerden sonra yeniden test ettim. | Computer Vision modüllerine ait 37 birim testi başarıyla geçti. |
| Demo görüntüleri ve gerçek model testleri | Görüntü formatlarının dönüştürülmesi ve bounding box sonuçlarının oluşturulması için Python kodları hazırladı. | Demo görüntülerini hazırladım, JPG, PNG ve WEBP formatlarında test dosyaları oluşturdum. Gerçek model üzerinde tahminler gerçekleştirdim ve başarılı veya hatalı tespitleri görsel olarak değerlendirdim. | Gerçek model çıktıları, güven skorları ve bounding box görselleri incelendi. |
| Entegrasyon ve GitHub | Entegrasyon adımlarının planlanması, Git komutlarının hazırlanması ve teknik sorunların çözülmesinde yardımcı oldu. | Kendi branch'imde geliştirme yaptım, terminal komutlarını kendim çalıştırdım, commit ve push işlemlerini gerçekleştirdim ve ekip arkadaşlarımla koordinasyon sağladım. | Git geçmişi, modül testleri ve entegrasyon kontrolleri. |
| Dokümantasyon ve sunum | Teknik dokümanlar, entegrasyon rehberleri, grafik kodları, illüstrasyonlar ve sunum içerikleri hazırlamada yardımcı oldu. | Sunumun içeriğini, anlatım sırasını, kullanılacak grafikleri ve görselleri belirledim. Önerileri değerlendirdim, uygun bulmadığım tasarımları reddettim ve gerekli düzenlemeleri istedim. | Sunumdaki teknik bilgiler gerçek kodlar, eğitim çıktıları ve test sonuçlarıyla karşılaştırıldı. |

### Machine Learning ve Python ile veri görselleştirme çalışmaları

Projenin görüntü tanıma bölümü yalnızca hazır bir yapay zekâ modelinin kullanılmasıyla sınırlı değildir. Projeye özel veri seti hazırlanmış, YOLO11n modeli iki farklı aşamada eğitilmiş ve elde edilen sonuçlar karşılaştırmalı olarak değerlendirilmiştir.

V1 modelinin eğitimi yaklaşık 21 saat 53 dakika, V2 modelinin fine-tuning süreci ise yaklaşık 9 saat 20 dakika sürmüştür. Her iki eğitim de kendi bilgisayarımda gerçekleştirilmiştir.

Model performansının yalnızca sayısal çıktılarla değil, Python ile hazırlanan grafiklerle de analiz edilmesi fikri tarafıma aittir. Bu kapsamda aşağıdaki analizlerin yapılmasını ben belirledim:

- Veri seti sınıf dağılımlarının karşılaştırılması.
- Eğitim ve doğrulama süreçlerinin loss grafikleri.
- V1 ve V2 modellerinin performans karşılaştırması.
- Precision, recall, mAP50 ve mAP50-95 analizi.
- Sınıf bazlı Average Precision (AP50) analizi.
- Confusion matrix analizi.
- Gerçek görüntüler üzerinde bounding box sonuçlarının değerlendirilmesi.

Yapay zekâ, bu analizlerin gerçekleştirilmesi için gerekli Python kodlarının hazırlanmasında yardımcı oldu. Analizlerin amacı, kullanılacak gerçek veriler, karşılaştırma kriterleri ve sunum biçimi benim yönlendirmelerim doğrultusunda belirlendi.

Grafiklerde yapay zekâ tarafından üretilmiş varsayımsal performans değerleri yerine gerçek model eğitimlerinden ve testlerinden elde edilen veriler kullanıldı.

### Veri etiği, lisanslama ve akademik sorumluluk

Veri seti araştırmalarında yalnızca görüntü sayısına değil, verinin niteliğine, etiketlerin uygunluğuna, sınıf çeşitliliğine ve kullanım koşullarına da dikkat ettim.

Veri setlerinin lisanslarını, kaynaklarını ve kullanım haklarını araştırmayı geliştirme sürecinin bir parçası olarak ele aldım. Veri sahiplerinin telif ve fikrî mülkiyet haklarına saygı gösterilmesi, akademik etik ilkelerinin korunması ve kullanılan verilerin kaynağının belirlenebilir olması benim önem verdiğim konulardır.

Veri seti seçiminde teknik uygunluğun yanında hukuki ve etik kullanım koşullarını da göz önünde bulundurdum. Bu konulardaki araştırma ve değerlendirme sorumluluğunu üstlendim.

### Yapay zekânın önerilerinin kontrol edilmesi ve düzeltilmesi

Yapay zekânın önerileri doğrudan doğru kabul edilmedi. Geliştirme sürecinde önerilen kodlar, komutlar ve teknik açıklamalar tarafımdan sorgulandı ve gerçek çalışma ortamında kontrol edildi.

- V1 ve V2 modellerinin farklı doğrulama veri setlerindeki sonuçlarının doğrudan karşılaştırılmasının yanıltıcı olabileceği belirlendi. Bu nedenle iki model ortak test veri setinde değerlendirildi.
- Confidence değerinin genel model doğruluğu anlamına gelmediği dikkate alındı. Performans metrikleri birbirinden ayrı olarak değerlendirildi.
- Windows ortamında Türkçe karakter içeren dosya yollarıyla ilgili görüntü okuma sorunları gerçek testlerle incelendi ve çözüm önerileri ekip arkadaşlarımla paylaşıldı.
- Manuel model testlerinin otomatik test toplama sürecinde yan etki oluşturabilmesi nedeniyle dosya yapısı düzenlendi ve testler yeniden çalıştırıldı.
- Yapay zekâ tarafından önerilen grafikler, görseller ve sunum tasarımları değerlendirildi. Projenin gereksinimlerine uygun olmayan öneriler reddedildi veya yeniden düzenlenmesi istendi.
- Modelin başarısız olduğu örnekler gizlenmedi. Yanlış pozitif tahminler, eksik tespitler ve düşük performans gösteren sınıflar da değerlendirildi.

### Teknik referanslar ve ek öğrenme kaynakları

**YouTube eğitimleri**

- Roboflow – YOLOv11: How to Train for Object Detection on a Custom Dataset
  https://www.youtube.com/watch?v=etjkjZoG2F0

- Nicolai Nielsen – YOLO11: Train on Custom Dataset
  https://www.youtube.com/watch?v=ZLegjS9aPSY

**Resmî teknik dokümantasyon**

- Ultralytics – YOLO11 Documentation
  https://docs.ultralytics.com/models/yolo11

- Ultralytics – YOLO Performance Metrics
  https://docs.ultralytics.com/guides/yolo-performance-metrics

**Teknik blog yazıları**

- Roboflow – How to Train a YOLOv11 Object Detection Model on a Custom Dataset
  https://roboflow.com/blog/yolov11-how-to-train-custom-data

- Roboflow – YOLO Object Detection
  https://roboflow.com/blog/yolo-object-detection

Bu kaynaklar YOLO mimarisi, özel veri setiyle model eğitimi, nesne tespiti ve model performans değerlendirmesi konularıyla ilgili teknik referanslar ve ek öğrenme kaynaklarıdır.

### Kendi sorumluluğum

Projenin Computer Vision ve Machine Learning bölümünün araştırılması, planlanması, geliştirilmesi, model eğitimlerinin gerçekleştirilmesi, test edilmesi ve sonuçlarının değerlendirilmesi benim sorumluluğumdadır.

Yapay zekâyı yalnızca kod üreten bir araç olarak değil, teknik öğrenme, araştırma, problem çözme ve geliştirme süreçlerinde etkileşimli bir yardımcı olarak kullandım.

Geliştirme sürecinde yapay zekâyı ben yönlendirdim. Hangi problemin çözüleceğine, hangi analizin yapılacağına, hangi sonuçların karşılaştırılacağına ve önerilerin uygulanıp uygulanmayacağına ben karar verdim.

Model eğitimlerini, Python kodlarının çalıştırılmasını, performans analizlerini, yazılım testlerini ve GitHub işlemlerini kendi bilgisayarımda gerçekleştirdim.

Modelin sınırlılıklarını da değerlendirdim. Bazı malzeme sınıflarındaki düşük tespit performansı ve yanlış pozitif tahminler nedeniyle sonuçların kullanıcı onayından geçirilmesinin önemini dikkate aldım.

Yapay zekâ geliştirme sürecinde destek sağlayan bir araçtır. Teknik kararların, uygulanan yöntemlerin ve elde edilen sonuçların sorumluluğu bana aittir. Geliştirdiğim modüllerin çalışma mantığını, model eğitim sürecini, performans analizlerini ve teknik kararların nedenlerini sunumda kendim açıklıyorum.
