"""The second leg position of everybody who runs (raw/runners-1.png, runners-2.png) and the three people of the beach standing (local/raw) -> ../build_r1/shared/assets/h8/*-mid.webp, beach-stand.webp.
Each new drawing is scaled and moved until head and body lie exactly over the drawing it alternates with, so only the legs change. Prints the anchors for H8.poses.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 cut2.py [name ...]"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.signal import fftconvolve
from cut1 import H, OUT, K, key, sizes
Q = 4  # the search runs on a quarter of the size
rgba = lambda n: np.asarray(Image.open(OUT / f"{n}.webp").convert("RGBA")).astype(np.float32)
grey = lambda a: a[..., :3] * (a[..., 3:] / 255) + 128 * (1 - a[..., 3:] / 255)
small = lambda a, k: np.asarray(Image.fromarray(a.round().clip(0, 255).astype("uint8"), "RGBA").resize((max(1, round(a.shape[1] * k)), max(1, round(a.shape[0] * k))), Image.LANCZOS)).astype(np.float32)


def piece(sheet, box):  # the figure whose middle lies in the box (raw pixels of the sheet)
    f, al = CACHE.setdefault(sheet, key(sheet)); lab, n = nd.label(nd.binary_dilation(al > .3, iterations=2)); m = np.zeros(al.shape, bool)
    for i, s in enumerate(nd.find_objects(lab), 1):
        c = [(s[1].start + s[1].stop) / 2 / K, (s[0].start + s[0].stop) / 2 / K]
        if box[0] <= c[0] <= box[2] and box[1] <= c[1] <= box[3]: m |= lab == i
    ys, xs = np.where((al > .3) & m); s = np.s_[ys.min() - 3:ys.max() + 4, xs.min() - 3:xs.max() + 4]; a = np.dstack([f, al * m * 255])[s]
    i = nd.distance_transform_edt(a[..., 3] < 178, return_distances=False, return_indices=True); a[..., :3] = np.where((a[..., 3] < 178)[..., None], a[..., :3][tuple(i)], a[..., :3]); return a


def fit(old, new, box, scales):  # box: the part of the old drawing (0..1) that must lie over the new one: head and body
    o = small(old, 1 / Q); M = np.zeros(o.shape[:2], np.float32); y0, y1, x0, x1 = round(box[1] * len(o)), round(box[3] * len(o)), round(box[0] * o.shape[1]), round(box[2] * o.shape[1]); M[y0:y1, x0:x1] = 1; M *= nd.binary_dilation(o[..., 3] > 100, iterations=3); O = grey(o); best = None
    for s in scales:
        n = grey(small(new, s / Q)); P = np.pad(n, ((o.shape[0],) * 2, (o.shape[1],) * 2, (0, 0)), constant_values=128); e = sum((M * O[..., c] ** 2).sum() - 2 * fftconvolve(P[..., c], (M * O[..., c])[::-1, ::-1], mode="valid") + fftconvolve(P[..., c] ** 2, M[::-1, ::-1], mode="valid") for c in range(3)) / M.sum() / 3
        j = np.unravel_index(np.argmin(e), e.shape); v = float(np.sqrt(max(0, e[j])))
        if best is None or v < best[0]: best = (v, s, (o.shape[1] - j[1]) * Q, (o.shape[0] - j[0]) * Q)
    return best  # rest of the difference, scale, x and y of the new drawing inside the old one


def lay(parts, old, name):  # parts: [(picture, scale, x, y)] in the pixels of the old drawing, the last one in front
    im = [(small(a, s), round(x), round(y)) for a, s, x, y in parts]; L, T = min(0, *[x for _, x, _ in im], 0), min(0, *[y for _, _, y in im], 0); R, B = max(old.shape[1], *[x + a.shape[1] for a, x, _ in im]), max(*[y + a.shape[0] for a, _, y in im], 1); W = Image.new("RGBA", (R - L, B - T))
    for a, x, y in im: W.alpha_composite(Image.fromarray(a.round().clip(0, 255).astype("uint8"), "RGBA"), (x - L, y - T))
    W.save(OUT / f"{name}.webp", quality=93, method=4); al = np.asarray(W)[..., 3]; foot = np.where(al > 128)[0].max(); return W, -L, -T, foot


CACHE = {}; S = np.arange(.62, 1.16, .01)
if __name__ == "__main__":
    for name, first, ax, parts in (("bro-run-mid", "bro-run-b", .55, [("runners-1", (330, 200, 620, 690), (.36, .16, 1, .58)), ("runners-1", (110, 90, 432, 690), (0, 0, .75, .47))]), ("kid-run-mid", "kid-run-a", .22, [("runners-1", (880, 160, 1220, 690), (0, 0, 1, .55))]),
                                  ("beach-mid", "beach-a", .5, [("runners-2", (40, 270, 400, 550), (0, 0, 1, .6))]), ("pilot-mid", "pilot-b", .6, [("runners-2", (930, 240, 1130, 550), (0, 0, 1, .48))]), ("mimi16-mid", "mimi16", .6, [("mimi-walk", (200, 100, 520, 700), (0, 0, 1, .6))])):
        if sys.argv[1:] and name not in sys.argv[1:]: continue
        old = rgba(first); P = []
        for sheet, box, head in parts: new = piece(sheet, box); v, s, x, y = fit(old, new, head, S); P.append((new, s, x, y)); print(f"{name}: {new.shape[1]} x {new.shape[0]}, scale {s:.2f}, at {x}, {y}, difference {v:.1f}")
        W, l, t, foot = lay(P, old, name); print(f"   {name} {W.width} x {W.height}; first drawing {first} {old.shape[1]} x {old.shape[0]}; anchor for the same place of the body: x {(ax * old.shape[1] + l) / W.width:.4f}; lowest foot at {foot / W.height:.4f} (it lies {foot - t - .985 * old.shape[0]:+.0f} px from the first one's anchor line)")
    if sys.argv[1:] and "beach-stand" not in sys.argv[1:]: sizes(); sys.exit()
    # the three people of the beach stand: two of them from try 2, the woman in red from try 3, all at one height
    from PIL import ImageOps
    for t in ("-2", "-3"): Image.open(H / f"local/raw/beach-stand{t}.png").convert("RGB").resize((600, 432), Image.LANCZOS).save(H / f"raw/_stand{t}.png")
    man, wo, red = piece("_stand-2", (100, 10, 230, 430)), piece("_stand-2", (235, 10, 372, 430)), piece("_stand-3", (365, 10, 520, 430)); base = max(a.shape[0] for a in (man, wo, red)); gap = 26; W = Image.new("RGBA", (sum(a.shape[1] for a in (man, wo, red)) - 2 * gap + 8, base + 6)); x = 4
    for a in (man, wo, red): W.alpha_composite(Image.fromarray(a.round().clip(0, 255).astype("uint8"), "RGBA"), (x, base + 3 - a.shape[0])); print("   standing", a.shape[1], "x", a.shape[0]); x += a.shape[1] - gap
    W.save(OUT / "beach-stand.webp", quality=93, method=4); print("beach-stand", W.size); [p.unlink() for p in H.glob("raw/_stand*.png")]; sizes()
