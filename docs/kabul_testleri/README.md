# FridgeMind — Final kabul testleri (T01–T16)

**Tarih:** 29 Kasım 2026
**Kaynak:** `docs/FridgeMind_Final_Entegrasyon_El_Kitabi_V3.pdf`, "Final kabul testleri" (sayfa 24–25)
**Test edilen sürüm:** `main` @ `5d30252b`
**Koordinasyon:** 4. kişi (arayüz, entegrasyon ve analiz)

## Sonuç

15 testin hepsi geçti. T16'da kontrol edilebilir maddelerin hepsi tamam; **ekip onayı** 29 Kasım 2026'da alındı (aşağıdaki tablo).

| Test | Konu | Sonuç | Kontrol | Kanıt |
|---|---|---|---|---|
| T01 | Temiz kurulum | ✅ Sıfırdan sanal ortam (Python 3.12.4): `pip install -r requirements.txt`, `pip check` ve `compileall` hatasız; 210 test geçti | 1 | `ciktilar/T01_temiz_kurulum.txt` |
| T02 | Boş veritabanı | ✅ 4 sekme, istisna yok, boş mesajları doğru | 5 | `ciktilar/T02_T03_T04_arayuz.txt`, `ekran/T02_*` |
| T03 | Manuel CRUD | ✅ tomato eklendi (ID 1), aynı ID'de 3 → 5 güncellendi, silindi; tablo tutarlı | 3 | `ciktilar/T02_T03_T04_arayuz.txt`, `ekran/T03_*` |
| T04 | Geçersiz giriş | ✅ Boş isim, NaN, inf, negatif, metin miktar, yanlış birim, `2026-02-30`, `20261201` reddedildi; hiçbiri kaydedilmedi | 10 | `ciktilar/T02_T03_T04_arayuz.txt`, `ciktilar/T04_..._api.txt`, `ekran/T04_*` |
| T05 | Fotoğraf | ✅ JPG, PNG, WEBP: gerçek model `list[dict]` döndürdü; `confidence` 0–1; `detected_count` = kutu sayısı | 13 | `ciktilar/T05_T07_T08_T11_T12_arayuz.txt`, `ciktilar/T04_..._api.txt`, `ekran/T05_*` |
| T06 | Bozuk/eksik fotoğraf ve model | ✅ Bozuk fotoğraf, olmayan dosya, desteklenmeyen biçim ve model dosyası yokken açıklayıcı hata; uygulama çökmedi; manuel giriş çalıştı | 8 | `ciktilar/T06_arayuz.txt`, `ciktilar/T04_..._api.txt`, `ekran/T06_*` |
| T07 | Fotoğraf onayı | ✅ Yanlış tespit kaldırıldı, isim değiştirildi, birim litre yapılınca adet önerisi taşınmadı, miktar girildi; yalnız onaylı satır eklendi | 2 | `ciktilar/T05_T07_T08_T11_T12_arayuz.txt`, `ekran/T07_*` |
| T08 | Fotoğraf rerun | ✅ 4 widget değişikliğinde model 1 kez çalıştı; aynı oturumda ve yeni oturumda çift kayıt yok; toplu kayıt hatasında rollback | 6 | `ciktilar/T05_T07_T08_T11_T12_arayuz.txt`, `ciktilar/T04_..._api.txt`, `ekran/T08_*` |
| T09 | Envanter → tarif | ✅ egg ve tomato gerçek DB'den; Eggs with Tomato 1.0, Menemen 2/3 (eksik pepper), Omelette 1/2 | 4 | `ciktilar/T04_..._api.txt` |
| T10 | Geçmiş stok | ✅ Tarihi geçmiş egg tarifte sayılmadı; bugün ve +3 gün uyarıda, +4 değil; tarihsiz ayrı | 4 | `ciktilar/T04_..._api.txt` |
| T11 | Tüketim | ✅ 10 egg − 3 = 7; `used` olayı `quantity=3` | 3 | `ciktilar/T05_T07_T08_T11_T12_arayuz.txt`, `ekran/T11_*` |
| T12 | İsraf | ✅ 2 l milk − 0.5 l `expired` = 1.5 l; neden doğru; grafikte "Tarihi geçti" | 4 | `ciktilar/T05_T07_T08_T11_T12_arayuz.txt`, `ekran/T12_*` |
| T13 | Fazla stok / rollback | ✅ Stoktan fazla tüketim ve israf reddedildi; olay yazma hatasında stok değişmedi | 3 | `ciktilar/T04_..._api.txt` |
| T14 | Birimler | ✅ 1 l + 500 ml ayrı toplam (1501 yok); top 5 birim bazında (g ve kg ayrı); dönemsel grafik yalnız seçili birimi çiziyor | 4 | `ciktilar/T04_..._api.txt` |
| T15 | Silme ve migration | ✅ Silinen malzemenin olayı korundu (`ingredient_id` NULL, isim kaldı); eski `events` aktarımı iki kez çalışınca çift kayıt yok | 2 | `ciktilar/T04_..._api.txt` |
| T16 | Son kontrol | ✅ Model dosyası erişilebilir (5.5 MB); `git status` temiz; çakışma yok; 4 feature branch `main`'de; `pytest -v` 210 geçti; `streamlit run app.py` açık. ✅ Ekip onayı alındı | — | `ciktilar/T16_kontrol.txt`, `ciktilar/T04_..._api.txt` |

`ciktilar/T04_..._api.txt` = `ciktilar/T04_T05_T06_T08_T09_T10_T13_T14_T15_T16_api.txt`

## Nasıl yapıldı

- **Ortam:** `main`'in geçici bir kopyası (`git worktree`), boş veritabanı, gerçek YOLO modeli. Geliştiricinin kendi veritabanı kullanılmadı.
- **Arayüz testleri** (T02–T08, T11, T12): uygulama `streamlit run app.py --server.port 8502` ile açıldı; Playwright ile Chrome'da gerçek bir kullanıcı gibi tıklama, yazma ve seçim yapıldı. Her adımın sonucu ayrıca veritabanından okunarak doğrulandı. Ekran görüntüleri `ekran/` klasöründe.
- **Veri ve kural testleri** (T04, T05, T06, T08, T09, T10, T13, T14, T15, T16): `scriptler/harness.py` gerçek modülleri her test için ayrı bir geçici veritabanıyla çağırır. Model çağrı sayısı (T08) ve "model dosyası yok" durumu (T06) Streamlit'in test aracıyla (AppTest) ölçüldü; ikincisi için model dosyası silinmiş ayrı bir kopya kullanıldı. Veritabanı hataları (T08, T13) SQLite tetikleyicisiyle (trigger) bilerek oluşturuldu.
- **Temiz kurulum** (T01): yeni bir sanal ortama `requirements.txt` sıfırdan kuruldu, ardından `pip check`, `compileall` ve tüm testler çalıştırıldı.
- **Test fotoğrafları:** veri setinin test fotoğraflarından `1zrq63y1n3151_jpg.rf.b48d2bfa3da42dc445786f58f1c54d21.jpg`; PNG ve WEBP hâlleri Pillow ile bu dosyadan üretildi. Bozuk fotoğraf, içinde resim olmayan bir `.jpg` dosyası.

Çıktılardaki geçici klasör yolları `<kabul_klasörü>` ve `<model_dosyası_silinmiş_kopya>` ile değiştirildi.

### Script yeniden çalıştırmaları

İki yerde script'in kendisi ilk denemede hata verdi; uygulama hatası değildi, script düzeltilip yeniden çalıştırıldı ve sonuçlar ikinci çalıştırmadandır:
- T11/T12 (arayüz): envanter seçiminden sonra sayfa yenilenirken alana yazılmaya çalışıldı; beklemeler artırıldı (`scriptler/ui_part3.py`).
- `harness.py`: AppTest dosya yolu ve Türkçe birim etiketi ("litre") düzeltildi.

## Bulgular

Testi düşürmeyen ama düzeltilmesi önerilen noktalar:
- ~~**Bozuk fotoğraf mesajı (T06):** hatanın bir kısmı İngilizce ("The selected file is not a valid image.", 1. kişinin modülünden). Altındaki bilgi kutusu "Görüntü tanıma kullanılamıyor" diyor; oysa sorun fotoğrafta, görüntü tanıma çalışıyor. Kullanıcıyı yanıltabilir.~~ **Düzeltildi:** bozuk dosyada artık "Bu dosya geçerli bir resim değil. Lütfen başka bir fotoğraf seçin." uyarısı çıkıyor; model yokken "Görüntü tanıma modeli bulunamadı" mesajı. Gerçek modülle yeniden denendi: `ciktilar/T06_yeni_mesaj.txt`, `ekran/T06_bozuk_foto_yeni_mesaj.png` (rapor notları §13).
- **WEBP (T05):** aynı fotoğraf WEBP'ye çevrilince model biraz farklı sonuç verdi (milk 2 yerine 3). Kayıplı sıkıştırmanın resmi değiştirmesinden kaynaklanıyor; hata değil.

## Yeniden çalıştırma

Script'ler bir çalışma klasörü (`<K>`) bekler: `<K>/repo` (`main`'in bir kopyası), `<K>/img` (`foto.jpg`, `foto.png`, `foto.webp`, `bozuk.jpg`) ve `<K>/ekran`.

```bash
git worktree add --detach <K>/repo main
# arayüz testleri için uygulama:
(cd <K>/repo && python -m streamlit run app.py --server.port 8502 --server.headless true) &
pip install playwright            # Chrome'u kullanır, tarayıcı indirmez
python scriptler/ui_part1.py <K>  # T02, T03, T04 (boş veritabanıyla başlamalı)
python scriptler/ui_part2.py <K>  # T05, T07, T08, T11, T12
python scriptler/ui_t06.py <K>    # T06 (arayüz, ilk çalıştırma)
python scriptler/ui_t06b.py <K>   # T06 (düzeltilmiş mesaj)
python scriptler/harness.py <K>   # veri ve kural testleri
```

## Ekip onayı

| Kişi | Rol | Onay | Tarih |
|---|---|---|---|
| 1. kişi | Görüntü tanıma | ☑ | 29 Kasım 2026 |
| 2. kişi | Envanter | ☑ | 29 Kasım 2026 |
| 3. kişi | Tarif motoru | ☑ | 29 Kasım 2026 |
| 4. kişi | Arayüz ve analiz | ☑ | 29 Kasım 2026 |

Onaylar ekip üyeleri tarafından 4. kişiye bildirildi; dosyada çakışma olmaması için tablo 4. kişi tarafından işaretlendi.
