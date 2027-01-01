"""Cut-out pictures with a grid of tenths over them, to read places off (0..1 of the width and height): uv run --no-project --with pillow python -X utf8 grid.py <out.png> [--w 900] [--cols 2] name ..."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; opt = lambda k, d: int(a[a.index(k) + 1]) if k in a else d; W, cols = opt("--w", 900), opt("--cols", 2); skip = {i + j for i, x in enumerate(a) if x.startswith("--") for j in (0, 1)}; names = [x for i, x in enumerate(a[1:], 1) if i not in skip]
S = pathlib.Path(__file__).resolve().parent.parent / "build_r1/shared/assets/s"; F = ImageFont.truetype("arial.ttf", 15); T = []
for n in names:
    im = Image.open(S / f"{n}.webp").convert("RGBA"); k = W / im.width; q = im.resize((W, round(im.height * k)), Image.LANCZOS); g = Image.new("RGB", q.size, "#8FA3B0"); g.paste(q, (0, 0), q); d = ImageDraw.Draw(g)
    for i in range(1, 20):
        c = "#D0021B" if i % 2 == 0 else "#ffffff"; x, y = round(W * i / 20), round(q.height * i / 20); d.line([(x, 0), (x, q.height)], fill=c, width=1); d.line([(0, y), (W, y)], fill=c, width=1)
        if i % 2 == 0: d.text((x + 2, 1), f".{i // 2}", fill="#000", font=F); d.text((2, y + 1), f".{i // 2}", fill="#000", font=F)
    b = Image.new("RGB", (W, q.height + 22), "#222"); b.paste(g, (0, 22)); ImageDraw.Draw(b).text((4, 3), f"{n}  {im.width} x {im.height}", fill="#FFD27A", font=F); T.append(b)
rows = [max(t.height for t in T[i:i + cols]) for i in range(0, len(T), cols)]; o = Image.new("RGB", (W * cols, sum(rows)), "#222"); y = 0
for r, h in enumerate(rows):
    for c in range(cols):
        if r * cols + c < len(T): o.paste(T[r * cols + c], (c * W, y))
    y += h
o.save(a[0]); print(len(T), "pictures", o.size)
