"""Contact sheet for my own look: sheet.py out.png columns width file..."""
import sys
from PIL import Image, ImageDraw
out, n, w, files = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
h = w * 9 // 16; s = Image.new("RGB", (w * n, (h + 18) * -(-len(files) // n)), "white"); d = ImageDraw.Draw(s)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB"); im.thumbnail((w - 4, h)); x, y = i % n * w, i // n * (h + 18)
    s.paste(im, (x, y + 16)); d.text((x + 3, y + 2), f.replace("\\", "/").split("/")[-1], fill="black")
s.save(out)
