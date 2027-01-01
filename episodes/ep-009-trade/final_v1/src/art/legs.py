"""Walking legs out of a figure's own picture:  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 legs.py [name ...]
A figure stands in profile and looks to the right. WHO[name] holds what was read off the picture (grid.py), all in percent of the cut-out picture:
  hem    the line where the clothes end (left to right); the body picture is everything above it (keep: areas below it that belong to the body as well, a bag, a cloak)
  near   the outline of the near leg, from a little above the hem down to the sole
  hip, knee, ankle, heel, toe    the joints; the hip lies hidden under the clothes
  step   length of a step in leg lengths; r: radius of the ankle, part of the width of the shin picture
  flip   the figure looks to the left (all points as they are in the picture)
The far leg is a darker copy of the near one. Pieces go to cut/<name>-body|leg1|leg2(-d).png, their names to own.json, the joints to v20/people.js (TR.PEOPLE, form of FOLK.legged).
Animals: BEAST[name]: body = polygons that are taken away (the legs); legs: [outline, hinge, far?, phase, dark?], foot = the ground, step in body widths."""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as N
H = pathlib.Path(__file__).resolve().parent; CUT = H / "cut"; V = H.parent / "shared" / "assets" / "v20"
exec((H / "legs_who.py").read_text(encoding="utf-8"))  # WHO, BEAST


def mask(size, polys, soft=.7):
    """the area of some polygons (percent), with a soft edge"""
    k = 3; m = Image.new("L", (size[0] * k, size[1] * k)); d = ImageDraw.Draw(m)
    for p in polys: d.polygon([(x * size[0] * k / 100, y * size[1] * k / 100) for x, y in p], fill=255)
    return np.asarray(m.resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(soft))).astype(np.float32) / 255


def dark(a, v=.8): b = a.copy(); b[..., :3] = b[..., :3] * v + np.array([26, 30, 44]) * (1 - v) * .5; return b


def save(a, name): Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA").save(CUT / f"{name}.png")


def disc(shape, c, r):
    y, x = np.mgrid[:shape[0], :shape[1]]; return np.clip(r + .5 - np.hypot(x - c[0], y - c[1]), 0, 1)


def person(n, q):
    im = np.asarray(Image.open(CUT / f"{n}.png").convert("RGBA")).astype(np.float32)
    if q.get("flip"):  # looks to the left: turned round here, turned back when it walks (TR.body)
        M = lambda v: (100 - v[0], v[1]); im = im[:, ::-1].copy(); q = dict(q, hem=[M(v) for v in reversed(q["hem"])], near=[M(v) for v in q["near"]], keep=[[M(v) for v in k] for k in q.get("keep", [])], **{k: M(q[k]) for k in ("hip", "knee", "ankle", "heel", "toe")})
    h, w = im.shape[:2]; P = lambda v: np.array([v[0] * w / 100, v[1] * h / 100]); hip, knee, ankle, heel, toe = (P(q[k]) for k in ("hip", "knee", "ankle", "heel", "toe"))
    hem = [(-5, q["hem"][0][1])] + list(q["hem"]) + [(105, q["hem"][-1][1])]; body = im.copy(); body[..., 3] *= np.maximum(mask((w, h), [hem + [(105, -5), (-5, -5)]]), mask((w, h), q.get("keep", [])) if q.get("keep") else 0); save(body, n + "-body")
    leg = im.copy(); leg[..., 3] *= mask((w, h), [q["near"]])
    # above the hem the leg goes on: its first clean row is repeated upwards, shifted so that it runs to the hip
    xs = lambda y: np.where(leg[int(y), :, 3] > 90)[0]; hy = max(np.interp(x, [v[0] for v in hem], [v[1] for v in hem]) for x in np.linspace(q["near"][0][0], q["near"][1][0], 7)) * h / 100 + q.get("clean", 1.2) * h / 100; row0 = int(hy); s = xs(row0); mid, wd = (s[0] + s[-1]) / 2, s[-1] - s[0] + 1
    top = int(hip[1] - wd * .62); L = np.zeros((h - top, w + 400, 4), np.float32); L[row0 - top:, 200:200 + w] = leg[row0:]; line = leg[row0 - 1:row0 + 2].mean(0)
    for y in range(top, row0):
        u = (row0 - y) / max(1, row0 - hip[1]); dx = (hip[0] - mid) * min(1.15, u); X = np.arange(w + 400) - 200 - dx; L[y - top] = np.stack([np.interp(X, np.arange(w), line[:, c], left=0, right=0) for c in range(4)], 1)
    off = np.array([200, -top]); hip, knee, ankle, heel, toe = (v + off for v in (hip, knee, ankle, heel, toe)); yy = np.arange(L.shape[0])[:, None]
    rk = q.get("rk", 1.0) * (lambda s: (s[-1] - s[0]) / 2)(np.where(L[int(knee[1]), :, 3] > 90)[0]); ck = np.array([np.where(L[int(knee[1]), :, 3] > 90)[0][[0, -1]].mean(), knee[1]]); round_ = disc(L.shape[:2], ck, rk + 1)
    up, lo = L.copy(), L.copy(); up[..., 3] *= np.maximum((yy <= ck[1]).astype(np.float32), round_); lo[..., 3] *= np.maximum((yy >= ck[1]).astype(np.float32), round_)
    # the top of the thigh is round
    s = np.where(up[int(hip[1]), :, 3] > 90)[0]; r = (s[-1] - s[0]) / 2 + 1; up[..., 3] *= np.maximum((yy >= hip[1]).astype(np.float32), disc(L.shape[:2], ((s[0] + s[-1]) / 2, hip[1]), r))
    out = {}
    for k, a in (("leg1", up), ("leg2", lo)):
        ys, xs_ = np.where(a[..., 3] > 8); y0, y1, x0, x1 = ys.min() - 2, ys.max() + 3, xs_.min() - 2, xs_.max() + 3; y0, x0 = max(0, y0), max(0, x0); c = a[y0:y1, x0:x1]; save(c, f"{n}-{k}"); save(dark(c), f"{n}-{k}-d"); out[k] = (x0, y0, c.shape[1], c.shape[0])
    F = lambda v, k: [round(float((v[0] - out[k][0]) / out[k][2]), 4), round(float((v[1] - out[k][1]) / out[k][3]), 4)]; b = body[..., 3]; ys = np.where(b.max(1) > 8)[0]; hb = hip - off; sole = max(heel[1], toe[1]) - off[1]; ya = F(ankle, "leg2")[1]
    e = {"body": [["tr-" + n + "-body", [round(hb[0] / w, 4), round(hb[1] / h, 4)]]], "top": round(float(hb[1] - ys.min()), 1), "leg": round(float(sole - hb[1]), 1), "l1": f"tr-{n}-leg1", "l2": f"tr-{n}-leg2", "a1": F(hip, "leg1"), "b1": F(ck, "leg1"), "a2": F(ck, "leg2"), "b2": F(ankle, "leg2"), "heel": F(heel, "leg2"), "toe": F(toe, "leg2"),
         "an": {"r": q.get("r", round(float((np.ptp(np.where(L[int(ankle[1]) - 6, :, 3] > 90)[0])) / 2 / out["leg2"][2]), 3)), "shin": [[1.2, ya], [-.2, ya]], "shoe": [[-.2, ya], [1.2, ya]]}, "step": q.get("step", .5), "sh": .2, "shx": 0, "lean": q.get("lean", 0), "tall": .998}
    if q.get("flip"): e["flip"] = True
    return e


def animal(n, q):
    im = np.asarray(Image.open(CUT / f"{n}.png").convert("RGBA")).astype(np.float32); h, w = im.shape[:2]; body = im.copy(); body[..., 3] *= 1 - mask((w, h), q["body"]); save(body, n + "-body"); L = []
    for i, (poly, hinge, far, ph, *dk) in enumerate(q["legs"], 1):
        a = im.copy(); a[..., 3] *= mask((w, h), [poly]); a = dark(a) if dk and dk[0] else a; ys, xs = np.where(a[..., 3] > 8); y0, y1, x0, x1 = max(0, ys.min() - 2), ys.max() + 3, max(0, xs.min() - 2), xs.max() + 3; c = a[y0:y1, x0:x1]; save(c, f"{n}-l{i}"); hx, hy = hinge[0] * w / 100, hinge[1] * h / 100
        L.append([f"tr-{n}-l{i}", [round(hinge[0] / 100, 4), round(hinge[1] / 100, 4)], [round((hx - x0) / c.shape[1], 4), round((hy - y0) / c.shape[0], 4)], bool(far), ph])
    return {"body": f"tr-{n}-body", "legs": L, "foot": q["foot"] / 100, "step": q.get("step", .2)}


if __name__ == "__main__":
    f = H / "legs.json"; D = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"people": {}, "beasts": {}}; names = sys.argv[1:]
    for n, q in WHO.items():
        if (not names or n in names) and (CUT / f"{n}.png").exists(): D["people"][n] = person(n, q); print(n, "walks: body", D["people"][n]["top"], "leg", D["people"][n]["leg"])
    for n, q in BEAST.items():
        if (not names or n in names) and (CUT / f"{n}.png").exists(): D["beasts"][n] = animal(n, q); print(n, "walks:", len(q["legs"]), "legs")
    D = {"people": {k: v for k, v in D["people"].items() if k in WHO}, "beasts": {k: v for k, v in D["beasts"].items() if k in BEAST}}; f.write_text(json.dumps(D, indent=1), encoding="utf-8")
    own = [f"w-{n}-{p}" for n in D["people"] for p in ("body", "leg1", "leg1-d", "leg2", "leg2-d")] + [f"w-{n}-{p}" for n, b in D["beasts"].items() for p in ["body"] + [f"l{i + 1}" for i in range(len(b["legs"]))]]; (H / "own.json").write_text(json.dumps(own), encoding="utf-8")
    (V / "people.js").write_text("/* Who can walk: TR.PEOPLE (people) and TR.BEASTS (animals), with the joints of their legs. Made by art/legs.py from the pictures. */\nObject.assign(TR.PEOPLE, " + json.dumps(D["people"], separators=(", ", ": ")) + ");\nObject.assign(TR.BEASTS, " + json.dumps(D["beasts"], separators=(", ", ": ")) + ");\n", encoding="utf-8"); print(len(own), "pieces")
