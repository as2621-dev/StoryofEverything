"""The grain of rice, drawn in code (the picture model made a hooked sliver of glass of it): cut/rice.png
uv run --no-project --with skia-python --with numpy --with pillow python -X utf8 rice.py"""
import pathlib, numpy as np, skia
from PIL import Image
H = pathlib.Path(__file__).resolve().parent; W, Q, K = 740, 224, 2
s = skia.Surface(W * K, Q * K); c = s.getCanvas(); c.clear(0); c.scale(K, K)
def path(d): return skia.ParsePath.FromSVGString(d) if hasattr(skia, "ParsePath") else skia.Path.MakeFromSVGString(d)
def curve(p, cs, close=True):
    q = skia.Path(); q.moveTo(*p)
    for a in cs: q.cubicTo(*a)
    if close: q.close()
    return q
G = curve((17, 114), [(20, 76, 140, 27, 330, 19), (500, 12, 640, 42, 704, 100), (714, 111, 706, 119, 692, 120), (668, 122, 652, 132, 638, 148), (572, 196, 410, 208, 280, 202), (140, 197, 18, 158, 17, 114)])
col = lambda h, a=255: skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)
c.drawPath(G, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 14), (0, 208)], [col("#FFFFFF"), col("#F8F5EC"), col("#E3DCCA")], [0, .52, 1])))
c.save(); c.clipPath(G, True)
c.drawPath(curve((10, 150), [(120, 196, 420, 196, 740, 120), (740, 240, 400, 250, 0, 240), (0, 220, 0, 180, 10, 150)]), skia.Paint(AntiAlias=True, Color=col("#C9BFA5", 120), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
c.drawPath(curve((70, 104), [(150, 56, 330, 40, 560, 58), (600, 62, 600, 74, 556, 74), (360, 66, 180, 84, 96, 122), (74, 130, 56, 116, 70, 104)]), skia.Paint(AntiAlias=True, Color=col("#FFFFFF", 235), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)))
for y, a in ((0, 90), (30, 110), (60, 90)): c.drawPath(curve((44, 122 + y * .6), [(200, 84 + y, 470, 80 + y, 640, 108 + y * .4)], False), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=col("#CFC6B0", a)))
c.restore(); c.drawPath(G, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.6, Color=col("#BDB399", 210)))
a = np.asarray(s.makeImageSnapshot().convert(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType) if hasattr(skia.Image, "convert") else s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32)
r = np.random.default_rng(5); n = r.normal(0, 1, a.shape[:2]); a[..., :3] += (n * 2.2)[..., None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA").resize((W, Q), Image.LANCZOS); im = im.crop(im.getbbox()); im.save(H / "cut" / "rice.png"); print("rice", im.size)
g = Image.new("RGB", (W * 2, Q * 2), (200, 160, 100)); g.paste(im.resize((im.width * 2, im.height * 2)), (0, 0), im.resize((im.width * 2, im.height * 2))); g.save("C:/Users/ash/AppData/Local/Temp/trade9/rice.png")
