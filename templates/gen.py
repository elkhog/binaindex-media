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
# New logo (from 1 Jan 2027): full bilingual lock-up, outlined, no font needed. Keep it one single-quoted line: gulf.py reads it.
MARK='<svg class="logo" width="274" height="72" viewBox="-541 -149 1080 284" role="img" aria-label="Bina Index"><g transform="translate(-622.5 -448)"><path fill="#FFFFFF" fill-rule="evenodd" d="M626 328H514L477 365V424L498 445L477 466V531L514 568H626V550H521L495 524V474L515 454H596V550H614V454H626V436H614V346H626ZM596 346V436H515L495 416V373L521 346Z"/><path fill="#FF5A0F" fill-rule="evenodd" d="M626 328H769V346H725V427H769V445H725V459H769V477H725V550H769V568H626ZM645 346V550H707V477H668V459H707V445H668V427H707V346Z"/></g><path fill="#FFFFFF" transform="translate(-476 -18)" d="m10 0v-85h42q16 0 24 6q8 6 8 16q0 7-3 11q-3 5-8 7q1 1 2 1q6 3 10 8q3 5 3 13q0 11-8 17q-9 6-26 6zm253 0v-8q-2 4-5 6q-6 3-15 3q-7 0-13-3q-5-2-8-7q-3-4-3-10q0-6 3-10q3-5 9-7q6-3 16-3h15q0-6-4-9q-3-3-11-3q-5 0-10 1q-5 2-9 5l-7-14q6-3 13-6q8-2 16-2q15 0 23 7q8 8 8 23v37zm-124 0v-66h18v8q3-3 7-5q6-4 15-4q8 0 14 3q6 4 9 10q4 6 4 16v38h-19v-35q0-8-4-11q-3-4-9-4q-5 0-9 2q-3 2-5 6q-2 3-2 10v32zm-37 0v-66h19v66zm-72-15h23q8 0 11-2q4-3 4-8q0-6-4-8q-3-3-11-3h-23zm0-35h19q8 0 11-3q4-2 4-8q0-5-4-7q-3-3-11-3h-19v21zm82-25q-6 0-9-3q-3-3-3-7q0-5 3-8q3-3 9-3q5 0 8 3q3 3 3 7q0 5-3 8q-3 3-8 3zm150 54v-6h-13q-7 0-9 2q-3 2-3 5q0 4 3 6q3 2 8 2q5 0 9-2q3-2 5-7z"/><path fill="#FF5A0F" transform="translate(-551 104)" d="m162 1q-10 0-17-4q-7-4-12-12q-4-8-4-18q0-10 4-18q5-7 12-11q7-5 17-5q8 0 14 4q3 2 5 4v-32h19v91h-18v-7q-2 3-5 4q-7 4-15 4zm89 0q-12 0-20-4q-9-5-13-12q-5-8-5-18q0-10 5-17q4-8 12-12q8-5 18-5q10 0 18 4q7 5 12 12q4 8 4 18v6h-49q0 2 1 4q3 4 7 7q4 2 10 2q5 0 9-2q4-1 8-5l10 11q-5 5-12 8q-7 3-15 3zm-202-1v-66h18v8q3-3 7-5q6-4 15-4q8 0 14 3q6 4 9 10q4 6 4 16v38h-19v-35q0-8-4-11q-3-4-9-4q-5 0-9 2q-3 2-5 6q-2 3-2 10v32zm236 0l25-34l-24-32h21l14 19l14-19h21l-25 33l25 33h-21l-15-20l-14 20zm-275 0v-85h20v85zm155-15q5 0 8-2q4-2 7-6q2-4 2-10q0-6-2-10q-3-4-7-6q-3-2-8-2q-5 0-8 2q-4 2-7 6q-2 4-2 10q0 6 2 10q3 4 7 6q3 2 8 2zm67-24h33q-1-3-2-5q-3-4-6-6q-4-2-9-2q-5 0-8 2q-4 2-6 6q-1 2-2 5z"/><path fill="#FFFFFF" transform="translate(198 -32)" d="m245 0v4q0 9-5 16q-5 7-13 11q-8 3-20 3q-5 0-10-1q-6 0-12-2l3-14q6 1 11 1h8q10 0 15-3q4-4 4-11v-4h-13q-11 0-19-4q-7-3-11-11q-4-8-4-19q0-12 4-20q4-7 11-11q8-4 19-4h32v53h30q-1-2-1-4v-26q1-6 2-11q1-6 2-9q3-1 10-2q7-2 16-2q12 0 20 4q9 3 13 11q4 8 4 21v34zm-116 0q-5 0-11-2q-3-1-5-3q-1 1-2 1q-7 4-17 4h-30v-39h-29v41q0 9-3 17q-4 7-11 11q-7 4-16 4h-8l1-16h7q5 0 9-4q3-4 3-12v-71h18v13h29v-13h19v53h11q4 0 7-1q2-2 3-6q1-4 1-12v-27h19v27q0 10-3 17q2 0 3 1q3 1 5 1h17v-22q0-2-1-7q0-4-1-10l-2-12l18-2q1 5 2 11q1 6 1 11q1 6 1 9v38zm164-16h29v-18q0-8-1-12q-2-4-6-6q-4-2-11-2q-6 0-10 1q-1 4-1 10q-1 5-1 10q0 5 1 11q0 3 0 6zm-67-37h-13q-5 0-9 1q-3 1-5 5q-1 4-1 13q0 8 1 12q2 4 5 5q4 1 9 1h13v-37zm-28-29v-10h3q0-2 0-3q0-5 2-9q3-4 7-6q4-2 9-2q2 0 5 1q3 1 5 2l-5 8h-2q-2-1-3-1q-3 0-5 2q-2 2-2 5q0 1 1 3h18v10zm-105 0v-16h18v16zm25 0v-16h18v16zm-12-21v-14h16v14z"/><path fill="#FF5A0F" transform="translate(190 106)" d="m92 0v-98h19v82h30v-53h18v53h29v-53h19v53h30v-82h18v98zm-87 0v-16h10q-3-6-3-13q0-8 3-14q3-6 8-11q5-4 11-7q7-2 14-2q6 0 11 1q6 2 10 4l-9 14q-2-2-5-2q-3-1-6-1q-6 0-10 2q-4 2-6 6q-3 4-3 10q0 4 2 8q1 2 4 5h39v16zm272 0v-98h19v98zm-136-82v-16h18v16zm47 111v-15h19v15z"/></svg>'
BRAND=f'<div class="brand">{MARK}</div>'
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
