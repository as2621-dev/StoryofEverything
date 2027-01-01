"""cut/stonestring.png -> shared/assets/ban/stone-tied.webp: today's thing for the channel intro, a black stone on a leather string.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/stonetied.py      (run in build_r1)
The stone is a plain kite, so everything outside the hull of its dark pixels is left-over shadow. The string is cut short, and stands at .53 of the width, as c0/intro.js expects."""
import json, pathlib, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.spatial import ConvexHull
im = Image.open("art/cut/stonestring.png").convert("RGBA"); a = np.asarray(im).astype(int); lum = a[..., :3].mean(-1); ys, xs = np.where((lum < 75) & (a[..., 3] > 200)); m = ys > 632; p = np.stack([xs[m], ys[m]], 1); h = p[ConvexHull(p).vertices]
S = 4; mask = Image.new("L", (im.width * S, im.height * S), 0); ImageDraw.Draw(mask).polygon([(int(x * S + S / 2), int(y * S + S / 2)) for x, y in h], fill=255); mask = np.asarray(mask.filter(ImageFilter.GaussianBlur(S * .5)).resize(im.size, Image.LANCZOS))
o = np.asarray(im).copy(); low = np.arange(im.height)[:, None] > 634; o[..., 3] = np.where(low, np.minimum(o[..., 3], mask), o[..., 3]); o = Image.fromarray(o, "RGBA").crop((0, 430, im.width, im.height)); W = 172; q = Image.new("RGBA", (W, o.height)); q.alpha_composite(o, (27, 0))
q.save("shared/assets/ban/stone-tied.webp", quality=92, method=6); f = pathlib.Path("shared/assets/ban/sizes.js"); s = f.read_text(encoding="utf-8"); s2 = re.sub(r'"ban/stone-tied": \["ban/stone-tied.webp", \d+, \d+\]', f'"ban/stone-tied": ["ban/stone-tied.webp", {W}, {o.height}]', s); assert s2 != s or str(o.height) in s; f.write_text(s2, encoding="utf-8", newline="\n"); print(q.size)
b = Image.new("RGBA", (W * 3 + 60, o.height + 20), (120, 160, 190, 255)); b.alpha_composite(q, (20, 10)); c = q.resize((116, round(o.height * 116 / W)), Image.LANCZOS); b.alpha_composite(c, (W + 60, 10)); b.convert("RGB").save("C:/Users/ash/AppData/Local/Temp/trade9/st.png")
