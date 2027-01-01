"""python zoom.py out.jpg name x0,y0,x1,y1 [name x0,y0,x1,y1 ...]: pieces of whole pictures (frame pixels) enlarged, with a grid every 20 or 50"""
import sys, pathlib
from PIL import Image, ImageDraw
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; A = sys.argv[2:]; ims = []
for n, b in zip(A[::2], A[1::2]):
    b = [int(v) for v in b.split(",")]; p = Image.open(O / f"{n}.webp").convert("RGBA"); k = p.width / 1920 if n[:2] in ("p-", "e-") or n.startswith("still") else 1; q = p.crop([round(v * k) for v in b]); s = min(940 / q.width, 760 / q.height); q = q.resize((round(q.width * s), round(q.height * s)), Image.LANCZOS); bg = Image.new("RGB", q.size, "#8FB4C8"); bg.paste(q, (0, 0), q); d = ImageDraw.Draw(bg); f = bg.width / (b[2] - b[0]); st = 20 if b[2] - b[0] < 420 else 50 if b[2] - b[0] < 1000 else 100
    for x in range(-(-b[0] // st) * st, b[2], st): d.line(((x - b[0]) * f, 0, (x - b[0]) * f, bg.height), fill="#D06060", width=1); d.text(((x - b[0]) * f + 2, 1), str(x), fill="white", stroke_width=2, stroke_fill="black")
    for y in range(-(-b[1] // st) * st, b[3], st): d.line((0, (y - b[1]) * f, bg.width, (y - b[1]) * f), fill="#6070D0", width=1); d.text((1, (y - b[1]) * f + 1), str(y), fill="white", stroke_width=2, stroke_fill="black")
    d.text((bg.width / 2 - 60, bg.height - 16), n, fill="yellow", stroke_width=2, stroke_fill="black"); ims.append(bg)
W = 950; rows = [ims[i:i + 2] for i in range(0, len(ims), 2)]; H = sum(max(i.height for i in r) + 8 for r in rows); im = Image.new("RGB", (W * min(2, len(ims)), H)); y = 0
for r in rows:
    for i, p in enumerate(r): im.paste(p, (i * W, y))
    y += max(i.height for i in r) + 8
im.save(sys.argv[1], quality=88); print(im.size)
