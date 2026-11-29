import sys; sys.path.insert(0, sys.argv[1]); K=sys.argv[1]
from ui_lib import *; setup(K)
from playwright.sync_api import sync_playwright
res=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome", headless=True); pg=open_app(b)
    n_before=q("select count(*) n from ingredients")[0]["n"]
    tab(pg,0); pg.set_input_files('[data-testid="stFileUploader"] input[type="file"]', f"{K}/img/bozuk.jpg"); wait(pg,1500)
    pg.get_by_role("button", name="Tespit et").click(); wait(pg,4000)
    errs=alerts(pg,"Error"); infos=alerts(pg,"Info")
    pg.screenshot(path=f"{K}/ekran/T06_bozuk_foto.png", full_page=True)
    check(res,"T06","arayüz: bozuk fotoğrafta açıklayıcı hata", any("not a valid image" in e or "geçerli" in e for e in errs), f"hata={errs}")
    check(res,"T06","arayüz: manuel giriş yönlendirmesi", any("manuel" in i.lower() for i in infos), f"bilgi={infos[:1]}")
    manual_add(pg,"flour",1,"kilogram")
    check(res,"T06","arayüz: bozuk fotoğraftan sonra manuel ekleme çalıştı", q("select count(*) n from ingredients")[0]["n"]==n_before+1 and q("select unit from ingredients where name='flour'")==[{"unit":"kg"}])
    b.close()
print("ÖZET:", sum(r[2] for r in res), "/", len(res))
