"""The child's portrait with one eye closed, both winks made from the same portrait, so nothing but the eye changes: the closed eye of raw/f-face4-r-2.png goes onto raw/f-face-4.png, once as it is and once mirrored.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 winks.py     -> raw/f-kid-face.png, f-kid-face-l.png (the child's left eye closed, on the right of the picture), f-kid-face-r.png"""
import pathlib, numpy as np
from PIL import Image
from scipy import ndimage as nd
R = pathlib.Path(__file__).resolve().parent / "raw"; A = np.asarray(Image.open(R / "f-face-4.png").convert("RGB")).astype(np.float32); W = np.asarray(Image.open(R / "f-face4-r-2.png").convert("RGB")).astype(np.float32); h, w = A.shape[:2]; y, x = np.mgrid[0:h, 0:w]


def pupil(im, x0, x1, y0=380, y1=480):  # the middle of the dark iris
    q = im[y0:y1, x0:x1].sum(2); m = q < np.percentile(q, 12); a, b = np.nonzero(m); return x0 + np.median(b), y0 + np.median(a)


L, Rt = pupil(A, 360, 490), pupil(A, 550, 680); print("pupils", L, Rt); ax = (L[0] + Rt[0]) / 2; V = {"": A.copy()}


def put(src, c):
    d = np.hypot((x - c[0]) / 66, (y - c[1] - 2) / 37); m = np.clip((1.12 - d) / .24, 0, 1)[..., None]; ring = (d > 1.0) & (d < 1.35) & (y > c[1] - 18)
    k = np.median(A[ring], 0) / np.median(src[ring], 0); print("colour of the patch x", k.round(3)); return A * (1 - m) + np.clip(src * k, 0, 255) * m


V["-r"] = put(W, L); s = int(round(2 * ax)); M = np.zeros_like(W); i = np.arange(w); j = s - i; ok = (j >= 0) & (j < w); M[:, i[ok]] = W[:, j[ok]]; V["-l"] = put(M, Rt)
for n, v in V.items(): Image.fromarray(v.astype(np.uint8)).save(R / f"f-kid-face{n}.png")
