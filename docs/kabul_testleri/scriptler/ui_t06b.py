import sys; sys.path.insert(0, sys.argv[1]); K=sys.argv[1]
from ui_lib import *; setup(K)
from playwright.sync_api import sync_playwright
res=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome", headless=True); pg=open_app(b)
    tab(pg,0); pg.set_input_files('[data-testid="stFileUploader"] input[type="file"]', f"{K}/img/bozuk.jpg"); wait(pg,1500)
    pg.get_by_role("button", name="Tespit et").click(); wait(pg,4000)
    w=alerts(pg,"Warning"); e=alerts(pg,"Error"); i=alerts(pg,"Info")
    pg.screenshot(path=f"{K}/ekran/T06_bozuk_foto_yeni_mesaj.png")
    check(res,"T06","bozuk dosyada 'başka fotoğraf seçin' uyarısı", any("geçerli bir resim değil" in x for x in w), f"uyarı={w}")
    check(res,"T06","teknik hata adı ve İngilizce metin yok", not any("ValueError" in x or "not a valid" in x for x in w+e), f"hata={e}")
    check(res,"T06","'görüntü tanıma kullanılamıyor' yazmıyor", not any("kullanılamıyor" in x for x in i), f"bilgi={i}")
    manual_add(pg,"flour",1,"kilogram")
    check(res,"T06","manuel ekleme çalıştı", q("select name from ingredients")==[{"name":"flour"}])
    b.close()
print("ÖZET:", sum(r[2] for r in res), "/", len(res))
