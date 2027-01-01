"""python grid.py out.jpg cols name ...: whole pictures (shared/assets/city) with a grid of frame pixels (1920 wide), every 100"""
import sys, pathlib
from PIL import Image, ImageDraw
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; c = int(sys.argv[2]); N = sys.argv[3:]; W = 1920 // c * 1; W = {1: 1900, 2: 960, 3: 640}[c]; ims = []
for n in N:
    p = Image.open(O / f"{n}.webp").convert("RGB"); H = round(W * p.height / p.width); p = p.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(p, "RGBA"); s = W / 1920
    for x in range(0, 1921, 100): d.line((x * s, 0, x * s, H), fill=(200, 0, 0, 150 if x % 500 == 0 else 70)); (x % 200 == 0) and d.text((x * s + 2, 1), str(x), fill="white", stroke_width=1, stroke_fill="black")
    for y in range(0, 1101, 100): d.line((0, y * s, W, y * s), fill=(0, 0, 200, 150 if y % 500 == 0 else 70)); d.text((1, y * s + 1), str(y), fill="white", stroke_width=1, stroke_fill="black")
    d.text((W / 2 - 40, 12), n, fill="yellow", stroke_width=2, stroke_fill="black"); ims.append(p)
h = max(i.height for i in ims); im = Image.new("RGB", (W * c, h * -(-len(ims) // c)))
for i, p in enumerate(ims): im.paste(p, (i % c * W, i // c * h))
im.save(sys.argv[1], quality=88); print(im.size)
