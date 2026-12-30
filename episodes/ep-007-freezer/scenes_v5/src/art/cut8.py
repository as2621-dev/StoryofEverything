"""Cut the new ep-007 pictures (gen8.py) out of their flat ground -> ../shared/assets/v8/*.webp, and write v8/sizes.js.
The keying, the cutting and the saving are cut v1's (build_r1/art/cut7.py, its functions, not its list).
New here: puppet kits are taken apart as connected pieces, and the pale sticker rim that the tool draws around some of them goes away.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut8.py [raw name ...]"""
import json, pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
H8 = pathlib.Path(__file__).resolve().parent; R1 = H8.parents[1] / "build_r1/art"
src = (R1 / "cut7.py").read_text(encoding="utf-8").split("STRIPS = {")[0].replace("pathlib.Path(__file__).resolve().parent", "R1")
exec(compile(src, "cut7", "exec"), globals()); H = HERE = H8; OUT = H8.parent / "shared/assets/v8"; OUT.mkdir(parents=True, exist_ok=True)

def peel(n):
    """the pale sticker rim that the tool draws around some kits: painted over with the ground colour in a copy of the raw picture, from outside to the dark line"""
    p = np.asarray(Image.open(H8 / f"raw/{n}.png").convert("RGB")).astype(float); s = p[..., 1] - np.maximum(p[..., 0], p[..., 2]); lum = p @ [.299, .587, .114]; out = s > 60; ground = np.median(p[s > 190], axis=0)
    for k in range(9): out |= nd.binary_dilation(out) & ((s > 8) | (lum > 158))
    p[out] = ground; q = H8 / f"raw/{n}.peeled.png"; Image.fromarray(p.astype("uint8")).save(q); return q.stem

def rounded(b, side, at):
    """a limb that was drawn too long: cut at a height (part of its own), with a round end"""
    ys, xs = np.where(b > 0.5); y0, y1 = ys.min(), ys.max(); yc = y0 + at * (y1 - y0); row = np.flatnonzero(b[int(yc)] > 0.5); cx, r = (row[0] + row[-1]) / 2, (row[-1] - row[0]) / 2; Y, X = np.mgrid[:b.shape[0], :b.shape[1]]
    disc = np.clip(r + 0.5 - np.hypot(X - cx, Y - yc), 0, 1); return b * np.maximum(disc, (Y >= yc) if side == "top" else (Y <= yc))
ROUND = {"a-arm2": ("top", .37), "a-leg2": ("top", .37), "k-arm1": ("bottom", .56), "k-arm2": ("top", .37), "k-leg2": ("top", .38)}

KITS = {  # connected pieces from left to right
    "kit-horse": ["h-body", "h-fore1", "h-fore2", "h-hind1", "h-hind2", "h-tail"], "kit-man-a": ["a-head", "a-torso", "a-arm1", "a-arm2", "a-leg1", "a-leg2"], "kit-man-b": ["b-head", "b-torso", "b-arm1", "b-arm2", "b-leg1", "b-leg2"], "kit-tudor": ["u-head", "u-torso", "u-arm1", "u-arm2", "u-leg1", "u-leg2"],
    "kit-child": ["k-head", "k-torso", "k-arm1", "k-arm2", "k-leg1", "k-leg2", "k-lantern"], "heads": ["head-1", "head-2", "head-3", "head-4"]}
STICKER = {"kit-horse", "kit-child"}
SHEETS = {"kit-wagon": (1, [["wagon-body"], ["wheel-big", "wheel-small", "ice-heap"]]), "tools1806": (0, [["t-saw", "t-axe", "t-tongs", "t-pole", "t-rope"]]), "ice-house-out": (1, [["icehouse-out"]]), "ice-plow": (1, [["ice-plow"]]), "brig-cut": (1, [["brig-cut"]]), "drinks": (1, [["mug", "water-glass", "ice-cube"]]), "warm-room": (0, [["warm-room"]]), "reefer-car": (0, [["car-closed"], ["car-open"]]),
    "iceman": (1, [["iceman", "mother-1905", "girl-1905"]]), "transfusion": (0, [["beds-1930", "doctor-1930"]]), "blood-today": (1, [["fridge-now", "blood-bag", "nurse-now", "girl-bed"]]), "donor-night": (1, [["doctor-phone", "donor-phone"]])}
STRIPS = {"ice-house": 0, "hot-house": 0, "hot-city": 0}
want = sys.argv[1:]; has = lambda n: (not want or n in want) and (H8 / "raw" / f"{n}.png").exists()
def tint(f, how):
    lum = (f @ [.299, .587, .114])[..., None]; sat = (f.max(2) - f.min(2))[..., None]
    if how == "far": return f * .72
    if how == "grey": return np.where(sat > 34, (lum * 1.42 + 14).clip(0, 226) * np.array([.985, .99, 1.0]), f).clip(0, 255)  # a grey horse out of the brown one
    if how == "charcoal": return np.where((f[..., 2] > f[..., 0] + 6)[..., None], lum * np.array([.86, .84, .82]), f)  # the blue coat becomes a dark grey one
for n, names in KITS.items():
    if not has(n): continue
    f, a, old = key(peel(n) if n in STICKER else n); on = old > 0.3; lab, c = nd.label(on); big = np.argsort(nd.sum(on, lab, range(1, c + 1)))[::-1][:len(names)] + 1
    for i, name in zip(sorted(big, key=lambda i: nd.center_of_mass(lab == i)[1]), names):
        b = a * (lab == i); g = f
        if name == "a-leg2": g = np.where((np.arange(f.shape[0]) < 545)[:, None, None], f * np.array([1.2, 1.03, .87]), f)  # the tool drew the shin grey and the thigh brown: one pair of trousers
        if name == "h-hind2": m = (b > .9) & (f[..., 0] > f[..., 2] + 55); print("hind2 brown", f[m].mean(0).round()); g = np.where(((f[..., 0] > f[..., 2] + 40))[..., None], (f * (np.array(BROWN) / f[m].mean(0))).clip(0, 255), f)  # drawn darker than the thigh
        if name == "h-hind1": m = (b > .9) & (f[..., 0] > f[..., 2] + 55); BROWN = f[m].mean(0)
        if name in ROUND: b = rounded(b, *ROUND[name])
        if name == "u-head": Y, X = np.mgrid[:b.shape[0], :b.shape[1]]; b = b * ~((Y > 232) & (X < 112))  # the back corner of the neck cloth would stick out over the collar
        w = lambda g, name: write(g, b, np.where(b > 0.5, 1.0, 0.0), name, 1); w(g, name)
        if name[2:] in ("fore1", "fore2", "hind1", "hind2", "arm1", "arm2", "leg1", "leg2"): w(tint(g, "far"), name + "-d")
        if name[:2] == "h-": w(tint(g, "grey"), "g" + name[1:]); name[2:] in ("fore1", "fore2", "hind1", "hind2") and w(tint(tint(g, "grey"), "far"), "g" + name[1:] + "-d")
        if name[:2] == "b-" and name[2:] in ("torso", "arm1", "arm2"): w(tint(g, "charcoal"), "c" + name[1:]); name != "b-torso" and w(tint(tint(g, "charcoal"), "far"), "c" + name[1:] + "-d")
for n, (e, rows) in SHEETS.items():
    if not has(n): continue
    f, a, old = key(n); old = main_part(old); a = a * (old > 0); on = old > 0.3
    for (y0, y1), names in zip(gaps(on.any(1), len(rows)), rows):
        for (x0, x1), name in zip(gaps(on[y0:y1].any(0), len(names)), names): m = np.zeros(old.shape); m[y0:y1, x0:x1] = 1; write(f, a * m, old * m, name, e)
for n, e in STRIPS.items():
    if has(n): f, a, old = key(n, True); write(f, a * (main_part(old) > 0), main_part(old), n, e, crop=False)
d = {p.stem: ["v8/" + p.name, *Image.open(p).size] for p in sorted(OUT.glob("*.webp"))}
(OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d) + ");\n", encoding="utf-8"); print(len(d), "pictures in v8")
