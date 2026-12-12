"""Генерира хоризонтален календар 2027 (A4) в коледен стил „плетен пуловер“."""
import calendar, datetime, base64, pathlib

HERE = pathlib.Path(__file__).parent
YEAR = 2027

MONTHS = ["Януари", "Февруари", "Март", "Април", "Май", "Юни", "Юли",
          "Август", "Септември", "Октомври", "Ноември", "Декември"]
DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Нд"]


def orthodox_easter(y):
    a, b, c = y % 4, y % 7, y % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    month = (d + e + 114) // 31
    day = (d + e + 114) % 31 + 1
    return datetime.date(y, month, day) + datetime.timedelta(days=13)  # юлиански -> григориански


easter = orthodox_easter(YEAR)
HOLIDAYS = {datetime.date(YEAR, m, d) for m, d in
            [(1, 1), (3, 3), (5, 1), (5, 6), (5, 24), (9, 6), (9, 22), (12, 24), (12, 25), (12, 26)]}
HOLIDAYS |= {easter + datetime.timedelta(days=k) for k in (-2, -1, 0, 1)}

# ---------- пиксел-арт мотиви (плетка) ----------
DEER = [
    "..X.X........",
    "...X.........",
    "..XXX........",
    ".XXXX........",
    "..XX.........",
    "..XXXXXXXXX..",
    "..XXXXXXXXXX.",
    "..XXXXXXXXX..",
    "..X.X...X.X..",
    "..X.X...X.X..",
]
FLAKE = [
    "...X...",
    ".X.X.X.",
    "..XXX..",
    "XXX.XXX",
    "..XXX..",
    ".X.X.X.",
    "...X...",
]
TREE = [
    "...X...",
    "..XXX..",
    ".XXXXX.",
    "..XXX..",
    ".XXXXX.",
    "XXXXXXX",
    "...X...",
]


def bitmap(rows, color, px, ox=0, oy=0):
    out = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == "X":
                out.append(f'<rect x="{ox + x*px}" y="{oy + y*px}" width="{px}" height="{px}" fill="{color}"/>')
    return "".join(out)


def knit_band(width, flip=False, small=False):
    """Лента като от пуловер: червено/зелено/бяло с елени, снежинки и елхи."""
    px = 3
    RED, GREEN, CREAM = "#b3122a", "#1d5c38", "#fbf4e6"
    parts = []
    y = 0
    # тънка бяла ивица с червени точки
    parts.append(f'<rect x="0" y="{y}" width="{width}" height="9" fill="{CREAM}"/>')
    for x in range(0, width, 12):
        parts.append(f'<rect x="{x+4}" y="{y+3}" width="3" height="3" fill="{RED}"/>')
    y += 9
    # зелена ивица с бели ромбчета
    parts.append(f'<rect x="0" y="{y}" width="{width}" height="15" fill="{GREEN}"/>')
    for x in range(0, width, 15):
        parts.append(bitmap([".X.", "XXX", ".X."], CREAM, 3, x + 3, y + 3))
    y += 15
    # голяма червена ивица с мотиви
    h = 0 if small else 42
    parts.append(f'<rect x="0" y="{y}" width="{width}" height="{h}" fill="{RED}"/>')
    x, i = 6, 0
    while not small and x < width - 40:
        kind = i % 4
        if kind in (0, 2):
            parts.append(bitmap(FLAKE, CREAM, px, x, y + 10))
            x += 7 * px + 14
        elif kind == 1:
            parts.append(bitmap(DEER, CREAM, px, x, y + 6))
            x += 13 * px + 14
        else:
            parts.append(bitmap(TREE, "#2f8a55", px, x, y + 10))
            x += 7 * px + 14
        i += 1
    y += h
    # зелен зиг-заг
    parts.append(f'<rect x="0" y="{y}" width="{width}" height="9" fill="{CREAM}"/>')
    for x in range(0, width, 12):
        parts.append(bitmap(["X.....X", ".X...X.", "..X.X..", "...X..."], GREEN, 2, x, y + 1))
    y += 9
    parts.append(f'<rect x="0" y="{y}" width="{width}" height="5" fill="{RED}"/>')
    y += 5
    tf = f' transform="translate(0,{y}) scale(1,-1)"' if flip else ""
    return y, f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{y}" viewBox="0 0 {width} {y}"><g{tf}>{"".join(parts)}</g></svg>'


def month_html(m):
    cal = calendar.Calendar(firstweekday=0)
    weeks = cal.monthdayscalendar(YEAR, m)
    while len(weeks) < 6:
        weeks.append([0] * 7)
    cells = "".join(f'<div class="dn{" we" if i >= 5 else ""}">{d}</div>' for i, d in enumerate(DAYS))
    for w in weeks:
        for i, d in enumerate(w):
            if d == 0:
                cells += '<div class="d"></div>'
                continue
            cls = ["d"]
            if i >= 5:
                cls.append("we")
            if datetime.date(YEAR, m, d) in HOLIDAYS:
                cls.append("hol")
            cells += f'<div class="{" ".join(cls)}">{d}</div>'
    return f'''<div class="month">
  <div class="mh"><span class="fl">❄</span>{MONTHS[m-1]}<span class="fl">❄</span></div>
  <div class="grid">{cells}</div>
</div>'''


W = 1123  # A4 landscape @96dpi
band_h, band_svg = knit_band(W)
bot_h, band_svg_flip = knit_band(W, flip=True, small=True)
b64 = lambda s: base64.b64encode(s.encode()).decode()
photo = base64.b64encode((HERE / "photo.png").read_bytes()).decode()

html = f'''<!DOCTYPE html>
<html lang="bg"><head><meta charset="utf-8">
<title>Календар 2027</title>
<link href="https://fonts.googleapis.com/css2?family=Lobster&family=Nunito:wght@600;800;900&display=swap" rel="stylesheet">
<style>
@page {{ size: A4 landscape; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 297mm; height: 210mm; }}
body {{
  font-family: 'Nunito', sans-serif;
  background:
    radial-gradient(circle at 18% 40%, rgba(255,214,140,.55), transparent 45%),
    radial-gradient(circle at 85% 60%, rgba(255,230,180,.45), transparent 50%),
    #fbf3e4;
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
  overflow: hidden; position: relative;
}}
.band {{ position: absolute; left: 0; width: 100%; height: {band_h}px; background-repeat: no-repeat; background-size: 100% 100%; }}
.band.top {{ top: 0; background-image: url("data:image/svg+xml;base64,{b64(band_svg)}"); }}
.band.bot {{ bottom: 0; height: {bot_h}px; background-image: url("data:image/svg+xml;base64,{b64(band_svg_flip)}"); }}
.bokeh {{ position: absolute; border-radius: 50%; background: radial-gradient(circle, rgba(255,200,90,.75), rgba(255,200,90,0) 70%); }}
.wrap {{ position: absolute; top: {band_h + 12}px; bottom: {bot_h + 12}px; left: 22px; right: 22px; display: flex; gap: 20px; }}
.left {{ width: 300px; display: flex; flex-direction: column; align-items: center; }}
.photo {{
  width: 300px; flex: 1; border-radius: 14px; overflow: hidden; position: relative;
  border: 6px solid #fff; outline: 3px solid #b3122a;
  box-shadow: 0 0 0 9px #fbf3e4, 0 0 0 12px #1d5c38, 0 10px 26px rgba(120,40,0,.35);
  background: url("data:image/png;base64,{photo}") 46% 55% / auto 128% no-repeat;
}}
.year {{
  font-family: 'Lobster', cursive; font-size: 84px; line-height: .95; color: #b3122a; margin-top: 18px;
  text-shadow: 2px 2px 0 #fff, 4px 4px 0 #e7c27a, 0 0 22px rgba(255,190,80,.7);
}}
.wish {{ font-family: 'Lobster', cursive; color: #1d5c38; font-size: 19px; text-align: center; line-height: 1.15; }}
.months {{ flex: 1; display: grid; grid-template-columns: repeat(4, 1fr); grid-template-rows: repeat(3, 1fr); gap: 10px; }}
.month {{
  background: rgba(255,255,255,.9); border-radius: 10px; overflow: hidden;
  border: 2px solid #b3122a; box-shadow: 0 3px 8px rgba(120,40,0,.18);
  display: flex; flex-direction: column;
}}
.mh {{
  background: #b3122a; color: #fff; font-family: 'Lobster', cursive; font-size: 20px; text-align: center;
  padding: 2px 0 3px; letter-spacing: .5px; border-bottom: 4px solid #1d5c38;
  background-image: linear-gradient(#b3122a, #9c0f24);
}}
.mh .fl {{ font-family: sans-serif; font-size: 11px; color: #f6e3b0; margin: 0 7px; vertical-align: 3px; }}
.grid {{ flex: 1; display: grid; grid-template-columns: repeat(7, 1fr); grid-auto-rows: 1fr; padding: 3px 5px 4px; }}
.dn {{ font-size: 10px; font-weight: 900; color: #1d5c38; text-align: center; align-self: center; }}
.dn.we {{ color: #b3122a; }}
.d {{ font-size: 12.5px; font-weight: 800; color: #3a2a1f; text-align: center; display: flex; align-items: center; justify-content: center; }}
.d.we {{ color: #b3122a; }}
.d.hol {{ color: #fff; }}
.d.hol::before {{ content: ""; }}
.d.hol {{ background: radial-gradient(circle, #b3122a 0 9.5px, transparent 10.5px); }}
.legend {{ margin-top: 6px; font-size: 10px; color: #1d5c38; font-weight: 800; }}
.legend i {{ display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #b3122a; vertical-align: -1px; margin-right: 4px; }}
</style></head>
<body>
<div class="band top"></div>
<div class="bokeh" style="width:160px;height:160px;left:300px;top:90px"></div>
<div class="bokeh" style="width:120px;height:120px;left:1000px;top:640px"></div>
<div class="wrap">
  <div class="left">
    <div class="photo"></div>
    <div class="year">2027</div>
    <div class="wish">Весела Коледа и<br>Щастлива Нова година!</div>
    <div class="legend"><i></i>Официални празници в България</div>
  </div>
  <div class="months">{"".join(month_html(m) for m in range(1, 13))}</div>
</div>
<div class="band bot"></div>
</body></html>'''

(HERE / "calendar-2027.html").write_text(html, encoding="utf-8")
print("easter", easter)
