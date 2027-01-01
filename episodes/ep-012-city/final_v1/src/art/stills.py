"""The approved stills as living pictures: every person of sam.json as a picture of its own (c-<still>-<name>.webp) and the still without them (e-<still>.webp).
  uv run --no-project --with pillow --with numpy --with scipy --with opencv-python-headless python -X utf8 stills.py [still ...]
The hole behind the people: raw/fill-<still>.png (klein2.py with the masks of `prep`), or a simple fill that is only good enough for the rim, as long as the person stays in front of it.
  stills.py prep [still ...]  ->  inp/<still>.png and inp/<still>-mask.png (1920 x 1088), what klein2.py needs to draw the ground behind the people
Places (1920 x 1080 px) go to ../shared/assets/city/cuts.js: window.CITY_CUT = {still: {name: [x, y, w, h]}}"""
import json, pathlib, re, sys
import cv2, numpy as np
from PIL import Image
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; SRC = H / "base"; OUT = H.parent / "shared/assets/city"; INP = H / "inp"; INP.mkdir(exist_ok=True)
J = json.loads((H / "sam.json").read_text(encoding="utf-8")); X = json.loads((H / "cutrules.json").read_text(encoding="utf-8")) if (H / "cutrules.json").exists() else {}  # {still: {"minus": {name: [names]}, "skip": [names], "keep": [names that stay in the picture], "bg": "whole" (the emptied picture as it is), "extra": [[x0, y0, x1, y1]] (also taken from the emptied picture), "water": [names]}}
W, HH = 1920, 1080; args = sys.argv[1:]; prep = args[:1] == ["prep"]; tri = args[:1] == ["tri"]; names = [a for a in args if a not in ("prep", "tri")] or list(J)  # tri: masks/t-*.png for the fine edges (sam.py matte), then masks/a-*.png are used
big = lambda im: np.asarray(im.convert("RGB").resize((W, HH), Image.LANCZOS)).astype(float)
def mask(s, n):
    m = Image.open(H / f"masks/{s}-{n}.png").convert("L").resize((W, HH), Image.BICUBIC); m = np.clip((nd.gaussian_filter(np.asarray(m).astype(float) / 255, 1.0) - .5) * 1.6 + .5, 0, 1); lab, c = nd.label(m > .5)
    if c > 1: z = nd.sum(m > .5, lab, range(1, c + 1)); m = m * nd.binary_dilation(np.isin(lab, [i + 1 for i in range(c) if z[i] > .02 * z.max()]), iterations=3)
    return m
def whole(m):  # no holes in a person
    b = nd.binary_closing(np.pad(m > .5, 12), iterations=6)[12:-12, 12:-12]; b = nd.binary_fill_holes(b); return np.maximum(m, np.where(nd.binary_erosion(b, iterations=2), 1, 0))
CUT = {}
f = OUT / "cuts.js"
if f.exists(): CUT = json.loads(re.search(r"= (\{.*\});", f.read_text(encoding="utf-8"), re.S).group(1))
for s in names:
    a = big(Image.open(SRC / f"{s}.png")); r = X.get(s, {}); A = {n: mask(s, n) for n in J[s]}; M = {n: np.max([A[n]] + [A[q] for q in r.get("plus", {}).get(n, [])], 0) for n in J[s] if n not in r.get("skip", [])}; M = {n: m if n in r.get("open", []) else whole(m) for n, m in M.items()}
    for n, less in r.get("minus", {}).items():
        for q in less: M[n] = M[n] * (1 - np.clip(M[q] * 1.0, 0, 1))
    if tri:
        for n, m in M.items(): Image.fromarray(((m > .5) * 255).astype("uint8")).save(H / f"masks/t-{s}-{n}.png")
        continue
    for n in M:
        if (H / f"masks/a-{s}-{n}.png").exists(): M[n] = np.asarray(Image.open(H / f"masks/a-{s}-{n}.png")).astype(float) / 255
    gone = np.max([M[n] for n in M if n not in r.get("keep", [])], 0) > .3; hole = nd.binary_dilation(gone, iterations=9)
    if prep:
        low = nd.binary_dilation(np.roll(gone, 16, 0), structure=np.ones((3, 9)), iterations=5); hole2 = hole | low; Image.fromarray(a.astype("uint8")).resize((1920, 1088), Image.LANCZOS).save(INP / f"{s}.png"); Image.fromarray((hole2 * 255).astype("uint8")).resize((1920, 1088), Image.NEAREST).save(INP / f"{s}-mask.png"); print(s, f"{hole2.mean():.0%} of the picture is drawn again"); continue
    if r.get("only"): CUT[s] = {}  # a model sheet: only the figures
    g = H / f"raw/fill-{s}.png"
    if r.get("only"): how = "sheet"
    elif g.exists():
        fill = big(Image.open(g)); away = nd.binary_dilation(gone, iterations=11)
        for x0, y0, x1, y1 in r.get("extra", []): away[y0:y1, x0:x1] = True  # small leftovers of the people
        if r.get("water"): z = nd.binary_dilation(np.max([M[n] for n in r["water"]], 0) > .2, iterations=9); fill = cv2.inpaint(fill.clip(0, 255).astype("uint8"), (z * 255).astype("uint8"), 7, cv2.INPAINT_TELEA).astype(float)  # boats: the water closes over them
        soft = nd.gaussian_filter(away.astype(float), 3)[..., None]; e = fill if r.get("bg") == "whole" else a * (1 - soft) + fill * soft; how = "drawn"
    else: k = cv2.resize(a.astype("uint8"), (960, 540), interpolation=cv2.INTER_AREA); h = cv2.resize((hole * 255).astype("uint8"), (960, 540)) > 100; k = cv2.inpaint(k, (h * 255).astype("uint8"), 5, cv2.INPAINT_TELEA); soft = nd.gaussian_filter(hole.astype(float), 2)[..., None]; e = a * (1 - soft) + cv2.resize(k, (W, HH), interpolation=cv2.INTER_CUBIC).astype(float) * soft; how = "simple"
    if how != "sheet": Image.fromarray(e.clip(0, 255).astype("uint8")).save(OUT / f"e-{s}.webp", quality=90, method=6); CUT[s] = {}
    for n, m in M.items():
        core = nd.binary_erosion(m > .9, iterations=2); i = nd.distance_transform_edt(~core, return_distances=False, return_indices=True); c = np.where((nd.binary_dilation(m > .02, iterations=2) & ~core)[..., None], a[tuple(i)] * .75 + a * .25, a); ys, xs = np.where(m > .1); b = [int(xs.min()) - 2, int(ys.min()) - 2, int(xs.max()) + 3, int(ys.max()) + 3]; b = [max(0, b[0]), max(0, b[1]), min(W, b[2]), min(HH, b[3])]
        im = np.dstack([c, m * 255])[b[1]:b[3], b[0]:b[2]]; Image.fromarray(im.clip(0, 255).astype("uint8"), "RGBA").save(OUT / f"c-{s}-{n}.webp", quality=93, method=6); CUT[s][n] = [b[0], b[1], b[2] - b[0], b[3] - b[1]]
    print(s, how, {n: v for n, v in CUT[s].items()})
if not prep and not tri: f.write_text("window.CITY_CUT = " + json.dumps(CUT, separators=(",", ":")) + ";\n", encoding="utf-8")
