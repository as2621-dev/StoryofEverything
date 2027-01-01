"""Small corrections in raw pictures: a piece of the same picture is laid over a mark that must not be there (a company logo, letters without sense). Can be run again.
uv run --no-project --with pillow python -X utf8 patch_raw.py"""
import pathlib
from PIL import Image, ImageDraw, ImageFilter
R = pathlib.Path(__file__).resolve().parent / "raw"
P = {"p-office": [((943, 600, 979, 638), (-44, 0))],  # the apple on the laptop
     "p-mstreet": [((1418, 806, 1496, 832), (0, -26))]}  # letters on the taxi
for n, L in P.items():
    im = Image.open(R / f"{n}.png").convert("RGB")
    for (x0, y0, x1, y1), (dx, dy) in L:
        q = im.crop((x0 + dx, y0 + dy, x1 + dx, y1 + dy)); m = Image.new("L", q.size, 0); ImageDraw.Draw(m).rectangle((2, 2, q.width - 3, q.height - 3), fill=255); im.paste(q, (x0, y0), m.filter(ImageFilter.GaussianBlur(1.2)))
    im.save(R / f"{n}.png"); print(n)

# plain ground over a loose thing: {name: [box]}; the colour of each row is taken at its left edge
G = {"f-bread12": [(683, 232, 800, 266)] + [(round(683 + 1.3 * k), 266 + k, 800, 267 + k) for k in range(20)]}  # two white lines of the plate
for n, L in G.items():
    im = Image.open(R / f"{n}.png").convert("RGB")
    for x0, y0, x1, y1 in L:
        for y in range(y0, y1): im.paste(im.crop((4, y, 5, y + 1)).resize((x1 - x0, 1)), (x0, y))
    im.save(R / f"{n}.png"); print(n)
