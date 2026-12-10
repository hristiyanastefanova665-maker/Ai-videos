"""Render all keyframes, then all clips. Skips what exists. usage: render.py [keyframes|clips|all] [workers]"""
import os, sys, subprocess, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
from production import SHOTS, KF, KF_EMPTY
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(HERE)
mode = sys.argv[1] if len(sys.argv) > 1 else "all"
W = int(sys.argv[2]) if len(sys.argv) > 2 else 2

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
    return r.returncode, tail[0]

def kf(s):
    out = f"keyframes/{s['id']}.png"
    if os.path.exists(out): return s["id"], "exists"
    p = (KF if s["chars"] else KF_EMPTY).format(scene=s["kf"])
    return (s["id"],) + run(["python3", "tools/keyframe.py", out, p] + s["chars"])

def clip(s):
    out = f"clips/{s['id']}.mp4"
    if os.path.exists(out): return s["id"], "exists"
    if not os.path.exists(f"keyframes/{s['id']}.png"): return s["id"], "no keyframe"
    return (s["id"],) + run(["python3", "tools/animate.py", f"keyframes/{s['id']}.png", out, s["motion"], "5"])

for fn, on in ((kf, mode in ("all", "keyframes")), (clip, mode in ("all", "clips"))):
    if not on: continue
    with cf.ThreadPoolExecutor(W) as ex:
        for r in ex.map(fn, SHOTS):
            print(fn.__name__, *r, flush=True)
