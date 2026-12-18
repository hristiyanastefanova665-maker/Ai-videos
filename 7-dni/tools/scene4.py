"""Scene 4 (the fortune teller). VO 58.48-70.22 of the narration.

  0.0- 2.5  clips/s4_path.mp4  the friends walk on the forest path   "Но по пътя срещнахме една врачка."
  2.5- 6.4  clips/s4_witch.mp4 the fortune teller with her lantern    "Тя ни предупреди, че екзорсистът има лоши намерения към нас."
  6.4-12.6  clips/s4_turn.mp4  they look at each other, turn and walk deeper into the forest
            "Затова решихме да не се връщаме при него и продължихме навътре в гората, за да потърсим друга помощ."
usage (from 7-dni/): PYTHONPATH=tools python3 tools/scene4.py out/7dni_scene4.mp4
"""
import sys, numpy as np
from scenelib import *

OUT = sys.argv[1]
DUR = 12.6
VO0 = 58.48
path = read_clip("clips/s4_path.mp4")
witch = read_clip("clips/s4_witch.mp4")
turn = read_clip("clips/s4_turn.mp4", crop_zoom=1.25, cx=0.5, cy=0.40)   # crop the garbled label on the ground

frames = []
for i in range(int(DUR * FPS)):
    t = i / FPS
    if t < 2.5:
        im = path[min(i + 40, len(path) - 1)]
    elif t < 6.4:
        im = witch[min(int((t - 2.5) * FPS), len(witch) - 1)]
    else:
        k = int((t - 6.4) * FPS)
        if k < len(turn):
            im = turn[k]
        else:
            im = push(turn[-1], (k - len(turn)) / (DUR * FPS), 1.0, 1.06)
    frames.append(finish(im, t, DUR, fade_out=1.0))

# ---- sound: VO, drone, wind, footsteps, lantern creak under the warning
n = int(DUR * SR)
ts = np.arange(n) / SR
mix = drone(n, 39.0, 0.03)
v = vo(VO0, VO0 + 11.9)   # stop before scene 5 starts (70.48)
mix[:len(v)] += v[:n]
mix += np.convolve(rng.standard_normal(n), np.ones(80) / 80, "same") * 0.28
for s in list(np.arange(0.1, 2.4, 0.27)) + list(np.arange(9.0, DUR - 0.5, 0.3)):
    a = int(s * SR); L = int(0.07 * SR)
    mix[a:a + L] += np.convolve(rng.standard_normal(L), np.ones(4) / 4, "same") * np.exp(-np.linspace(0, 6, L)) * 0.05
for s in (2.9, 4.6):                                   # lantern creak
    a = int(s * SR); L = int(0.35 * SR)
    f = 520 + 140 * np.sin(np.linspace(0, 3, L))
    mix[a:a + L] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, L)) * 0.012
mix *= np.clip((DUR - ts) / 1.0, 0, 1)
encode(frames, mix, OUT)
