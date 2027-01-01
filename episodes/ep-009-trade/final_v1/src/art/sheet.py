"""contact sheet: python sheet.py out.jpg cols cell_w cell_h [--dark] files...   (cut-outs lie on paper, or on dark with --dark)"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont
a = [x for x in sys.argv[1:] if x != "--dark"]; dark = "--dark" in sys.argv; out, cols, w, h = a[0], int(a[1]), int(a[2]), int(a[3]); fs = a[4:]; F = ImageFont.truetype("arial.ttf", 16)
im = Image.new("RGB", (cols * w, -(-len(fs) // cols) * (h + 20)), "#1D2B36" if dark else "#E7DEC8"); d = ImageDraw.Draw(im)
for i, f in enumerate(fs):
    p = Image.open(f).convert("RGBA"); p.thumbnail((w - 8, h - 6), Image.LANCZOS); x, y = i % cols * w, i // cols * (h + 20); im.paste(p, (x + (w - p.width) // 2, y + 20 + (h - p.height) // 2), p); d.text((x + 4, y + 1), pathlib.Path(f).stem, fill="#FFD27A" if dark else "#7A1F10", font=F)
im.save(out, quality=88); print(out, im.size, len(fs))
