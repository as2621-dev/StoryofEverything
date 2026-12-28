"""Cut the pictures for shot 40 (gen10.py) out of their ground -> ../shared/assets/v6/*.webp, and add them to v6/sizes.js. Same way as cut9.py.
  uv run --no-project --with pillow --with numpy --with scipy --with scikit-image python -X utf8 art/cut10.py
soviet-kit -> soviet-rocket (its neck made shorter, as on photographs of the rocket of October 1957), sputnik-ball; the hammer, sickle and star of the flag become outlines (soviet-emblem.json): the cloth is drawn in the scene, so that it can wave"""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
exec(compile((H / "cut9.py").read_text(encoding="utf-8").split("med = lambda")[0].replace("__file__", repr(str(H / "cut9.py"))), "cut9", "exec"), globals())
from skimage import measure
BOX = {}; D = line_of("soviet-kit"); f, a, old = key("soviet-kit"); old = main_part(old); P = parts(old, 3, 5)
g, b = peel(f, a * P[0], D); y0, y1 = 222, 304; g = np.concatenate([g[:y0], g[y1:]]); b = np.concatenate([b[:y0], b[y1:]]); BOX["soviet-rocket"] = write(g, b, "soviet-rocket", 1.6)
g, b = peel(f, a * P[2], D); BOX["sputnik-ball"] = write(g, b, "sputnik-ball", 1.6)
# the emblem: yellow on red, traced at eight times the size
im = Image.open(H / "raw/soviet-kit.png").convert("RGB").crop((556, 224, 640, 332)); k = 8; q = np.asarray(im.resize((im.width * k, im.height * k), Image.BICUBIC)).astype(float); red, gold = np.array([196, 48, 46.]), np.array([240, 186, 60.]); u = np.clip(((q - red) @ (gold - red)) / ((gold - red) @ (gold - red)), 0, 1); u = nd.gaussian_filter(u, 4)
C = []
for c in measure.find_contours(u, .5):
    c = measure.approximate_polygon(c, 1.1)[:, ::-1] / k
    if len(c) > 8 and np.ptp(c[:, 0]) > 5: C.append([[round(float(x), 2), round(float(y), 2)] for x, y in c])
all_ = np.array([p for c in C for p in c]); print("emblem", len(C), "outlines,", [len(c) for c in C], all_.min(0), all_.max(0)); (H / "soviet-emblem.json").write_text(json.dumps(C), encoding="utf-8")
print(BOX); t = (OUT / "sizes.js").read_text(encoding="utf-8"); add = {n: ["v6/" + n + ".webp", *Image.open(OUT / f"{n}.webp").size] for n in BOX}; t = "".join(l + "\n" for l in t.splitlines() if '"soviet-rocket"' not in l) + "Object.assign(window.V4_SIZES, " + json.dumps(add) + ");\n"; (OUT / "sizes.js").write_text(t, encoding="utf-8", newline="\n")
# a look at all three
s = Image.new("RGB", (1500, 1060), (150, 160, 168)); r = Image.open(OUT / "soviet-rocket.webp"); s.paste(r, (20, 20), r); r = Image.open(OUT / "sputnik-ball.webp"); s.paste(r, (450, 60), r)
from PIL import ImageDraw
d = ImageDraw.Draw(s); d.rectangle((900, 40, 1480, 760), fill=(196, 48, 46)); m = np.zeros((720, 580), bool)
for c in C: t2 = Image.new("1", (580, 720)); ImageDraw.Draw(t2).polygon([(x * 6.6, y * 6.6) for x, y in c], fill=1); m ^= np.asarray(t2)
s.paste(Image.new("RGB", (580, 720), (240, 186, 60)), (900, 40), Image.fromarray((m * 255).astype("uint8"))); s.save(H.parent / "../../../.up/s1/cut10.png")
