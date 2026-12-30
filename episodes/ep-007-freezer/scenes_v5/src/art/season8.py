"""Other seasons out of the same pictures, in code: the garden of the ice house under snow, the pond in autumn; and the green rim of the key colour off the ship's yards.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/season8.py"""
import json, pathlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
A = pathlib.Path(__file__).resolve().parents[1] / "shared/assets"
def load(f): p = np.asarray(Image.open(A / f).convert("RGBA")).astype(float); return p[..., :3], p[..., 3]
def save(c, a, n): Image.fromarray(np.dstack([c.clip(0, 255), a]).astype("uint8"), "RGBA").save(A / f"v8/{n}.webp", quality=92, method=6)
def hsv(c):
    mx, mn = c.max(2), c.min(2); d = mx - mn + 1e-6; r, g, b = c[..., 0], c[..., 1], c[..., 2]
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60; return h, d / (mx + 1e-6), mx / 255
soft = lambda m, s=1.0: nd.gaussian_filter(m.astype(float), s)[..., None]
# snow: whatever is green turns white with a blue shade; the soil, the stones and the wood keep their colours
c, a = load("v8/ice-house.webp"); h, s, v = hsv(c); Y = np.arange(c.shape[0])[:, None] * np.ones(c.shape[1]); X = np.arange(c.shape[1]) * np.ones((c.shape[0], 1))
green = (h > 52) & (h < 200) & (s > .07) & (Y < 778) & ~((X > 735) & (X < 1590) & (Y < 716) & (h < 60)) & ~((X > 735) & (X < 1420) & (Y > 700)); lum = c @ [.299, .587, .114]
far = green & (h > 130); t = ((lum - 70) / 130).clip(0, 1); snow = np.dstack([176 + 74 * t, 194 + 58 * t, 206 + 48 * t]); snow[far] = snow[far] * .93
m = soft(nd.binary_opening(green, iterations=1), 1.1); save(c * (1 - m) + snow * m, a, "ice-house-w")
# autumn: dark green (trees) becomes orange and red, light green (grass) straw
c, a = load("v7/pond-summer.webp"); h, s, v = hsv(c); lum = c @ [.299, .587, .114]; Y = np.arange(c.shape[0])[:, None] * np.ones(c.shape[1]); green = ((h > 45) & (h < 170) & (s > .1)) | ((h > 45) & (h < 202) & (lum > 138) & (s > .085) & (Y < 930)); tree = nd.binary_opening(green & (lum < 150), iterations=1)
k = (lum / 150)[..., None]; X = np.arange(c.shape[1]) * np.ones((c.shape[0], 1)); tone = (.5 + .5 * np.sin(X / 61))[..., None]; leaf = (np.array([214, 118, 44]) * tone + np.array([196, 82, 40]) * (1 - tone)) * k; gr = np.dstack([lum * 1.12 + 6, lum * .98, lum * .66])
fir = (h > 95) & (h < 175) & (lum < 105); m1 = soft(green & ~tree & ~fir, 1.2); m2 = soft(tree & ~fir, 1.2); save(c * (1 - m1) * 1 + gr * m1 if False else (c * (1 - m1) + gr * m1) * (1 - m2) + leaf * m2, a, "pond-autumn")
# the ship: no green on it
c, a = load("v8/brig-cut.webp"); lim = np.maximum(c[..., 0], c[..., 2]); gl = np.minimum(c[..., 1], np.where(c[..., 0] > c[..., 2], c[..., 0] * .86 + c[..., 2] * .14, lim)); edge = nd.binary_dilation(a < 250, iterations=5) | (c[..., 1] > c[..., 0]); c[..., 1] = np.where(edge, gl, c[..., 1])
lab, n = nd.label(a > 40); size = nd.sum(a > 40, lab, range(1, n + 1)); a = a * np.isin(lab, 1 + np.flatnonzero(size > 900)); print(n, "pieces of the ship,", int((size > 900).sum()), "kept"); save(c, a, "brig-cut")
d = {p.stem: ["v8/" + p.name, *Image.open(p).size] for p in sorted((A / "v8").glob("*.webp"))}; (A / "v8/sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d) + ");\n", encoding="utf-8"); print(len(d), "pictures in v8")
