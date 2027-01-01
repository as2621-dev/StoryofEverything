"""uv run --no-project --with pillow,numpy,scipy python -X utf8 art/halo.py out.jpg [still ...]: puts the cut-out people back into the emptied picture and shows where the result differs from the approved still (light rims, ghosts)"""
import json, pathlib, re, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; O = H.parent / "shared/assets/city"; CUT = json.loads(re.search(r"= (\{.*\});", (O / "cuts.js").read_text(encoding="utf-8"), re.S).group(1)); S = sys.argv[2:] or ["camp", "baby", "village", "uruk", "mohenjo-street", "mohenjo-view", "vijaya-market", "vijaya-view", "ny-street", "ny-view", "tokyo", "mars"]; T = []
for s in S:
    base = Image.open(H / f"base/{s}.png").convert("RGB").resize((1920, 1080), Image.LANCZOS); e = Image.open(O / f"e-{s}.webp").convert("RGB").resize((1920, 1080), Image.LANCZOS); c = e.copy()
    for n, (x, y, w, h) in CUT[s].items(): p = Image.open(O / f"c-{s}-{n}.webp").convert("RGBA").resize((round(w), round(h)), Image.LANCZOS); c.paste(p, (round(x), round(y)), p)
    d = np.abs(np.asarray(c).astype(float) - np.asarray(base)).mean(2); d = nd.gaussian_filter(d, 3); lab, k = nd.label(d > 14); z = nd.sum(d > 14, lab, range(1, k + 1)) if k else []; B = sorted(zip(z, nd.find_objects(lab)), key=lambda q: -q[0])[:6]
    im = c.copy(); g = ImageDraw.Draw(im)
    for q, b in B: g.rectangle([b[1].start - 6, b[0].start - 6, b[1].stop + 6, b[0].stop + 6], outline=(255, 0, 0), width=4)
    print(s, f"mean {d.mean():.2f}", [(int(q), b[1].start, b[0].start, b[1].stop, b[0].stop) for q, b in B]); T.append(im.resize((960, 540), Image.LANCZOS))
o = Image.new("RGB", (1920, 540 * -(-len(T) // 2)))
for i, t in enumerate(T): o.paste(t, (i % 2 * 960, i // 2 * 540))
o.save(sys.argv[1], quality=88)
