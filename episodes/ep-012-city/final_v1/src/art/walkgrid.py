"""python walkgrid.py out.jpg name ...: the lower part of each walker with a grid in parts of its width and height, to read off hem, hip, ankle"""
import sys, pathlib
from PIL import Image, ImageDraw
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; N = sys.argv[2:]; W, H, c = 380, 640, 5; im = Image.new("RGB", (W * c, H * -(-len(N) // c)), "#8FB4C8"); d = ImageDraw.Draw(im)
for i, n in enumerate(N):
    p = Image.open(O / f"{n}.webp").convert("RGBA"); y0 = .40; q = p.crop((0, int(p.height * y0), p.width, p.height)); s = min((W - 40) / q.width, (H - 24) / q.height); q = q.resize((int(q.width * s), int(q.height * s)), Image.LANCZOS); x, y = i % c * W + 34, i // c * H + 20; im.paste(q, (x, y), q)
    for k in range(40, 101, 5):
        yy = y + (k / 100 - y0) * p.height * s; d.line((x - 4, yy, x + q.width, yy), fill="#C00000" if k % 10 == 0 else "#E89090", width=1); d.text((x - 30, yy - 6), f".{k}" if k < 100 else "1", fill="black")
    for k in range(0, 101, 10):
        xx = x + k / 100 * p.width * s; d.line((xx, y, xx, y + q.height), fill="#3040C0" if k % 50 == 0 else "#98A8E8", width=1)
    d.text((x, y - 16), f"{n} {p.width}x{p.height}", fill="black")
im.save(sys.argv[1], quality=90); print(im.size)
