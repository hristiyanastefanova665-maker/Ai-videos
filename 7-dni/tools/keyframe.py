"""Make a 16:9 keyframe with the user's characters via the Qwen-Image-Edit-2511 HF space.

usage: keyframe.py OUT.png "prompt" char1 [char2 ...]   (chars = names of assets/chars/*.png, or 'sheet')
Builds a 16:9 collage of the requested character portraits (name banners cropped off) as image 1,
passes the full character sheet as image 2 for style, and asks Qwen to turn it into one scene.
"""
import sys, json, base64, io, os
from PIL import Image
from gradio_client import Client

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out, prompt, chars = sys.argv[1], sys.argv[2], sys.argv[3:]

def b64(im):
    b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

W, H = 1344, 756
canvas = Image.new("RGB", (W, H), (10, 14, 32))
if chars:
    n = len(chars); cw = W // n
    for i, c in enumerate(chars):
        im = Image.open(os.path.join(HERE, "assets", "chars", c + ".png")).convert("RGB")
        im = im.crop((0, 0, im.width, int(im.height * (0.80 if c not in ("exorcist", "nun") else 0.82))))
        r = min(cw / im.width, H / im.height); im = im.resize((int(im.width * r), int(im.height * r)))
        canvas.paste(im, (i * cw + (cw - im.width) // 2, H - im.height))
sheet = Image.open(os.path.join(HERE, "assets", "character-sheet.png")).convert("RGB")
imgs = [b64(canvas), b64(sheet)]
c = Client("akhaliq/qwen-image-edit-2511-LoRAs-Fast", verbose=False, headers={"Authorization": "Bearer hf_placeholder"})
res = c.predict(json.dumps(imgs), prompt, os.environ.get("LORA", "Style-Transfer"), 0, True, 1.0, 4, api_name="/edit_image")
data = res["image"].split(",", 1)[1]
Image.open(io.BytesIO(base64.b64decode(data))).save(out)
print(out, res.get("seed"))
