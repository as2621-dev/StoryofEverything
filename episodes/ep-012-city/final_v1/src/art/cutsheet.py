"""look at cut figures on a plain dark and a plain light ground: uv run --no-project --with pillow python -X utf8 cutsheet.py out.jpg cols cell name ..."""
from PIL import Image, ImageDraw
import glob, pathlib, sys
D = pathlib.Path(__file__).resolve().parents[1] / "shared/assets/city"; out, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); L = [pathlib.Path(f) for n in sys.argv[4:] for f in sorted(glob.glob(str(D / f"{n}.webp")))]; r = -(-len(L) // c)
im = Image.new("RGB", (c * w, r * w), "#33506B"); d = ImageDraw.Draw(im)
for i, f in enumerate(L):
    x, y = i % c * w, i // c * w; d.rectangle((x + w // 2, y, x + w - 1, y + w - 1), fill="#EADFC4"); p = Image.open(f).convert("RGBA"); s = min((w - 8) / p.width, (w - 22) / p.height); p = p.resize((max(1, round(p.width * s)), max(1, round(p.height * s))), Image.LANCZOS); im.paste(p, (x + (w - p.width) // 2, y + 18 + (w - 22 - p.height) // 2), p); d.text((x + 3, y + 2), f"{f.stem} {Image.open(f).size[0]}x{Image.open(f).size[1]}", fill="yellow", stroke_width=2, stroke_fill="black")
im.save(out, quality=90); print(len(L), im.size)
