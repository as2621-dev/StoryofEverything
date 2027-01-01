#!/usr/bin/env bash
# bash sheet.sh c1 out.jpg [cols] [width]: the frames of try.js on one page, each with its scene and second
cd "$(dirname "$0")"; uv run --no-project --with pillow python -X utf8 - "$@" <<'P'
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
ch, out = sys.argv[1:3]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = int(sys.argv[4]) if len(sys.argv) > 4 else 480
fs = sorted(pathlib.Path("_snap/try", ch).glob("*.jpg")); h = round(w * 9 / 16); f = ImageFont.truetype("arial.ttf", 18); sh = Image.new("RGB", (cols * w, -(-len(fs) // cols) * h), "black")
for i, p in enumerate(fs):
    im = Image.open(p).resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); lab = p.stem[4:]; d.rectangle([0, h - 22, 10 + 10 * len(lab), h], fill="black"); d.text((4, h - 21), lab, fill="yellow", font=f); sh.paste(im, (i % cols * w, i // cols * h))
sh.save(out, quality=88); print(len(fs), "frames ->", out, sh.size)
P
