"""Scene 6 (treasure and the second book). VO 79.30-87.54 of the narration.

  0.0- 3.4  clips/s6_inside.mp4  the friends around the chest of gold   "Вътре открихме съкровище и още една книга."
  3.4- 8.9  clips/s6_book2.mp4   Stefan and Maria read the second book  "Именно от нея разбрахме как можем да премахнем проклятието от първата книга."
usage (from 7-dni/): PYTHONPATH=tools python3 tools/scene6.py out/7dni_scene6.mp4
"""
import sys, numpy as np
from scenelib import *

OUT = sys.argv[1]
DUR = 8.9
VO0 = 79.30
inside = read_clip("clips/s6_inside.mp4")
book = read_clip("clips/s6_book2.mp4")
frames = []
for i in range(int(DUR * FPS)):
    t = i / FPS
    if t < 3.4:
        im = inside[min(i + 20, len(inside) - 1)]
    else:
        k = int((t - 3.4) * FPS)
        im = book[k] if k < len(book) else push(book[-1], (k - len(book)) / 24, 1.0, 1.03)
    frames.append(finish(im, t, DUR, fade_out=0.7, gain=0.95 + 0.05 * np.sin(t * 9) * np.sin(t * 3.1)))

n = int(DUR * SR)
ts = np.arange(n) / SR
mix = drone(n, 40.0, 0.03)
v = vo(VO0, VO0 + 8.3)
mix[:len(v)] += v[:n]
for s in rng.uniform(0, 3.3, 14):                      # coins clinking
    a = int(s * SR); L = int(0.25 * SR)
    f = rng.uniform(2500, 4200)
    mix[a:a + L] += np.sin(2 * np.pi * f * ts[:L]) * np.exp(-ts[:L] * 25) * 0.02
for s in rng.uniform(0, DUR, 50):                      # candle crackle
    a = int(s * SR); L = int(0.01 * SR)
    mix[a:a + L] += rng.standard_normal(L) * rng.uniform(0.01, 0.03)
a = int(3.6 * SR); L = int(0.6 * SR)                   # heavy page turn
mix[a:a + L] += np.convolve(rng.standard_normal(L), np.ones(20) / 20, "same") * np.sin(np.linspace(0, np.pi, L)) * 0.15
mix *= np.clip((DUR - ts) / 0.7, 0, 1)
encode(frames, mix, OUT)
