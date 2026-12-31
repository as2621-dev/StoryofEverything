"""raw/f-*.png (a figure on plain green) -> cut/<name>.png with a clean edge, and one contact sheet on a paper ground and a dark ground.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 cut.py [name ...]
The green is taken from the border of the picture; what is joined to the border goes with a wide tolerance, closed holes (between arm and body) only when they are almost exactly that green. Green light on the edge is taken back."""
import pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage as N
H = pathlib.Path(__file__).resolve().parent; (H / "cut").mkdir(exist_ok=True)
def lab(a):
    a = a / 255.; a = np.where(a > .04045, ((a + .055) / 1.055) ** 2.4, a / 12.92) @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089]); f = np.where(a > .008856, np.cbrt(a), 7.787 * a + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def cut(f, out, d0=13, d1=26, hole=9, small=400):
    im = np.asarray(Image.open(f).convert("RGB")).astype(np.float32); h, w, _ = im.shape; b = np.concatenate([im[:14].reshape(-1, 3), im[-14:].reshape(-1, 3), im[:, :14].reshape(-1, 3), im[:, -14:].reshape(-1, 3)]); bg = np.median(b, 0); L = lab(im); B = lab(bg[None, None])[0, 0]
    d = np.sqrt((.55 * (L[..., 0] - B[0])) ** 2 + (L[..., 1] - B[1]) ** 2 + (L[..., 2] - B[2]) ** 2); soft = d < d1; lb, n = N.label(soft); edge = np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]])); out_ = np.isin(lb, edge[edge > 0]); hl, m = N.label(d < hole); sz = N.sum(np.ones_like(hl), hl, np.arange(m + 1)) if m else [0]; holes = np.isin(hl, [i for i in range(1, m + 1) if sz[i] > 60]); holes = N.binary_dilation(holes, iterations=2) & (d < d1)
    a = np.where(out_ | holes, np.clip((d - d0) / (d1 - d0), 0, 1), 1.0); a = np.where(N.binary_erosion(a > .02, iterations=1), a, 0); a = N.gaussian_filter(a, .6) * (a > 0)
    k, m = N.label(a > .3); sz = N.sum(a > .3, k, np.arange(m + 1)); keep = [i for i in range(1, m + 1) if sz[i] > small]; a = np.where(np.isin(k, keep) | (N.binary_dilation(np.isin(k, keep), iterations=3)), a, 0)
    near = N.binary_dilation(a < .98, iterations=4) & (a > 0); g = im[..., 1]; lim = np.maximum(im[..., 0], im[..., 2]) * 1.02; im[..., 1] = np.where(near & (g > lim), lim, g)
    ys, xs = np.where(a > .05); y0, y1, x0, x1 = max(0, ys.min() - 2), min(h, ys.max() + 3), max(0, xs.min() - 2), min(w, xs.max() + 3); r = np.dstack([im, a * 255]).clip(0, 255).astype(np.uint8)[y0:y1, x0:x1]; Image.fromarray(r, "RGBA").save(out); touch = [s for s, v in zip("left right top bottom".split(), (xs.min() < 3, xs.max() > w - 4, ys.min() < 3, ys.max() > h - 4)) if v]; return r.shape[1], r.shape[0], touch, [int(v) for v in bg]
if __name__ == "__main__":
    fs = [H / "raw" / f"f-{n}.png" for n in sys.argv[1:]] or sorted((H / "raw").glob("f-*.png"))
    for f in fs: q = cut(f, H / "cut" / (f.stem[2:] + ".png")); print(f.stem[2:], q[0], "x", q[1], "touches the edge: " + ", ".join(q[2]) if q[2] else "", "" if q[3][1] > max(q[3][0], q[3][2]) + 25 else f"ground is not green: {q[3]}")
