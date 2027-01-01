"""raw/f-*.png (a figure on plain green) -> cut/<name>.png with a clean edge, and one contact sheet on a paper ground and a dark ground.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 cut.py [name ...]
The green is taken from the border of the picture; what is joined to the border goes with a wide tolerance, closed holes (between arm and body) only when they are almost exactly that green. Green light on the edge is taken back."""
import pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage as N
H = pathlib.Path(__file__).resolve().parent; (H / "cut").mkdir(exist_ok=True)
def lab(a):
    a = a / 255.; a = np.where(a > .04045, ((a + .055) / 1.055) ** 2.4, a / 12.92) @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089]); f = np.where(a > .008856, np.cbrt(a), 7.787 * a + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def cut(f, out, d0=13, d1=26, hole=9, small=400):
    im = np.asarray(Image.open(f).convert("RGB")).astype(np.float32); h, w, _ = im.shape; b = np.concatenate([im[:14].reshape(-1, 3), im[-14:].reshape(-1, 3), im[:, :14].reshape(-1, 3), im[:, -14:].reshape(-1, 3)]); bg = np.median(b, 0); L = lab(im); B = lab(bg[None, None])[0, 0]
    d = np.sqrt((.55 * (L[..., 0] - B[0])) ** 2 + (L[..., 1] - B[1]) ** 2 + (L[..., 2] - B[2]) ** 2); soft = d < d1; lb, n = N.label(soft); edge = np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]])); out_ = np.isin(lb, edge[edge > 0]); hl, m = N.label(d < hole); sz = N.sum(np.ones_like(hl), hl, np.arange(m + 1)) if m else [0]; holes = np.isin(hl, [i for i in range(1, m + 1) if sz[i] > 60]); holes = N.binary_dilation(holes, iterations=2) & (d < d1)
    a = np.where(out_ | holes, np.clip((d - d0) / (d1 - d0), 0, 1), 1.0); a = np.where(N.binary_erosion(a > .02, iterations=1), a, 0); a = N.gaussian_filter(a, .6) * (a > 0)
    k, m = N.label(a > .3); sz = N.sum(a > .3, k, np.arange(m + 1)); keep = [i for i in range(1, m + 1) if sz[i] > small]; a = np.where(np.isin(k, keep) | (N.binary_dilation(np.isin(k, keep), iterations=3)), a, 0)
    near = N.binary_dilation(a < .98, iterations=4) & (a > 0); g = im[..., 1]; lim = np.maximum(im[..., 0], im[..., 2]) * 1.02; im[..., 1] = np.where(near & (g > lim), lim, g)
    ys, xs = np.where(a > .05); y0, y1, x0, x1 = max(0, ys.min() - 2), min(h, ys.max() + 3), max(0, xs.min() - 2), min(w, xs.max() + 3); r = np.dstack([im, a * 255]).clip(0, 255).astype(np.uint8)[y0:y1, x0:x1]; Image.fromarray(r, "RGBA").save(out); touch = [s for s, v in zip("left right top bottom".split(), (xs.min() < 3, xs.max() > w - 4, ys.min() < 3, ys.max() > h - 4)) if v]; return r.shape[1], r.shape[0], touch, [int(v) for v in bg]
SOLID = {"plate"}  # green things lie on it: only the ground around it goes, no closed holes
def cut2(f, out, near=9, line=8, small=400):
    """Ground = what is joined to the border and is the green of the border or a darker or lighter shade of that same green (its shadow). A pale dress next to it stays solid."""
    im = np.asarray(Image.open(f).convert("RGB")).astype(np.float32); h, w, _ = im.shape; b = np.concatenate([im[:14].reshape(-1, 3), im[-14:].reshape(-1, 3), im[:, :14].reshape(-1, 3), im[:, -14:].reshape(-1, 3)]); bg = np.median(b, 0); L, B = lab(im), lab(bg[None, None])[0, 0]
    d = np.sqrt((.55 * (L[..., 0] - B[0])) ** 2 + (L[..., 1] - B[1]) ** 2 + (L[..., 2] - B[2]) ** 2)
    k = (im @ bg) / (bg @ bg); q = lab(np.clip(k, 0, 1.3)[..., None] * bg); dl = np.sqrt(((L - q) ** 2).sum(-1)); soft = (d < near) | ((dl < line) & (k > .5) & (k < 1.12)); soft = N.binary_opening(soft, iterations=1) | (d < near)
    lb, n = N.label(soft); edge = np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]])); o = np.isin(lb, edge[edge > 0]); hl, m = N.label((d < near) & ~o); sz = N.sum(np.ones_like(hl), hl, np.arange(m + 1)) if m else [0]; ho = np.isin(hl, [i for i in range(1, m + 1) if sz[i] > 60]); o |= N.binary_dilation(ho, iterations=2) & soft & (pathlib.Path(f).stem[2:] not in SOLID)
    a = np.where(o, 0, np.where(N.binary_dilation(o, iterations=2), np.clip((d - 4) / 13, 0, 1), 1.0)); a = N.gaussian_filter(a, .6) * (N.binary_dilation(~o, iterations=1)); a = np.where(a < .04, 0, a)
    k2, m = N.label(a > .3); sz = N.sum(a > .3, k2, np.arange(m + 1)); keep = np.isin(k2, [i for i in range(1, m + 1) if sz[i] > small]); a = np.where(N.binary_dilation(keep, iterations=3), a, 0)
    rim = N.binary_dilation(a < .98, iterations=4) & (a > 0); g = im[..., 1]; lim = np.maximum(im[..., 0], im[..., 2]) * 1.02; im[..., 1] = np.where(rim & (g > lim), lim, g)
    ys, xs = np.where(a > .05); y0, y1, x0, x1 = max(0, ys.min() - 2), min(h, ys.max() + 3), max(0, xs.min() - 2), min(w, xs.max() + 3); r = np.dstack([im, a * 255]).clip(0, 255).astype(np.uint8)[y0:y1, x0:x1]; Image.fromarray(r, "RGBA").save(out); touch = [s for s, v in zip("left right top bottom".split(), (xs.min() < 3, xs.max() > w - 4, ys.min() < 3, ys.max() > h - 4)) if v]; return r.shape[1], r.shape[0], touch, [int(v) for v in bg]
TIGHT = {"son1": (5, 9, 4), "madchild": (5, 9, 4), "sieve": (6, 12, 5), "copper": (5, 9, 2)}  # green clothes: a narrower idea of what the green ground is
def papyrus(p, lap=18):
    """The picture shows two rolls with a gap to the sheet between them: push the rolls over the edges of the sheet."""
    im = Image.open(p); a = np.asarray(im)[..., 3].mean(0) > 115; e = np.flatnonzero(np.diff(np.concatenate([[0], a.astype(int), [0]]))); r = [(x, y) for x, y in zip(e[::2], e[1::2]) if y - x > 40]; assert len(r) == 3, r
    l, m, q = [im.crop((x, 0, y, im.height)) for x, y in r]; o = Image.new("RGBA", (l.width + m.width + q.width - 2 * lap, im.height)); o.alpha_composite(m, (l.width - lap, 0)); o.alpha_composite(l, (0, 0)); o.alpha_composite(q, (l.width + m.width - 2 * lap, 0)); o.save(p); print("papyrus closed:", o.size)
def cook(p):
    """The small chili in her hand goes: the scene lets its own one fall into the pot."""
    im = np.asarray(Image.open(p)).copy(); r, g, b, a = [im[..., i].astype(int) for i in range(4)]; h, w = a.shape; m = (r > 120) & (g < 70) & (b < 80) & (a > 60); m[:, :int(w * .7)] = False
    k, n = N.label(N.binary_dilation(m, iterations=2)); sz = N.sum(m, k, np.arange(n + 1)); j = int(np.argmax(sz)); ys, xs = np.where(k == j); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); q = N.binary_dilation(k == j, iterations=5); q[:y0 - 26, :] = False; st = np.zeros_like(q); st[y0 - 26:y0 + 3, x0 + 16:] = True; st[y0 - 6:y0 + 3, x0 - 6:] = True; q |= st & ((r < 118) | (g > r))
    im[..., 3] = np.where(q, 0, a); Image.fromarray(im, "RGBA").save(p); print("chili taken out of the hand:", (x0, y0, x1, y1), "of", (w, h))
def jugs(p, gap=24):
    """The picture shows three jugs and the cloth; the words say four gallons, so one jug stands there twice."""
    im = Image.open(p); a = np.asarray(im)[..., 3].max(0) > 60; e = np.flatnonzero(np.diff(np.concatenate([[0], a.astype(int), [0]]))); r = [(x, y) for x, y in zip(e[::2], e[1::2]) if y - x > 40]; assert len(r) == 4, r
    q = [im.crop((r[i][0], 0, r[i][1], im.height)) for i in (0, 1, 2, 1, 3)]; o = Image.new("RGBA", (sum(k.width for k in q) + gap * 4, im.height)); x = 0
    for k in q: o.alpha_composite(k, (x, 0)); x += k.width + gap
    o.save(p); print("four jugs:", o.size)
# figures and things without any green of their own: what is still green there is ground or its shadow, seen through rigging, under a stool, between fingers
NOGREEN = set("rover wrench sailship polisher jpship portugal fortright necklace goat operators urwoman urwoman2 mars1 mars2 stringer donkey captain romanship crane digger outrigger fireleft castaway oxwagon sheaf sheep indusman villager handdark hand3 jar jong ivory perfume peppersack pepper stone stonestring earlypick earlylook indiansay venturechop1 venturechop2 venturedig venturefish venturefree friend1b courier korran seller granny sacks tablet bead1 potato motherempty hop2".split())
def degreen(p, raw):
    r = np.asarray(Image.open(raw).convert("RGB")).astype(np.float32); bg = np.median(np.concatenate([r[:14].reshape(-1, 3), r[-14:].reshape(-1, 3), r[:, :14].reshape(-1, 3), r[:, -14:].reshape(-1, 3)]), 0)
    im = np.asarray(Image.open(p).convert("RGBA")).astype(np.float32).copy(); c, a = im[..., :3], im[..., 3]; k = (c @ bg) / (bg @ bg); d = np.sqrt(((c - k[..., None] * bg) ** 2).sum(-1)); over = c[..., 1] - np.maximum(c[..., 0], c[..., 2])
    m = (a > 40) & (over > 7) & (d < 9 + 17 * np.clip(k, 0, 1.2)); lb, n = N.label(m); sz = N.sum(m, lb, np.arange(n + 1)) if n else [0]; m = np.isin(lb, [i for i in range(1, n + 1) if sz[i] > 14]); q = N.binary_dilation(m, iterations=1)
    im[..., 3] = np.minimum(a, 255 * (1 - N.gaussian_filter(q.astype(np.float32), .6)) * ~m); near = N.binary_dilation(m | (a < 40), iterations=5); lim = np.maximum(c[..., 0], c[..., 2]); im[..., 1] = np.where(near & (c[..., 1] > lim), lim, c[..., 1])
    Image.fromarray(im.clip(0, 255).astype(np.uint8), "RGBA").save(p); return int(m.sum())
def jongsail(p):
    """A pale sail behind the others was half eaten by the green: it goes altogether, the ropes stay."""
    im = np.asarray(Image.open(p)).copy(); r, g, b, a = [im[..., i].astype(int) for i in range(4)]; h, w = a.shape; m = np.zeros((h, w), bool); m[int(h * .06):int(h * .64), int(w * .31):int(w * .535)] = True; m &= (r - b < 24) & ((r + g + b) / 3 > 88) & (a > 0); m = N.binary_dilation(m, iterations=1) & (r - b < 34) & ((r + g + b) / 3 > 60)
    a = np.where(m, 0, a); k, n = N.label(a > 60); z = N.sum(a > 60, k, np.arange(n + 1)); a = np.where(np.isin(k, [i for i in range(1, n + 1) if z[i] > 260]) | (a <= 60), a, 0); im[..., 3] = np.where(N.binary_dilation(a > 60, iterations=2), a, 0); Image.fromarray(im.astype(np.uint8), "RGBA").save(p); print("sail taken out:", int(m.sum()))
def beadhole(p):
    """The shadow line inside the hole of the white bead goes: everything within the hull of the open part is open."""
    from scipy.spatial import ConvexHull
    from PIL import ImageDraw
    im = Image.open(p); a = np.asarray(im)[..., 3]; h, w = a.shape; yy, xx = np.mgrid[:h, :w]; ys, xs = np.where((a < 60) & (np.hypot(xx - w / 2, yy - h / 2) < .17 * w)); q = np.stack([xs, ys], 1); v = q[ConvexHull(q).vertices]; M = Image.new("L", (w * 4, h * 4), 255); ImageDraw.Draw(M).polygon([(int(x * 4 + 2), int(y * 4 + 2)) for x, y in v], fill=0); M = M.resize((w, h), Image.LANCZOS); o = np.asarray(im).copy(); o[..., 3] = np.minimum(a, np.asarray(M)); Image.fromarray(o, "RGBA").save(p); print("hole of the bead cleaned:", len(xs))
THICK = {"wrench": 7}  # a thing without thin parts: a hair-thin line beside it is the rim of its shadow
def thick(p, r):
    im = np.asarray(Image.open(p)).copy(); a = im[..., 3].copy(); y, x = np.ogrid[-r:r + 1, -r:r + 1]; k = N.binary_dilation(N.binary_opening(np.pad(a > 90, r), x * x + y * y <= r * r), iterations=1)[r:-r, r:-r]; im[..., 3] = np.where(k, a, 0); Image.fromarray(im, "RGBA").save(p); return int(((a > 90) & ~k).sum())
if __name__ == "__main__":
    fs = [H / "raw" / f"f-{n}.png" for n in sys.argv[1:]] or sorted((H / "raw").glob("f-*.png"))
    for f in fs: g = H / "cut" / (f.stem[2:] + ".png"); q = cut(f, g, *TIGHT[f.stem[2:]]) if f.stem[2:] in TIGHT else cut2(f, g); print(f.stem[2:], q[0], "x", q[1], "touches the edge: " + ", ".join(q[2]) if q[2] else "", "" if q[3][1] > max(q[3][0], q[3][2]) + 25 else f"ground is not green: {q[3]}")
    for f in fs:
        if f.stem[2:] in NOGREEN: print(f.stem[2:], "green pixels taken out:", degreen(H / "cut" / (f.stem[2:] + ".png"), f))
    for f in fs:
        if f.stem[2:] in THICK: print(f.stem[2:], "thin lines taken out:", thick(H / "cut" / (f.stem[2:] + ".png"), THICK[f.stem[2:]]))
    if any(f.stem == "f-papyrus" for f in fs): papyrus(H / "cut/papyrus.png")
    if any(f.stem == "f-cook" for f in fs): cook(H / "cut/cook.png")
    if any(f.stem == "f-jugs" for f in fs): jugs(H / "cut/jugs.png")
    if any(f.stem == "f-jong" for f in fs): jongsail(H / "cut/jong.png")
    if any(f.stem == "f-bead1" for f in fs): beadhole(H / "cut/bead1.png")
