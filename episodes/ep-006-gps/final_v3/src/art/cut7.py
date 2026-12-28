"""Cut the girl's new pictures (gen7.py) out of their ground -> ../shared/assets/v6/*.webp, and add them to v6/sizes.js. Keying: ep-004's key5.py, as in cut6.py.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut7.py
girl-kit   -> girl-head, girl-torso, girl-hand (relaxed), girl-shoe (sleeves and trouser legs are drawn in the scene, so that they bend)
girl-phone -> girl-phone: her own hand with the phone, the screen a hole; girl-back: she from behind"""
import json, pathlib, re, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared/assets/v6"
src = pathlib.Path(r"E:/Youtube/Story of Everything/episodes/ep-004-cable/build_r5/art/key5.py").read_text(encoding="utf-8").split("# thin rigging must survive")[0]
src = src.replace("HERE = pathlib.Path(__file__).parent", "HERE = H").replace('OUT = HERE / "../shared/assets/v4"; OUT.mkdir(exist_ok=True)', "")
exec(compile(src, "key5", "exec"), globals()); K = 1.6

def write(f, a, name, k=K, smooth=0):
    a = clean(a); ys, xs = np.where(a > 0.3); b = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    rgb = Image.fromarray(f.round().clip(0, 255).astype("uint8"), "RGB").crop(b); al = Image.fromarray((a * 255).round().astype("uint8"), "L").crop(b)
    size = (round(rgb.width * k), round(rgb.height * k)); rgb = rgb.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
    x = np.asarray(al.resize(size, Image.BICUBIC)).astype(float) / 255; x = np.clip((nd.gaussian_filter(x, smooth) - 0.5) * (4 if smooth else 1.35) + 0.5, 0, 1)
    rgb.putalpha(Image.fromarray((x * 255).round().astype("uint8"), "L")); rgb.save(OUT / f"{name}.webp", quality=92, exact=True); print(f"{name:12s} {size}  from {b}"); return b

def parts(old, n, grow=9):
    lab, c = nd.label(nd.binary_dilation(old > 0.3, iterations=grow)); size = nd.sum(old > 0.3, lab, range(1, c + 1)); big = np.argsort(size)[::-1][:n] + 1
    return [lab == i for i in sorted(big, key=lambda i: nd.find_objects((lab == i).astype(int))[0][1].start)]

f, a, old = key("girl-kit"); old = main_part(old); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; P = parts(old, 4); skin = (f[..., 0] - f[..., 2] < 95) & (f[..., 0] > 170)
write(f, a * P[0], "girl-head")
# the armhole gets the colour of the jacket (the sleeve is drawn over it), the foot of the pack's handle the colour of the strap
for (y0, y1, x0, x1), was, now in (((205, 335, 455, 520), (178, 126, 50), (213, 155, 70)), ((165, 262, 440, 492), (120, 92, 45), (79, 98, 108))):
    z = np.zeros(a.shape, bool); z[y0:y1, x0:x1] = True; d1, d2 = (np.linalg.norm(f - np.array(c, float), axis=2) for c in (was, now)); m = z & (d1 < d2) & (d1 < 48) & P[1]; print("recoloured", int(m.sum()), np.median(f[m], 0))
    m = nd.gaussian_filter(nd.binary_dilation(m, iterations=1).astype(float), .8)[..., None]; f = f + m * (np.array(now, float) - np.median(f[m[..., 0] > .9], 0))
write(f, a * P[1], "girl-torso")
for nm, m in (("arm", P[2]), ("leg", P[3])):  # the widths of the sleeve and the trouser leg, for the drawn ones
    print(nm, [(y, int(np.where(m[y] & (a[y] > .5))[0].min()), int(np.where(m[y] & (a[y] > .5))[0].max())) for y in range(190, 690, 20) if (m[y] & (a[y] > .5)).any()])
write(f, a * P[2] * (yy >= 478), "girl-hand"); write(f, a * P[3] * (yy >= 597), "girl-shoe")
for nm, y, x in (("jacket", 420, 575), ("sleeve", 280, 838), ("trouser", 330, 1088), ("strap", 290, 535)): print(nm, "#%02X%02X%02X" % tuple(int(v) for v in np.median(f[y - 9:y + 9, x - 9:x + 9].reshape(-1, 3), 0)))
f, a, old = key("girl-phone"); old = main_part(old); P = parts(old, 2)
w = P[0] & (a > .9) & (f.min(2) > 222); lab, n = nd.label(w); k = 1 + int(np.argmax(nd.sum(w, lab, range(1, n + 1)))); m = nd.binary_fill_holes(lab == k)
ys, xs = np.where(m); print("screen in the raw picture", xs.min(), xs.max(), ys.min(), ys.max()); hole = nd.gaussian_filter(nd.binary_dilation(m, iterations=1).astype(float), .7)
b = write(f, a * P[0], "girl-phone", 2 * K, 3.2); im = np.asarray(Image.open(OUT / "girl-phone.webp")).astype(np.float32).copy()
hb = Image.fromarray((hole * 255).round().astype("uint8"), "L").crop(b).resize((im.shape[1], im.shape[0]), Image.BICUBIC); im[..., 3] *= 1 - np.asarray(hb) / 255.0
Image.fromarray(im.clip(0, 255).astype("uint8"), "RGBA").save(OUT / "girl-phone.webp", quality=92, method=6, exact=True)
print("phone: middle of the glass %.1f, %.1f; half size %.1f x %.1f (px of the webp)" % (((xs.min() + xs.max() + 1) / 2 - b[0]) * 2 * K, ((ys.min() + ys.max() + 1) / 2 - b[1]) * 2 * K, (xs.max() + 1 - xs.min()) * K, (ys.max() + 1 - ys.min()) * K))
write(f, a * P[1], "girl-back")
t = (OUT / "sizes.js").read_text(encoding="utf-8"); SZ = json.loads(re.search(r"\{.*\}", t, re.S).group(0))
SZ.pop("girl-grip", None)
for p in OUT.glob("girl-*.webp"): SZ[p.stem] = ["v6/" + p.name, *Image.open(p).size]
(OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(dict(sorted(SZ.items()))) + ");\n", encoding="utf-8")
