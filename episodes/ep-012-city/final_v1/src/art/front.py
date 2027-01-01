"""uv run --no-project --with pillow --with numpy --with scipy python -X utf8 front.py: the roof and the pillars of the Mumbai platform as a sheet of their own (p-platform-front.webp), so that the train can roll in behind them"""
import pathlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; im = Image.open(O / "p-platform.webp").convert("RGB"); a = np.asarray(im).astype(float); lum = a @ [.3, .59, .11]; y, x = np.mgrid[:a.shape[0], :a.shape[1]]
sat = a.max(2) - a.min(2); roof = (y > 240) & (y < 486) & (x > 135) & (x < 1785) & (lum < 178) & (sat < 60); roof = nd.binary_fill_holes(nd.binary_closing(roof, iterations=4)); lab, n = nd.label(roof); z = nd.sum(roof, lab, range(1, n + 1)); roof = lab == 1 + int(np.argmax(z))
wide = (x > 434) & (x < 534) | (x > 1364) & (x < 1478); slim = (x > 455) & (x < 509) | (x > 1382) & (x < 1443); pil = np.where((y < 536) | (y > 897), wide, slim) & (y > 440) & (y < 936) & (lum < 118) & (sat < 48) & (a[..., 1] - a[..., 0] < 5); pil = nd.binary_closing(pil, iterations=1); lab, n = nd.label(pil); z = nd.sum(pil, lab, range(1, n + 1)); pil = np.isin(lab, [i + 1 for i in range(n) if z[i] > 500])
m = nd.gaussian_filter((roof | pil).astype(float), .8); Image.fromarray(np.dstack([a, m * 255]).clip(0, 255).astype("uint8"), "RGBA").save(O / "p-platform-front.webp", quality=92, method=6); print("roof", int(roof.sum()), "pillars", int(pil.sum()))
