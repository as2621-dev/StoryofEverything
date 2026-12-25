"""Cut the ep-006 pictures out of their flat ground -> ../shared/assets/v6/*.webp, and write v6/sizes.js.
The keying itself is ep-004's key5.py (its functions, not its list). A sheet with several subjects is cut into its parts, left to right."""
import json, pathlib, re, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared/assets/v6"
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
    rgb.putalpha(Image.fromarray((x * 255).round().astype("uint8"), "L")); rgb.save(OUT / f"{name}.webp", quality=92, exact=True); print(f"{name:12s} {size}  from {b}")

def parts(old, n, grow=9):
    """the n biggest subjects as masks, left to right (rows first when they do not overlap in height)"""
    lab, c = nd.label(nd.binary_dilation(old > 0.3, iterations=grow)); size = nd.sum(old > 0.3, lab, range(1, c + 1)); big = np.argsort(size)[::-1][:n] + 1
    box = {i: nd.find_objects((lab == i).astype(int))[0] for i in big}; mid = np.median([b[0].start for b in box.values()])
    return [lab == i for i in sorted(big, key=lambda i: (rows and box[i][0].start > old.shape[0] * .45, box[i][1].start))]

SOLID = {"ship3": 0, "h1": 1, "canteen": 1, "radio-men": 1, "officers": 1, "notice-crowd": 1, "bench": 1, "quill-hand": 1, "tool-board": 0}
SHEETS = {"people": (["traveler", "cane-man", "sailor"], 1, 0), "vehicles": (["fire-engine", "ambulance", "tractor", "snowplow"], 1, 1), "space": (["gps-sat", "lander"], 1, 0),
          "tall": (["eiffel", "tall-clock"], 0, 0), "infra": (["mast", "bank", "pylon"], 0, 0), "long": (["city-train", "submarine"], 1, 1)}
STRIPS = {"rocks": 1, "moon": 1, "city-now": 1}
want = sys.argv[1:]
for n, e in SOLID.items():
    if want and n not in want: continue
    f, a, old = key(n); a = a * (main_part(old) > 0); write(f, a, main_part(old), n, e)
for n, (names, e, rows) in SHEETS.items():
    if want and n not in want: continue
    f, a, old = key(n); old = main_part(old)
    if n == "long": a[318:372] = 0; old[318:372] = 0  # the rails the generator drew under the train; the film draws its own
    for m, name in zip(parts(old, len(names)), names): write(f, a * m, old * m, name, e)
for n, e in STRIPS.items():
    if want and n not in want: continue
    f, a, old = key(n, n == "city-now"); a = a * (main_part(old) > 0); write(f, a, main_part(old), n, e, crop=False)
d = {p.stem: ["v6/" + p.name, *Image.open(p).size] for p in sorted(OUT.glob("*.webp"))}
(OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d) + ");\n", encoding="utf-8")
