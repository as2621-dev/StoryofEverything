"""Moving parts cut out of finished pictures -> shared/assets/v6 (names added to v6/sizes.js).
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/parts6.py
phone-open: the hand with the phone, its screen a hole (a map is drawn behind it). h1-base / h1-balL / h1-balR: Harrison's first sea clock
without its two balances, and each balance on its own (pivot 177,59 and 1343,59 in the 1518 px picture)."""
import json, pathlib, re, numpy as np
from PIL import Image
from scipy import ndimage as nd
R = pathlib.Path(__file__).resolve().parents[1] / "shared" / "assets"; V = R / "v6"
def load(p): return np.asarray(Image.open(p).convert("RGBA")).astype(np.float32)
def save(a, n): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA").save(V / f"{n}.webp", quality=92, method=6, exact=False); SZ[n] = [f"v6/{n}.webp", a.shape[1], a.shape[0]]
t = (V / "sizes.js").read_text(encoding="utf-8"); SZ = json.loads(re.search(r"\{.*\}", t, re.S).group(0))
# the phone
a = load(R / "v4" / "phone-hand.webp"); w = (a[..., 3] > 200) & (a[..., :3].min(2) > 225); lab, n = nd.label(w); k = 1 + int(np.argmax(nd.sum(w, lab, range(1, n + 1)))); m = nd.binary_fill_holes(lab == k); m = nd.binary_dilation(m, iterations=2)
hole = nd.gaussian_filter(m.astype(np.float32), 0.8); a[..., 3] *= 1 - hole; save(a, "phone-open")
# the sea clock
a = load(V / "h1.webp"); H, W = a.shape[:2]; y, x = np.mgrid[0:H, 0:W]
top = lambda x0, x1, post: (y < 106) & (x >= x0) & (x < x1) & ~((abs(x - post) < 15) & (y > 78))
L, Rr = top(0, 362, 177), top(1158, W, 1343); b = a.copy(); b[..., 3][L | Rr] = 0; save(b, "h1-base")
for nme, mk, x0, x1 in (("h1-balL", L, 0, 362), ("h1-balR", Rr, 1158, W)):
    c = a.copy(); c[..., 3][~mk] = 0; save(c[0:110, x0:x1], nme)
(V / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(dict(sorted(SZ.items()))) + ");\n", encoding="utf-8"); print({k: SZ[k] for k in ("phone-open", "h1-base", "h1-balL", "h1-balR")})
