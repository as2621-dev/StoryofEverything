"""Cuts the figures of raw/*.png out of their flat green ground -> ../build_r1/shared/assets/s/*.webp and sizes.js (name -> file, width, height).
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 cut.py [sheet ...]        no sheet: all that are there
SHEETS says which figure is which: names from left to right (or top to bottom with "rows"). A sheet with another number of figures than names stops with an error."""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; RAW = H / "raw"; OUT = H.parent / "build_r1/shared/assets/s"; OUT.mkdir(parents=True, exist_ok=True)


def key(name):
    """the picture as floats, with green taken out: colour, alpha (0..1)"""
    f = np.asarray(Image.open(RAW / f"{name}.png").convert("RGB")).astype(float); o = np.maximum(f[..., 0], f[..., 2]); g = np.clip(f[..., 1] - o, 0, None); ref = np.median(np.concatenate([g[:12].ravel(), g[-12:].ravel()]))
    al = np.minimum(np.clip(1.15 - 1.25 * g / ref, 0, 1), np.clip(1.3 - 1.5 * g / np.maximum(f[..., 1], 1), 0, 1))  # the second: a soft shadow on the green is dark green, and goes too
    f[..., 1] = np.minimum(f[..., 1], o + 4); return f, al


def save(f, al, name, pad=3):
    ys, xs = np.where(al > .3); s = np.s_[max(0, ys.min() - pad):ys.max() + pad + 1, max(0, xs.min() - pad):xs.max() + pad + 1]; f, al = f[s], al[s]
    # the rim (3 px) takes the colour of the figure just inside it, never green; a line too thin to have an inside (a wire) keeps its own. The edge itself moves in by half a pixel
    core = nd.distance_transform_edt(al > .9) > 3; d, i = nd.distance_transform_edt(~core, return_indices=True); f = np.where(((d > 0) & (d < 8))[..., None], f[tuple(i)], f); al = np.clip((al - .3) / .6, 0, 1)
    Image.fromarray(np.dstack([f, al * 255]).round().clip(0, 255).astype("uint8"), "RGBA").save(OUT / f"{name}.webp", quality=95, method=6); print(f"  {name:16s} {al.shape[1]:4d} x {al.shape[0]:4d}  from {s[1].start},{s[0].start}"); return s[1].start, s[0].start


def figures(name, names, rows=False, least=.004, join=6):
    """every separate figure of a sheet; loose bits (a drop, a bone) go to the figure that is nearest"""
    f, al = key(name); m = nd.binary_dilation(al > .3, iterations=join); lab, c = nd.label(m); size = nd.sum(al > .3, lab, range(1, c + 1)); big = [i + 1 for i in range(c) if size[i] > least * al.size]
    assert len(big) == len(names), f"{name}: {len(big)} figures, {len(names)} names; sizes {sorted((round(v / al.size, 4) for v in size), reverse=True)[:12]}"
    mid = {i: nd.center_of_mass(lab == i) for i in big}; order = sorted(big, key=(lambda i: (round(mid[i][0] / al.shape[0] * 2), mid[i][1])) if rows == "grid" else (lambda i: mid[i][0]) if rows else (lambda i: mid[i][1])); own = {i: [i] for i in big}
    for i in range(1, c + 1):
        if i not in own and size[i - 1] > 12: y, x = nd.center_of_mass(lab == i); d = {j: nd.distance_transform_edt(lab != j)[int(y), int(x)] for j in big}; j = min(d, key=d.get); own[j].append(i) if d[j] < 90 else None
    return {n: save(f, al * np.isin(lab, own[i]), n) for n, i in zip(names, order)}


def bands(name, names):
    """long picture strips: full rectangles, no alpha"""
    f, al = key(name); r = np.flatnonzero(al.mean(1) > .5); runs = np.split(r, np.flatnonzero(np.diff(r) > 4) + 1); runs = [q for q in runs if len(q) > 60]; assert len(runs) == len(names), (name, [(q[0], q[-1]) for q in runs])
    for n, q in zip(names, runs):
        c = np.flatnonzero(al[q[0]:q[-1] + 1].mean(0) > .5); b = f[q[0] + 3:q[-1] - 2, c[0] + 3:c[-1] - 2]; Image.fromarray(b.round().clip(0, 255).astype("uint8")).save(OUT / f"{n}.webp", quality=95, method=6); print(f"  {n:16s} {b.shape[1]} x {b.shape[0]}  from {c[0] + 3},{q[0] + 3}")


def whale():
    figures("whale", ["whale"]); im = Image.open(OUT / "whale.webp").convert("RGBA"); a = np.asarray(im).astype(float); al = a[..., 3] / 255
    # THE SHADOW: the same whale as one big soft dark sheet, like a cloud
    p = 60; big = np.pad(al, p); soft = nd.gaussian_filter(big, 13); lum = np.pad(a[..., :3] @ np.array([.3, .59, .11]), p, mode="edge"); inner = nd.gaussian_filter(lum, 22); inner = (inner - inner.min()) / np.ptp(inner)
    c = np.array([22, 32, 46]) + inner[..., None] * np.array([16, 19, 22]); Image.fromarray(np.dstack([c, soft * 255]).round().clip(0, 255).astype("uint8"), "RGBA").save(OUT / "whale-shadow.webp", quality=92, method=6)
    # THE TOY: the same whale, sewn: a seam of small stitches along the edge, a button for an eye
    k = 2; t = im.resize((im.width * k, im.height * k), Image.LANCZOS); d = ImageDraw.Draw(t); din = nd.distance_transform_edt(np.asarray(t)[..., 3] > 128); ring = contour(din, 21); step = 26
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(ring, axis=0).T))]
    for s in np.arange(0, L[-1] - 14, step): q = [(np.interp(s + u, L, ring[:, 1]), np.interp(s + u, L, ring[:, 0])) for u in (0, 7, 14)]; d.line(q, fill=(244, 232, 205, 255), width=5)
    ex, ey = [v * k for v in EYE]; d.ellipse([ex - 40, ey - 40, ex + 40, ey + 40], fill=(74, 104, 134, 255)); d.ellipse([ex - 30, ey - 30, ex + 30, ey + 30], fill=(38, 34, 32, 255)); d.ellipse([ex - 22, ey - 22, ex + 22, ey + 22], outline=(92, 84, 78, 255), width=4)
    for u in (-8, 8): d.ellipse([ex + u - 4, ey - 4, ex + u + 4, ey + 4], fill=(236, 224, 200, 255))
    d.line([(ex - 8, ey), (ex + 8, ey)], fill=(236, 224, 200, 255), width=4); t.resize(im.size, Image.LANCZOS).save(OUT / "whale-toy.webp", quality=95, method=6)
    # its outline as numbers, for the drawing that grows under Nora's pencil (0..1 of the width)
    o = contour(nd.gaussian_filter(al, 2.2), .5); L = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]; s = np.linspace(0, L[-1], 150); pts = [[round(float(np.interp(v, L, o[:, 1]) / im.width), 4), round(float(np.interp(v, L, o[:, 0]) / im.width), 4)] for v in s]
    (OUT / "whale.js").write_text("window.WHALE = " + json.dumps({"w": im.width, "h": im.height, "eye": [round(EYE[0] / im.width, 4), round(EYE[1] / im.width, 4)], "line": pts}, separators=(",", ":")) + ";\n", encoding="utf-8"); print("  outline", len(pts), "points; toy, shadow")
EYE = (816, 270)  # the middle of its eye in whale.webp


def contour(a, level):
    """the longest line at this level (marching along the edge of a mask), as [[y, x], ...]"""
    m = nd.binary_fill_holes(a > level); lab, c = nd.label(m); m = lab == 1 + int(np.argmax(nd.sum(m, lab, range(1, c + 1)))); m = np.pad(m, 1); ys, xs = np.where(m); y, x = ys[0], xs[ys == ys[0]][0]; st = (y, x); N = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]; d = 7; out = [st]
    for _ in range(200000):
        for k in range(8):
            e = (d + 6 + k) % 8 if d % 2 == 0 else (d + 5 + k + 1) % 8; q = (y + N[e][0], x + N[e][1])
            if m[q]: y, x = q; d = e; break
        if (y, x) == st: break
        out.append((y, x))
    o = np.array(out, float) - 1; k = np.ones(9) / 9; return np.c_[nd.convolve1d(o[:, 0], k, mode="wrap"), nd.convolve1d(o[:, 1], k, mode="wrap")]


SHEETS = {
    "whale": whale,
    "heads": lambda: figures("heads", ["head-man", "head-woman", "head-old"]),
    "eyes-a": lambda: bands("eyes-a", ["eyes-young", "eyes-woman", "eyes-nora"]),
    "eyes-b": lambda: bands("eyes-b", ["eyes-armond", "eyes-armond-open", "eyes-man"]),
}
for n in sys.argv[1:] or [n for n in SHEETS if (RAW / f"{n}.png").exists()]: print(n); SHEETS[n]()
d = {"s/" + p.stem: ["s/" + p.name, *Image.open(p).size] for p in sorted(OUT.glob("*.webp"))}; (OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d) + ");\n", encoding="utf-8"); print(len(d), "pictures in sizes.js")
