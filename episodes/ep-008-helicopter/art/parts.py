"""List the separate figures on the green sheets with their boxes (pixels of the drawing), to name them in cut1.py.  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 parts.py sheet ..."""
import pathlib, sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent
def key(n):
    a = np.asarray(Image.open(H / f"raw/{n}.png").convert("RGB")).astype(float); o = np.maximum(a[..., 0], a[..., 2]); g = np.clip(a[..., 1] - o, 0, None); return np.clip(1.15 - 1.25 * g / np.median(g[:20]), 0, 1)
for n in sys.argv[1:]:
    al = key(n); lab, c = nd.label(nd.binary_dilation(al > .3, iterations=3)); print(n)
    for i, s in enumerate(nd.find_objects(lab), 1):
        ar = int((al[s] > .3)[lab[s] == i].sum())
        if ar > 60: print("   ", [s[1].start + 3, s[0].start + 3, s[1].stop - 3, s[0].stop - 3], ar)
