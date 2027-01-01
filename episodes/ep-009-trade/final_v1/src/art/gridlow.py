"""The lower part of cut-out figures with a fine grid in percent, to read off hem and legs:  uv run --no-project --with pillow python -X utf8 gridlow.py out.jpg FROM name ...   (FROM: per cent of the height where the picture starts)"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).resolve().parent; out, fr, a = sys.argv[1], float(sys.argv[2]), sys.argv[3:]; T = []; fo = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 14)
for n in a:
    im = Image.open(H / "cut" / f"{n}.png").convert("RGBA"); W0, H0 = im.size; k = 900 / (H0 * (100 - fr) / 100); im = im.resize((round(W0 * k), round(H0 * k)), Image.LANCZOS); w, h = im.size; y0 = h * fr / 100; im = im.crop((0, round(y0), w, h))
    bg = Image.new("RGBA", (w + 36, im.height + 40), (236, 228, 208, 255)); bg.alpha_composite(im, (36, 20)); d = ImageDraw.Draw(bg)
    for i in range(0, 101, 5): x = 36 + w * i / 100; d.line([(x, 20), (x, 20 + im.height)], fill=(200, 0, 0) if i % 10 == 0 else (90, 110, 220), width=1); d.text((x - 7, 3), str(i), fill=(180, 0, 0), font=fo)
    i = int(fr)
    while i <= 100:
        y = 20 + (h * i / 100 - y0)
        if y >= 20: d.line([(36, y), (36 + w, y)], fill=(200, 0, 0) if i % 5 == 0 else (150, 165, 230), width=1); d.text((4, y - 8), str(i), fill=(180, 0, 0), font=fo) if i % 5 == 0 or True else None
        i += 1 if fr >= 55 else 2
    d.text((40, bg.height - 18), f"{n} {W0}x{H0}", fill=(0, 0, 0), font=fo); T.append(bg.convert("RGB"))
S = Image.new("RGB", (sum(t.width + 8 for t in T), max(t.height for t in T)), (255, 255, 255)); x = 0
for t in T: S.paste(t, (x, 0)); x += t.width + 8
S.save(out, quality=90); print(S.size)
