"""Cuts the figures of the local model (raw/k/*.png, on any flat green) out -> ../build_r1/shared/assets/s/<name>.webp and sizes.js.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 cut2.py [--look out.png] name ...      name=other takes raw/k/other.png for it;  no names: all that have changed
The green is read from the picture's own border. A pixel is background when it is as green for its brightness as the border is (so a soft shadow on the green goes too)."""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; RAW = H / "raw/k"; OUT = H.parent / "build_r1/shared/assets/s"
FLIP = {"caller", "god", "diner-1", "diner-2", "kl-yawn", "thr-m1", "thr-m2"}   # drawn facing right; the scenes have them facing left
LAMP = {"kl-coat", "kl-coat-2", "st-coat", "st-coat-2"}   # they carry a lantern, its glass shows the green
KEEP = {}   # name: share of the biggest piece from which a loose piece stays (default .03)
ERASE = {   # loose ends of wires in the picture: areas (shares of the finished picture) that become empty
    "lab-man": [[(0, 0), (.22, 0), (.22, .19), (.118, .19), (.118, .222), (.035, .3), (.035, .26), (0, .26)]], "ar-bed": [[(0, 0), (.16, 0), (.16, .252), (0, .252)]],
    "henry-climb": [[(0, 0), (1, 0), (1, .102), (.5, .102), (.5, .112), (.27, .112), (.25, .069), (0, .069)], [(0, .06), (.112, .06), (.112, .098), (0, .098)], [(.8, .09), (1, .09), (1, .19), (.9, .19), (.85, .158), (.8, .138)]]}


def lab(rgb):
    c = rgb / 255; c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92); xyz = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089]); f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def key(im, name):
    f = np.asarray(im.convert("RGB")).astype(float); h, w = f.shape[:2]; L = lab(f); m = max(6, h // 90); ed = np.zeros((h, w), bool); ed[:m] = ed[-m:] = True; ed[:, :m] = ed[:, -m:] = True
    g = ed & (L[..., 1] < -12) & (L[..., 2] > 5); assert g.sum() > .35 * ed.sum(), f"{name}: the border is not green ({g.sum() / ed.sum():.0%})"
    # the green changes a little over the picture: a smooth map of it from all pixels that are surely background
    b0 = np.median(L[g], 0); u0 = b0[1:] / np.hypot(*b0[1:]); c = L[..., 1:]; al = c @ u0 / np.hypot(*b0[1:]); of = np.abs(c[..., 0] * u0[1] - c[..., 1] * u0[0]) / np.hypot(*b0[1:]); r = al / np.maximum(L[..., 0] / b0[0], .2)
    t = np.clip((r - 1.25 * of - .42) / .34, 0, 1) * np.clip((L[..., 0] - 12) / 14, 0, 1)   # 1 = background; nearly black pixels are always outline
    a = 1 - t; return f, a


def cut(name, src=None):
    im = Image.open(RAW / f"{src or name}.png"); f, a = key(im, name); s = a > .5; la, n = nd.label(nd.binary_dilation(s, iterations=3)); size = nd.sum(s, la, range(1, n + 1)); big = size.max(); keep = [i + 1 for i in range(n) if size[i] > KEEP.get(name, .03) * big]; a = a * np.isin(la, keep)
    # single specks of background inside the figure (a green reflex) are filled, real holes (bigger than 0.02 % of the picture) stay
    ho, k = nd.label(a < .5); hs = nd.sum(a < .5, ho, range(1, k + 1)); a = np.where(np.isin(ho, [i + 1 for i in range(k) if hs[i] < .0002 * a.size]), 1.0, a)
    # the dark outline stays: only the mixed pixels of the edge take the colour of the nearest clean pixel, and whatever is still green inside takes the colour beside it (glass of a lantern: lamplight)
    gr = f[..., 1] - np.maximum(f[..., 0], f[..., 2]) > 14; core = (a > .9) & ~gr; d, ix = nd.distance_transform_edt(~core, return_indices=True); f2 = np.where((d > 0)[..., None], f[tuple(ix)], f)
    if name in LAMP: f2 = np.where((gr & (a > .9) & (nd.uniform_filter((gr & (a > .9)).astype(float), 5) > .5))[..., None], (255., 226., 140.), f2)
    f = f2; a = np.clip((a - .35) / .55, 0, 1); ys, xs = np.where(a > .3); q = np.s_[max(0, ys.min() - 3):ys.max() + 4, max(0, xs.min() - 3):xs.max() + 4]; o = np.dstack([f[q], a[q] * 255]).round().clip(0, 255).astype("uint8")
    if name in FLIP: o = o[:, ::-1]
    if name in ERASE:
        o = o.copy(); m = Image.new("L", (o.shape[1], o.shape[0]), 255); [ImageDraw.Draw(m).polygon([(x * o.shape[1], y * o.shape[0]) for x, y in q], fill=0) for q in ERASE[name]]; o[..., 3] = np.minimum(o[..., 3], np.asarray(m))
    e = [n for n, b in zip(("left", "top", "right", "bottom"), (xs.min() < 3, ys.min() < 3, xs.max() > a.shape[1] - 4, ys.max() > a.shape[0] - 4)) if b]; Image.fromarray(o, "RGBA").save(OUT / f"{name}.webp", quality=94, method=5); print(f"  {name:14s} {o.shape[1]:4d} x {o.shape[0]:4d}  {len(keep)} of {n} pieces, {k} holes{'  touches ' + ', '.join(e) if e else ''}{'  flipped' if name in FLIP else ''}"); return o


def look(names, out, cols=6, W=300, Hh=250):
    """the finished figures on a dark and a light ground, half and half"""
    n = len(names); s = Image.new("RGB", (cols * W, -(-n // cols) * Hh), "#24384F"); d = ImageDraw.Draw(s)
    for i, nm in enumerate(names):
        x, y = i % cols * W, i // cols * Hh; d.rectangle([x + W // 2, y, x + W, y + Hh], fill="#EFE6CF"); im = Image.open(OUT / f"{nm}.webp").convert("RGBA"); k = min((W - 12) / im.width, (Hh - 26) / im.height); im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS); s.paste(im, (x + (W - im.width) // 2, y + Hh - 4 - im.height), im); d.text((x + 5, y + 4), nm, fill="#FFD84A")
    s.save(out); print(n, "figures ->", out, s.size)


if __name__ == "__main__":
    A = sys.argv[1:]; sheet = A.pop(A.index("--look") + 1) if "--look" in A else None; A = [x for x in A if x != "--look"]; todo = [x.split("=") for x in A] or [[p.stem] for p in sorted(RAW.glob("*.png")) if not p.stem.startswith("t-") and not (OUT / f"{p.stem}.webp").exists() or (OUT / f"{p.stem}.webp").exists() and (OUT / f"{p.stem}.webp").stat().st_mtime < p.stat().st_mtime]; done = []
    for q in todo:
        try: cut(*q); done.append(q[0])
        except Exception as e: print("  FAILED", q[0], repr(e)[:160])
    d = {"s/" + p.stem: ["s/" + p.name, *(v // 4 if p.stem.startswith("head-") and Image.open(p).width > 700 else v for v in Image.open(p).size)] for p in sorted(OUT.glob("*.webp"))}; (OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d) + ");\n", encoding="utf-8"); print(len(d), "pictures in sizes.js")
    if sheet and done: look(done, sheet)
