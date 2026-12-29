"""The second sailor of shot 10 (owner's note of 2026-12-29: the man on the right in the same simple clothes as the sailor on the left, only in other colours).
Takes sailor.webp and gives cap, jacket and trousers new colours; the man, the folds and the grain of the paper stay as they are -> ../shared/assets/v6/sailor-green.webp, and adds it to v6/sizes.js.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut17.py"""
import json, pathlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
OUT = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/v6"; im = Image.open(OUT / "sailor.webp").convert("RGBA"); A = np.asarray(im).astype(float); C, al = A[..., :3], A[..., 3:]; R, G, B = C[..., 0], C[..., 1], C[..., 2]; L = C @ [.299, .587, .114]; K = 1500 / im.height
def st(x, a, b): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def poly(p, soft=1.0): m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([(x / K, y / K) for x, y in p], fill=255); return nd.gaussian_filter(np.asarray(m) / 255., soft)
# how much each point belongs to a garment: by its colour, and by where it is
jacket = st(B - R, -12, 14) * poly([(-20, 40), (560, 40), (560, 880), (-20, 880)])
cap = st((R - G) / np.maximum(R, 1), .43, .55) * poly([(0, -20), (250, -20), (246, 60), (176, 96), (176, 160), (140, 262), (0, 262)], 1.5)
trous = (1 - st(R - G, 28, 44)) * np.maximum(1 - st(B - R, -18, -4), st(L, 100, 130)) * poly([(124, 700), (302, 712), (308, 646), (334, 646), (408, 690), (430, 1380), (20, 1380), (66, 930), (72, 800), (150, 800)])  # skin is redder, the jacket is darker
out = C.copy()
for w, col in ((jacket, (72, 115, 82)), (cap, (222, 168, 62)), (trous, (166, 138, 104))):
    sel = (w > .9) & (al[..., 0] > 250); l0 = np.median(L[sel]); k = (L / l0)[..., None]; col = np.array(col, float); new = np.where(k <= 1, col * k, col + (255 - col) * np.clip((k - 1) * .75, 0, 1)); w = w[..., None]; out = out * (1 - w) + new * w; print("median lightness", round(l0, 1), "points", int(sel.sum()))
Image.fromarray(np.concatenate([out, al], 2).clip(0, 255).round().astype("uint8"), "RGBA").save(OUT / "sailor-green.webp", quality=93, exact=True)
add = {"sailor-green": ["v6/sailor-green.webp", *im.size]}; t = (OUT / "sizes.js").read_text(encoding="utf-8"); t = "".join(l + "\n" for l in t.splitlines() if '"sailor-green"' not in l) + "Object.assign(window.V4_SIZES, " + json.dumps(add) + ");\n"; (OUT / "sizes.js").write_text(t, encoding="utf-8", newline="\n"); print(add)
