"""FridgeMind kabul testleri — arayüz dışı kontroller (gerçek modüller, geçici veritabanı)."""
import sys, os, math, sqlite3, tempfile, hashlib, subprocess
from datetime import date, timedelta
from pathlib import Path
K=Path(sys.argv[1]); R=K/"repo"; os.chdir(R); sys.path.insert(0,str(R))
from fridgemind import inventory as inv, database
from fridgemind.models import ValidationError, DuplicatePhotoError
from fridgemind.recipe_engine import load_recipes, recommend_recipes
from fridgemind.analytics import (get_expiring_soon, get_expired, summarize_consumption,
    summarize_waste, get_top_wasted_ingredients, summarize_by_period, summary_rows, period_chart)
res=[]
def check(tid,name,ok,detail=""):
    res.append((tid,name,bool(ok))); print(f"{tid} {'GEÇTİ' if ok else 'KALDI'} | {name} | {detail}")
def fresh_db():
    d=tempfile.mkdtemp(); inv.DB_PATH=Path(d)/"t.db"; inv.init_db(); return inv.DB_PATH
def raises(exc, fn, *a, **k):
    try: fn(*a,**k)
    except exc: return True
    except Exception as e: return f"başka hata: {type(e).__name__}: {e}"
    return False
T=date.today(); iso=lambda n=0:(T+timedelta(days=n)).isoformat()

# T04 geçersiz giriş (API)
fresh_db()
for label,args in [("boş isim",("",1,"piece")),("NaN miktar",("egg",float("nan"),"piece")),("inf miktar",("egg",float("inf"),"piece")),
                   ("negatif miktar",("egg",-1,"piece")),("yanlış birim",("egg",1,"kutu")),("yanlış tarih 2026-02-30",("egg",1,"piece","2026-02-30")),
                   ("yanlış tarih biçimi 20261201",("egg",1,"piece","20261201")),("metin miktar",("egg","bir","piece"))]:
    r=raises(ValidationError, inv.add_ingredient, *args); check("T04",f"reddedildi: {label}", r is True, "" if r is True else str(r))
check("T04","hiçbiri kaydedilmedi", inv.get_ingredients()==[])

# T05 gerçek model
from fridgemind.image_recognition import detect_ingredients
for ext in ("jpg","png","webp"):
    out=detect_ingredients(str(K/"img"/f"foto.{ext}"))
    ok=isinstance(out,list) and out and all(isinstance(d,dict) for d in out)
    conf=all(0.0<=d["confidence"]<=1.0 for d in out)
    cnt=all(d["detected_count"]==len(d.get("detections",[])) and d["detected_count"]>=1 for d in out)
    keys=all({"name","confidence","detected_count","source"}<=d.keys() for d in out)
    check("T05",f"{ext.upper()}: list[dict], alanlar tam", ok and keys, str([(d['name'],d['detected_count'],round(d['confidence'],2)) for d in out]))
    check("T05",f"{ext.upper()}: confidence 0–1 aralığında", conf)
    check("T05",f"{ext.upper()}: detected_count = kutu sayısı", cnt)

# T06 bozuk fotoğraf ve eksik dosya
r=raises(ValueError, detect_ingredients, str(K/"img"/"bozuk.jpg")); check("T06","bozuk fotoğraf açıklayıcı hata (ValueError)", r is True, str(r))
r=raises(FileNotFoundError, detect_ingredients, str(K/"img"/"yok.jpg")); check("T06","olmayan dosya FileNotFoundError", r is True, str(r))
r=raises(ValueError, detect_ingredients, str(K/"img"/"foto.gif")); check("T06","desteklenmeyen biçim reddedildi", r is True, str(r))

# T08 rerun ve rollback (AppTest ile model çağrı sayısı)
import streamlit
from streamlit.testing.v1 import AppTest
import fridgemind.image_recognition as cv
data=(K/"img"/"foto.jpg").read_bytes()
class Up:
    name="foto.jpg"
    def getvalue(self): return data
fresh_db()
calls=[]; real=cv.detect_ingredients
cv.detect_ingredients=lambda p: (calls.append(p), real(p))[1]
orig_up=streamlit.file_uploader; streamlit.file_uploader=lambda *a,**k: Up()
try:
    at=AppTest.from_file(str(R/"app.py"), default_timeout=180).run()
    next(b for b in at.button if b.key=="detect_btn").click(); at.run()
    pid=hashlib.sha256(data).hexdigest()[:16]
    at.number_input(key=f"{pid}_1_qty_piece").set_value(3.0); at.run()
    at.selectbox(key=f"{pid}_0_unit").set_value("litre"); at.run()
    at.checkbox(key=f"{pid}_1_keep").uncheck(); at.run(); at.checkbox(key=f"{pid}_1_keep").check(); at.run()
    check("T08","widget değişimleri modeli tekrar çalıştırmadı", len(calls)==1, f"model çağrısı={len(calls)} (4 widget değişikliğinden sonra)")
finally:
    cv.detect_ingredients=real; streamlit.file_uploader=orig_up
fresh_db()
con=sqlite3.connect(inv.DB_PATH); con.execute("CREATE TRIGGER f BEFORE INSERT ON ingredients WHEN NEW.name='milk' BEGIN SELECT RAISE(ABORT,'test'); END"); con.commit(); con.close()
r=raises(sqlite3.Error, inv.add_confirmed_ingredients, [{"name":"egg","quantity":4,"unit":"piece"},{"name":"milk","quantity":1,"unit":"l"}], photo_hash="c"*64)
check("T08","toplu kayıtta hata: hiçbir satır eklenmedi (rollback)", r is True and inv.get_ingredients()==[] and not inv.is_photo_saved("c"*64))
fresh_db()
inv.add_confirmed_ingredients([{"name":"egg","quantity":4,"unit":"piece"}], photo_hash="d"*64)
r=raises(DuplicatePhotoError, inv.add_confirmed_ingredients, [{"name":"egg","quantity":4,"unit":"piece"}], photo_hash="d"*64)
check("T08","aynı fotoğraf ikinci kez: DuplicatePhotoError, stok değişmedi", r is True and [i["quantity"] for i in inv.get_ingredients()]==[4.0])

# T09 envanter -> tarif (gerçek DB)
fresh_db(); inv.add_ingredient("egg",4,"piece"); inv.add_ingredient("tomato",2,"piece")
stock=inv.get_ingredients(); recipes=load_recipes(); m={x["recipe_name"]:x for x in recommend_recipes(recipes, stock, iso())}
check("T09","egg ve tomato gerçek DB'den okundu", {s["name"] for s in stock}=={"egg","tomato"})
check("T09","Eggs with Tomato match_ratio=1.0 (2/2)", math.isclose(m["Eggs with Tomato"]["match_ratio"],1.0), str({k:m["Eggs with Tomato"][k] for k in ("match_ratio","missing_ingredients")}))
check("T09","Menemen match_ratio=2/3, eksik pepper", math.isclose(m["Menemen"]["match_ratio"],2/3) and m["Menemen"]["missing_ingredients"]==["pepper"], f"{m['Menemen']['match_ratio']:.4f} {m['Menemen']['missing_ingredients']}")
check("T09","Omelette 1/2, eksik milk", math.isclose(m["Omelette"]["match_ratio"],0.5) and m["Omelette"]["missing_ingredients"]==["milk"])

# T10 geçmiş stok ve tarih uyarıları
fresh_db()
inv.add_ingredient("egg",4,"piece",expiry_date=iso(-1)); inv.add_ingredient("tomato",2,"piece",expiry_date=iso(0))
inv.add_ingredient("milk",1,"l",expiry_date=iso(3)); inv.add_ingredient("cheese",200,"g",expiry_date=iso(4)); inv.add_ingredient("onion",3,"piece")
stock=inv.get_ingredients(); m={x["recipe_name"]:x for x in recommend_recipes(load_recipes(), stock, iso())}
check("T10","tarihi geçmiş egg tarifte mevcut sayılmadı", "egg" in m["Eggs with Tomato"]["missing_ingredients"], str(m["Eggs with Tomato"]["missing_ingredients"]))
soon={i["name"] for i in get_expiring_soon(stock, iso(), days=3)}; exp={i["name"] for i in get_expired(stock, iso())}
check("T10","bugün (tomato) ve +3 gün (milk) uyarıda; +4 gün (cheese) değil", soon=={"tomato","milk"}, str(soon))
check("T10","geçmiş (egg) ayrı listede, yaklaşanlarla karışmadı", exp=={"egg"} and not soon&exp, str(exp))
check("T10","tarihsiz (onion) iki listede de yok", "onion" not in soon|exp)

# T13 fazla stok ve rollback
fresh_db(); eid=inv.add_ingredient("egg",5,"piece")
r=raises(ValidationError, inv.use_ingredient, eid, 6); check("T13","stoktan fazla tüketim reddedildi", r is True, str(r))
r=raises(ValidationError, inv.record_waste, eid, 6, "spoiled"); check("T13","stoktan fazla israf reddedildi", r is True, str(r))
con=sqlite3.connect(inv.DB_PATH); con.execute("CREATE TRIGGER g BEFORE INSERT ON consumption_events BEGIN SELECT RAISE(ABORT,'olay yazılamadı'); END"); con.commit(); con.close()
r=raises(sqlite3.Error, inv.use_ingredient, eid, 2)
check("T13","olay yazma hatasında stok değişmedi", r is True and inv.get_ingredients()[0]["quantity"]==5.0 and inv.get_events()==[], f"stok={inv.get_ingredients()[0]['quantity']}")

# T14 birimler
fresh_db(); a=inv.add_ingredient("milk",2,"l"); b=inv.add_ingredient("cream",1000,"ml"); c=inv.add_ingredient("cheese",500,"g"); d=inv.add_ingredient("flour",2,"kg")
inv.use_ingredient(a,1); inv.use_ingredient(b,500); inv.record_waste(c,100,"spoiled"); inv.record_waste(d,1,"expired"); inv.record_waste(a,0.25,"expired")
ev=inv.get_events(); cs=summarize_consumption(ev)
rows={(r["name"],r["unit"]):r["quantity"] for r in summary_rows(cs)}
check("T14","1 l + 500 ml ayrı toplam (1501 oluşmadı)", rows=={("milk","l"):1.0,("cream","ml"):500.0}, str(rows))
top=get_top_wasted_ingredients(ev, limit=5); units=[t["unit"] for t in top]
check("T14","top 5 birim bazında: g ve kg ayrı", {(t["ingredient_name"],t["unit"]) for t in top}=={("cheese","g"),("flour","kg"),("milk","l")} and units==sorted(units), str(top))
pr=summarize_by_period(ev,"day")
check("T14","dönemsel: (tarih, tür, birim) ayrı satırlar", all(len({r["unit"]})==1 for r in pr) and {(r["type"],r["unit"]) for r in pr}=={("used","l"),("used","ml"),("wasted","g"),("wasted","kg"),("wasted","l")}, str(pr))
ch=period_chart(pr,"l"); vals=ch.to_dict()["data"]["values"]
check("T14","dönemsel grafik yalnız seçili birimi çiziyor", {v["type"] for v in vals}=={"used","wasted"} and len(vals)==2, str(vals))

# T15 silme ve migration
fresh_db(); eid=inv.add_ingredient("egg",5,"piece"); inv.use_ingredient(eid,2); inv.delete_ingredient(eid)
ev=inv.get_events()
check("T15","silinen malzemenin olayı korundu (ingredient_id NULL, isim kaldı)", len(ev)==1 and ev[0]["ingredient_id"] is None and ev[0]["ingredient_name"]=="egg", str(ev))
r=subprocess.run([sys.executable,"-m","pytest","-q","-p","no:cacheprovider","tests/test_inventory.py","-k","Migration"],capture_output=True,text=True)
check("T15","eski events tablosu aktarımı çift kayıt üretmiyor (TestMigration)", r.returncode==0, r.stdout.strip().splitlines()[-1])

# T16 (kontrol edilebilir maddeler)
mp=R/"fridgemind"/"weights"/"fridgemind_best.pt"
check("T16","model dosyası erişilebilir", mp.is_file() and mp.stat().st_size>1_000_000, f"{mp.stat().st_size} bayt")
print("ÖZET:", sum(r[2] for r in res), "/", len(res))
