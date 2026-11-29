import sys; sys.path.insert(0, sys.argv[1]); K=sys.argv[1]
from ui_lib import *; setup(K)
from playwright.sync_api import sync_playwright
res=[]
def upload_detect(pg, f):
    tab(pg,0)
    pg.set_input_files('[data-testid="stFileUploader"] input[type="file"]', f); wait(pg,1500)
    pg.get_by_role("button", name="Tespit et").click()
    pg.wait_for_selector('text=Tespit edilen malzemeler', timeout=120000); wait(pg,2000)
    return [x.input_value() for x in pg.locator('[data-testid="stTextInput"] input').all() if x.input_value()]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome", headless=True)
    # T05: üç biçim
    for ext in ("jpg","png","webp"):
        pg=open_app(b); names=upload_detect(pg, f"{K}/img/foto.{ext}")
        caps=[c for c in pg.locator('[data-testid="stCaptionContainer"]').all_inner_texts() if "%" in c]
        pg.screenshot(path=f"{K}/ekran/T05_{ext}.png", full_page=True)
        check(res,"T05",f"{ext.upper()} tespit edildi", "milk" in names and "egg" in names, f"isimler={names[:2]} | {caps}")
        pg.close()
    n0=q("select count(*) n from ingredients")[0]["n"]
    check(res,"T05","onaylanmadan hiçbir şey kaydedilmedi", n0==0, f"malzeme={n0}")
    # T07: onay formu
    pg=open_app(b); upload_detect(pg, f"{K}/img/foto.jpg")
    names=pg.locator('[data-testid="stTextInput"] input')
    names.nth(0).fill("yogurt"); names.nth(0).press("Tab"); wait(pg)            # yanlış isim düzeltildi
    pg.locator('[data-testid="stSelectbox"]').nth(0).click(); wait(pg,400)
    pg.get_by_role("option", name="litre", exact=True).click(); wait(pg)
    qty=pg.locator('[data-testid="stNumberInput"] input').nth(0).input_value()
    check(res,"T07","litreye geçince adet önerisi taşınmadı", qty in ("0.00","0,00"), f"miktar={qty}")
    qn=pg.locator('[data-testid="stNumberInput"] input').nth(0); qn.fill("1"); qn.press("Tab"); wait(pg)
    pg.locator('[data-testid="stCheckbox"]').nth(1).click(); wait(pg)            # yanlış tespit (egg) kaldırıldı
    pg.screenshot(path=f"{K}/ekran/T07_onay_formu.png", full_page=True)
    save=pg.get_by_role("button", name="Onaylananları envantere ekle"); save.click(); wait(pg,3000)
    rows=q("select name,quantity,unit,source from ingredients")
    check(res,"T07","yalnız onaylanan satır, düzeltilmiş isim/birim/miktarla", rows==[{"name":"yogurt","quantity":1.0,"unit":"l","source":"image"}], str(rows))
    # T08: çift kayıt yok
    save=pg.get_by_role("button", name="Onaylananları envantere ekle")
    check(res,"T08","aynı oturumda kaydet düğmesi kapandı", save.is_disabled(), str(alerts(pg,"Success")[:2]))
    pg.close(); pg=open_app(b); upload_detect(pg, f"{K}/img/foto.jpg")
    save=pg.get_by_role("button", name="Onaylananları envantere ekle")
    pg.screenshot(path=f"{K}/ekran/T08_yeni_oturum.png", full_page=True)
    check(res,"T08","yeni oturumda (sayfa yenilendi) kaydet kapalı", save.is_disabled() and any("zaten kaydedildi" in a for a in alerts(pg,"Success")))
    check(res,"T08","veritabanı değişmedi", q("select count(*) n from ingredients")[0]["n"]==1)
    pg.close()
    # T11: tüketim
    pg=open_app(b); manual_add(pg,"egg",10)
    select_ingredient(pg,"yumurta")
    eid=q("select id from ingredients where name='egg'")[0]["id"]
    u=pg.locator(f'.st-key-use_amount_{eid} input'); u.fill("3"); u.press("Tab"); wait(pg,800)
    pg.get_by_role("button", name="Tüketim kaydet").click(); wait(pg,2500)
    st_=q("select quantity from ingredients where id=?",eid)[0]["quantity"]
    ev=q("select event_type,quantity,unit,ingredient_name from consumption_events")
    tab(pg,1); pg.screenshot(path=f"{K}/ekran/T11_tuketim.png")
    check(res,"T11","10 egg - 3 = 7", st_==7.0, f"stok={st_}")
    check(res,"T11","used olayı quantity=3", ev==[{"event_type":"used","quantity":3.0,"unit":"piece","ingredient_name":"egg"}], str(ev))
    # T12: israf
    manual_add(pg,"milk",2,"litre")
    select_ingredient(pg,"süt")
    mid=q("select id from ingredients where name='milk'")[0]["id"]
    w=pg.locator(f'.st-key-waste_amount_{mid} input'); w.fill("0.5"); w.press("Tab"); wait(pg,800)
    pg.locator(f'.st-key-waste_reason_{mid}').click(); wait(pg,400)
    pg.get_by_role("option", name="Tarihi geçti", exact=True).click(); wait(pg,800)
    pg.get_by_role("button", name="İsraf kaydet").click(); wait(pg,2500)
    st_=q("select quantity,unit from ingredients where id=?",mid)[0]
    ev=q("select event_type,quantity,unit,reason from consumption_events where event_type='wasted'")
    check(res,"T12","2 l milk - 0.5 l = 1.5 l", st_=={"quantity":1.5,"unit":"l"}, str(st_))
    check(res,"T12","wasted olayı, reason=expired", ev==[{"event_type":"wasted","quantity":0.5,"unit":"l","reason":"expired"}], str(ev))
    tab(pg,3); wait(pg,2500)
    charts=pg.locator('[data-testid="stVegaLiteChart"]').count()
    pg.locator('[data-testid="stVegaLiteChart"]').first.scroll_into_view_if_needed(); wait(pg,1500)
    pg.screenshot(path=f"{K}/ekran/T12_israf_grafik.png")
    check(res,"T12","analiz grafikleri çizildi", charts>=3, f"grafik={charts}")
    b.close()
print("ÖZET:", sum(r[2] for r in res), "/", len(res))
