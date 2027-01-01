"""Small corrections to finished pictures, by code: no quota. The picture as it came from the generator stays in raw/_as_made/.
  /c/Users/ash/anaconda3/python.exe touch_up.py"""
import pathlib, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
RAW = pathlib.Path(__file__).parent / "raw"; OLD = RAW / "_as_made"; OLD.mkdir(exist_ok=True)

def load(n):
    if not (OLD / f"{n}.png").exists(): shutil.copy2(RAW / f"{n}.png", OLD / f"{n}.png")
    return np.asarray(Image.open(OLD / f"{n}.png").convert("RGB")).astype(float)

def save(n, a): Image.fromarray(np.clip(a, 0, 255).round().astype("uint8")).save(RAW / f"{n}.png")

def cover(a, poly, dx, dy=0, soft=1.2):
    """Cover the polygon with the piece of the same picture that lies dx, dy away, matched to the colour around it."""
    h, w, _ = a.shape; m = Image.new("L", (w, h)); ImageDraw.Draw(m).polygon(poly, fill=255)
    ring = np.asarray(m.filter(ImageFilter.MaxFilter(9))) > 0; ring &= ~(np.asarray(m.filter(ImageFilter.MaxFilter(5))) > 0)
    src = np.roll(a, (-dy, -dx), (0, 1)); sky = ring & (a.min(2) > 180) & (src.min(2) > 180)      # only pale sky counts
    k = np.asarray(m.filter(ImageFilter.GaussianBlur(soft))).astype(float)[..., None] / 255
    return a * (1 - k) + (src + (a[sky] - src[sky]).mean(0)) * k

# 14 September 1939: the machine had three blades, the picture has four (photo: sikorskyarchives.com/vs-300)
a = load("liftoff-1939")
save("liftoff-1939", cover(a, [(752, 251), (762, 251), (766, 246), (800, 254), (858, 283), (858, 301), (834, 301), (752, 265)], 120))

# The two boys are brothers: the same light skin for both
a = load("iowa-bat"); r, g, b = a[..., 0], a[..., 1], a[..., 2]
skin = (r - g > 44) & (r > 140) & (g - b < 54); box = np.zeros(skin.shape, bool)
for x0, y0, x1, y1 in ((766, 266, 812, 318), (948, 282, 994, 334), (842, 304, 912, 394)): box[y0:y1, x0:x1] = True
m = Image.fromarray((skin & box).astype("uint8") * 255).filter(ImageFilter.MedianFilter(3))
k = np.asarray(m.filter(ImageFilter.GaussianBlur(0.7))).astype(float)[..., None] / 255
save("iowa-bat", a * (1 + k * (np.array([237, 181, 141]) / np.array([192, 130, 93]) - 1)))

# "They cover its eyes": the cloth has to lie over the eye, not beside it
a = load("flying-rhino"); h, w, _ = a.shape; z = 4; at = lambda ps: [((700 + x / 6) * z, (440 + y / 6) * z) for x, y in ps]
def layer(draw, soft):
    m = Image.new("L", (w * z, h * z)); draw(ImageDraw.Draw(m)); return np.asarray(m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(soft))).astype(float)[..., None] / 255
cloth = [(388, 474), (405, 440), (452, 392), (520, 344), (590, 322), (660, 322), (716, 344), (738, 392), (738, 448), (722, 512), (640, 490), (520, 462), (430, 462)]
rnd = np.random.default_rng(8); grain = np.asarray(Image.fromarray((rnd.normal(128, 40, (h, w))).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8))).astype(float)[..., None] - 128
a *= 1 - .42 * layer(lambda d: d.polygon(at([(x - 3, y - 7) for x, y in cloth]), fill=255), 1.3) * (1 - layer(lambda d: d.polygon(at(cloth), fill=255), .1))      # soft shadow of the paper edge
k = layer(lambda d: d.polygon(at(cloth), fill=255), .5); a = a * (1 - k) + (np.array([189, 206, 213]) + grain * .25) * k
fold = layer(lambda d: [d.line(at(p), fill=255, width=9, joint="curve") for p in ([(420, 452), (480, 420), (560, 398), (630, 396)], [(560, 440), (630, 430), (690, 440)])], .5); a *= 1 - .16 * fold
save("flying-rhino", a)
