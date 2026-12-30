"""Cut the ep-007 pictures out of their flat ground -> ../shared/assets/v7/*.webp, and write v7/sizes.js.
The keying itself is ep-004's key5.py (its functions, not its list). A sheet with several subjects is cut at the widest empty gaps: rows first, then left to right.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut7.py [raw name ...]"""
import json, pathlib, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared/assets/v7"; OUT.mkdir(exist_ok=True)
src = (H.parents[2] / "ep-004-cable/build_r5/art/key5.py").read_text(encoding="utf-8").split("# thin rigging must survive")[0]
src = src.replace("HERE = pathlib.Path(__file__).parent", "HERE = H").replace('OUT = HERE / "../shared/assets/v4"; OUT.mkdir(exist_ok=True)', "")
exec(compile(src, "key5", "exec"), globals()); K = 1.6

def write(f, a, old, name, edge, k=K, crop=True):
    if edge: a, old = clean(a), clean(old)
    if crop: ys, xs = np.where(old > 0.3); b = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    else: b = (0, 0, a.shape[1], a.shape[0])
    rgb = Image.fromarray(f.round().clip(0, 255).astype("uint8"), "RGB").crop(b); al = Image.fromarray((a * 255).round().astype("uint8"), "L").crop(b)
    size = (round(rgb.width * k), round(rgb.height * k)); rgb = rgb.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
    x = np.asarray(al.resize(size, Image.BICUBIC)).astype(float) / 255; x = np.clip((x - 0.5) * 1.35 + (0.44 if not edge else 0.5), 0, 1)
    rgb.putalpha(Image.fromarray((x * 255).round().astype("uint8"), "L")); rgb.save(OUT / f"{name}.webp", quality=92, exact=True); print(f"{name:16s} {size}  from {b}")

def gaps(line, n):
    """cut a row of booleans into n runs at its n - 1 widest empty gaps -> [(from, to), ...]"""
    on = np.flatnonzero(line); g = sorted(((on[i + 1] - on[i], i) for i in range(len(on) - 1)), reverse=True)[:n - 1]; e = [on[0]] + [(on[i] + on[i + 1]) // 2 for _, i in sorted(g, key=lambda q: q[1])] + [on[-1] + 1]
    assert all(w > 6 for w, _ in g), ("no clear gap", g); return list(zip(e, e[1:]))

GREEN = {  # raw picture: edge (0 = thin lines must survive, 1 = solid shapes, 2 = big smooth ones), names in rows
    "child-walk": (1, [["walk-a", "walk-b", "child-look"]]), "child-home": (1, [["child-table", "child-ice"]]), "tudor": (1, [["tudor", "tudor-churn", "tudor-purse"]]), "icemen": (1, [["iceman-axe", "iceman-saw", "iceman-cut"]]),
    "captains": (1, [["captain-1", "captain-2", "cafe-owner"]]), "horses": (0, [["horse-wagon"], ["horse-cutter"]]), "islanders": (1, [["island-woman", "island-man", "point-man"]]), "guests": (1, [["guests"]]), "kids1800": (1, [["girl-spoon", "boy-1790"]]),
    "hands": (1, [["hand-point", "hand-open"], ["hands-wool", "hand-wipe"]]), "brig": (0, [["brig"]]), "clipper": (0, [["clipper"]]), "animals": (1, [["elephant", "camel"], ["snail", "cat-sleep"]]), "trucks": (1, [["truck-1938"], ["truck-now", "boat-cold"]]),
    "trains": (1, [["loco"], ["bullet"]]), "maglev": (1, [["maglev"]]), "icing": (1, [["icing"]]), "jones": (1, [["jones"]]), "parts": (1, [["jp-engine", "jp-fan", "jp-coil"], ["jp-wheel", "jp-radiator", "jp-comp"]]), "reefer-ship": (0, [["reefer-ship"]]), "icebox": (1, [["icebox"]]),
    "hospital": (1, [["nurse", "run-man"]]), "kids": (1, [["pool-child", "bandage-child", "chip-child"]]), "ages": (1, [["ages"]]), "cabinet": (1, [["cabinet"]]), "fridges": (1, [["fridge", "freezer", "blood-fridge"]]), "tiangong": (0, [["tiangong"]]), "stations": (0, [["iss", "grav-sat"]]),
    "towers": (0, [["bremen", "sounding-rocket", "capsule", "air-tower"]]), "linde-machine": (1, [["linde-machine"]]), "oven": (1, [["oven"]]), "savants": (1, [["linde", "linde-son", "onnes"]]), "printer": (1, [["printer"]]), "beds": (1, [["patient"], ["mri"]]),
    "laser-lab": (1, [["laser-lab"]]), "team": (1, [["team"]]), "workers": (1, [["cutter", "nitro-chef", "sensor-woman"]]), "bose": (1, [["bose", "einstein"]]), "sunhail": (1, [["wall-child", "hail-man", "astronaut"]]), "hailman2": (1, [["hail-run", "hail-stop"]]), "savants2": (1, [["linde-calm", "onnes-point"]]), "ride": (1, [["ride-row"], ["ride-girl", "ride-seat"]]), "runners": (1, [["runner-1", "runner-2", "runner-3"]]),
}
MAGENTA = {"food": (1, [["kiwi-box", "salad"], ["lettuce", "sack"]]), "tall": (1, [["palm", "factory", "skyscraper", "hospital"]])}
TOUCH = {"tall", "runners"}; RIM = {"sunhail", "ride", "runners", "hailman2"}  # drawn with a thin dark line all around, which our paper people do not have: the rim takes the colour from 3 px further in
def no_rim(f, a):
    deep = nd.distance_transform_edt(a > 0.5) > 3.4; d, src = nearest(deep, f); f = np.where((deep | (d > 5.5))[..., None], f, src)
    bad = (f[..., 1] - np.maximum(f[..., 0], f[..., 2]) > 12) & (a > 0); _, src = nearest(~nd.binary_dilation(bad, iterations=1) & (a > 0.9), f); return np.where(nd.binary_dilation(bad, iterations=1)[..., None], src, f)  # green that shone through the hair
HANDS = {  # open hands: only the skin stays, so that the ground shows between the fingers (outlines in raw pixels)
    "ride": [[(237, 494), (240, 485), (244, 481), (252, 481), (255.7, 482.6), (257.8, 490), (260, 500), (263.7, 494), (266.3, 492), (269, 493.7), (268.4, 501.7), (266.8, 510), (264, 516), (261, 519), (255, 520), (250, 518), (242.4, 507), (237.6, 500.7)],
             [(352.8, 491.6), (357, 491.6), (360.2, 497.5), (361.8, 491), (363, 481), (367.7, 479.4), (369.8, 482.6), (373.5, 479.4), (376, 481.5), (376.2, 484.7), (378.9, 483), (381, 485), (380, 492.7), (383, 492.7), (383.3, 495.9), (380, 501.7), (374.6, 510), (371.6, 515), (370.3, 517), (366, 518), (359.7, 515), (356.5, 510), (354.4, 500.7)]],
    "hailman2": [[(541.5, 274), (541, 262), (546, 248), (552, 232), (556, 228), (564, 228), (590, 224), (612, 226), (612, 268), (590, 280), (572, 292), (557, 294.5), (551, 296), (546, 288), (542, 279)], [(206.5, 331), (212, 334), (222, 337.5), (236, 340.5), (238.5, 342), (244, 352), (244, 384), (214, 398), (194, 398), (184, 382), (184, 362), (196, 342)]],
    "runners": [[(516, 326), (548, 316), (560, 330), (569, 338), (569, 368), (516, 368)], [(916, 336), (952, 326), (962, 338), (972, 346), (972, 380), (916, 380)]]}
def hands(n, f, a):
    p = np.asarray(Image.open(H / f"raw/{n}.png").convert("RGB")).astype(float); r, g, b = p[..., 0], p[..., 1], p[..., 2]; sk = (r > 150) & (r > g + 10) & (r > b + 25)
    for q in HANDS.get(n, []):
        m = Image.new("L", a.shape[::-1]); ImageDraw.Draw(m).polygon(q, fill=255); m = np.asarray(m) > 0; lab, c = nd.label(sk & m); s = lab == 1 + int(np.argmax(nd.sum(sk & m, lab, range(1, c + 1)))); full = nd.binary_fill_holes(s); _, col = nearest(s, p)
        fat = nd.binary_dilation(full); gap = fat & ~full & nd.binary_closing(np.pad(full, 4), iterations=3)[4:-4, 4:-4]; col = np.where(gap[..., None], col * [.74, .66, .6], col)
        al = np.clip((nd.gaussian_filter(fat.astype(float), 0.5) - 0.5) * 2 + 0.5, 0, 1); f = np.where((m & ~(full & ~s))[..., None], col, f); a = np.where(m, al, a)
    return f, a
STRIPS = {"cafe": 0, "pond-winter": 0, "pond-summer": 0, "harbor": 0}  # magenta, kept at full width
want = sys.argv[1:]
for table, mag in ((GREEN, False), (MAGENTA, True)):
    for n, (e, rows) in table.items():
        if want and n not in want or not (H / "raw" / f"{n}.png").exists(): continue
        f, a, old = key(n, mag); old = main_part(old); a = a * (old > 0); on = old > 0.3; f = no_rim(f, a) if n in RIM else f; f, a = hands(n, f, a)
        for (y0, y1), names in zip(gaps(on.any(1), len(rows)), rows):
            if n in TOUCH:  # subjects that reach over each other: take them apart as connected pieces, left to right
                lab, c = nd.label(nd.binary_dilation(on, iterations=2)); big = np.argsort(nd.sum(on, lab, range(1, c + 1)))[::-1][:len(names)] + 1
                for i, name in zip(sorted(big, key=lambda i: nd.center_of_mass(lab == i)[1]), names): write(f, a * (lab == i), old * (lab == i), name, e)
                continue
            for (x0, x1), name in zip(gaps(on[y0:y1].any(0), len(names)), names):
                m = np.zeros(old.shape); m[y0:y1, x0:x1] = 1; write(f, a * m, old * m, name, e)
for n, e in STRIPS.items():
    if want and n not in want or not (H / "raw" / f"{n}.png").exists(): continue
    f, a, old = key(n, True); write(f, a * (main_part(old) > 0), main_part(old), n, e, crop=False)
if not want or "kitchen" in want: f, a, old = key("kitchen"); write(f, a, old, "kitchen", 1, crop=False)  # its window panes become holes
d = {p.stem: ["v7/" + p.name, *Image.open(p).size] for p in sorted(OUT.glob("*.webp"))}
(OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d) + ");\n", encoding="utf-8"); print(len(d), "pictures in v7")
