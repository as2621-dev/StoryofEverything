"""nm-table: the thin outline of the grey metal legs was partly taken for background (dark green next to green). The three edges are drawn again.
  uv run --no-project --with pillow python -X utf8 art/legs.py     (in the episode folder, after cut2.py nm-table)"""
from PIL import Image, ImageDraw
F = "build_r1/shared/assets/s/nm-table.webp"; K = 4; X, Y = 720, 364      # the numbers below count from this corner of the 1200 x 662 picture
im = Image.open(F).convert("RGBA"); assert im.size == (1200, 662), im.size; b = im.resize((im.width * K, im.height * K), Image.LANCZOS); d = ImageDraw.Draw(b); INK = (34, 26, 24, 255)
up = lambda P: [((x + X) * K, (y + Y) * K) for x, y in P]
hole = Image.new("L", b.size, 255); h = ImageDraw.Draw(hole); [h.polygon(up(q), fill=0) for q in ([(163, 170), (172, 196), (167, 213), (156, 219), (156, 205), (160, 196)], [(146, 96), (152, 96), (154, 222), (146, 222)], [(258, 226), (264, 226), (264, 298), (258, 298)], [(289.5, 104), (294, 104), (290, 180), (289.5, 298)])]
a = b.getchannel("A"); a.paste(0, mask=hole.point(lambda v: 255 - v)); b.putalpha(a); d = ImageDraw.Draw(b)
for P, fill, lines in (([(153, 98), (163, 98), (164, 176), (158, 216), (154, 216)], (120, 130, 127, 255), [[(153, 98), (154, 216)]]),
                       ([(257, 108), (265, 108), (265, 224), (258, 224)], (126, 136, 131, 255), [[(257, 108), (258, 224), (265, 224)]]),
                       ([(265, 24), (287, 24), (287, 293), (266, 293)], (163, 172, 170, 255), [[(265, 24), (266, 293), (287, 293), (287, 24)]])):
    d.polygon(up(P), fill=fill); [d.line(up(q), fill=INK, width=round(2.2 * K), joint="curve") for q in lines]
d.polygon(up([(267, 24), (271, 24), (271.5, 291), (267.5, 291)]), fill=(188, 196, 194, 255))      # the light side of the front leg
b.resize(im.size, Image.LANCZOS).save(F, quality=94, method=5); print("legs drawn")
