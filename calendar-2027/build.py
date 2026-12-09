import calendar, datetime as dt
Y=2027
months=["Януари","Февруари","Март","Април","Май","Юни","Юли","Август","Септември","Октомври","Ноември","Декември"]
days=["Пн","Вт","Ср","Чт","Пт","Сб","Нд"]
hol={(1,1):"Нова година",(3,3):"Освобождението",(4,30):"Разпети петък",(5,1):"Ден на труда",(5,2):"Великден",(5,3):"Великден",
     (5,6):"Гергьовден",(5,24):"24 май",(9,6):"Съединението",(9,22):"Независимостта",(12,24):"Бъдни вечер",(12,25):"Коледа",(12,26):"Коледа"}
cal=calendar.Calendar(0)
mhtml=[]
for m in range(1,13):
    rows="".join(f"<span class='dn{' we' if i>4 else ''}'>{d}</span>" for i,d in enumerate(days))
    weeks=cal.monthdayscalendar(Y,m)
    while len(weeks)<6: weeks.append([0]*7)
    for w in weeks:
        for i,d in enumerate(w):
            if d==0: rows+="<span></span>"; continue
            c=[]
            if i>4: c.append("we")
            if (m,d) in hol: c.append("hol")
            rows+=f"<span class='{' '.join(c)}'>{d}</span>"
    mhtml.append(f"<div class='month'><h3>{months[m-1]}</h3><div class='grid'>{rows}</div></div>")
html=f"""<!DOCTYPE html><html lang="bg"><head><meta charset="utf-8"><style>
@font-face{{font-family:PF;src:url(PlayfairDisplay.ttf);font-weight:400 900}}
@page{{size:297mm 420mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:297mm;height:420mm}}
body{{background:#fbf6ee;font-family:Inter,sans-serif;color:#2b2320;position:relative;overflow:hidden}}
.photo{{position:absolute;top:0;left:0;width:297mm;height:190mm;background:url(photo.png) center 30%/cover}}
.photo:after{{content:"";position:absolute;inset:auto 0 0 0;height:22mm;background:linear-gradient(transparent,#fbf6ee)}}
.title{{position:absolute;top:184mm;left:0;right:0;text-align:center}}
.title h1{{font-family:PF;font-weight:800;font-size:56pt;color:#a3161d;letter-spacing:4pt;line-height:1}}
.title p{{font-family:PF;font-style:normal;font-size:13pt;color:#1f4d36;letter-spacing:6pt;margin-top:1.5mm}}
.orn{{display:flex;align-items:center;justify-content:center;gap:4mm;margin-top:2mm;color:#c9a24a}}
.orn i{{display:block;width:40mm;height:.5mm;background:#c9a24a}}
.months{{position:absolute;top:225mm;left:14mm;right:14mm;bottom:13mm;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:4mm 9mm}}
.month h3{{font-family:PF;font-weight:700;font-size:15pt;color:#1f4d36;text-align:center;border-bottom:.4mm solid #c9a24a;padding-bottom:1.2mm;margin-bottom:1.5mm}}
.grid{{display:grid;grid-template-columns:repeat(7,1fr);row-gap:.3mm;text-align:center;font-size:9.5pt;font-weight:500;font-variant-numeric:tabular-nums}}
.grid span{{line-height:5.9mm;height:5.9mm}}
.dn{{font-size:7pt;font-weight:700;color:#8a7d72;text-transform:uppercase}}
.we{{color:#a3161d}}
.dn.we{{color:#a3161d}}
.hol{{background:#a3161d;color:#fff;border-radius:50%;width:5.9mm;justify-self:center;font-weight:700}}
.legend{{position:absolute;bottom:5.5mm;left:0;right:0;text-align:center;font-size:8pt;color:#6b5f55}}
.legend b{{display:inline-block;width:3.2mm;height:3.2mm;border-radius:50%;background:#a3161d;vertical-align:-0.5mm;margin-right:1.5mm}}
</style></head><body>
<div class="photo"></div>
<div class="title"><h1>2027</h1><p>ВЕСЕЛА КОЛЕДА И ЩАСТЛИВА НОВА ГОДИНА</p><div class="orn"><i></i>✦<i></i></div></div>
<div class="months">{''.join(mhtml)}</div>
<div class="legend"><b></b>Официални празници: 1.I · 3.III · 30.IV–3.V Великден · 1.V · 6.V · 24.V · 6.IX · 22.IX · 24–26.XII</div>
</body></html>"""
open("calendar-2027.html","w").write(html)
