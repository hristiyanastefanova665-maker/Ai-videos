"""Генерира календар 2027 в размер на визитка (85 x 55 mm, хоризонтален).

Изход: calendar-2027.html, calendar-2027.pdf (2 страници: лице и гръб),
       front.png, back.png
"""
import calendar
import pathlib
from datetime import date

import subprocess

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

RED = "#C8102E"
GREEN = "#0B5D3B"
DARK_GREEN = "#06402A"


def month_html(m: int) -> str:
    cal = calendar.Calendar(firstweekday=0)
    weeks = cal.monthdatescalendar(YEAR, m)
    while len(weeks) < 6:
        weeks.append([None] * 7)
    rows = []
    for week in weeks:
        cells = []
        for i, d in enumerate(week):
            if d is None or d.month != m:
                cells.append("<td></td>")
                continue
            cls = "hol" if (i >= 5 or d in HOLIDAYS) else ""
            cells.append(f'<td class="{cls}">{d.day}</td>')
        rows.append("<tr>" + "".join(cells) + "</tr>")
    head = "".join(
        f'<th class="{"we" if i >= 5 else ""}">{w}</th>' for i, w in enumerate(WEEKDAYS)
    )
    return (
        f'<div class="month"><div class="mname">{MONTHS[m - 1]}</div>'
        f"<table><tr>{head}</tr>{''.join(rows)}</table></div>"
    )


HTML = f"""<!DOCTYPE html>
<html lang="bg"><head><meta charset="utf-8"><title>Календар {YEAR}</title>
<style>
@page {{ size: 85mm 55mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ font-family: "DejaVu Sans", Arial, sans-serif; }}
.card {{ width: 85mm; height: 55mm; overflow: hidden; position: relative;
         page-break-after: always; break-after: page; }}

/* ---------- ЛИЦЕ ---------- */
.front {{ background: {GREEN}; color: #fff; }}
.front .band {{ position: absolute; left: 0; right: 0; top: 36mm; height: 9mm;
                background: {RED}; }}
.front .band2 {{ position: absolute; left: 0; right: 0; top: 45mm; height: .8mm;
                 background: #fff; }}
.front .year {{ position: absolute; left: 0; right: 0; top: 9mm; text-align: center;
                font-size: 25mm; line-height: 1; font-weight: 800; letter-spacing: .5mm;
                font-family: "DejaVu Sans", Arial, sans-serif; }}
.front .year span {{ color: {RED}; }}
.front .label {{ position: absolute; left: 0; right: 0; top: 37.6mm; text-align: center;
                 font-size: 3.6mm; letter-spacing: 1.6mm; font-weight: 700;
                 text-transform: uppercase; }}
.front .dots {{ position: absolute; left: 0; right: 0; bottom: 2.6mm; text-align: center;
                font-size: 2.2mm; letter-spacing: 1.2mm; color: #fff; opacity: .85; }}
.front .corner {{ position: absolute; width: 6mm; height: 6mm; border: .5mm solid #fff; }}
.front .tl {{ left: 2.5mm; top: 2.5mm; border-right: none; border-bottom: none; }}
.front .tr {{ right: 2.5mm; top: 2.5mm; border-left: none; border-bottom: none; }}

/* ---------- ГРЪБ ---------- */
.back {{ background: #fff; padding: 1.6mm 2mm 1.4mm; display: flex; flex-direction: column; }}
.back .top {{ display: flex; justify-content: space-between; align-items: center;
              background: {GREEN}; color: #fff; border-bottom: .5mm solid {RED};
              padding: .35mm 1.6mm; margin-bottom: .8mm; border-radius: .6mm; }}
.back .top b {{ font-size: 2.6mm; letter-spacing: .5mm; }}
.back .top span {{ font-size: 1.5mm; }}
.back .top i {{ font-style: normal; color: #FFB3BE; }}
.grid {{ flex: 1; display: grid; grid-template-columns: repeat(4, 1fr);
         grid-template-rows: repeat(3, 1fr); column-gap: 1.3mm; row-gap: .5mm; }}
.month {{ display: flex; flex-direction: column; }}
.mname {{ font-size: 1.75mm; font-weight: 700; color: {RED}; text-align: center;
          text-transform: uppercase; letter-spacing: .15mm; line-height: 1.15;
          border-bottom: .15mm solid {GREEN}; margin-bottom: .1mm; }}
table {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
th, td {{ font-size: 1.45mm; line-height: 1.6mm; text-align: center; padding: 0; }}
th {{ color: {DARK_GREEN}; font-weight: 700; }}
th.we {{ color: {RED}; }}
td {{ color: {DARK_GREEN}; }}
td.hol {{ color: {RED}; font-weight: 700; }}
</style></head>
<body>
<div class="card front">
  <div class="corner tl"></div><div class="corner tr"></div>
  <div class="year">20<span>27</span></div>
  <div class="band"></div><div class="band2"></div>
  <div class="label">Календар</div>
  <div class="dots">✦ ✦ ✦</div>
</div>
<div class="card back">
  <div class="top"><b>{YEAR}</b><span><i>■</i> празници и почивни дни</span></div>
  <div class="grid">{''.join(month_html(m) for m in range(1, 13))}</div>
</div>
</body></html>
"""

html_path = OUT / "calendar-2027.html"
html_path.write_text(HTML, encoding="utf-8")

subprocess.run(["node", str(OUT / "render.js")], check=True)
print("ok")
