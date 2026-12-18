"""
Remove (or replace) the background of a photo with BiRefNet.

  python photo_bg.py my_photo.jpg                      -> my_photo_cutout.png (transparent)
  python photo_bg.py my_photo.jpg --bg beach.jpg       -> my_photo_on_beach.jpg
  python photo_bg.py my_photo.jpg --bg beach.jpg --lite   (faster, lighter model)

Needs:  pip install "rembg[cpu,cli]" pillow numpy
The model (about 1 GB, or 220 MB for --lite) downloads automatically the first time.
"""
import argparse, os
import numpy as np
import onnxruntime as ort
from PIL import Image, ImageOps, ImageFilter
from rembg import remove, new_session

p = argparse.ArgumentParser()
p.add_argument("photo")
p.add_argument("--bg", help="new background image (optional)")
p.add_argument("--lite", action="store_true", help="use birefnet-general-lite (faster, less memory)")
p.add_argument("--match", type=float, default=0.35, help="0-1: how much to tint you towards the new background's colour")
a = p.parse_args()

model = "birefnet-general-lite" if a.lite else "birefnet-general"
opts = ort.SessionOptions()          # lower memory use, works on 8 GB laptops
opts.enable_cpu_mem_arena = False
opts.enable_mem_pattern = False
session = new_session(model, sess_opts=opts)
img = ImageOps.exif_transpose(Image.open(a.photo)).convert("RGB")
mask = remove(img, session=session, only_mask=True).convert("L")
base = os.path.splitext(a.photo)[0]

if not a.bg:
    out = img.copy(); out.putalpha(mask)
    out.save(base + "_cutout.png"); print("saved", base + "_cutout.png"); raise SystemExit

# fit the background to the photo size (cover, centred)
bg = ImageOps.exif_transpose(Image.open(a.bg)).convert("RGB")
W, H = img.size
s = max(W / bg.width, H / bg.height)
bg = bg.resize((int(bg.width * s) + 1, int(bg.height * s) + 1), Image.LANCZOS)
x, y = (bg.width - W) // 2, (bg.height - H) // 2
bg = bg.crop((x, y, x + W, y + H))

fg = np.asarray(img, np.float32); B = np.asarray(bg, np.float32)
m = np.asarray(mask, np.float32)[..., None] / 255.0
# gentle colour match: shift your average colour a little towards the background
sel = m[..., 0] > 0.6
if sel.any():
    fg = fg + (B.reshape(-1, 3).mean(0) - fg[sel].mean(0)) * a.match * 0.5
# soft edge blend so you sit in the scene
edge = np.clip(m - np.asarray(mask.filter(ImageFilter.GaussianBlur(4)), np.float32)[..., None] / 255.0, 0, 1)
blur = np.asarray(bg.filter(ImageFilter.GaussianBlur(8)), np.float32)
fg = fg * (1 - 0.25 * edge) + blur * 0.25 * edge
out = fg * m + B * (1 - m)
name = base + "_on_" + os.path.splitext(os.path.basename(a.bg))[0] + ".jpg"
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(name, quality=95)
print("saved", name)
