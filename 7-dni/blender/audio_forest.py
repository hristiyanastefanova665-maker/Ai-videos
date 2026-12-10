"""Sound for the Blender forest test: wind, footsteps on leaves, low drone + VO 64.75-70.45 s."""
import subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import butter, lfilter

SR = 48000
DUR = 10.0
out = sys.argv[1]
n = int(SR * DUR)
t = np.arange(n) / SR
rng = np.random.default_rng(7)

def bp(x, lo, hi):
    b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], "band")
    return lfilter(b, a, x)

wind = bp(rng.standard_normal(n), 120, 900) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * t + 1) ** 2) * 0.05
drone = (np.sin(2 * np.pi * 41 * t) + 0.5 * np.sin(2 * np.pi * 61.5 * t + 0.3 * np.sin(2 * np.pi * 0.2 * t))) * 0.035
steps = np.zeros(n)
for k in range(10):                      # ten walkers, 0.55 s per step
    ph = rng.uniform(0, 0.55)
    for s in np.arange(ph, DUR, 0.55 + rng.uniform(-0.02, 0.02)):
        i = int(s * SR)
        L = int(0.09 * SR)
        if i + L >= n:
            break
        env = np.exp(-np.linspace(0, 7, L))
        steps[i:i + L] += bp(rng.standard_normal(L), 300, 4000) * env * rng.uniform(0.02, 0.05) / (1 + k * 0.15)
fade = np.clip(t / 1.5, 0, 1) * np.clip((DUR - t) / 1.0, 0, 1)
bed = (wind + drone + steps) * fade

vo = subprocess.run(["ffmpeg", "-v", "error", "-ss", "64.75", "-t", "5.7", "-i", "assets/voiceover.mp3",
                     "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
vo = np.frombuffer(vo, np.float32)
st = int(2.6 * SR)
bed[st:st + len(vo)] += vo[: n - st]
bed /= max(1.0, np.abs(bed).max() / 0.95)
sf.write(out, np.stack([bed, bed], 1), SR)
