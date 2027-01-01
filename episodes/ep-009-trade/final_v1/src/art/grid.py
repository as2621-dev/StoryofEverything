"""A cut-out figure on paper with a grid in percent, to read off where hip, knee and hem are:  uv run --no-project --with pillow python -X utf8 grid.py out.jpg [h] name ..."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).resolve().parent; out, a = sys.argv[1], sys.argv[2:]; h = int(a.pop(0)) if a[0].isdigit() else 1000; T = []; fo = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 15)
for n in a:
    im = Image.open(H / "cut" / f"{n}.png").convert("RGBA"); W0, H0 = im.size; w = round(W0 * h / H0); im = im.resize((w, h), Image.LANCZOS); bg = Image.new("RGBA", (w + 34, h + 40), (231, 222, 200, 255)); bg.alpha_composite(im, (34, 20)); d = ImageDraw.Draw(bg)
    for i in range(0, 21):
        x, y = 34 + w * i / 20, 20 + h * i / 20; c, k = ((200, 0, 0), 1) if i % 2 == 0 else ((70, 90, 200), 1)
        if i % 2 == 0 or w > 420: d.line([(x, 20), (x, 20 + h)], fill=c, width=k)
        d.line([(34, y), (34 + w, y)], fill=c, width=k); d.text((2, y - 8), str(i * 5), fill=c, font=fo)
        if i % 2 == 0: d.text((x - 6, 2), str(i * 5), fill=c, font=fo)
    d.text((40, h + 22), f"{n} {W0}x{H0}", fill=(0, 0, 0), font=fo); T.append(bg.convert("RGB"))
S = Image.new("RGB", (sum(t.width + 8 for t in T), max(t.height for t in T)), (255, 255, 255)); x = 0
for t in T: S.paste(t, (x, 0)); x += t.width + 8
S.save(out, quality=88); print(S.size)
