"""Shared helpers for assembling the scenes: clip/keyframe frames, camera moves, grain, VO + bed, encode."""
import subprocess, numpy as np
from PIL import Image, ImageFilter

W, H, FPS, SR = 1920, 1080, 24, 48000
rng = np.random.default_rng(3)


def read_clip(path, crop_zoom=1.0, cx=0.5, cy=0.5):
    vf = f"scale={W}:{H}:flags=lanczos,fps={FPS}"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    fr = [Image.frombytes("RGB", (W, H), raw[i:i + W * H * 3]) for i in range(0, len(raw), W * H * 3)]
    if crop_zoom != 1.0:
        fr = [push(f, 0, crop_zoom, crop_zoom, cx, cy) for f in fr]
    return fr


def still(path, scale=2):
    return Image.open(path).convert("RGB").resize((W * scale, H * scale), Image.LANCZOS)


def push(img, u, z0, z1, cx=0.5, cy=0.5, cx1=None, cy1=None, dx=0, dy=0):
    """Crop-zoom camera move: zoom z0->z1, centre (cx,cy)->(cx1,cy1), u in 0..1 (eased)."""
    e = u * u * (3 - 2 * u)
    z = z0 + (z1 - z0) * e
    cx = cx + ((cx1 if cx1 is not None else cx) - cx) * e
    cy = cy + ((cy1 if cy1 is not None else cy) - cy) * e
    w, h = img.width / z, img.height / z
    x = min(max(cx * img.width - w / 2 + dx, 0), img.width - w)
    y = min(max(cy * img.height - h / 2 + dy, 0), img.height - h)
    return img.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + h))


_y, _x = np.mgrid[0:H, 0:W]
VIG = np.clip(1.15 - 0.45 * (((_x - W / 2) / (W / 2)) ** 2 + ((_y - H / 2) / (H / 2)) ** 2), 0.35, 1)[..., None]


def finish(im, t, dur, fade_in=0.4, fade_out=0.6, grain=7, gain=1.0):
    arr = np.asarray(im).astype(np.float32) * VIG * gain
    if t < fade_in:
        arr *= t / fade_in
    if t > dur - fade_out:
        arr *= max(0.0, (dur - t) / fade_out)
    arr += rng.integers(-grain, grain + 1, (H, W, 1))
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def fog_layer(seed=0):
    """Big soft noise texture for drifting fog overlays (2W x H, values 0..1)."""
    r = np.random.default_rng(seed)
    n = Image.fromarray((r.random((H // 16, W // 8)) * 255).astype(np.uint8)).resize((W * 2, H), Image.BICUBIC)
    n = n.filter(ImageFilter.GaussianBlur(60))
    a = np.asarray(n).astype(np.float32) / 255
    return (a - a.min()) / (a.max() - a.min() + 1e-6)


def vo(t0, t1):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", "assets/voiceover.mp3",
                                         "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)


def drone(n, f=43.0, amp=0.03):
    ts = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * ts) + 0.6 * np.sin(2 * np.pi * f * 1.5 * ts + 0.4 * np.sin(2 * np.pi * 0.15 * ts))) * amp * np.clip(ts / 2, 0, 1)


def encode(frames, mix, out):
    mix = mix / max(1.0, np.abs(mix).max() / 0.95)
    wav = "/tmp/scene_audio.f32"
    np.stack([mix, mix], 1).astype(np.float32).tofile(wav)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", wav,
                          "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-maxrate", "8M", "-bufsize", "16M",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close()
    p.wait()
    print(out, len(frames), "frames")
