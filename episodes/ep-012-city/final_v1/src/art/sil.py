"""python sil.py: dark shapes of people behind light, made from the people of the stills"""
import pathlib, numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageFilter
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"
for src, out, col in [("c-camp-woman2", "sil-mother", (74, 40, 20))]:
    a = Image.open(O / f"{src}.webp").convert("RGBA").split()[3]; m = np.pad(np.asarray(a) > 120, 60); yy, xx = np.mgrid[-34:35, -34:35]; m = nd.binary_closing(m, xx ** 2 + yy ** 2 <= 34 ** 2)[60:-60, 60:-60]; h0 = int(m.shape[0] * .36); m[:h0] = (np.asarray(a) > 120)[:h0]; a = Image.fromarray((m * 255).astype("uint8")); im = Image.new("RGBA", a.size, col + (255,)); im.putalpha(a.filter(ImageFilter.GaussianBlur(1.6))); im.save(O / f"{out}.webp", quality=90); print(out, im.size)
