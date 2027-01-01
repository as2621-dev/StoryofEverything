"""The walkers: city/<name>.webp -> city/w-<name>.webp (the figure without its legs) and ../shared/assets/city/figs.js (where hip, ankle, sole ... are).   uv run --no-project --with pillow --with numpy --with scipy python -X utf8 fig.py
figs.json {name: {...}}, all places in parts of the picture's width and height:
  legs: [x0, x1] the columns the legs stand in;  y0: from here down skin can be seen under the hem;  y1: below this nothing of the dress is left, everything goes away (keep: boxes [x0, y0, x1, y1] or outlines [[x, y], ...] that stay: a stick, a suitcase)
  hip, ankle: [x, y];  waist: y;  shoe: [kind, length as part of the height];  skinat, cloth, shoeat: where the colours are read
  trousers: True: legs in trousers from the hip down (tw: half widths at hip, knee, ankle);  flip: True: the picture is turned round first (all places are then read in the turned picture);  from: another picture, box: the part of it that is this figure (a box or an outline)
The hem keeps its own shape: between y0 and y1 only what has the colour of skin goes away."""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared/assets/city"
DEF = dict(legs=[0, 1], y0=.80, y1=.80, hip=[.5, .53], ankle=[.5, .945], waist=.42, shoe=["hide", .15], skinat=[.4, .89], cloth=[.5, .7])
FIGS = json.loads((H / "figs.json").read_text(encoding="utf-8")) if (H / "figs.json").exists() else {}
ONLY = sys.argv[1:]  # names: only these are made again, the others keep their measures
NAMES = "woman-w1 grand-w1 man-w1 girl-w1 boy-w1 man2-w1 stones water rope strange1 strange2 uru1 uru2 uru3 uru4 uru4k girl-w3 girl-bowl carrier paes girl-w5 girl-w6 oxman go1 go2 go3 go4 go5 go5k girl-w2 girl-w4 school".split()
hexa = lambda c: "#%02X%02X%02X" % tuple(int(max(0, min(255, v))) for v in c)


def lab(a):
    c = a[..., :3] / 255.; c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92); X = c @ np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]]).T / [.95047, 1, 1.08883]; f = np.where(X > .008856, np.cbrt(X), 7.787 * X + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def shape(P, w, h):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).polygon([(x * w, y * h) for x, y in P], fill=1); return np.asarray(m).astype(bool)


if __name__ == "__main__":
    out = json.loads((OUT / "figs.js").read_text(encoding="utf-8").split("= ", 1)[1].strip().rstrip(";")) if ONLY else {}
    for n in ONLY or NAMES:
        q = {**DEF, **FIGS.get(n, {})}; p = OUT / f"{q.get('from', n)}.webp"
        if not p.exists(): print("no picture", n); continue
        im = Image.open(p).convert("RGBA"); im = im.transpose(Image.FLIP_LEFT_RIGHT) if q.get("flip") else im; w, h = im.size; a = np.asarray(im).copy(); X, Y = np.arange(w)[None, :] / w, np.arange(h)[:, None] / h
        if "box" in q: b = q["box"]; a[..., 3] = np.where(shape(b, w, h) if isinstance(b[0], list) else (X >= b[0]) & (X < b[2]) & (Y >= b[1]) & (Y < b[3]), a[..., 3], 0)
        ys = np.where((a[..., 3] > 60).any(1))[0]; top, sole = int(ys.min()), int(ys.max()); hh = sole - top

        def med(v, r=7):
            x, y = int(v[0] * w), int(v[1] * h); c = a[max(0, y - r):y + r, max(0, x - r):x + r].reshape(-1, 4); c = c[c[:, 3] > 200][:, :3]; return np.median(c, 0) if len(c) else np.array([190, 131, 85])
        skin, cloth = med(q["skinat"]), med(q["cloth"]); al = a[..., 3].astype(float); L = nd.gaussian_filter(lab(a.astype(float)), (.8, .8, 0)); S, C = lab(skin[None, None].astype(float))[0, 0], lab(cloth[None, None].astype(float))[0, 0]
        inlegs = (X >= q["legs"][0]) & (X <= q["legs"][1]); W = np.array([.35, 1, .6]); near = (np.abs(L - S) * W).sum(-1) < (np.abs(L - C) * W).sum(-1)  # the hue counts more than the light: skin in the shadow of the hem is skin too
        if not q.get("trousers"): red = (S[1] + C[1]) / 2; near = (near & (L[..., 1] > min(red, C[1] + 4))) | (L[..., 1] > red + 2)
        gone = (Y > q["y1"]) | (inlegs & (Y > q["y0"]) & near); keep = np.zeros_like(gone)
        for b in q.get("keep", []): keep |= shape(b, w, h) if isinstance(b[0], list) else (X >= b[0]) & (X < b[2]) & (Y >= b[1]) & (Y < b[3])
        body = (al > 100) & (~gone | keep); low = (Y > q["y0"] - .01) & inlegs & ~keep; body = np.where(low, nd.binary_opening(body, iterations=2), body); lb, k = nd.label(body); big = np.argmax(nd.sum(body, lb, range(1, k + 1))) + 1; body = nd.binary_dilation(lb == big, iterations=1)
        b = a.copy(); b[..., 3] = np.where(low, al * np.clip(nd.gaussian_filter(body.astype(float), .7) * 1.25, 0, 1), np.where(gone & ~keep, 0, al * body)).astype("uint8"); Image.fromarray(b, "RGBA").save(OUT / f"w-{n}.webp", quality=92, method=6)
        px = lambda v: [round(v[0] * w), round(v[1] * h)]; hip, ank = px(q["hip"]), px(q["ankle"])
        e = dict(w=w, h=h, hip=hip, ankle=ank, sole=sole, top=top, waist=round(q["waist"] * h), shoe=[q["shoe"][0], round(q["shoe"][1] * hh)], shin=[round(v * hh, 1) for v in q.get("shin", [.017, .024])], skin=hexa(skin), dark=hexa(skin * .84))
        if "shoeat" in q: s = med(q["shoeat"], 5); e["shoe"] += [hexa(s), hexa(s * .83), hexa(s * 1.13)]
        if q.get("step"): e["step"] = q["step"]
        if q.get("trousers"): e["trousers"] = [hexa(cloth), hexa(cloth * .84), *[round(v * hh, 1) for v in q.get("tw", [.062, .05, .036])]]
        out[n] = e
    (OUT / "figs.js").write_text("window.CITY_FIG = " + json.dumps(out, separators=(",", ":")) + ";\n", encoding="utf-8"); print(len(out), "walkers")
