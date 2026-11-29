import sys; sys.path.insert(0, sys.argv[1]); K=sys.argv[1]
from ui_lib import *; setup(K)
from playwright.sync_api import sync_playwright
res=[]
def fill_num(pg, key, val):
    loc=pg.locator(f'.st-key-{key} input'); loc.wait_for(state="visible", timeout=30000)
    loc.scroll_into_view_if_needed(); loc.click(); loc.fill(str(val)); loc.press("Tab"); wait(pg,1200)
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome", headless=True)
    # T11
    pg=open_app(b)
    eid=q("select id from ingredients where name='egg'")[0]["id"]
    check(res,"T11","başlangıç: 10 egg", q("select quantity from ingredients where id=?",eid)[0]["quantity"]==10.0)
    select_ingredient(pg,"yumurta"); wait(pg,1500)
    fill_num(pg, f"use_amount_{eid}", 3)
    pg.locator(f'.st-key-use_btn_{eid} button').click(); wait(pg,3000)
    st_=q("select quantity from ingredients where id=?",eid)[0]["quantity"]
    ev=q("select event_type,quantity,unit,ingredient_name from consumption_events")
    tab(pg,1); pg.screenshot(path=f"{K}/ekran/T11_tuketim.png")
    check(res,"T11","10 egg - 3 = 7", st_==7.0, f"stok={st_}")
    check(res,"T11","used olayı quantity=3", ev==[{"event_type":"used","quantity":3.0,"unit":"piece","ingredient_name":"egg"}], str(ev))
    pg.close()
    # T12
    pg=open_app(b); manual_add(pg,"milk",2,"litre"); pg.close()
    mid=q("select id from ingredients where name='milk'")[0]["id"]
    check(res,"T12","başlangıç: 2 l milk", q("select quantity,unit from ingredients where id=?",mid)[0]=={"quantity":2.0,"unit":"l"})
    pg=open_app(b); select_ingredient(pg,"süt"); wait(pg,1500)
    fill_num(pg, f"waste_amount_{mid}", 0.5)
    pg.locator(f'.st-key-waste_reason_{mid}').click(); wait(pg,500)
    pg.get_by_role("option", name="Tarihi geçti", exact=True).click(); wait(pg,1000)
    pg.locator(f'.st-key-waste_btn_{mid} button').click(); wait(pg,3000)
    st_=q("select quantity,unit from ingredients where id=?",mid)[0]
    ev=q("select event_type,quantity,unit,reason from consumption_events where event_type='wasted'")
    check(res,"T12","2 l milk - 0.5 l = 1.5 l", st_=={"quantity":1.5,"unit":"l"}, str(st_))
    check(res,"T12","wasted olayı, reason=expired", ev==[{"event_type":"wasted","quantity":0.5,"unit":"l","reason":"expired"}], str(ev))
    tab(pg,3); wait(pg,3000)
    charts=pg.locator('[data-testid="stVegaLiteChart"]').count()
    pg.get_by_text("İsraf nedenleri").first.scroll_into_view_if_needed(); wait(pg,1500)
    pg.screenshot(path=f"{K}/ekran/T12_israf_grafik.png")
    check(res,"T12","analiz grafikleri çizildi (tüketim, israf nedeni, dönemsel)", charts>=3, f"grafik={charts}")
    b.close()
print("ÖZET:", sum(r[2] for r in res), "/", len(res))
