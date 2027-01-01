"""uv run --no-project --with pillow python -X utf8 fzoom.py out.jpg cols k name[:x0,y0,x1,y1] ...: parts of cut figures, k times larger, on a light and strong colour, to see dirty edges"""
import sys, pathlib
from PIL import Image, ImageDraw
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; c, k = int(sys.argv[2]), float(sys.argv[3]); T = []
for a in sys.argv[4:]:
    n, _, b = a.partition(":"); q = Image.open(O / f"{n}.webp").convert("RGBA"); q = q.crop(tuple(map(int, b.split(",")))) if b else q; q = q.resize((round(q.width * k), round(q.height * k)), Image.LANCZOS); g = Image.new("RGB", (q.width + 8, q.height + 20), (240, 225, 235)); g.paste(q, (4, 18), q); ImageDraw.Draw(g).text((4, 3), a, fill=(150, 0, 0)); T.append(g)
w = max(t.width for t in T); h = max(t.height for t in T); im = Image.new("RGB", (w * c, h * -(-len(T) // c)), (240, 225, 235))
for i, t in enumerate(T): im.paste(t, (i % c * w, i // c * h))
im.save(sys.argv[1], quality=90); print(im.size)
