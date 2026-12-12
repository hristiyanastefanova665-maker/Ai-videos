"""Scene 2 (morning cafe, the message). VO 27.50-40.18 of the narration.

  0.0- 5.0  clips/s2_cafe.mp4 (Wan 2.2)            "На следващата сутрин всички се събрахме..."
  5.0- 9.3  keyframes/s2_phones.png: push-in, phones buzz, red glow pulses   "...всички получихме едно и също съобщение."
  9.3-11.0  red screen "6 ДНИ" (same look as the 7 ДНИ card of scene 1)      "Оставаха ни 6 дни."
 11.0-13.4  last cafe frame, slow push-in, darker                            "Решихме да потърсим помощ."
usage: python3 tools/scene2.py out/7dni_scene2.mp4
"""
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

OUT = sys.argv[1]
W, H, FPS = 1920, 1080, 24
DUR = 13.4
VO0, VO1 = 27.50, 40.40
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 150)
rng = np.random.default_rng(2)


def read_clip(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return [Image.frombytes("RGB", (W, H), raw[i:i + W * H * 3]) for i in range(0, len(raw), W * H * 3)]


def push(img, t, z0, z1, cx=0.5, cy=0.5, dx=0, dy=0):
    z = z0 + (z1 - z0) * t
    w, h = img.width / z, img.height / z
    x = cx * img.width - w / 2 + dx
    y = cy * img.height - h / 2 + dy
    x = min(max(x, 0), img.width - w); y = min(max(y, 0), img.height - h)
    return img.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + h))


def grain(im, a=10):
    arr = np.asarray(im).astype(np.int16)
    arr += rng.integers(-a, a + 1, (H, W, 1), dtype=np.int16)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def vignette():
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    return np.clip(1.15 - 0.45 * d ** 2, 0.35, 1)[..., None]


VIG = vignette()
cafe = read_clip("clips/s2_cafe.mp4")
phones = Image.open("keyframes/s2_phones.png").convert("RGB").resize((W * 2, H * 2), Image.LANCZOS)
# mask of the red screens, to pulse their glow
pa = np.asarray(phones).astype(np.float32)
red_mask = ((pa[..., 0] > 150) & (pa[..., 0] > pa[..., 1] * 1.8)).astype(np.float32)
glow = Image.fromarray((red_mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(40))
glow = np.asarray(glow).astype(np.float32)[..., None] / 255.0
last_cafe = cafe[-1]

frames = []
n = int(DUR * FPS)
for i in range(n):
    t = i / FPS
    if t < 5.0:
        im = cafe[min(i, len(cafe) - 1)]
    elif t < 9.3:
        u = (t - 5.0) / 4.3
        # buzz: short jitters twice a second
        buzz = (t * 2.2) % 1.0 < 0.18
        dx = rng.uniform(-6, 6) if buzz else 0
        dy = rng.uniform(-4, 4) if buzz else 0
        pulse = 0.5 + 0.5 * np.sin(t * 2 * np.pi * 1.1)
        arr = pa * (1 + 0.0) + glow * np.array([255, 30, 20]) * (0.25 + 0.45 * pulse) * (0.4 + 0.6 * u)
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        im = push(im, u, 1.0, 1.55, 0.36, 0.72, dx * 2, dy * 2)
    elif t < 11.0:
        u = (t - 9.3) / 1.7
        flick = 0.85 + 0.15 * rng.random()
        bg = Image.new("RGB", (W, H), (int(150 * flick), int(12 * flick), int(14 * flick)))
        d = ImageDraw.Draw(bg)
        for y in range(0, H, 6):
            d.line([(0, y), (W, y)], fill=(int(110 * flick), 8, 10), width=2)
        txt = "6 ДНИ"
        bb = d.textbbox((0, 0), txt, font=FONT)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        jx = rng.integers(-3, 4) if rng.random() < 0.25 else 0
        d.text(((W - tw) / 2 + jx, (H - th) / 2 - bb[1]), txt, font=FONT, fill=(245, 238, 230))
        im = push(bg, u, 1.0, 1.08)
        if u < 0.08 or rng.random() < 0.04:   # glitch in
            arr = np.asarray(im).copy()
            for _ in range(8):
                y = rng.integers(0, H - 40); h = rng.integers(5, 40)
                arr[y:y + h] = np.roll(arr[y:y + h], rng.integers(-120, 120), axis=1)
            im = Image.fromarray(arr)
    else:
        u = (t - 11.0) / (DUR - 11.0)
        im = push(last_cafe, u, 1.0, 1.12, 0.5, 0.48)
        im = ImageEnhance.Brightness(im).enhance(1.0 - 0.25 * u)
    arr = np.asarray(im).astype(np.float32) * VIG
    if t > DUR - 0.6:
        arr *= max(0.0, (DUR - t) / 0.6)
    if t < 0.4:
        arr *= t / 0.4
    frames.append(grain(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)), 7))

# ---- sound: VO + low drone + phone buzzes + sting on "6 ДНИ"
SR = 48000
N = int(DUR * SR)
ts = np.arange(N) / SR
vo = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(VO0), "-t", str(VO1 - VO0), "-i", "assets/voiceover.mp3",
                                   "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
mix = np.zeros(N)
mix[:len(vo)] += vo[:N]
mix += (np.sin(2 * np.pi * 43 * ts) + 0.6 * np.sin(2 * np.pi * 64.5 * ts)) * 0.03 * np.clip(ts / 2, 0, 1)
room = np.convolve(rng.standard_normal(N), np.ones(60) / 60, "same") * 0.03   # cafe room tone
mix += room * (ts < 5.0)
for k in range(9):                       # buzzes in the phones shot
    s = 5.0 + k / 2.2
    if s > 9.2:
        break
    i0, L = int(s * SR), int(0.18 * SR)
    e = np.sin(np.linspace(0, np.pi, L))
    mix[i0:i0 + L] += np.sign(np.sin(2 * np.pi * 150 * ts[:L])) * e * 0.04
i0 = int(9.3 * SR); L = int(2.0 * SR)                                       # sting + static on the card
mix[i0:i0 + L] += (np.sin(2 * np.pi * 55 * ts[:L]) * np.exp(-ts[:L] * 1.5) * 0.35
                   + rng.standard_normal(L) * 0.05 * np.exp(-ts[:L] * 2.5))
mix *= np.clip((DUR - ts) / 0.6, 0, 1)
mix /= max(1.0, np.abs(mix).max() / 0.95)
wav = "/tmp/scene2_audio.f32"
np.stack([mix, mix], 1).astype(np.float32).tofile(wav)

p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", wav,
                      "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-maxrate", "8M", "-bufsize", "16M",
                      "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], stdin=subprocess.PIPE)
for f in frames:
    p.stdin.write(f.tobytes())
p.stdin.close()
p.wait()
print(OUT, len(frames), "frames")
