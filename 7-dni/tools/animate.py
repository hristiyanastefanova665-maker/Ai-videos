"""Animate a keyframe with Wan 2.2 I2V (zerogpu-aoti space, token injected by the proxy).
usage: animate.py IN.png OUT.mp4 "motion prompt" [seconds]"""
import sys, os, shutil
from gradio_client import Client, handle_file
inp, out, prompt = sys.argv[1:4]
dur = float(sys.argv[4]) if len(sys.argv) > 4 else 5.0
NEG = ("3d render, photorealistic, bright colors, overexposed, static, blurry, text, subtitles, watermark, "
       "deformed face, changing face, extra fingers, bad hands, extra people, morphing, walking backwards")
c = Client("zerogpu-aoti/wan2-2-fp8da-aoti-faster", verbose=False, headers={"Authorization": "Bearer hf_placeholder"})
v, seed = c.predict(handle_file(inp), prompt + ", dark horror comic 2D animation, hand-drawn ink style, consistent faces, smooth motion",
                    6, NEG, dur, 1, 1, 42, True, api_name="/generate_video")
shutil.copy(v["video"] if isinstance(v, dict) else v, out)
print(out, seed)
