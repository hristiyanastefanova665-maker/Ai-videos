"""Builds a 2027 wall calendar (A4 portrait) as an editable PPTX for Canva.

Page 1: whole year on one page, photo on top.
Pages 2-13: one month per page, photo on top.
No AI: layout is drawn element by element with python-pptx.
"""
import calendar
import datetime as dt
import sys
from pptx import Presentation
from pptx.util import Mm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

PHOTO = sys.argv[1]
OUT = sys.argv[2]
YEAR = 2027
FONT = "Montserrat"

BG = RGBColor(0xFB, 0xF6, 0xEE)
RED = RGBColor(0x9E, 0x1B, 0x22)
GOLD = RGBColor(0xB8, 0x8A, 0x2E)
INK = RGBColor(0x2B, 0x2B, 0x2B)
GREY = RGBColor(0x8A, 0x84, 0x7A)

MONTHS = ["Януари", "Февруари", "Март", "Април", "Май", "Юни", "Юли",
          "Август", "Септември", "Октомври", "Ноември", "Декември"]
DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Нд"]

# Official Bulgarian public holidays 2027 (Orthodox Easter = 2 May 2027)
HOLIDAYS = {
    dt.date(2027, 1, 1): "Нова година",
    dt.date(2027, 3, 3): "Освобождението на България",
    dt.date(2027, 4, 30): "Велики петък",
    dt.date(2027, 5, 1): "Ден на труда / Велика събота",
    dt.date(2027, 5, 2): "Великден",
    dt.date(2027, 5, 3): "Великден (втори ден)",
    dt.date(2027, 5, 6): "Гергьовден",
    dt.date(2027, 5, 24): "Ден на българската просвета и култура",
    dt.date(2027, 9, 6): "Съединението на България",
    dt.date(2027, 9, 22): "Независимостта на България",
    dt.date(2027, 12, 24): "Бъдни вечер",
    dt.date(2027, 12, 25): "Рождество Христово",
    dt.date(2027, 12, 26): "Рождество Христово",
}

cal = calendar.Calendar(firstweekday=0)  # Monday first

prs = Presentation()
prs.slide_width = Mm(210)
prs.slide_height = Mm(297)
blank = prs.slide_layouts[6]


def bg(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BG


def text(slide, x, y, w, h, s, size, color=INK, bold=False, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, spacing=None):
    tb = slide.shapes.add_textbox(Mm(x), Mm(y), Mm(w), Mm(h))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = s
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.name = FONT
    r.font.color.rgb = color
    if spacing is not None:
        rPr = r._r.get_or_add_rPr()
        rPr.set("spc", str(spacing))
    return tb


def line(slide, x, y, w, color=GOLD, h=0.4):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Mm(x), Mm(y), Mm(w), Mm(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    return sh


def photo(slide, x, y, w):
    h = w * 1025 / 1535
    # thin gold frame behind photo
    fr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Mm(x - 1.2), Mm(y - 1.2), Mm(w + 2.4), Mm(h + 2.4))
    fr.fill.solid()
    fr.fill.fore_color.rgb = GOLD
    fr.line.fill.background()
    slide.shapes.add_picture(PHOTO, Mm(x), Mm(y), Mm(w), Mm(h))
    return y + h


def day_color(d):
    if d in HOLIDAYS or d.weekday() == 6:
        return RED
    if d.weekday() == 5:
        return RED
    return INK


# ---------- Page 1: year at a glance ----------
s = prs.slides.add_slide(blank)
bg(s)
bottom = photo(s, 12, 12, 186)
text(s, 10, bottom + 3, 190, 16, str(YEAR), 40, RED, bold=True, spacing=1200)
line(s, 80, bottom + 19.5, 50)

top0 = bottom + 23
colw, gap = 58, 6
rowh = (285 - top0) / 4
cell = colw / 7
for m in range(1, 13):
    col, row = (m - 1) % 3, (m - 1) // 3
    x0 = 12 + col * (colw + gap)
    y0 = top0 + row * rowh
    text(s, x0, y0, colw, 4.5, MONTHS[m - 1].upper(), 8, RED, bold=True, spacing=150)
    for i, dname in enumerate(DAYS):
        text(s, x0 + i * cell, y0 + 5, cell, 3.2, dname, 5, GREY, bold=True)
    for wi, week in enumerate(cal.monthdatescalendar(YEAR, m)):
        for di, d in enumerate(week):
            if d.month != m:
                continue
            c = day_color(d)
            text(s, x0 + di * cell, y0 + 8.6 + wi * 3.6, cell, 3.4, str(d.day), 6.5, c,
                 bold=d in HOLIDAYS)

# ---------- Pages 2-13: one month each ----------
for m in range(1, 13):
    s = prs.slides.add_slide(blank)
    bg(s)
    bottom = photo(s, 12, 12, 186)
    text(s, 12, bottom + 4, 140, 14, MONTHS[m - 1].upper(), 30, RED, bold=True,
         align=PP_ALIGN.LEFT, spacing=400)
    text(s, 150, bottom + 4, 48, 14, str(YEAR), 30, GOLD, bold=True, align=PP_ALIGN.RIGHT)
    line(s, 12, bottom + 19.5, 186)

    gx, gw = 12, 186
    cw = gw / 7
    hy = bottom + 23
    for i, dname in enumerate(DAYS):
        text(s, gx + i * cw, hy, cw, 6, dname.upper(), 10,
             RED if i >= 5 else GREY, bold=True, spacing=100)
    weeks = cal.monthdatescalendar(YEAR, m)
    gy = hy + 8
    holi = [(d, n) for d, n in HOLIDAYS.items() if d.month == m]
    gh = (270 if holi else 282) - gy
    rh = gh / len(weeks)
    for wi, week in enumerate(weeks):
        line(s, gx, gy + wi * rh, gw, RGBColor(0xE4, 0xD9, 0xC6), 0.3)
        for di, d in enumerate(week):
            if d.month != m:
                continue
            text(s, gx + di * cw + 2, gy + wi * rh + 1.5, cw - 4, rh - 3, str(d.day), 20,
                 day_color(d), bold=d in HOLIDAYS, anchor=MSO_ANCHOR.TOP)
    line(s, gx, gy + len(weeks) * rh, gw, RGBColor(0xE4, 0xD9, 0xC6), 0.3)

    if holi:
        txt = "   •   ".join(f"{d.day} – {n}" for d, n in sorted(holi))
        text(s, 12, 273, 186, 12, txt, 8, RED, align=PP_ALIGN.CENTER)

prs.save(OUT)
print("saved", OUT)
