"""uv run --no-project --with pillow python -X utf8 big.py c5 out.jpg cols width name ...: only these scenes' frames from _snap/try, larger"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont
ch, out, cols, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); N = sys.argv[5:]; fs = [p for n in N for p in sorted(pathlib.Path(__file__).resolve().parent.joinpath("_snap/try", ch).glob("*.jpg")) if (p.stem[4:] == n or p.stem[4:].rsplit("-", 1)[0] == n)]; h = round(w * 9 / 16); f = ImageFont.truetype("arial.ttf", 18); sh = Image.new("RGB", (cols * w, -(-len(fs) // cols) * h), "black")
for i, p in enumerate(fs):
    im = Image.open(p).resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); lab = p.stem[4:]; d.rectangle([0, h - 22, 10 + 10 * len(lab), h], fill="black"); d.text((4, h - 21), lab, fill="yellow", font=f); sh.paste(im, (i % cols * w, i // cols * h))
sh.save(out, quality=88); print(len(fs), "frames ->", out, sh.size)
