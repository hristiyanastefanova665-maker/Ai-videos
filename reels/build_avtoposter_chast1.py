#!/usr/bin/env python3
"""Instagram Reel assembly: segments + photo Ken Burns + captions + music."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = os.path.dirname(os.path.abspath(__file__))
SEG, PH, OUT = f"{S}/seg", f"{S}/ph", f"{S}/out"
os.makedirs(OUT, exist_ok=True)
FPS = 30
W, H = 1080, 1920

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)

# ---------------- timeline (frames) ----------------
# (name, source file, trim start frame, length frames)
video_pieces = [
    ("s01", 0, 80), ("s02", 0, 48), ("s03", 0, 42), ("s05", 2, 39),
    ("s06", 0, 30), ("s07", 1, 40), ("s08", 10, 79), ("s09", 0, 40),
]
XF = 12  # photo crossfade frames (0.4s)
photo_len = [79, 80, 79, 123]  # visible lengths, P1..P4

# ---------------- photo composites ----------------
def full_frame_comp(src, scale_w=1080, top=330, box=None):
    """Whole photo (or box), full width, on blurred extension of itself (2x res)."""
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(box)
    k = 2
    fw = scale_w * k
    fg = im.resize((fw, round(im.height * fw / im.width)), Image.LANCZOS)
    bg = im.resize((round(im.width * H * k / im.height), H * k), Image.LANCZOS)
    x0 = (bg.width - W * k) // 2
    bg = bg.crop((x0, 0, x0 + W * k, H * k)).filter(ImageFilter.GaussianBlur(60))
    bg = Image.eval(bg, lambda v: int(v * 0.62))
    canvas = bg.copy()
    # feathered top/bottom edges of the fg
    mask = Image.new("L", fg.size, 255)
    md = ImageDraw.Draw(mask)
    feather = 140 * k // 2
    for i in range(feather):
        a = int(255 * i / feather)
        md.line([(0, i), (fg.width, i)], fill=a)
        md.line([(0, fg.height - 1 - i), (fg.width, fg.height - 1 - i)], fill=a)
    canvas.paste(fg, ((W * k - fg.width) // 2, top * k), mask)
    return canvas

def detail_crop(src, box):
    im = Image.open(src).convert("RGB").crop(box)
    return im.resize((W * 2, H * 2), Image.LANCZOS)

photos = [
    # P1: detail – grille + logo on the top panel (6303)
    ("P1", lambda: detail_crop(f"{PH}/p6303.png", (660, 0, 1560, 1600)), 1.00, 1.08, 0.62),
    # P2: whole framed poster (6304)
    ("P2", lambda: full_frame_comp(f"{PH}/p6304.png", top=360), 1.00, 1.05, 0.55),
    # P3: detail – middle + bottom panel (6302)
    ("P3", lambda: full_frame_comp(f"{PH}/p6302.png", top=470, box=(380, 980, 1780, 2400)), 1.06, 1.00, 0.6),
    # P4: whole framed poster (6303), slow pull-out for the end card
    ("P4", lambda: full_frame_comp(f"{PH}/p6303.png", top=330), 1.07, 1.00, 0.5),
]

def render_photo(name, make, z0, z1, cy, nframes):
    png = f"{OUT}/{name}.png"
    make().save(png)
    D = nframes / FPS
    run(f'ffmpeg -v error -y -loop 1 -framerate {FPS} -t {D:.4f} -i {png} '
        f'-vf "scale=w=\'trunc({W}*({z0}+({z1}-{z0})*t/{D:.4f})/2)*2\':h=-2:eval=frame:flags=lanczos,'
        f'crop={W}:{H}:x=(iw-{W})/2:y=(ih-{H})*{cy},setsar=1,format=yuv420p" '
        f'-frames:v {nframes} -c:v libx264 -crf 12 -preset fast -r {FPS} {OUT}/{name}.mp4')

# ---------------- captions ----------------
FONT_R = "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"
FONT_B = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
GOLD = (255, 207, 112, 255)
WHITE = (255, 255, 255, 255)
CAP_TOP, CAP_H = 125, 420

def emoji_img(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * size / im.height), size), Image.LANCZOS)

def render_caption(path, lines, size=66, only_line=None):
    """lines: list of list of (text, emph) or str; emoji tokens start with '#E:'"""
    def tok(t):
        return (t, False) if isinstance(t, str) else t
    while True:
        fr, fb = ImageFont.truetype(FONT_R, size), ImageFont.truetype(FONT_B, size)
        widths = []
        for ln in lines:
            w = 0
            for t, e in map(tok, ln):
                if t.startswith("#E:"):
                    w += emoji_img(t[3:], size).width + 14
                else:
                    w += (fb if e else fr).getlength(t)
            widths.append(w)
        if max(widths) <= 960 or size < 40:
            break
        size -= 2
    lh = int(size * 1.25)
    txt = Image.new("RGBA", (W, CAP_H))
    shadow_mask = Image.new("L", (W, CAP_H))
    d, sd = ImageDraw.Draw(txt), ImageDraw.Draw(shadow_mask)
    y = (CAP_H - lh * len(lines)) // 2
    for i, ln in enumerate(lines):
        x = (W - widths[i]) / 2
        draw = only_line is None or only_line == i
        for t, e in map(tok, ln):
            if t.startswith("#E:"):
                em = emoji_img(t[3:], size)
                if draw:
                    txt.alpha_composite(em, (int(x) + 12, y + int(size * 0.14)))
                x += em.width + 14
                continue
            f = fb if e else fr
            if draw:
                d.text((x, y), t, font=f, fill=GOLD if e else WHITE)
                sd.text((x, y), t, font=f, fill=255, stroke_width=2, stroke_fill=255)
            x += f.getlength(t)
        y += lh
    # soft drop shadow + discreet contour
    blur = shadow_mask.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.70))
    contour = shadow_mask.filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: int(v * 0.45))
    out = Image.new("RGBA", (W, CAP_H))
    sh = Image.new("RGBA", (W, CAP_H), (0, 0, 0, 255)); sh.putalpha(blur)
    out.alpha_composite(sh, (0, 4))
    ct = Image.new("RGBA", (W, CAP_H), (0, 0, 0, 255)); ct.putalpha(contour)
    out.alpha_composite(ct)
    out.alpha_composite(txt)
    out.save(path)

E = True
captions = [
    # (start s, end s, lines, kwargs)
    (0.03, 2.60, [["Какво подаряваш на човек,"], ["който ", ("обича колата си…", E)]], {}),
    (2.67, 5.60, [["…и вече има"], [("автопостер?", E), "#E:👀"]], {}),
    (5.67, 7.93, [["Нещо лично."], [("Нещо специално.", E)]], {"only_line": 0}),
    (6.97, 7.93, [["Нещо лично."], [("Нещо специално.", E)]], {"only_line": 1}),
    (7.97, 10.57, [["Спомените с ", ("любимата кола", E), "…"]], {}),
    (10.63, 13.20, [["…заслужават повече"], ["от място в ", ("телефона.", E)]], {}),
    (13.27, 15.83, [[("Превърни", E), " любимата му кола"]], {}),
    (15.90, 18.50, [["в нещо, което може да гледа"], [("всеки ден.", E), "#E:❤️"]], {}),
    (18.57, 21.13, [[("Част 1", E), " от идеите за подарък"], ["за автомобилни фенове."]], {}),
    (21.20, 25.00, [["Следи за ", ("част 2!", E)]], {"size": 84}),
]

def top_gradient(path):
    g = Image.new("RGBA", (W, 760))
    d = ImageDraw.Draw(g)
    for yy in range(760):
        a = int(105 * (1 - yy / 760) ** 1.6)
        d.line([(0, yy), (W, yy)], fill=(0, 0, 0, a))
    g.save(path)

def main():
    # 1) trim video pieces to exact frame counts
    parts = []
    for name, ss, n in video_pieces:
        p = f"{OUT}/v_{name}.mp4"
        run(f'ffmpeg -v error -y -i {SEG}/{name}.mp4 -vf "trim=start_frame={ss}:end_frame={ss+n},setpts=PTS-STARTPTS,format=yuv420p" '
            f'-c:v libx264 -crf 12 -preset fast -r {FPS} {p}')
        parts.append(p)
    with open(f"{OUT}/vlist.txt", "w") as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    run(f"ffmpeg -v error -y -f concat -safe 0 -i {OUT}/vlist.txt -c copy {OUT}/A.mp4")

    # 2) photo pieces with crossfades
    for i, (name, make, z0, z1, cy) in enumerate(photos):
        n = photo_len[i] + (XF if i < len(photos) - 1 else 0)
        render_photo(name, make, z0, z1, cy, n)
    xf = XF / FPS
    inputs = " ".join(f"-i {OUT}/{p[0]}.mp4" for p in photos)
    fc, last, t = [], "[0:v]", 0.0
    for i in range(1, len(photos)):
        t += photo_len[i - 1] / FPS
        lab = f"[x{i}]"
        fc.append(f"{last}[{i}:v]xfade=transition=fade:duration={xf:.4f}:offset={t:.4f}{lab}")
        last = lab
    run(f'ffmpeg -v error -y {inputs} -filter_complex "{";".join(fc)}" -map "{last}" -c:v libx264 -crf 12 -preset fast -r {FPS} {OUT}/B.mp4')

    # 3) captions + gradient
    top_gradient(f"{OUT}/grad.png")
    cap_inputs, fc = [], []
    for i, (st, en, lines, kw) in enumerate(captions):
        p = f"{OUT}/cap{i}.png"
        render_caption(p, lines, **kw)
        cap_inputs.append((p, st, en))
    total_frames = sum(n for _, _, n in video_pieces) + sum(photo_len)
    total = total_frames / FPS
    inp = f"-i {OUT}/A.mp4 -i {OUT}/B.mp4 -loop 1 -i {OUT}/grad.png "
    inp += " ".join(f"-loop 1 -t {en - st + 0.1:.3f} -i {p}" for p, st, en in cap_inputs)
    music_idx = 3 + len(cap_inputs)
    inp += f" -i {S}/music/m1.mp3"
    fc.append("[0:v][1:v]concat=n=2:v=1:a=0,setsar=1[base]")
    fc.append("[base][2:v]overlay=0:0:shortest=0[g0]")
    last = "[g0]"
    for i, (p, st, en) in enumerate(cap_inputs):
        d = en - st
        fc.append(f"[{3+i}:v]format=rgba,fade=t=in:st=0:d=0.25:alpha=1,fade=t=out:st={d-0.2:.3f}:d=0.2:alpha=1,"
                  f"setpts=PTS+{st:.3f}/TB[c{i}]")
        fc.append(f"{last}[c{i}]overlay=x=0:y='{CAP_TOP}+22*max(0\\,1-(t-{st:.3f})/0.35)':"
                  f"enable='between(t,{st:.3f},{en:.3f})':eof_action=pass[o{i}]")
        last = f"[o{i}]"
    fc.append(f"{last}fade=t=out:st={total-0.6:.3f}:d=0.6,format=yuv420p[vout]")
    fc.append(f"[{music_idx}:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,"
              f"afade=t=in:st=0:d=0.05,afade=t=out:st={total-1.2:.3f}:d=1.2,"
              f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    run(f'ffmpeg -v error -y {inp} -filter_complex "{";".join(fc)}" -map "[vout]" -map "[aout]" '
        f'-t {total:.3f} -r {FPS} -c:v libx264 -profile:v high -level 4.2 -preset slow -crf 17 -maxrate 14M -bufsize 28M '
        f'-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 '
        f'-c:a aac -b:a 256k -ar 48000 -movflags +faststart {OUT}/reel.mp4')
    print("total", total)

if __name__ == "__main__":
    main()
