"""Shot 70: the blind man in three pieces (body, near leg, far leg) so that he can walk; his cane is drawn in code. Reads cane-man.webp, writes cm-*.webp and pieces13.js"""
import json, pathlib
import numpy as np
from PIL import Image, ImageDraw
A = pathlib.Path("shared/assets"); im = Image.open(A / "v6/cane-man.webp").convert("RGBA"); W, H = im.size; a = np.array(im); al = a[..., 3].astype(float); P = {}
def poly(p):
    m = Image.new("L", (W * 2, H * 2), 0); ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in p], fill=255); return np.array(m.resize((W, H), Image.LANCZOS)) / 255.0
near = poly([(157, 676), (300, 676), (300, 800), (330, 962), (420, 980), (420, 1038), (244, 1038), (243, 985), (187, 764)]); far = poly([(92, 664), (156, 676), (186, 764), (112, 905), (100, 965), (160, 992), (160, 1038), (0, 1038), (0, 925), (58, 800), (96, 716)]); cane = poly([(341, 577), (366, 588), (602, 985), (602, 1038), (556, 1038), (346, 640), (338, 612)])
def out(name, rgb, alpha):
    q = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(alpha, 0, 255)]).astype(np.uint8), "RGBA"); bx = q.getbbox(); q.crop(bx).save(A / f"v6/{name}.webp", quality=92, method=6); P[name] = [f"v6/{name}.webp", bx[0], bx[1], bx[2] - bx[0], bx[3] - bx[1]]
def leg(m, col, top):  # the leg goes on under the coat, in one even colour
    k = poly(top); la = m * al / 255; o = la + k * (1 - la); return (a[..., :3] * la[..., None] + np.array(col)[None, None] * (k * (1 - la))[..., None]) / np.maximum(o, 1e-6)[..., None], o * 255
cn = np.median(a[720:780, 215:270, :3].reshape(-1, 3), 0); cf = np.median(a[800:860, 70:110, :3].reshape(-1, 3), 0)
out("cm-near", *leg(near, cn, [(150, 590), (292, 590), (299, 690), (166, 700)])); out("cm-far", *leg(far, cf, [(96, 590), (240, 590), (228, 720), (186, 770), (150, 820), (72, 806), (104, 690)])); body = al * (1 - np.clip(near + far, 0, 1)); hand = np.arange(H)[:, None] < 640; body = np.where(cane > .02, body * (1 - cane), body); yy = np.arange(H)[:, None]; R_, B_ = a[..., 0].astype(float), a[..., 2].astype(float); body = np.where((yy > 694) | ((yy > 655) & (R_ > B_ + 8)), 0, body); out("cm-body", a[..., :3], body)
(A / "v6/pieces13.js").write_text("Object.assign(window.V6_PIECES, " + json.dumps(P) + ");\n", encoding="utf-8"); S = Image.new("RGB", (W * 4, H), (150, 160, 166)); hip = (185, 628)
for i, (tn, tf) in enumerate(((0, 0), (18, -18), (36, -34), (18, -18))):
    c = Image.new("RGBA", (W, H))
    for n, th in (("cm-far", tf), ("cm-near", tn), ("cm-body", 0)):
        f, x, y, w, h = P[n]; q = Image.new("RGBA", (W, H)); q.paste(Image.open(A / f), (x, y)); c.alpha_composite(q.rotate(-th, center=hip, resample=Image.BICUBIC))
    S.paste(c, (W * i, 0), c)
S.resize((W * 4 // 3, H // 3)).save("../../../.up/s1/cut13.jpg", quality=60); print({k: v[1:] for k, v in P.items()})
