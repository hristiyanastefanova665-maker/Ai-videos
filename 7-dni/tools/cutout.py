"""Cut characters out of their portrait crops with RMBG-1.4 (ONNX, CPU). Name banners removed."""
import onnxruntime as ort, numpy as np, os, sys
from PIL import Image
M = sys.argv[1]
s = ort.InferenceSession(M, providers=["CPUExecutionProvider"])
src = "assets/chars"
for f in sorted(os.listdir(src)):
    im = Image.open(os.path.join(src, f)).convert("RGB")
    # drop the red name banner at the bottom
    keep = 0.80 if f not in ("exorcist.png", "nun.png") else 0.80
    im = im.crop((0, 0, im.width, int(im.height * keep)))
    # upscale 2x for better quality
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    x = np.asarray(im.resize((1024, 1024), Image.BILINEAR)).astype(np.float32) / 255.0
    x = (x - 0.5) / 1.0
    x = x.transpose(2, 0, 1)[None]
    m = s.run(None, {s.get_inputs()[0].name: x})[0][0, 0]
    m = (m - m.min()) / (m.max() - m.min() + 1e-6)
    mask = Image.fromarray((m * 255).astype(np.uint8)).resize(im.size, Image.BILINEAR)
    out = im.copy(); out.putalpha(mask)
    out.save(f"assets/cut/{f}")
    print(f, out.size)
