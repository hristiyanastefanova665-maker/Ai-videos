"""Builds out/soundtrack.wav: original Christmas instrumental + sound design, mixed under the voiceover.
Everything is synthesised here (no third-party music), so it is free to use.
Usage: python3 soundtrack.py
"""
import numpy as np, wave, os
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 37.0
N = int(SR * DUR)
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(5)

def tt(d): return np.arange(int(d * SR)) / SR
def env_ad(d, a, dec):
    t = tt(d); e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / dec); return e
def place(buf, sig, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf): return
    sig = sig[: len(buf) - i]
    if sig.ndim == 1 and buf.ndim == 2: sig = np.stack([sig, sig], 1)
    buf[i:i + len(sig)] += sig * gain
def pan(sig, p):  # p -1..1
    l = np.cos((p + 1) * np.pi / 4); r = np.sin((p + 1) * np.pi / 4)
    return np.stack([sig * l, sig * r], 1)
def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'lowpass', fs=SR, output='sos'), x)
def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'highpass', fs=SR, output='sos'), x)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)

# ---------------- instruments ----------------
def celesta(m, d=2.2, vel=1.0):
    f = mtof(m); t = tt(d)
    s = (np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*2*f*t)*np.exp(-t/.25) + .12*np.sin(2*np.pi*4.02*f*t)*np.exp(-t/.08))
    return s * env_ad(d, .003, .9) * vel
def bell(m, d=5.0, vel=1.0):
    f = mtof(m); t = tt(d)
    parts = [(.5, 1, 2.6), (1, 1, 2.0), (1.19, .55, 1.4), (1.56, .45, 1.1), (2.0, .35, .9), (2.51, .22, .6), (3.01, .15, .45), (4.1, .1, .25)]
    s = sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/dec) for r, a, dec in parts)
    return s * np.minimum(1, t/.002) * vel * .4
def pad(ms, d, vel=1.0, bright=6):
    t = tt(d); s = np.zeros_like(t)
    for m in ms:
        f = mtof(m)
        for det in (-0.07, 0.0, 0.07):
            ff = f * 2 ** (det / 12)
            vib = 1 + .0015*np.sin(2*np.pi*4.6*t + rng.random()*6)
            for h in range(1, bright + 1):
                s += np.sin(2*np.pi*ff*h*t*vib + rng.random()*6) / (h ** 1.6)
    a = np.minimum(1, t / .9) * np.minimum(1, (d - t) / 1.0).clip(0, 1)
    return s * a * vel / (len(ms) * 3)
def piano(m, d=3.0, vel=1.0):
    f = mtof(m); t = tt(d)
    s = sum((1/h**1.3)*np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*(.6+h*.35)) for h in range(1, 9))
    return s * np.minimum(1, t/.004) * vel * .5
def bass(m, d, vel=1.0):
    f = mtof(m); t = tt(d)
    s = np.sin(2*np.pi*f*t) + .25*np.sin(2*np.pi*2*f*t)
    return s * np.minimum(1, t/.02) * np.exp(-t/2.2) * np.minimum(1, (d-t)/.2).clip(0, 1) * vel
def noise(d): return rng.standard_normal(int(d*SR))
def sleigh(d=.12, vel=1.0):
    n = hp(noise(d), 6000) ; t = tt(d)
    return n * np.exp(-t/.035) * vel * .5
def whoosh(d=1.0, lo=300, hi=3500, vel=1.0):
    n = noise(d); t = tt(d)
    # sweep: blend lowpassed and highpassed noise over time
    a = bp(n, lo, lo*3); b = bp(n, hi/3, hi)
    k = t / d
    e = np.sin(np.pi * k) ** 2
    return (a*(1-k) + b*k) * e * vel
def sparkle(at, buf, n=9, base=88, spread=.5, vel=.25, seed=0):
    r = np.random.default_rng(seed)
    scale = [0, 2, 4, 7, 9]
    for i in range(n):
        m = base + scale[r.integers(0, 5)] + 12*r.integers(0, 2)
        place(buf, pan(celesta(m, 1.4, vel*(.5+.5*r.random())), r.uniform(-.7, .7)), at + r.random()*spread)
def thump(d=.5, vel=1.0):
    t = tt(d); f = 95*np.exp(-t*6)+55
    return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t/.09) * vel + lp(noise(d), 900)*np.exp(-t/.05)*.3*vel

# ---------------- music ----------------
music = np.zeros((N, 2))
BPM = 76; beat = 60 / BPM; bar = 4 * beat
# D major, chords as midi lists (root for bass)
prog = [('D', [62, 66, 69], 38), ('Bm', [59, 62, 66], 35), ('G', [55, 59, 62], 31), ('A', [57, 61, 64], 33),
        ('D', [62, 66, 69], 38), ('Bm', [59, 62, 66], 35), ('Em', [55, 59, 64], 28), ('A', [57, 61, 64], 33),
        ('G', [55, 59, 62], 31), ('A', [57, 61, 64], 33), ('D', [62, 66, 69], 38), ('D', [62, 66, 69], 38)]
start = 0.35
for i, (name, ch, root) in enumerate(prog):
    t0 = start + i * bar
    if t0 > DUR: break
    lvl = min(1.0, .45 + i * .06)
    last = i >= 10
    # pad
    place(music, pan(pad([m - 12 for m in ch] + [ch[0]], bar + 1.2, .55 * lvl), 0), t0)
    # celesta arpeggio (8ths), up the chord
    arp = [ch[0]+12, ch[1]+12, ch[2]+12, ch[1]+24, ch[2]+12, ch[1]+12, ch[0]+24, ch[2]+12]
    if not last:
        for k, m in enumerate(arp):
            place(music, pan(celesta(m, 1.8, .22 * (1 if k % 2 == 0 else .75)), -.35 + .1*(k % 4)), t0 + k * beat/2)
    # bass from bar 2
    if i >= 1 and not last:
        place(music, bass(root, bar*.95, .5*lvl), t0)
        place(music, bass(root+7 if root+7 < 45 else root-5, beat*.9, .25*lvl), t0 + 2.5*beat)
    # piano chords from bar 4 (scene 4 onwards)
    if 4 <= i and not last:
        for m in ch: place(music, pan(piano(m, bar, .3*lvl), .25), t0 + .01*(m % 3))
        place(music, pan(piano(ch[2]+12, beat*2, .22*lvl), .3), t0 + 2*beat)
    # sleigh bells for the tree scene onwards
    if 7 <= i <= 9:
        for k in range(16):
            place(music, pan(sleigh(.12, (.35 if k % 2 == 0 else .2)), .5), t0 + k*beat/4)
# final chord at the brand reveal
fin = 30.55
for m in [50, 57, 62, 66, 69, 74, 78]:
    place(music, pan(piano(m, 6.0, .32), (m-62)/30), fin)
place(music, pan(pad([50, 57, 62, 66, 69], 6.5, .5, bright=8), 0), fin - .2)
for k, m in enumerate([86, 90, 93, 98]):
    place(music, pan(celesta(m, 2.5, .2), -.4 + k*.25), fin + .35 + k*.18)

# ---------------- sound design ----------------
sfx = np.zeros((N, 2))
place(sfx, pan(whoosh(1.6, 400, 5000, .10), -.4), .9)               # ribbon wraps around the box
place(sfx, pan(hp(whoosh(.9, 1200, 8000, .07), 900), .4), 1.6)
place(sfx, pan(piano(81, 1.2, .25), 0), 2.45); sparkle(2.4, sfx, 7, 91, .6, .18, 1)   # bow tied
place(sfx, pan(whoosh(.8, 700, 6000, .08), .3), 5.15)                # ribbon unties
place(sfx, pan(whoosh(.9, 500, 4000, .07), -.3), 5.85)
place(sfx, pan(thump(.6, .35), 0), 6.5)                               # lid opens
place(sfx, pan(hp(noise(.5), 2000) * env_ad(.5, .01, .1) * .05, 0), 6.5)
for k in range(12):                                                    # magic glissando
    m = [74, 76, 78, 81, 83, 86, 88, 90, 93, 95, 98, 100][k]
    place(sfx, pan(celesta(m, 1.6, .2), -.6 + k*.1), 6.6 + k*.07)
place(sfx, pan(bell(86, 3.0, .35), .2), 6.75)
sparkle(8.35, sfx, 8, 93, .8, .16, 2)                                 # card turns into artwork
place(sfx, pan(whoosh(1.0, 300, 3000, .08), 0), 8.2)
for i in range(5):                                                     # posters fly out
    place(sfx, pan(whoosh(.7, 250, 2600, .09), [-.5, .5, -.2, .3, 0][i]), 10.45 + i*.42)
place(sfx, pan(whoosh(1.0, 400, 7000, .10), 0), 14.45)               # transition flash
place(sfx, pan(bell(93, 2.5, .2), 0), 14.95)
sparkle(16.2, sfx, 14, 91, 1.2, .14, 3)                               # drawing comes to life
for i in range(6):                                                     # framed moments land
    place(sfx, pan(lp(noise(.25), 1800) * env_ad(.25, .004, .04) * .12, [-.4, .4, 0, -.4, .4, 0][i]), 18.75 + i*.25)
place(sfx, pan(whoosh(1.0, 300, 4000, .08), 0), 22.0)                # into the tree scene
for k in range(10):
    place(sfx, pan(sleigh(.15, .3), .2), 22.4 + k*.06)
place(sfx, pan(bell(81, 4.0, .28), -.2), 22.5)
place(sfx, pan(whoosh(1.2, 400, 8000, .12), 0), 28.0)                # brand reveal sweep
place(sfx, pan(bell(74, 6.0, .45), 0), 30.55)
place(sfx, pan(bell(86, 5.0, .25), .3), 30.6)
sparkle(31.6, sfx, 8, 93, .9, .14, 4)                                 # gold shimmer on name
place(sfx, pan(celesta(93, 1.5, .25), 0), 33.35); place(sfx, pan(celesta(98, 1.5, .18), 0), 33.45)  # CTA

# ---------------- reverb ----------------
def reverb(x, secs=2.6, wet=.28, seed=9):
    r = np.random.default_rng(seed); n = int(secs*SR); t = np.arange(n)/SR
    out = np.zeros_like(x)
    for c in range(2):
        ir = r.standard_normal(n) * np.exp(-t/ (secs/6.5)); ir = lp(ir, 6000); ir /= np.sqrt((ir**2).sum())
        out[:, c] = fftconvolve(x[:, c], ir)[:len(x)]
    return x*(1-wet) + out*wet*1.6
music = reverb(music, 3.0, .35)
sfx = reverb(sfx, 2.2, .25, 10)

# ---------------- voiceover + ducking ----------------
with wave.open(os.path.join(HERE, 'assets/voiceover.wav')) as w:
    vo = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
# smooth voice envelope → duck music under speech
win = int(.25*SR)
envv = np.sqrt(np.convolve(vo**2, np.ones(win)/win, 'same'))
act = (envv > .02).astype(float)
k = int(.35*SR); act = np.convolve(act, np.ones(k)/k, 'same').clip(0, 1)
duck = 1 - .45*act
# overall music arc: gentle start, build to the reveal, ring out at the end
t = np.arange(N)/SR
arc = np.interp(t, [0, 1.2, 14, 28, 30.5, 35.8, 36.2, 37], [0, .55, .7, .85, 1.0, 1.0, 1.0, 0])
m = music / (np.abs(music).max() + 1e-9)
s = sfx / (np.abs(sfx).max() + 1e-9)
voc = vo / (np.abs(vo).max() + 1e-9)
mix = m * (arc*duck)[:, None] * .55 + s * .30 + np.stack([voc, voc], 1) * .80
mix /= np.abs(mix).max() / .95
out = (mix * 32767).astype(np.int16)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out/soundtrack_raw.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
print('ok')
if os.environ.get('STATS'):
    db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-12)
    for a,b in [(0,5),(5,15),(15,22),(22,29),(29,36)]:
        sl=slice(int(a*SR),int(b*SR))
        print(a,b,'music %.1f'%db((m*(arc*duck)[:,None]*.55)[sl]),'sfx %.1f'%db((s*.30)[sl]),'vo %.1f'%db((voc*.8)[sl]))
