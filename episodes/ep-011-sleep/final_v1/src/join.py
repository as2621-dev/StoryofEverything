"""Puts the stills of still.js on one sheet: join.py folder out.png cols width"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
D, out, cols, w = pathlib.Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); fs = sorted(D.glob("*.png")); lab = (D / "labels.txt").read_text(encoding="utf-8").splitlines(); h = round(w * 9 / 16); f = ImageFont.truetype("arial.ttf", 18); sh = Image.new("RGB", (cols * w, -(-len(fs) // cols) * h), "black")
for i, (p, l) in enumerate(zip(fs, lab)): im = Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle([0, h - 24, 12 + d.textlength(l, font=f), h], fill="black"); d.text((5, h - 22), l, fill="yellow", font=f); sh.paste(im, ((i % cols) * w, (i // cols) * h))
sh.save(out); print(len(fs), "stills ->", out, sh.size)
