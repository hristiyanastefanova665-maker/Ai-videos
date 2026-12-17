"""Scene 7 (the nun). VO 87.58-103.28 of the narration.

  0.0- 3.6  clips/s7_shadow.mp4  the nun at the end of the nave steps forward  "Но в храма имаше и още някой. Една монахиня."
  3.6- 9.2  clips/s7_nun.mp4     close-up (centre crop, the sides of the keyframe had stray faces)
            "Тя ни обясни, че за да премахнем и другото проклятие, един от нас трябва да умре."
  9.2-12.8  clips/s7_looks1.mp4  Christiana, Filip, Ani look at each other   "Всички се спогледахме. Никой не знаеше какво да направим."
 12.8-16.3  clips/s7_wide.mp4    all ten frozen, the nun behind them           "Не знаехме кой от нас трябва да бъде жертвата."
usage (from 7-dni/): PYTHONPATH=tools python3 tools/scene7.py out/7dni_scene7.mp4
"""
import sys, numpy as np
from scenelib import *

OUT = sys.argv[1]
DUR = 16.3
VO0 = 87.58
shadow = read_clip("clips/s7_shadow.mp4")
nun = read_clip("clips/s7_nun.mp4", crop_zoom=1.75, cx=0.55, cy=0.44)
looks = read_clip("clips/s7_looks1.mp4")
wide = read_clip("clips/s7_wide.mp4")
frames = []
for i in range(int(DUR * FPS)):
    t = i / FPS
    if t < 3.6:
        im = shadow[min(i + 24, len(shadow) - 1)]
    elif t < 9.2:
        k = int((t - 3.6) * FPS)
        im = nun[k] if k < len(nun) else push(nun[-1], (k - len(nun)) / 20, 1.0, 1.04)
    elif t < 12.8:
        im = looks[min(int((t - 9.2) * FPS) + 10, len(looks) - 1)]
    else:
        im = wide[min(int((t - 12.8) * FPS), len(wide) - 1)]
    frames.append(finish(im, t, DUR, fade_out=1.2, gain=0.95 + 0.05 * np.sin(t * 9) * np.sin(t * 3.1)))

n = int(DUR * SR)
ts = np.arange(n) / SR
mix = drone(n, 37.0, 0.035)
v = vo(VO0, VO0 + 15.8)
mix[:len(v)] += v[:n]
for s in rng.uniform(0, DUR, 70):                      # candle crackle
    a = int(s * SR); L = int(0.01 * SR)
    mix[a:a + L] += rng.standard_normal(L) * rng.uniform(0.01, 0.03)
for s in (0.6, 1.5, 2.4):                               # her footsteps on stone
    a = int(s * SR); L = int(0.12 * SR)
    mix[a:a + L] += np.sin(2 * np.pi * 90 * ts[:L]) * np.exp(-ts[:L] * 40) * 0.15
a = int(3.6 * SR); L = int(2.5 * SR)                    # sting on the close-up
mix[a:a + L] += (np.sin(2 * np.pi * 52 * ts[:L]) * 0.35 + rng.standard_normal(L) * 0.04) * np.exp(-ts[:L] * 1.4)
a = int(7.1 * SR); L = int(2.0 * SR)                    # "един от нас трябва да умре" - low hit
mix[a:a + L] += np.sin(2 * np.pi * 41 * ts[:L]) * np.exp(-ts[:L] * 1.2) * 0.35
for b in np.arange(9.3, DUR - 1.0, 0.85):               # heartbeat under the silence
    for off, g in ((0, 0.3), (0.22, 0.2)):
        a = int((b + off) * SR); L = int(0.15 * SR)
        mix[a:a + L] += np.sin(2 * np.pi * 50 * ts[:L]) * np.exp(-ts[:L] * 30) * g
mix *= np.clip((DUR - ts) / 1.2, 0, 1)
encode(frames, mix, OUT)
