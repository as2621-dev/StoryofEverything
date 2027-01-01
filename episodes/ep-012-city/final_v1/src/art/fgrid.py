"""uv run --no-project --with pillow python -X utf8 fgrid.py out.jpg cols width name ...: cut figures with a grid of tenths of their own width and height, to read off hands, tips and wheels"""
import sys, pathlib
from PIL import Image, ImageDraw
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; c, W = int(sys.argv[2]), int(sys.argv[3]); T = []
for n in sys.argv[4:]:
    q = Image.open(O / f"{n}.webp").convert("RGBA"); s = min(W / q.width, W * 1.35 / q.height); q = q.resize((round(q.width * s), round(q.height * s)), Image.LANCZOS); g = Image.new("RGB", (W + 40, q.height + 44), (214, 204, 180)); g.paste(q, (30, 34), q); d = ImageDraw.Draw(g, "RGBA"); d.text((2, 2), n, fill=(150, 0, 0))
    for i in range(11):
        x, y = 30 + q.width * i / 10, 34 + q.height * i / 10; d.line((x, 34, x, 34 + q.height), fill=(200, 0, 0, 170 if i % 5 == 0 else 80)); d.line((30, y, 30 + q.width, y), fill=(0, 0, 200, 170 if i % 5 == 0 else 80)); d.text((x - 6, 20), f".{i}" if i < 10 else "1", fill=(150, 0, 0)); d.text((6, y - 6), f".{i}" if i < 10 else "1", fill=(0, 0, 150))
    T.append(g)
w = max(t.width for t in T); h = max(t.height for t in T); im = Image.new("RGB", (w * c, h * -(-len(T) // c)), (214, 204, 180))
for i, t in enumerate(T): im.paste(t, (i % c * w, i // c * h))
im.save(sys.argv[1], quality=90); print(im.size)
