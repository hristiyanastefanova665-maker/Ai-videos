"""Scene 8 (the decision, the ending). VO 103.36-116.43 of the narration (to the end of the voice).

  0.0- 1.9  clips/s8_nod.mp4     the friends look at each other, decided      "Накрая взехме решение."
  1.9- 5.0  clips/s8_vcr.mp4     a hand takes the cursed cassette, the TV's red light comes on
            "Решихме да пуснем прокълнатата касета на монахинята."
  5.0- 9.4  clips/s8_chain.mp4   the nun chained to the chair before the TV
            "Вързахме я за един стол с вериги, за да умре тя и проклятието да изчезне."
  9.4-17.5  keyframes/s8_end.png wide shot, slow pull back, TV glow flickers, candles dim, fade to black
            "Но дали това наистина ще сложи край на всичко?"
(keyframes/s8_face.png was not used: the model put the nun inside the TV, which is not the story.)
usage (from 7-dni/): PYTHONPATH=tools python3 tools/scene8.py out/7dni_scene8.mp4
"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scenelib import *

OUT = sys.argv[1]
DUR = 17.5
VO0 = 103.36
nod = read_clip("clips/s8_nod.mp4")
vcr = read_clip("clips/s8_vcr.mp4")
chain = read_clip("clips/s8_chain.mp4")
end = still("keyframes/s8_end.png")
ea = np.asarray(end).astype(np.float32)
# mask of the bright TV screen to flicker it, and of the warm candles to dim them
tv = ((ea.mean(2) > 170) & (ea[..., 2] > ea[..., 0] + 20)).astype(np.float32)
tv = np.asarray(Image.fromarray((tv * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(30))).astype(np.float32)[..., None] / 255
warm = ((ea[..., 0] > 150) & (ea[..., 0] > ea[..., 2] + 40)).astype(np.float32)
warm = np.asarray(Image.fromarray((warm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(25))).astype(np.float32)[..., None] / 255

frames = []
for i in range(int(DUR * FPS)):
    t = i / FPS
    if t < 1.9:
        im = nod[min(i + 30, len(nod) - 1)]
    elif t < 5.0:
        im = vcr[min(int((t - 1.9) * FPS) + 20, len(vcr) - 1)]
    elif t < 9.4:
        k = int((t - 5.0) * FPS)
        im = chain[k] if k < len(chain) else push(chain[-1], (k - len(chain)) / 12, 1.0, 1.02)
    else:
        u = (t - 9.4) / (DUR - 9.4)
        fl = 0.75 + 0.25 * rng.random()
        dim = max(0.0, 1 - u * 1.3)                       # candles go out
        arr = ea * (1 - warm * (1 - dim) * 0.85) + tv * np.array([60, 90, 140]) * (fl - 0.8)
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        im = push(img, u, 1.35, 1.12, 0.52, 0.5, 0.52, 0.53)   # slow pull back (crop keeps the stray mark out)
    frames.append(finish(im, t, DUR, fade_out=3.0, gain=0.95 + 0.05 * np.sin(t * 9) * np.sin(t * 3.1)))

n = int(DUR * SR)
ts = np.arange(n) / SR
mix = drone(n, 36.0, 0.035)
v = vo(VO0, VO0 + 13.1)
mix[:len(v)] += v[:n]
a = int(4.4 * SR); L = int(0.25 * SR)                  # cassette clunk into the player
mix[a:a + L] += np.sin(2 * np.pi * 120 * ts[:L]) * np.exp(-ts[:L] * 25) * 0.4
for s in (5.1, 5.9, 6.6, 7.8):                          # chains
    a = int(s * SR); L = int(0.4 * SR)
    for f in (1800, 2650, 3400):
        mix[a:a + L] += np.sin(2 * np.pi * f * ts[:L] + rng.uniform(0, 6)) * np.exp(-ts[:L] * 12) * 0.015
static = rng.standard_normal(n) * 0.03                  # TV static from when the tape plays
mix += static * np.clip((ts - 4.6) / 0.5, 0, 1) * np.clip((DUR - 1.5 - ts) / 2.0, 0, 1)
a = int(9.4 * SR); L = int(6.0 * SR)                    # long low tone under the last question
mix[a:a + L] += np.sin(2 * np.pi * 34 * ts[:L]) * np.exp(-ts[:L] * 0.35) * 0.3
mix *= np.clip((DUR - ts) / 3.0, 0, 1)
encode(frames, mix, OUT)
