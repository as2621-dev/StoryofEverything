"""two more style references: the channel's own child, and hands.   uv run --no-project --with pillow python -X utf8 mkref.py"""
import glob
from PIL import Image
A = "E:/Youtube/Story of Everything/episodes/ep-010-map/build_r1/shared/assets/"
def f(n): return Image.open(glob.glob(A + "*/" + n + ".webp")[0]).convert("RGBA")
im = Image.new("RGB", (832, 1216), "#EFE6D0"); c = f("child-look"); w, h = c.size; a = c.getchannel("A"); a.paste(0, (int(w * .80), int(h * .335), w, int(h * .62))); c.putalpha(a); k = 1050 / h; c = c.resize((round(w * k), 1050)); im.paste(c, ((832 - c.width) // 2 + 30, 83), c); im.save("ref/boy.png")
im = Image.new("RGB", (1216, 1216), "#EFE6D0"); a, b = f("hand-point"), f("quill-hand"); a = a.resize((900, round(900 * a.height / a.width))); b = b.resize((900, round(900 * b.height / b.width))); im.paste(a, (150, 90), a); im.paste(b, (160, 480), b); im.save("ref/hands.png")
