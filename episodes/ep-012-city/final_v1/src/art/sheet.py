"""look at cut-outs on a plain ground: uv run --no-project --with pillow python -X utf8 sheet.py out.jpg "<glob in shared/assets/city>" [height] [r g b]"""
from PIL import Image, ImageDraw
import glob, pathlib, sys
C = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; out, pat = sys.argv[1:3]; H = int(sys.argv[3]) if len(sys.argv) > 3 else 200; bg = tuple(int(v) for v in sys.argv[4:7]) or (70, 110, 150); L = sorted(f for p in pat.split(",") for f in glob.glob(str(C / p))); W = 2000; rows, x = [[]], 6
for f in L:
    p = Image.open(f).convert("RGBA"); s = min(H / p.height, 2.2 * H / p.width, 1.5); p = p.resize((max(1, int(p.width * s)), max(1, int(p.height * s))), Image.LANCZOS)
    if x + p.width > W - 6: rows.append([]); x = 6
    rows[-1].append((x, p, pathlib.Path(f).stem)); x += p.width + 12
im = Image.new("RGB", (W, len(rows) * (H + 16) + 6), bg); d = ImageDraw.Draw(im)
for i, r in enumerate(rows):
    for x, p, n in r: im.paste(p, (x, 4 + i * (H + 16)), p); d.text((x, 4 + i * (H + 16) + H), n, fill="white")
im.save(out, quality=88); print(len(L), im.size)
