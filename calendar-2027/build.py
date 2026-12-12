"""Коледен календар 2027 в размер на визитка (55 x 85 mm, вертикален).

Изход: calendar-2027.html, calendar-2027.pdf, calendar-2027.png (~600 dpi)
"""
import calendar
import pathlib
import random
import subprocess
from datetime import date

YEAR = 2027
OUT = pathlib.Path(__file__).parent

MONTHS = ["Януари", "Февруари", "Март", "Април", "Май", "Юни",
          "Юли", "Август", "Септември", "Октомври", "Ноември", "Декември"]
WEEKDAYS = ["П", "В", "С", "Ч", "П", "С", "Н"]

# Официални празници в България за 2027 (Великден: 2 май 2027)
HOLIDAYS = {
    date(2027, 1, 1), date(2027, 3, 3),
    date(2027, 4, 30), date(2027, 5, 1), date(2027, 5, 2), date(2027, 5, 3),
    date(2027, 5, 6), date(2027, 5, 24), date(2027, 9, 6), date(2027, 9, 22),
    date(2027, 12, 24), date(2027, 12, 25), date(2027, 12, 26),
}

RED = "#B3122B"
GREEN = "#0E5A3A"
DARK_GREEN = "#0A3D27"
GOLD = "#D4A63A"
CREAM = "#FFFBF2"


def month_html(m: int) -> str:
    weeks = calendar.Calendar(firstweekday=0).monthdatescalendar(YEAR, m)
    while len(weeks) < 6:
        weeks.append([None] * 7)
    rows = []
    for week in weeks:
        cells = []
        for i, d in enumerate(week):
            if d is None or d.month != m:
                cells.append("<td></td>")
            elif d in HOLIDAYS:
                cells.append(f'<td class="hol">{d.day}</td>')
            elif i >= 5:
                cells.append(f'<td class="we">{d.day}</td>')
            else:
                cells.append(f"<td>{d.day}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    head = "".join(f'<th class="{"we" if i >= 5 else ""}">{w}</th>'
                   for i, w in enumerate(WEEKDAYS))
    return (f'<div class="month"><div class="mname">{MONTHS[m - 1]}</div>'
            f"<table><tr>{head}</tr>{''.join(rows)}</table></div>")


# --- графични елементи (SVG) ---
SYMBOLS = f"""
<svg width="0" height="0" style="position:absolute">
 <defs>
  <symbol id="leaf" viewBox="-1 -7 22 14">
   <path d="M0 0 Q2 -4 4.5 -3 Q5.5 -6.5 8.5 -4.5 Q10.5 -7 13 -4.5 Q15.5 -6 16.5 -3 Q19 -2.5 20.5 0
            Q19 2.5 16.5 3 Q15.5 6 13 4.5 Q10.5 7 8.5 4.5 Q5.5 6.5 4.5 3 Q2 4 0 0Z" fill="#2E8B57"/>
   <path d="M1 0 L19 0" stroke="#9ED3AE" stroke-width=".8" fill="none"/>
  </symbol>
  <symbol id="holly" viewBox="0 0 44 30">
   <use href="#leaf" x="1" y="9" width="22" height="14" transform="rotate(-18 12 16)"/>
   <use href="#leaf" x="21" y="9" width="22" height="14" transform="rotate(200 32 16)"/>
   <circle cx="20" cy="18" r="3.4" fill="{RED}"/><circle cx="25.5" cy="19.5" r="3.4" fill="{RED}"/>
   <circle cx="22.5" cy="14" r="3.4" fill="{RED}"/>
   <circle cx="19" cy="17" r="1" fill="#fff" opacity=".7"/><circle cx="24.5" cy="18.5" r="1" fill="#fff" opacity=".7"/>
   <circle cx="21.5" cy="13" r="1" fill="#fff" opacity=".7"/>
  </symbol>
  <symbol id="flake" viewBox="-12 -12 24 24">
   <g stroke="currentColor" stroke-width="1.3" stroke-linecap="round" fill="none">
    <g id="arm"><path d="M0 0V-10M0 -6.5L-3 -9M0 -6.5L3 -9M0 -3.5L-2 -5.2M0 -3.5L2 -5.2"/></g>
    <use href="#arm" transform="rotate(60)"/><use href="#arm" transform="rotate(120)"/>
    <use href="#arm" transform="rotate(180)"/><use href="#arm" transform="rotate(240)"/>
    <use href="#arm" transform="rotate(300)"/>
   </g>
  </symbol>
  <symbol id="tree" viewBox="0 0 20 26">
   <path d="M10 2 L16 10 H13 L18 17 H14 L19.5 23 H0.5 L6 17 H2 L7 10 H4Z" fill="#fff"/>
   <rect x="8.5" y="23" width="3" height="3" fill="#fff"/>
   <circle cx="10" cy="2.5" r="2.2" fill="{GOLD}"/>
   <circle cx="8" cy="12" r="1" fill="{RED}"/><circle cx="12.5" cy="17.5" r="1" fill="{RED}"/>
   <circle cx="7" cy="20" r="1" fill="{GOLD}"/><circle cx="11" cy="8.5" r=".9" fill="{GOLD}"/>
  </symbol>
  <symbol id="bauble" viewBox="0 0 12 22">
   <line x1="6" y1="0" x2="6" y2="9" stroke="{GOLD}" stroke-width=".7"/>
   <rect x="4.3" y="8.3" width="3.4" height="2.2" rx=".5" fill="{GOLD}"/>
   <circle cx="6" cy="15.5" r="5.6" fill="currentColor"/>
   <path d="M1 14.5 Q6 17.5 11 14.5" stroke="{GOLD}" stroke-width=".7" fill="none"/>
   <circle cx="4" cy="13.5" r="1.3" fill="#fff" opacity=".55"/>
  </symbol>
 </defs>
</svg>"""


def flakes() -> str:
    """Фини снежинки на фона (фиксиран seed – винаги еднакво разположение)."""
    rnd = random.Random(27)
    out = []
    for _ in range(30):
        x, y = rnd.uniform(1, 49), rnd.uniform(15, 79)
        s = rnd.uniform(1.6, 3.4)
        out.append(f'<svg class="bgflake" style="left:{x:.1f}mm;top:{y:.1f}mm;'
                   f'width:{s:.1f}mm;height:{s:.1f}mm"><use href="#flake"/></svg>')
    return "".join(out)


HTML = f"""<!DOCTYPE html>
<html lang="bg"><head><meta charset="utf-8"><title>Коледен календар {YEAR}</title>
<style>
@font-face {{ font-family: "Lobster"; src: url("fonts/Lobster.ttf"); }}
@font-face {{ font-family: "Marck"; src: url("fonts/MarckScript.ttf"); }}
@font-face {{ font-family: "Nunito"; src: url("fonts/Nunito-600.ttf"); font-weight: 600; }}
@font-face {{ font-family: "Nunito"; src: url("fonts/Nunito-800.ttf"); font-weight: 800; }}
@page {{ size: 55mm 85mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: "Nunito", sans-serif; }}

.card {{ width: 55mm; height: 85mm; position: relative; overflow: hidden;
         /* рамка като захарен бастун */
         background: repeating-linear-gradient(45deg, {RED} 0 1.1mm, #fff 1.1mm 2.2mm,
                                               {GREEN} 2.2mm 3.3mm, #fff 3.3mm 4.4mm); }}
.inner {{ position: absolute; inset: 1.1mm; background: {CREAM}; border-radius: 1.2mm;
          box-shadow: inset 0 0 0 .25mm {GOLD}; overflow: hidden;
          padding: 0 1.5mm 1mm; display: flex; flex-direction: column; }}
.bgflake {{ position: absolute; color: {GREEN}; opacity: .09; }}

/* ---------- заглавна лента ---------- */
.head {{ position: relative; flex: none; height: 12.5mm; margin: 0 -1.5mm .8mm;
         background: linear-gradient(180deg, #13704A, {DARK_GREEN});
         border-bottom: .45mm solid {RED}; box-shadow: 0 .25mm 0 {GOLD};
         display: flex; flex-direction: column; align-items: center; justify-content: center; color: #fff; }}
.head .row {{ display: flex; align-items: center; }}
.head .year {{ font-family: "Lobster"; font-size: 6.6mm; line-height: 1; color: #fff;
               text-shadow: 0 .2mm 0 rgba(0,0,0,.35); margin: 0 1.3mm; }}
.head .wish {{ font-family: "Marck"; font-size: 2.45mm; color: #FBE7B0; line-height: 1; margin-top: .5mm; }}
.head .holly {{ position: absolute; top: .4mm; width: 8.5mm; height: 5.8mm; }}
.head .hl {{ left: .3mm; }}
.head .hr {{ right: .3mm; transform: scaleX(-1); }}
.head .tree {{ width: 4mm; height: 5.2mm; }}
.head .hf {{ position: absolute; color: #fff; opacity: .55; }}
.baub {{ position: absolute; top: 7.2mm; width: 1.9mm; height: 3.5mm; z-index: 2; }}

/* ---------- месеци ---------- */
.grid {{ position: relative; flex: 1; display: grid; grid-template-columns: repeat(3, 1fr);
         grid-template-rows: repeat(4, 1fr); column-gap: 1mm; row-gap: .3mm; }}
.month {{ display: flex; flex-direction: column; }}
.mname {{ font-family: "Lobster"; font-size: 2.6mm; color: {RED}; text-align: center;
          line-height: 1.05; }}
.mname::before, .mname::after {{ content: "❄"; font-family: "DejaVu Sans";
          color: {GREEN}; font-size: 1.2mm; vertical-align: .3mm; margin: 0 .6mm; opacity: .75; }}
table {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
th, td {{ font-size: 1.36mm; line-height: 7px; height: 7px; letter-spacing: -.03mm; text-align: center; padding: 0;
          font-weight: 600; color: {DARK_GREEN}; }}
th {{ font-weight: 800; color: {GREEN}; border-bottom: .15mm solid {GOLD}; }}
th.we, td.we {{ color: {RED}; font-weight: 800; }}
.hol {{ background: radial-gradient(circle at 50% 52%, {RED} .8mm, transparent .84mm);
        color: #fff !important; font-weight: 800; font-size: 1.2mm; letter-spacing: -.07mm; }}
.legend .dot {{ display: inline-block; width: 1.3mm; min-width: 1.3mm; height: 1.3mm; border-radius: 50%; flex: none;
        background: {RED}; vertical-align: -.2mm; }}

.legend {{ position: absolute; left: 0; right: 0; text-align: center; bottom: .7mm; font-size: 1.15mm; color: {DARK_GREEN};
           font-weight: 600; }}
.legend .w {{ color: {RED}; font-weight: 800; }}
</style></head>
<body>
{SYMBOLS}
<div class="card"><div class="inner">
  {flakes()}
  <div class="head">
    <svg class="holly hl"><use href="#holly"/></svg>
    <svg class="holly hr"><use href="#holly"/></svg>
    <svg class="hf" style="left:3mm;top:7.5mm;width:1.6mm;height:1.6mm"><use href="#flake"/></svg>
    <svg class="hf" style="left:6.5mm;top:9.6mm;width:1.1mm;height:1.1mm"><use href="#flake"/></svg>
    <svg class="hf" style="right:3mm;top:7.5mm;width:1.6mm;height:1.6mm"><use href="#flake"/></svg>
    <svg class="hf" style="right:6.5mm;top:9.6mm;width:1.1mm;height:1.1mm"><use href="#flake"/></svg>
    <div class="row">
      <svg class="tree"><use href="#tree"/></svg>
      <span class="year">{YEAR}</span>
      <svg class="tree"><use href="#tree"/></svg>
    </div>
    <span class="wish">Весела Коледа и Честита Нова година</span>
  </div>
  <div class="grid">{''.join(month_html(m) for m in range(1, 13))}</div>
  <div class="legend"><span class="w">●</span> празник &nbsp;<span class="w">С Н</span> почивни дни</div>
</div></div>
</body></html>
"""

(OUT / "calendar-2027.html").write_text(HTML, encoding="utf-8")
subprocess.run(["node", str(OUT / "render.js")], check=True)
print("ok")
