"""a contact sheet of raw pictures: uv run --no-project --with pillow python -X utf8 look.py out.jpg cols width name [name ...]   (names may be globs)"""
from PIL import Image, ImageDraw
import glob, pathlib, sys
H = pathlib.Path(__file__).resolve().parent / "raw"; out, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); L = [pathlib.Path(f) for n in sys.argv[4:] for f in sorted(glob.glob(str(H / f"{n}.png")))]; rows = [L[i:i + c] for i in range(0, len(L), c)]; Y = 0; P = []
for r in rows:
    ims = [Image.open(f).convert("RGB") for f in r]; h = max(round(w * i.height / i.width) for i in ims); h = min(h, round(w * 1.2))
    for k, (f, i) in enumerate(zip(r, ims)): s = min(w / i.width, h / i.height); P.append((k * w, Y, i.resize((round(i.width * s), round(i.height * s)), Image.LANCZOS), f.stem))
    Y += h
im = Image.new("RGB", (c * w, Y), "black"); d = ImageDraw.Draw(im)
for x, y, i, n in P: im.paste(i, (x, y)); d.rectangle((x, y, x + 8 + 7 * len(n), y + 15), fill="black"); d.text((x + 3, y + 2), n, fill="yellow")
im.save(out, quality=88); print(len(P), im.size)
