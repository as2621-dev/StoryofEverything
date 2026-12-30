"""Three cut-outs need a hand after cut7.py. This cuts them again first, so it can be run as often as wanted:
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 fix7.py
astronaut: came with a piece of cabin wall behind her; the wall goes, her arm and hand stay.
ride-seat: came in one piece with its shoulder bar; the bar becomes a picture of its own (ride-bar), so that it can lie IN FRONT of the girl: everybody on the ride is strapped in.
runner-1:  the red baton in his hand goes; the scene draws its own baton, which is handed on."""
import json, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared/assets/v7"; subprocess.run([sys.executable, "-X", "utf8", str(H / "cut7.py"), "sunhail", "ride", "runners"], check=True, stdout=subprocess.DEVNULL)

def load(n, size): im = Image.open(OUT / f"{n}.webp").convert("RGBA"); assert im.size == size, (n, im.size); return np.asarray(im).astype(float).copy()
def poly(p, size, k=4): m = Image.new("L", (size[0] * k, size[1] * k)); ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in p], fill=255); return np.asarray(m.resize(size, Image.BOX)).astype(float) / 255
def save(a, n, crop=False):
    im = Image.fromarray(a.round().clip(0, 255).astype("uint8"), "RGBA"); bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox(); im = im.crop(bb) if crop else im; im.save(OUT / f"{n}.webp", quality=92, exact=True); print(n, im.size, "from", bb)
def tidy(a, least=400):
    """only pieces of some size stay"""
    lab, n = nd.label(a[..., 3] > 40); s = nd.sum(a[..., 3] > 40, lab, range(1, n + 1)); big = np.isin(lab, [i + 1 for i in range(n) if s[i] > least]); a[..., 3] *= nd.binary_dilation(big, iterations=2) & (big | (a[..., 3] <= 40)); return a

# ---- astronaut
a = load("astronaut", (539, 851)); h, w = a.shape[:2]; Y, X = np.mgrid[:h, :w]
ARM = [(240, 326), (252, 336), (263, 355), (276, 357), (300, 359), (338, 361), (350, 355), (366, 350.5), (381, 350), (394, 353), (406, 360), (413, 368), (412, 373), (407, 374), (413, 384), (412, 390), (407, 391), (406, 395), (401, 398), (396, 396), (394, 401), (391, 403.5), (385, 401), (375, 392.5), (364, 394.5), (350, 396), (336, 394.5), (320, 394.5), (300, 397), (285, 400), (270, 401), (240, 401)]
arm = poly(ARM, (w, h)); lab, n = nd.label((a[..., 3] > 0) & (X >= 253) & (Y <= 560) & (arm < 0.5)); wall = lab == 1 + int(np.argmax(nd.sum(a[..., 3] > 0, lab, range(1, n + 1)))); r, g, b = a[..., 0], a[..., 1], a[..., 2]
grey = np.clip((np.minimum(np.minimum(r, g), b) - 120) / 45, 0, 1) * np.clip((38 - (r - b)) / 14, 0, 1)  # the light wall between the fingers
keep = np.where(wall, 0, 1.0); keep = np.where((arm > 0) & (X >= 262), np.minimum(arm, 1 - grey), keep); a[..., 3] *= keep; save(tidy(a), "astronaut", True)

# ---- the shoulder bar of the ride
a = load("ride-seat", (325, 488))
BAR = [(8, 88), (11, 78), (24, 70), (38, 77), (41, 79.5), (70, 79.5), (74, 73.5), (82, 70.5), (92, 69), (100, 65), (108, 61.5), (130, 63), (150, 68), (171, 78), (187, 93), (197, 114), (204, 137), (207, 145), (221, 146), (233, 155), (239, 172), (245, 205), (245, 217), (241, 229), (237, 239), (227, 248), (225, 254), (227.5, 275), (225, 289), (217, 299), (204, 305), (189, 300), (180, 281), (177, 262), (171, 232), (164, 200), (157, 170), (151, 147), (142, 132), (129, 120), (115, 113), (100, 110), (92, 109), (80, 107.5), (71, 102), (68, 99), (41, 99.5), (35, 105), (25, 106), (13, 101)]
m = poly(BAR, (325, 488)); b = a.copy(); b[..., 3] *= m; save(tidy(b), "ride-bar", True)
y0, y1 = 64, 112; u = np.clip((np.arange(488) - y0) / (y1 - y0), 0, 1)[:, None, None]; row = a[y0 - 1][None] * (1 - u) + a[y1 + 1][None] * u; w = np.zeros((488, 325, 1)); w[y0:y1 + 1, :94] = 1; a = a * (1 - w) + row * w  # what the bar covered on the seat
a[..., 3] *= 1 - (np.arange(325) >= 94)[None, :] * nd.grey_dilation(m, size=5); save(tidy(a), "ride-seat")

# ---- the baton
a = load("runner-1", (790, 829)); r, g, b = a[..., 0], a[..., 1], a[..., 2]; band = poly([(752, 76), (790, 92), (790, 118), (722, 262), (684, 246), (700, 196)], (790, 829)); skin = np.clip((g - 108) / 22, 0, 1) * np.clip((r - 168) / 20, 0, 1)
a[..., 3] *= 1 - band * (1 - skin); save(tidy(a, 60), "runner-1")
d = {q.stem: ["v7/" + q.name, *Image.open(q).size] for q in sorted(OUT.glob("*.webp"))}; (OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d) + ");\n", encoding="utf-8"); print(len(d), "pictures in v7")
