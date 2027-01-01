"""uv run --no-project --with pillow python -X utf8 fsheet.py out.jpg cols name ...: cut figures (shared/assets/city) side by side on paper colour, with name and size"""
import sys, pathlib
from PIL import Image, ImageDraw
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; c = int(sys.argv[2]); N = sys.argv[3:]; w = 1920 // c; h = round(w * 1.25); im = Image.new("RGB", (w * c, h * -(-len(N) // c)), (214, 204, 180)); d = ImageDraw.Draw(im)
for i, n in enumerate(N):
    x, y, p = i % c * w, i // c * h, O / f"{n}.webp"
    if p.exists():
        q = Image.open(p).convert("RGBA"); s = min((w - 16) / q.width, (h - 34) / q.height); r = q.resize((max(1, int(q.width * s)), max(1, int(q.height * s))), Image.LANCZOS); im.paste(r, (x + 8, y + 26), r); d.text((x + 6, y + 6), f"{n} {q.width}x{q.height}", fill=(140, 0, 0))
    else: d.text((x + 6, y + 6), n + " MISSING", fill=(220, 0, 0))
im.save(sys.argv[1], quality=88); print(im.size)
