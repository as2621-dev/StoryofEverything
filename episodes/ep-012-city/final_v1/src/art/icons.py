"""uv run --no-project --with pillow python -X utf8 icons.py: the five small pictures for the squares (baby, seed, list, brick, bread), 208 px, made from the film's own cut pictures; the clay tablet is drawn"""
import pathlib
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; N = 208
def put(n, name, box=None, size=190, rot=0, dark=1.0, sat=1.0):
    im = Image.open(O / f"{name}.webp").convert("RGBA")
    if box: im = im.crop([round(box[0] * im.width), round(box[1] * im.height), round(box[2] * im.width), round(box[3] * im.height)])
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    im = im.crop(im.getbbox()); a = im.getchannel("A"); rgb = ImageEnhance.Color(ImageEnhance.Brightness(im.convert("RGB")).enhance(dark)).enhance(sat); im = rgb.convert("RGBA"); im.putalpha(a); k = size / max(im.size); im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS); save(n, im)
def save(n, im):
    c = Image.new("RGBA", (N, N), (0, 0, 0, 0)); x, y = (N - im.width) // 2, (N - im.height) // 2; s = Image.new("RGBA", (N, N), (0, 0, 0, 0)); s.paste((60, 40, 20, 90), (x + 2, y + 4), im.getchannel("A")); c.alpha_composite(s.filter(ImageFilter.GaussianBlur(3))); c.alpha_composite(im, (x, y)); c.save(O / f"icon-{n}.webp", quality=92, method=6)
put(1, "bundle", size=186); put(2, "ear", box=(0, 0, 1, .62), size=196, dark=.9, sat=1.25); put(4, "brick", size=186, rot=14); put(5, "loaf", size=186)
S = 4; w, h = 150 * S, 178 * S; t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t); d.rounded_rectangle((0, 0, w - 1, h - 1), 30 * S, fill="#8A5F35"); d.rounded_rectangle((0, 0, w - 1, h - 8 * S), 30 * S, fill="#C99A63"); L = dict(fill="#6E4524", width=9 * S)
for y in (58, 112): d.line((10 * S, y * S, 140 * S, y * S), fill="#A77A48", width=4 * S)
for cx, cy in ((30, 32), (58, 32), (30, 86), (30, 138), (58, 138)): d.ellipse(((cx - 11) * S, (cy - 11) * S, (cx + 11) * S, (cy + 11) * S), fill="#6E4524")
d.line([(108 * S, 50 * S), (108 * S, 14 * S)], **L)
for y in (20, 34): d.line([(92 * S, y * S), (108 * S, (y + 13) * S), (124 * S, y * S)], fill="#6E4524", width=7 * S, joint="curve")
d.line([(88 * S, 72 * S), (128 * S, 72 * S), (118 * S, 100 * S), (98 * S, 100 * S), (88 * S, 72 * S)], fill="#6E4524", width=8 * S, joint="curve"); d.line([(90 * S, 126 * S), (126 * S, 152 * S)], **L); d.line([(126 * S, 126 * S), (90 * S, 152 * S)], **L)
save(3, t.resize((150, 178), Image.LANCZOS).rotate(-4, expand=True, resample=Image.BICUBIC)); print("icons 1-5")
