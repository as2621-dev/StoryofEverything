"""Shot 44: the walking man in three pieces (body, near leg, far leg) so that he can walk. Reads walk-man.webp, writes wm-*.webp and pieces12.js"""
import json, pathlib
import numpy as np
from PIL import Image, ImageDraw
A = pathlib.Path("shared/assets"); im = Image.open(A / "v4/walk-man.webp").convert("RGBA"); W, H = im.size; a = np.array(im)
def poly(p):
    m = Image.new("L", (W * 2, H * 2), 0); ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in p], fill=255); return np.array(m.resize((W, H), Image.LANCZOS)) / 255
r, g, b, al = (a[..., i].astype(float) for i in range(4)); L = (r + g + b) / 3
brown = (r > b + 14) & (al > 40)                                             # case, hands, shoes are not blue
trous = (al > 40) & (b >= r)                                                 # suit
near = poly([(236, 636), (252, 650), (300, 652), (384, 622), (420, 640), (600, 980), (600, 1069), (415, 1069), (415, 1000), (322, 786)])
far = poly([(236, 636), (322, 786), (300, 850), (236, 960), (240, 1069), (80, 1069), (90, 960), (150, 855), (205, 845), (236, 800)])
from scipy import ndimage as nd
far = far * (1 - nd.gaussian_filter(nd.binary_dilation((near > .02), iterations=4).astype(float), .8)) * (1 - nd.gaussian_filter(nd.binary_dilation(brown & (np.arange(H)[:, None] < 870), iterations=4).astype(float), .8))
P = {}
def out(name, rgb, alpha):
    q = Image.fromarray(np.dstack([rgb, np.clip(alpha, 0, 255)]).astype(np.uint8), "RGBA"); bx = q.getbbox(); q.crop(bx).save(A / f"v6/{name}.webp", quality=92, method=6); P[name] = [f"v6/{name}.webp", bx[0], bx[1], bx[2] - bx[0], bx[3] - bx[1]]; return q
def leg(m, col, top):  # the leg goes on under the jacket; that part is one even colour
    k = Image.new("L", (W * 2, H * 2), 0); ImageDraw.Draw(k).polygon([(x * 2, y * 2) for x, y in top], fill=255); k = np.array(k.resize((W, H), Image.LANCZOS)) / 255.0
    la = m * al / 255; rgb = a[..., :3].astype(float); o = la + k * (1 - la); c = (rgb * la[..., None] + np.array(col)[None, None] * (k * (1 - la))[..., None]) / np.maximum(o, 1e-6)[..., None]; return c, o * 255
cn = np.median(a[700:760, 330:380, :3].reshape(-1, 3), 0); cf = np.median(a[800:850, 250:285, :3].reshape(-1, 3), 0); print("colours", cn, cf)
qn = out("wm-near", *leg(near, cn, [(246, 548), (404, 548), (412, 632), (392, 690), (300, 740), (262, 690)])); qf = out("wm-far", *leg(far, cf, [(226, 552), (372, 552), (346, 690), (322, 780), (268, 866), (190, 872), (204, 800), (212, 690)]))
rest = al * (1 - np.clip(near + far, 0, 1)); keep = brown & (np.arange(H)[:, None] < 860); rest = np.where(keep, al, rest); out("wm-body", a[..., :3], rest)
(A / "v6/pieces12.js").write_text("Object.assign(window.V6_PIECES, " + json.dumps(P) + ");\n", encoding="utf-8")
S = Image.new("RGB", (W * 3, H), (150, 160, 166))
hip = (318, 584)
for i, (tn, tf) in enumerate(((0, 0), (20, -20), (38, -38))):
    c = Image.new("RGBA", (W, H))
    for n, th in (("wm-far", tf), ("wm-near", tn), ("wm-body", 0)):
        f, x, y, w, h = P[n]; q = Image.new("RGBA", (W, H)); q.paste(Image.open(A / f), (x, y)); c.alpha_composite(q.rotate(-th, center=hip, resample=Image.BICUBIC))
    S.paste(c, (W * i, 0), c)
S.resize((W * 3 // 2, H // 2)).save("../../../.up/s1/cut12.jpg", quality=60); print({k: v[1:] for k, v in P.items()})
