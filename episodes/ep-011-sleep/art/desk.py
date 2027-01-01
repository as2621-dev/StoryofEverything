"""The desk and the chair of the scientist without the scientist (she jumps up in c5/callhelp and the furniture has to stay). Made from the same drawing (sci-sit):
the person is cut away and the parts of the table, the seat and the chair back that were behind her are filled in.   python -X utf8 art/desk.py  (needs pillow; run in the episode folder)"""
import json, pathlib
from PIL import Image, ImageDraw
A = "build_r1/shared/assets/s/"; K = 4
im = Image.open(A + "sci-sit.webp").convert("RGBA"); w, h = im.size; big = im.resize((w * K, h * K), Image.LANCZOS)
WOOD, FRONT, POST, INK = im.getpixel((700, 380)), im.getpixel((400, 408)), (190, 147, 98, 255), (45, 30, 18, 255)
up = lambda P: [(x * K, y * K) for x, y in P]
# 1. cut the person away: body with head, arms and hands; legs and shoes between the legs of the table
hole = Image.new("L", big.size, 0); d = ImageDraw.Draw(hole)
d.polygon(up([(113, 0), (400, 0), (400, 200), (470, 290), (556, 304), (556, 328), (532, 332), (541, 372), (440, 386), (300, 392), (296, 393), (296, 420), (318, 420), (318, 566), (116, 566), (104, 520), (104, 440), (118, 380), (122, 300)]), fill=255)
d.polygon(up([(359, 467), (560, 467), (560, 838), (354, 838)]), fill=255)
big.putalpha(Image.composite(Image.new("L", big.size, 0), big.getchannel("A"), hole)); d = ImageDraw.Draw(big)


def shape(P, fill, ink=3):
    d.polygon(up(P), fill=fill); q = up(P); d.line(q + [q[0], q[1]], fill=INK, width=ink * K, joint="curve")


# 2. what was behind the person
shape([(74, 281), (95, 281), (108, 340), (116, 400), (121, 531), (99, 531), (91, 400)], POST)                                  # right post of the chair back
shape([(68, 566), (112, 526), (318, 526), (318, 562), (286, 567)], WOOD)                       # seat
d.polygon(up([(299, 394), (366, 330), (540, 330), (590, 368), (590, 394)]), fill=WOOD)          # table top
d.line(up([(296, 396), (365, 329), (560, 329)]), fill=INK, width=3 * K, joint="curve")
d.line(up([(296, 395), (600, 395)]), fill=INK, width=2 * K)
# the keyboard, without the hand
kb = [(527, 330), (556, 330), (590, 364), (562, 368), (540, 368)]; shape(kb, (62, 62, 68, 255), 2)
for i in range(1, 4): d.line(up([(527 + i * 9, 334 + i * 8), (554 + i * 9, 334 + i * 8)]), fill=(120, 122, 130, 255), width=2 * K)
d.polygon(up([(296, 396), (320, 396), (320, 418), (296, 418)]), fill=FRONT); d.line(up([(320, 397), (296, 397), (296, 417), (322, 417)]), fill=INK, width=3 * K, joint="curve")
big.resize((w, h), Image.LANCZOS).save(A + "sci-desk.webp", quality=92, method=6)
O = pathlib.Path(A); S = {"s/" + p.stem: ["s/" + p.name, *(v // 4 if p.stem.startswith("head-") and Image.open(p).width > 700 else v for v in Image.open(p).size)] for p in sorted(O.glob("*.webp"))}   # the heads: see heads.py
(O / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(S) + ");\n", encoding="utf-8", newline="\n"); print("sci-desk", w, h, "|", len(S), "pictures in sizes.js")
