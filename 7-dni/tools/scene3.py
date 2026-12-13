"""Scene 3 (the exorcist and the four objects). VO 40.42-58.46 of the narration.

  0.0- 4.2  clips/s3_exo.mp4   (Wan 2.2)   "Така се срещнахме с един екзорсист, който ни обясни,"
  4.2- 7.1  clips/s3_talk.mp4  (Wan 2.2)   "че за да премахнем проклятието, трябва да намерим определени предмети."
  7.1-13.6  keyframes/s3_items.png, camera slides along the row, one object per word:
            змийска кожа / череп на куче / пръст на жив човек / пръст от скорошен гроб
 13.6-18.6  keyframes/s4_path.png, the friends walk back with flashlights in fog
            "След като намерихме всички необходими предмети, тръгнахме обратно към екзорсиста."
usage: python3 tools/scene3.py out/7dni_scene3.mp4
"""
import sys, numpy as np
from PIL import Image
from scenelib import *

OUT = sys.argv[1]
DUR = 18.6
VO0 = 40.42
exo = read_clip("clips/s3_exo.mp4")
talk = read_clip("clips/s3_talk.mp4", crop_zoom=1.12, cx=0.55, cy=0.56)   # crop the garbled letters top-left
items = still("keyframes/s3_items.png")
path = still("keyframes/s4_path.png")
FOG = fog_layer(5)
# word times inside the scene (from the transcript, 47.50-53.74) -> x-centre of each object in the keyframe
OBJ = [(7.1, 0.14), (8.9, 0.34), (10.6, 0.60), (12.0, 0.85)]

frames = []
for i in range(int(DUR * FPS)):
    t = i / FPS
    gain = 1.0
    if t < 4.2:
        im = exo[min(i, len(exo) - 1)]
    elif t < 7.1:
        k = int((t - 4.2) * FPS) + 10
        im = talk[min(k, len(talk) - 1)]
    elif t < 13.6:
        # glide from object to object
        xs = [o[1] for o in OBJ]
        ts_ = [o[0] for o in OBJ] + [13.6]
        j = max(n for n in range(4) if ts_[n] <= t)
        u = min(1.0, (t - ts_[j]) / 0.9)
        x0 = xs[j - 1] if j > 0 else xs[0] - 0.04
        cx = x0 + (xs[j] - x0) * (u * u * (3 - 2 * u))
        z = 1.55 - 0.08 * ((t - 7.1) / 6.5)
        im = push(items, 0, z, z, cx, 0.72)
        gain = 0.93 + 0.07 * np.sin(t * 11) * np.sin(t * 3.7)       # candle flicker
    else:
        u = (t - 13.6) / (DUR - 13.6)
        im = push(path, u, 1.0, 1.18, 0.5, 0.52, 0.5, 0.48)
        arr = np.asarray(im).astype(np.float32)
        off = int(t * 60) % W
        fog = FOG[:, off:off + W] if off + W <= 2 * W else FOG[:, :W]
        arr = arr * (1 - 0.25 * fog[..., None]) + 0.25 * fog[..., None] * np.array([150, 170, 195])
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    frames.append(finish(im, t, DUR, gain=gain))

# ---- sound
n = int(DUR * SR)
ts = np.arange(n) / SR
mix = drone(n, 41.0, 0.03)
v = vo(VO0, VO0 + DUR - 0.5)
mix[:len(v)] += v[:n]
crackle = np.zeros(n)                           # candles in the exorcist's room
for s in rng.uniform(0, 13.6, 90):
    a = int(s * SR); L = int(0.01 * SR)
    crackle[a:a + L] += rng.standard_normal(L) * rng.uniform(0.01, 0.04)
mix += crackle
wind = np.convolve(rng.standard_normal(n), np.ones(80) / 80, "same") * 0.25 * np.clip((ts - 13.6) / 1.0, 0, 1)
mix += wind
for s in np.arange(13.9, DUR - 0.3, 0.27):      # footsteps on the path
    a = int(s * SR); L = int(0.07 * SR)
    mix[a:a + L] += np.convolve(rng.standard_normal(L), np.ones(4) / 4, "same") * np.exp(-np.linspace(0, 6, L)) * 0.05
mix *= np.clip((DUR - ts) / 0.6, 0, 1)
encode(frames, mix, OUT)
