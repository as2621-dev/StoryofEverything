"""Take the wheels off the tractor, so that they can turn (owner's note of 2026-12-29 on shot 74) -> ../shared/assets/v6/tractor-body.webp, tractor-wr.webp (rear), tractor-wf.webp (front), and add them to v6/sizes.js.
Both tyres have 20 lugs and both rims 8 bolts, so a wheel is put together from its own clean parts: the tyre from the half that stands free against the ground, turned by 180 degrees for the other half; the rim as the median of its 8 turns, which also takes the fixed light out of it.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut16.py"""
import json, pathlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
OUT = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/v6"; src = Image.open(OUT / "tractor.webp").convert("RGBA"); A = np.asarray(src).astype(float); a = A[..., 3:] / 255; P = np.concatenate([A[..., :3] * a, A[..., 3:]], 2)  # colours times alpha, so that edges stay clean
WH = {"tractor-wr": ((117.98, 312.25), 120.5, 75.0, 35.0), "tractor-wf": ((470.45, 345.96), 85.0, 53.5, 18.5)}  # centre, radius of the tyre with its lugs, of the rim, where the clean half begins (degrees, 0 = right, 90 = down)
def at(cx, cy, r, th): return np.stack([nd.map_coordinates(P[..., k], [cy + r * np.sin(th), cx + r * np.cos(th)], order=3, mode="constant") for k in range(4)], -1)
def save(p, name): al = np.clip(p[..., 3:], 0, 255); rgb = np.where(al > 1, p[..., :3] / np.maximum(al / 255, 1e-3), 0); Image.fromarray(np.concatenate([rgb, al], 2).clip(0, 255).round().astype("uint8"), "RGBA").save(OUT / f"{name}.webp", quality=93, exact=True)
body = P.copy(); H, W = P.shape[:2]; Y, X = np.mgrid[0:H, 0:W].astype(float); add = {}
for name, ((cx, cy), R, rim, s0) in WH.items():
    n = int(2 * (2 * R + 6)); y, x = (np.mgrid[0:n, 0:n] - (n - 1) / 2) / 2; r, th = np.hypot(x, y), np.arctan2(y, x); u = (np.degrees(th) - s0) % 180  # twice the size of the picture
    t0 = np.radians(s0 + u); tyre = at(cx, cy, r, t0); w = np.clip((3 - u) / 3, 0, 1)[..., None] * .5 + np.clip((u - 177) / 3, 0, 1)[..., None] * .5; tyre = tyre * (1 - w) + at(cx, cy, r, np.radians(s0 + np.where(u < 90, u + 180, u - 180))) * w  # a soft seam of three degrees
    k = np.median(np.stack([at(cx, cy, r, th + np.pi / 4 * i) for i in range(8)]), 0); g = np.random.default_rng(16).normal(0, 1, (n, n)); k[..., :3] += (nd.gaussian_filter(g, .9) * 7)[..., None]  # the grain of the paper
    m = np.clip((rim + .75 - r) / 1.5, 0, 1)[..., None]; q = k * m + tyre * (1 - m); q *= np.clip(R + .5 - r, 0, 1)[..., None]; save(q, name); add[name] = [f"v6/{name}.webp", n, n]
    d, an = np.hypot(X - cx, Y - cy), np.arctan2(Y - cy, X - cx); hole = at(cx, cy, np.full_like(d, R + 3.5), an); f = np.clip(R + 2.5 - d, 0, 1)[..., None]; body = body * (1 - f) + hole * f  # behind the wheel: what stands just outside it
save(body, "tractor-body"); add["tractor-body"] = ["v6/tractor-body.webp", W, H]
t = (OUT / "sizes.js").read_text(encoding="utf-8"); t = "".join(l + "\n" for l in t.splitlines() if '"tractor-body"' not in l) + "Object.assign(window.V4_SIZES, " + json.dumps(add) + ");\n"; (OUT / "sizes.js").write_text(t, encoding="utf-8", newline="\n"); print(add)
