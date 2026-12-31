"""The hand with the finger gets the child's own colours: skin like the portrait, sleeve like the jacket. Starts from the untouched copy, so it can run again.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 tint.py"""
import pathlib, shutil, numpy as np
from PIL import Image
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; P = H / "cut" / "hand-finger.png"; O = H / "raw" / "old" / "hand-finger-cut.png"
if not O.exists(): shutil.copy(P, O)
a = np.array(Image.open(O).convert("RGBA")).astype(np.float32); f = np.array(Image.open(H / "cut" / "kid-face.png").convert("RGBA")).astype(np.float32)
yel = lambda q: (q[..., 0] > 1.08 * q[..., 1]) & (q[..., 1] > 1.6 * q[..., 2]) & (q[..., 0] > 170)
skin = lambda q: (q[..., 3] > 200) & (q[..., 0] > 1.15 * q[..., 1]) & (q[..., 1] > 1.02 * q[..., 2]) & (q[..., 1] < 1.6 * q[..., 2]) & (q[..., 0] > 110)
h, w = f.shape[:2]; face = f[int(.42 * h):int(.62 * h), int(.36 * w):int(.64 * w)]; hood = f[int(.86 * h):int(.97 * h), int(.25 * w):int(.75 * w)]
ms, my = skin(a), yel(a); ks = np.median(face[skin(face)][:, :3], 0) / np.median(a[ms][:, :3], 0); ky = np.array([0xE6, 0xB4, 0x68]) / np.median(a[my][:, :3], 0); print("skin x", ks.round(3), "sleeve x", ky.round(3))
s = nd.gaussian_filter(my.astype(np.float32), .8)[..., None]; a[..., :3] = np.clip(a[..., :3] * (ks * (1 - s) + ky * s), 0, 255); Image.fromarray(a.astype(np.uint8)).save(P)
