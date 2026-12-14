# usage: python3 gen.py <path/to/data.js> [steel_photo.jpg] [cement_photo.jpg] [whatsapp_photo.jpg]
# writes A.html (steel post), A2.html (cement post), W.html (WhatsApp card) next to this file; render with shot.py
import json,subprocess,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
DATA=sys.argv[1] if len(sys.argv)>1 else '/home/claude/live/assets/data.js'
PH=(sys.argv[2:5]+['steel.jpg','cement.jpg','yard.jpg'][len(sys.argv[2:5]):])
S=json.loads(subprocess.check_output(['node','-e',"global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.SITE))",os.path.abspath(DATA)]))
AR='٠١٢٣٤٥٦٧٨٩'
def ar(n): return f"{n:,}".translate(str.maketrans('0123456789,',AR+'٬'))
def en(n): return f"{n:,}"
def pill(r):
  if r['dir']=='u' and r['chg']: return f'<span class="pill up">▲ {r["chg"]:.2f}%</span>'
  if r['dir']=='d' and r['chg']: return f'<span class="pill dn">▼ {r["chg"]:.2f}%</span>'
  return '<span class="pill fl">● ثابت · Unchanged</span>'
def lg(r): k=r.get('co') or r.get('lg'); return f'<img class="lg" src="{k}.png">' if k else '<div class="lg"></div>'
def short(n): return n.replace(' (أطوال)','').replace('حديد ','').replace('أسمنت ','')
def shorten(n): return n.replace(' (bars)','').replace(' Steel','').replace(' Cement','')
CSS=open('base.css').read()
MARK='<svg width="54" height="54" viewBox="0 0 64 64"><line x1="11" y1="26" x2="11" y2="15" stroke="#FB923C" stroke-width="3.5" stroke-linecap="round"/><line x1="32" y1="26" x2="32" y2="10" stroke="#FB923C" stroke-width="3.5" stroke-linecap="round"/><line x1="53" y1="26" x2="53" y2="4" stroke="#FB923C" stroke-width="3.5" stroke-linecap="round"/><g fill="#fff"><rect x="4" y="26" width="56" height="6" rx="1"/><rect x="4" y="44" width="56" height="6" rx="1"/><rect x="8" y="32" width="6" height="12"/><rect x="8" y="50" width="6" height="11"/><rect x="29" y="32" width="6" height="12"/><rect x="29" y="50" width="6" height="11"/><rect x="50" y="32" width="6" height="12"/><rect x="50" y="50" width="6" height="11"/></g></svg>'
BRAND=f'<div class="brand">{MARK}<div><b>مؤشر البناء</b><small>BINA INDEX</small></div></div>'
FOOT='<div class="foot"><div><b>سعر النهارده.. من المصنع</b><small>Today\'s price, straight from the factory</small></div><div class="h">@binaindex.mena<small>binaindex.com</small></div></div>'
def page(body,cls): return f'<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="pg {cls}">{body}</div></body></html>'
st=S['prices']['steel']['rows']; ce=S['prices']['cement']['rows']; br=S['prices']['brick']['rows']; cr=S['prices']['ceramic']['rows']
date_ar=S['updated']; date_en=S['updated_en']
# A: photo hero (steel)
rows=''.join(f'<div class="row">{lg(r)}<div class="nm"><b>{short(r["name"])}</b><small>{shorten(r["name_en"])}</small></div><div class="pr"><b>{ar(r["price"])}</b><small>EGP {en(r["price"])}</small></div>{pill(r)}</div>' for r in st)
A=f'''<div class="hero" style="background-image:url({PH[0]})"><div class="shade"></div>{BRAND}<div class="date">{date_ar}<small>{date_en}</small></div>
<div class="ht"><span class="chip">أسعار المصانع · Factory prices</span><h1>أسعار الحديد النهارده</h1><h2>Rebar prices today · EGP / ton</h2></div></div>
<div class="list">{rows}</div><div class="note">أسعار استرشادية تسليم أرض المصنع · Guide ex-factory prices · التفاصيل على مؤشر البناء</div>{FOOT}'''
open('A.html','w').write(page(A,'A dense'))
rows=''.join(f'<div class="row">{lg(r)}<div class="nm"><b>{short(r["name"]).replace(" (متوسط السوق)"," (متوسط)")}</b><small>{shorten(r["name_en"])}</small></div><div class="pr"><b>{ar(r["price"])}</b><small>EGP {en(r["price"])}</small></div>{pill(r)}</div>' for r in ce)
A2=A.replace(PH[0],PH[1]).replace('أسعار الحديد النهارده','أسعار الأسمنت النهارده').replace('Rebar prices today','Cement prices today')
A2=A2[:A2.index('<div class="list">')]+f'<div class="list">{rows}</div>'+A2[A2.index('<div class="note">'):]
open('A2.html','w').write(page(A2,'A dense'))
# B: bourse board (cement), dark
cards=''.join(f'<div class="cd">{lg(r)}<div class="nm"><b>{short(r["name"]).replace(" (متوسط السوق)","")}</b><small>{shorten(r["name_en"])}</small></div><div class="pr"><b>{ar(r["price"])}</b><small>{en(r["price"])}</small></div>{pill(r)}</div>' for r in ce[:6])
B=f'''<div class="top">{BRAND}<div class="date">{date_ar}<small>{date_en}</small></div></div>
<div class="bt"><span class="live"><i></i>مؤشر الأسعار · Price index</span><h1>أسعار الأسمنت النهارده</h1><h2>Cement prices today · EGP / ton</h2></div>
<div class="grid">{cards}</div><div class="photo" style="background-image:url(cement.jpg)"><span>أسعار استرشادية تسليم أرض المصنع<br><small>Guide ex-factory prices</small></span></div>{FOOT}'''
open('B.html','w').write(page(B,'B'))
# W: WhatsApp channel summary
def mini(r): return f'<div class="mr">{lg(r)}<div class="nm"><b>{short(r["name"])}</b><small>{shorten(r["name_en"])}</small></div><div class="pr"><b>{ar(r["price"])}</b><small>{en(r["price"])}</small></div><span class="dot {"up" if r["dir"]=="u" and r["chg"] else "dn" if r["dir"]=="d" and r["chg"] else "fl"}">{"▲" if r["dir"]=="u" and r["chg"] else "▼" if r["dir"]=="d" and r["chg"] else "●"}</span></div>'
W=f'''<div class="wh" style="background-image:url({PH[2]})"><div class="shade"></div>{BRAND}<div class="wt"><h1>📊 أسعار مواد البناء النهارده</h1><h2>Building materials prices today</h2><div class="dt">{date_ar} · {date_en}</div></div></div>
<div class="cols"><div class="col"><div class="ch">الحديد <small>Rebar · ج/طن</small></div>{''.join(mini(r) for r in st)}</div><div class="col"><div class="ch">الأسمنت <small>Cement · ج/طن</small></div>{''.join(mini(r) for r in ce)}</div></div>
<div class="strip"><div><img class="lg" src="brick.png"><b>الطوب الأحمر من {ar(min(r["price"] for r in br))} ج/ألف</b><small>Red brick from EGP {en(min(r["price"] for r in br))} / 1,000</small></div><div><img class="lg" src="cleopatra.png"><b>السيراميك من {ar(min(r["price"] for r in cr))} ج/م²</b><small>Ceramics from EGP {en(min(r["price"] for r in cr))} / m²</small></div></div>
<div class="note"><span style=\"color:#9CA3AF\">●</span> ثابت · <span style=\"color:#16A34A\">▲</span> طلع · <span style=\"color:#DC2626\">▼</span> نزل — أسعار استرشادية تسليم أرض المصنع · Guide ex-factory prices</div>{FOOT}'''
open('W.html','w').write(page(W,'W'))
