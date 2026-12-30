"""Cut the banner's pieces (gen9.py and branding/art) -> ../shared/assets/ban/*.webp and ban/sizes.js. For the channel intro and the closing card.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut9.py"""
import json, pathlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; RAW = H / "raw"; BR = H.parents[3] / "branding/art"; OUT = H.parent / "shared/assets/ban"; OUT.mkdir(parents=True, exist_ok=True)
rgb = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(float)
def key(a):  # branding/key.py
    a = a.copy(); other = np.maximum(a[..., 0], a[..., 2]); green = np.clip(a[..., 1] - other, 0, None) / np.maximum(a[..., 1], 1); al = np.clip(1.12 - 1.2 * green / np.median(green[:20]), 0, 1); a[..., 1] = np.where(green > 0, other, a[..., 1]); return a, al
def save(f, al, name, w=None, crop=True):
    if crop: ys, xs = np.where(al > .3); s = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; f, al = f[s], al[s]
    # the colour of the clear pixels is taken from the nearest paper, so that no green shows when the picture is made smaller
    i = nd.distance_transform_edt(al < .6, return_distances=False, return_indices=True); f = np.where((al < .6)[..., None], f[tuple(i)], f)
    im = Image.fromarray(np.dstack([f, al * 255]).round().clip(0, 255).astype("uint8"), "RGBA")
    if w and im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT / f"{name}.webp", quality=92, method=6); print(f"{name:14s} {im.size}")
def pieces(src, names, far=()):
    f, al = key(rgb(RAW / f"{src}.png")); lab, n = nd.label(al > .3); size = nd.sum(al > .3, lab, range(1, n + 1)); big = np.argsort(size)[::-1][:len(names)] + 1
    for i, name in zip(sorted(big, key=lambda i: nd.center_of_mass(lab == i)[1]), names):
        own = nd.binary_dilation(lab == i, iterations=2); n2 = 1 if src in ("b-train", "b-ice") else 2; core = nd.binary_erosion(own & (al > .95), iterations=n2)  # the outermost pixels hold green: their colour comes from further in, and the edge moves in a little
        j = nd.distance_transform_edt(~core, return_distances=False, return_indices=True); g = np.where(core[..., None], f, f[tuple(j)]) if n2 > 1 else f; e2 = al * own if n2 == 1 else nd.gaussian_filter(nd.binary_erosion(own & (al > .5), iterations=1).astype(float), .7); save(g, e2, name)
        if name in far: save(g * .74, e2, name + "-d")
ramp = lambda n, a, b: np.clip((np.arange(n) - a) / (b - a), 0, 1)
# the two coasts; the inner end of each fades out behind the waves, as in the banner
a = np.asarray(Image.open(BR / "wing-left.png").convert("RGBA")).astype(float); W = a.shape[1]; save(a[..., :3], a[..., 3] / 255 * (1 - ramp(W, W * (1 - 50 / 1048), W))[None], "coast-l", crop=False)
e = rgb(RAW / "wr-empty.png"); f, al = key(e); W = f.shape[1]; al2 = al * ramp(W, 0, W * 50 / 914)[None]; save(f, al2, "coast-r", crop=False)
# what stands in front of the train: the palms and the cliff
mx, mn = f.max(2), f.min(2); hue = np.degrees(np.arctan2(np.sqrt(3) * (f[..., 1] - f[..., 2]), 2 * f[..., 0] - f[..., 1] - f[..., 2])); sat = (mx - mn) / np.maximum(mx, 1); gold = ((hue > 26) & (hue < 52) & (sat > .4)).astype(float)
Y, X = np.mgrid[:f.shape[0], :f.shape[1]]; box = (X > 838) & (X < 1092) & (Y > 252) & (Y < 474); gold = nd.binary_opening(nd.binary_closing(gold * box > .5, iterations=1), iterations=1); lab, n = nd.label(gold); gold = np.isin(lab, np.flatnonzero(nd.sum(gold, lab, range(1, n + 1)) > 60) + 1)
rock = Image.new("L", (f.shape[1], f.shape[0]), 0); ImageDraw.Draw(rock).polygon([(670 + x / 4, 300 + y / 4) for x, y in [(1660, 95), (1640, 200), (1612, 250), (1600, 380), (1565, 470), (1555, 560), (1530, 640), (1515, 700), (1430, 765), (1430, 800), (2700, 800), (2700, 95)]], fill=255)
front = np.maximum(nd.gaussian_filter(gold.astype(float), .6), np.asarray(rock) / 255.) * al; front[474:] = 0; save(f, front, "coast-r-front", crop=False)
# the white pelican that sits on the ledge: what the two pictures do not share
o = rgb(BR / "v5-01.png"); fo, ao = key(o); d = np.abs(o - e).max(2); bx = (X > 1050) & (X < 1172) & (Y > 188) & (Y < 334); m = nd.binary_fill_holes(nd.binary_closing((d > 34) & bx, iterations=2)); lab, n = nd.label(m); m = lab == 1 + np.argmax(nd.sum(m, lab, range(1, n + 1))); ys, xs = np.where(m); print("sitting pelican at", xs.min(), ys.min(), xs.max(), ys.max()); save(fo, ao * nd.gaussian_filter(m.astype(float), .6), "pel-sit")
pieces("b-pelican", ["pel-body", "pel-up", "pel-down"], ("pel-up", "pel-down")); pieces("b-elephant", ["el-body", "el-trunk", "el-fore", "el-hind", "el-tail"], ("el-fore", "el-hind")); pieces("b-train", ["train-r"]); pieces("b-ice", ["ice-tied"])
for n, w in (("igloo", 420), ("starship", 260), ("satellite", 420), ("ancient-ship", 560), ("container-ship", 900)): q = np.asarray(Image.open(BR / f"{n}.png").convert("RGBA")).astype(float); save(q[..., :3], q[..., 3] / 255, n, w)
s = {"ban/" + p.stem: ["ban/" + p.name, *Image.open(p).size] for p in sorted(OUT.glob("*.webp"))}; (OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(s) + ");\n", encoding="utf-8"); print(len(s), "pictures")
