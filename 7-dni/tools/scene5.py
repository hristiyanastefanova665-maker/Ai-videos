"""Scene 5 (the cursed book, the temple). VO 70.48-79.16 of the narration.

  0.0- 5.3  clips/s5_book.mp4    Maria opens the old book, red symbols glow   "Докато вървяхме, открихме една стара книга. Оказа се, че тя е прокълната."
  5.3- 9.6  clips/s5_temple.mp4  the ten friends see the abandoned temple    "Продължихме пътя си и скоро намерихме изоставен храм."
usage (from 7-dni/): PYTHONPATH=tools python3 tools/scene5.py out/7dni_scene5.mp4
"""
import sys, numpy as np
from scenelib import *

OUT = sys.argv[1]
DUR = 9.6
VO0 = 70.48
book = read_clip("clips/s5_book.mp4")
temple = read_clip("clips/s5_temple.mp4")
frames = []
for i in range(int(DUR * FPS)):
    t = i / FPS
    if t < 5.3:
        im = book[min(i, len(book) - 1)]
    else:
        k = int((t - 5.3) * FPS)
        im = temple[k] if k < len(temple) else push(temple[-1], (k - len(temple)) / 48, 1.0, 1.03)
    frames.append(finish(im, t, DUR, fade_out=0.8))

n = int(DUR * SR)
ts = np.arange(n) / SR
mix = drone(n, 41.0, 0.03)
v = vo(VO0, VO0 + 8.75)
mix[:len(v)] += v[:n]
mix += np.convolve(rng.standard_normal(n), np.ones(80) / 80, "same") * 0.25
a = int(1.2 * SR); L = int(1.5 * SR)                     # pages + low whisper-like swell on "прокълната"
mix[a:a + L] += np.convolve(rng.standard_normal(L), np.ones(12) / 12, "same") * np.sin(np.linspace(0, np.pi, L)) * 0.05
a = int(3.2 * SR); L = int(2.0 * SR)
mix[a:a + L] += np.sin(2 * np.pi * 55 * ts[:L]) * np.exp(-ts[:L] * 1.6) * 0.3
a = int(5.3 * SR); L = int(4.0 * SR)                     # low choir-like pad for the temple reveal
mix[a:a + L] += (np.sin(2 * np.pi * 110 * ts[:L]) + np.sin(2 * np.pi * 164.8 * ts[:L])) * np.sin(np.linspace(0, np.pi, L)) * 0.02
mix *= np.clip((DUR - ts) / 0.8, 0, 1)
encode(frames, mix, OUT)
