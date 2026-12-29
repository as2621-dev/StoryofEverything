"""Shots 20 and 21: the coast of home without its telegraph pole (the film is in the 1700s here; such poles came a hundred years later). coast-ireland.webp (ep-004) -> v6/coast-home.webp"""
import pathlib, numpy as np
from PIL import Image
A = pathlib.Path(__file__).resolve().parents[1] / "shared/assets"
im = Image.open(A / "v4/coast-ireland.webp").convert("RGBA"); a = np.asarray(im).astype(np.float32); out = a.copy(); H, W = a.shape[:2]
X0, X1, DX = 1290, 1346, 64                                # the shaft with its shadow on the grass; what covers it comes from DX further left (between the tree and the pole)
top = lambda x: int(np.argmax(a[600:, x, 3] > 128)) + 600   # the first row of the wall in a column
xs = list(range(1212, 1280)) + list(range(1322, 1346)); k, c = np.polyfit(xs, [top(x) for x in xs], 1); print("the wall rises", round(-k, 4), "per column")
wall = lambda x: k * x + c
for x in range(1255, 1350):                                 # over the wall: nothing there but sky (the roof starts at 1344, lower than the cross-arms)
    out[:(int(round(wall(x))) - 2 if x < 1340 else 560), x, 3] = 0
for x in range(X0, X1):                                     # wall and grass from further left, moved along the slope; the last columns fade into what is there
    y = np.arange(H) - k * DX; y0 = np.clip(np.floor(y).astype(int), 0, H - 2); f = (y - y0)[:, None]; col = a[y0, x - DX] * (1 - f) + a[y0 + 1, x - DX] * f
    r = slice(int(round(wall(x))) - 2, 754); q = min(1, (X1 - x) / 6, (x - X0 + 1) / 4); out[r, x] = col[r] * q + a[r, x] * (1 - q)
Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA").save(A / "v6/coast-home.webp", quality=92, method=6)
