"""uv run --no-project --with pillow --with numpy --with scipy python -X utf8 dabba3.py: the lunch carrier with empty hands (dabba3.webp) and his near hand alone (dabba3h.webp, same size), so that one box can go from hand to hand"""
import pathlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; a = np.asarray(Image.open(O / "dabba2.webp").convert("RGBA")).copy(); f = a[..., :3].astype(int); y, x = np.mgrid[:a.shape[0], :a.shape[1]]; sat = f.max(2) - f.min(2)
brown = (sat > 42) & (f[..., 0] > f[..., 2] + 40) & (f[..., 0] > 95); brown = nd.binary_opening(brown, iterations=1); zone = (y > 325) & (y < 452) & ((x > 206) | (x > 182) & (y > 412) & (y < 436)); gone = zone & ~nd.binary_dilation(brown, iterations=1)
al = a[..., 3].astype(float) * ~gone; lab, n = nd.label(al > 40); z = nd.sum(al > 40, lab, range(1, n + 1)); al[(lab != 1 + int(np.argmax(z))) & (y > 320) & (y < 500)] = 0; al = np.minimum(al, nd.gaussian_filter(al, .7) * 1.25); b = a.copy(); b[..., 3] = al.clip(0, 255); Image.fromarray(b, "RGBA").save(O / "dabba3.webp", quality=93, method=6)
h = (x > 205) & (y > 419) & (y < 485) & (al > 0); c = b.copy(); c[..., 3] = np.where(h, b[..., 3], 0); Image.fromarray(c, "RGBA").save(O / "dabba3h.webp", quality=93, method=6); print(a.shape, int(gone.sum()))
