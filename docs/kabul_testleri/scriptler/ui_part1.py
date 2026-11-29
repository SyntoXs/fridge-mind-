import sys; sys.path.insert(0, sys.argv[1]); K=sys.argv[1]
from ui_lib import *; setup(K)
from playwright.sync_api import sync_playwright
res=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome", headless=True); pg=open_app(b)
    # T02 boş DB
    tabs=pg.locator('[data-testid="stTab"]').count()
    infos=[]
    for i in range(4):
        tab(pg,i); infos+=alerts(pg,"Info"); pg.screenshot(path=f"{K}/ekran/T02_bos_sekme{i+1}.png")
    exc=pg.locator('[data-testid="stException"]').count()
    check(res,"T02","4 sekme var", tabs==4, f"sekme={tabs}")
    check(res,"T02","hiçbir sekmede istisna yok", exc==0, f"istisna={exc}")
    for m in ["Envanter boş","Öneri için önce envantere malzeme ekleyin","Henüz tüketim/israf kaydı yok"]:
        check(res,"T02",f"boş mesajı: {m}", any(m in x for x in infos))
    # T04 (arayüz) boş isim
    tab(pg,0); pg.locator('.st-key-manual_name input').fill("   ")
    pg.get_by_role("button", name="Ekle", exact=True).click(); wait(pg,2000)
    errs=alerts(pg,"Error"); pg.screenshot(path=f"{K}/ekran/T04_bos_isim.png")
    check(res,"T04","arayüzde boş isim reddedildi", any("boş" in e.lower() for e in errs) and q("select count(*) n from ingredients")[0]["n"]==0, f"hata={errs}")
    # T03 manuel CRUD
    manual_add(pg,"tomato",3)
    rows=q("select id,name,quantity,unit,source from ingredients")
    check(res,"T03","tomato eklendi", rows==[{"id":1,"name":"tomato","quantity":3.0,"unit":"piece","source":"manual"}], str(rows))
    tab(pg,1); pg.screenshot(path=f"{K}/ekran/T03_eklendi.png")
    qn=pg.locator('.st-key-edit_qty_1 input'); qn.fill("5"); qn.press("Tab"); wait(pg,800)
    pg.get_by_role("button", name="Güncelle").click(); wait(pg,2500)
    rows=q("select id,name,quantity from ingredients")
    check(res,"T03","güncelleme: aynı ID, miktar 5", rows==[{"id":1,"name":"tomato","quantity":5.0}], str(rows))
    tab(pg,1); pg.screenshot(path=f"{K}/ekran/T03_guncellendi.png")
    pg.get_by_role("button", name="Sil").click(); wait(pg,2500)
    rows=q("select * from ingredients"); tab(pg,1); infos=alerts(pg,"Info")
    pg.screenshot(path=f"{K}/ekran/T03_silindi.png")
    check(res,"T03","silindi, tablo boş mesajı", rows==[] and any("Envanter boş" in x for x in infos), str(rows))
    b.close()
print("ÖZET:", sum(r[2] for r in res), "/", len(res))
