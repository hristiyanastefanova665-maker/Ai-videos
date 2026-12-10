"""Narration (unchanged words, only spaced) + score + sound effects for scenes 2-8. -> out/part2_audio.wav"""
import numpy as np, subprocess, soundfile as sf
SR = 48000; DUR = 141.73
vo, _ = sf.read("/tmp/claude-0/s/831294394995/scratchpad/vo48.wav") if False else (None, None)
raw = subprocess.run(["ffmpeg","-v","error","-i","assets/voiceover.mp3","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
vo = np.frombuffer(raw, np.float32)
out = np.zeros(int(DUR*SR)+SR, np.float32)
SEG = [(27.7,40.6,0),(40.6,54.0,17.9),(54.0,58.6,36.3),(58.6,70.55,42.9),(70.55,79.23,58.85),
       (79.23,87.7,72.53),(87.7,98.45,85.0),(98.45,103.45,101.75),(103.45,116.43,108.75)]
for a,b,p in SEG:
    x = vo[int(a*SR):int(b*SR)].copy(); f=int(0.02*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    out[int(p*SR):int(p*SR)+len(x)] += x
t = np.arange(len(out))/SR
rng = np.random.default_rng(1)
def env(t0,t1,fade=1.0):
    e=np.clip((t-t0)/fade,0,1)*np.clip((t1-t)/fade,0,1); return e
def lp(x,k):  # one-pole lowpass
    y=np.empty_like(x); acc=0.0
    a=k
    # vectorised approx via cumulative filter
    from scipy.signal import lfilter
    return lfilter([a],[1,a-1],x).astype(np.float32)
from scipy.signal import lfilter, butter
def band(x,lo,hi):
    b,a=butter(2,[lo/(SR/2),hi/(SR/2)],btype='band'); return lfilter(b,a,x).astype(np.float32)
noise = rng.standard_normal(len(out)).astype(np.float32)
# score: low drone that swells with tension
drone = (0.05*np.sin(2*np.pi*55*t)+0.03*np.sin(2*np.pi*82.4*t+0.5*np.sin(t*0.3))+0.02*np.sin(2*np.pi*110.3*t)).astype(np.float32)
brown = lp(noise,0.004)*0.9
tension = 0.6+0.4*np.clip((t-85)/30,0,1)
sfx = (drone+brown)*tension*env(0,DUR-8,3) 
# phones vibrating (4.9-9)
for i in range(8):
    s=4.9+i*0.13
    for k in range(3):
        a=s+k*0.55; m=env(a,a+0.35,0.02); sfx+= (0.08*np.sign(np.sin(2*np.pi*165*t))*m).astype(np.float32)
# notification chime
for f0,s in ((880,9.05),(1318,9.2)): sfx+=(0.12*np.sin(2*np.pi*f0*t)*np.exp(-np.clip(t-s,0,None)*5)*(t>s)).astype(np.float32)
# heartbeats 11-17.9 and 94-101.75
def beats(t0,t1,bpm0,bpm1):
    global sfx
    x=t0
    while x<t1:
        for d in (0,0.18):
            m=(t>x+d)*np.exp(-np.clip(t-x-d,0,None)*18); sfx+=(0.35*np.sin(2*np.pi*48*t)*m).astype(np.float32)
        bpm=bpm0+(bpm1-bpm0)*(x-t0)/(t1-t0); x+=60/bpm
beats(11,17.9,70,100); beats(94.2,101.7,60,95); beats(121.3,126,80,110)
# bass hits on each ritual object
for s in (24.9,26.35,27.8,29.25,108.8,133.8): sfx+=(0.45*np.sin(2*np.pi*40*t)*np.exp(-np.clip(t-s,0,None)*2.5)*(t>s)).astype(np.float32)
# candles crackle in candlelit scenes
crack = (rng.random(len(out))<0.0004).astype(np.float32)*rng.standard_normal(len(out)).astype(np.float32)
crack = band(crack,800,5000)*3
for a,b in ((17.9,31.3),(76.1,133.7)): sfx+=crack*env(a,b,0.5)*0.5
# wind in the forest / cemetery / temple exterior
wind = band(noise,150,900)*(0.6+0.4*np.sin(t*0.7))*0.18
sfx += wind*env(31.3,72.6,1.5)
# temple echo drip
for s in np.arange(73,85,2.7): sfx+=(0.1*np.sin(2*np.pi*1400*t)*np.exp(-np.clip(t-s,0,None)*25)*(t>s)).astype(np.float32)
# VCR insert clunk ~112.3
for s,f0 in ((112.2,90),(112.35,220)): sfx+=(0.5*np.sin(2*np.pi*f0*t)*np.exp(-np.clip(t-s,0,None)*30)*(t>s)).astype(np.float32)
# chains 113.7-117
for s in np.arange(113.7,117.2,0.23):
    s+=rng.random()*0.1; f0=2500+rng.random()*2500
    sfx+=(0.07*np.sin(2*np.pi*f0*t)*np.exp(-np.clip(t-s,0,None)*35)*(t>s)).astype(np.float32)
# TV static
stat = band(noise,1500,7000)*0.07*(0.7+0.3*np.sin(t*23))
sfx += stat*env(117.8,133.0,0.3)
mix = out*1.0 + sfx
mix[t>DUR-0.5]*=0
mix = np.tanh(mix*1.1)/np.tanh(1.1)
sf.write("out/part2_audio.wav", np.stack([mix,mix],1)[:int(DUR*SR)], SR)
print("ok", len(mix)/SR)
