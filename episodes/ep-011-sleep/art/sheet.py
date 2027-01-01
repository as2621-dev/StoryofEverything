"""One sheet of the pictures of the local model, to choose from: uv run --no-project --with pillow python -X utf8 sheet.py <out.png> [--w 420] [--cols 4] [--from N] [--max 24] [name ...]   (no names = all, newest last)"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; opt = lambda k, d: int(a[a.index(k) + 1]) if k in a else d; W, cols, fr, mx = opt("--w", 420), opt("--cols", 4), opt("--from", 0), opt("--max", 24); skip = {i + j for i, x in enumerate(a) if x.startswith("--") for j in (0, 1)}
names = [x for i, x in enumerate(a[1:], 1) if i not in skip]; K = pathlib.Path(__file__).resolve().parent / "raw/k"; fs = sorted(K.glob("*.png"), key=lambda p: p.stat().st_mtime)
if names: fs = [K / f"{n}{s}.png" for n in names for s in ("", "-2", "-3") if (K / f"{n}{s}.png").exists()]
fs = fs[fr:fr + mx]; F = ImageFont.truetype("arial.ttf", 18); ims = [Image.open(f).convert("RGB") for f in fs]; hs = [round(i.height * W / i.width) for i in ims]; rows = [max(hs[k:k + cols]) + 24 for k in range(0, len(hs), cols)]
out = Image.new("RGB", (W * cols, sum(rows)), "#222"); d = ImageDraw.Draw(out); y = 0
for r, H in enumerate(rows):
    for c in range(cols):
        k = r * cols + c
        if k < len(ims): out.paste(ims[k].resize((W - 6, hs[k]), Image.LANCZOS), (c * W, y + 24)); d.text((c * W + 4, y + 2), fs[k].stem, fill="#FFD27A", font=F)
    y += H
out.save(a[0]); print(len(ims), "pictures", out.size)
