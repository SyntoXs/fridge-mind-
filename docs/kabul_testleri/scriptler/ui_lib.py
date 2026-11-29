import sqlite3, time
DB=None
def setup(k): 
    global DB; DB=f"{k}/repo/data/fridgemind.db"
def q(sql, *a):
    con=sqlite3.connect(DB); con.row_factory=sqlite3.Row
    try: return [dict(r) for r in con.execute(sql,a)]
    finally: con.close()
def alerts(pg,kind): return [t.split("\n")[-1].strip() for t in pg.locator(f'[data-testid="stAlertContent{kind}"]').all_inner_texts()]
def wait(pg,ms=1800): pg.wait_for_timeout(ms)
def open_app(b):
    pg=b.new_page(viewport={"width":1400,"height":1100})
    pg.goto("http://localhost:8502/", wait_until="networkidle")
    pg.wait_for_selector('[data-testid="stTab"]', timeout=60000); wait(pg,1500)
    return pg
def tab(pg,i): pg.locator('[data-testid="stTab"]').nth(i).click(); wait(pg)
def manual_add(pg,name,qty,unit_label=None):
    tab(pg,0)
    n=pg.locator('.st-key-manual_name input'); n.fill(name)
    qn=pg.locator('.st-key-manual_qty input'); qn.fill(str(qty)); qn.press("Tab")
    if unit_label:
        pg.locator('.st-key-manual_unit').click(); wait(pg,400)
        pg.get_by_role("option", name=unit_label, exact=True).click(); wait(pg,400)
    pg.get_by_role("button", name="Ekle", exact=True).click(); wait(pg,2500)
def select_ingredient(pg, text):
    tab(pg,1)
    pg.locator('.st-key-selected_ingredient').click(); wait(pg,400)
    pg.get_by_role("option").filter(has_text=text).first.click(); wait(pg,2000)
def check(res, tid, name, ok, detail=""):
    res.append((tid,name,bool(ok),detail)); print(f"{tid} {'GEÇTİ' if ok else 'KALDI'} | {name} | {detail}")
