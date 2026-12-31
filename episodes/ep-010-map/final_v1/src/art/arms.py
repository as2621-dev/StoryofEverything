"""An arm that ends in mid-air gets a longer sleeve: the colours at the cut edge are carried on in the direction of the arm.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 arms.py     -> shared/assets/v14/<name>-long.webp + long.json (how much was added, in parts of the picture), which pack.py puts into sizes.js"""
import json, pathlib, numpy as np
from PIL import Image
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; A = H.parent / "shared" / "assets"; OUT = {}
# name: file, direction of the arm (x, y), how far (pixels of the picture), scale of the saved file
JOBS = {"hand-press": ("v4/hand-press.webp", (1, 0.03), 760, 0.7), "hand-quill": ("v14/hand-quill.webp", (1, 0.47), 620, 1), "hand-flat": ("v14/hand-flat.webp", (0.24, 1), 560, 0.8), "hand-point": ("", (-1, 0.12), 0, 0.7),
        "hand-marie": ("v14/hand-marie.webp", (1, 1), 760, 0.9), "hand-dots": ("v14/hand-dots.webp", (1, 0.8), 700, 1), "hand-finger": ("v14/hand-finger.webp", (0, 1), 760, 1), "hand-coin": ("v14/hand-coin.webp", (1, 0.1), 500, 0.9), "hand-reed": ("v14/hand-reed.webp", (0.6, 1), 500, 0.9), "hand-mars-flat": ("v14/hand-mars-flat.webp", (0.24, 1), 560, 0.8)}
for n, (f, d, far, k) in JOBS.items():
    if not f: f = next(p for p in A.glob("v*/" + n + ".webp")).relative_to(A).as_posix()
    im = np.array(Image.open(A / f).convert("RGBA")).astype(np.float32); h, w = im.shape[:2];
    far = far or round(w * 2.4); dx, dy = d; L = far if dx < 0 else 0; R = far if dx > 0 else 0; B = far if dy >= 0.2 else round(abs(dy) * far)
    p = im.copy(); p[..., :3] *= im[..., 3:] / 255; e = {'hand-point': 70}.get(n, 6); s = p if dx >= 0 else p[:, ::-1]; ax = abs(dx); y, x = np.mgrid[0:h + B, 0:w + L + R].astype(np.float32)
    tr = (x - (w - 1 - e)) / ax if ax else np.full_like(x, -1e9); tb = (y - (h - 1 - e)) / dy if dy >= 0.2 else np.full_like(x, -1e9); t = np.maximum(0, np.maximum(tr, tb)); X, Y = x - t * ax, y - t * dy
    soft = np.stack([nd.gaussian_filter(s[..., c], 1.6) for c in range(4)], -1); q = np.stack([nd.map_coordinates(soft[..., c], [Y, X], order=1, mode="constant") for c in range(4)], -1); inn = (t <= 0) & (y < h) & (x < w); q[(t <= 0) & ~inn] = 0; q[inn] = s[y[inn].astype(int), x[inn].astype(int)]
    a = q[..., 3:]; q[..., :3] = np.where(a > 1, q[..., :3] * 255 / np.maximum(a, 1), 0); q = q if dx >= 0 else q[:, ::-1]; o = Image.fromarray(np.clip(q, 0, 255).astype(np.uint8)); o = o.resize((round(o.width * k), round(o.height * k)), Image.LANCZOS) if k != 1 else o
    o.save(A / "v14" / (n + "-long.webp"), "WEBP", quality=88, method=5); OUT[n] = {"f": f"v14/{n}-long.webp", "l": L / w, "r": R / w, "b": B / h}; print(n, f, f"{w}x{h}", "->", o.size)
(H / "long.json").write_text(json.dumps(OUT, indent=1), encoding="utf-8")
