"""Which cut-outs are partly see-through inside (their colour is close to the green ground)?  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 alpha.py"""
import pathlib, numpy as np
from PIL import Image
from scipy import ndimage as N
H = pathlib.Path(__file__).resolve().parent; L = []
for f in sorted((H / "raw").glob("f-*.png")):
    p = H / "cut" / (f.stem[2:] + ".png")
    if not p.exists(): continue
    a = np.asarray(Image.open(p))[..., 3] / 255.; s = N.binary_erosion(N.binary_fill_holes(a > .25), iterations=5); n = s.sum()
    if n: L.append((round(100 * ((a > .05) & (a < .97) & s).sum() / n, 2), round(100 * ((a <= .05) & s).sum() / n, 2), p.stem))
print("name: per cent of the inside that is half see-through, per cent that is open"); print("  ".join(f"{n}: {v} {o}" for v, o, n in sorted(L, reverse=True)[:45]))
