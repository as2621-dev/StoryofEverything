"""uv run --no-project --with pillow --with numpy python -X utf8 sealsigns.py: the signs on the seal. The drawing model wrote something like letters; here are signs of the kind that stand on the real seals of Mohenjo-daro (jar, fish, strokes, wheel, man, comb), cut into the same stone. The picture before: raw/_cutold/seal.webp"""
import pathlib, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
H = pathlib.Path(__file__).resolve().parent; O = H.parent / "shared/assets/city/seal.webp"; B = H / "raw/_cutold/seal.webp"; B.parent.mkdir(exist_ok=True); B.exists() or shutil.copy(O, B)
im = Image.open(B).convert("RGBA"); W, h = im.size; K = 4
box = (int(.11 * W), int(.085 * h), int(.89 * W), int(.288 * h))  # stone of its own is laid over the old signs
strip = im.crop((box[0], int(.905 * h), box[2], int(.975 * h))); q = Image.new("RGBA", (box[2] - box[0], box[3] - box[1])); y = 0; k = 0
while y < q.height: q.paste(strip if k % 2 else strip.transpose(Image.FLIP_TOP_BOTTOM), (0, y)); y += strip.height; k += 1
m = Image.new("L", q.size, 0); ImageDraw.Draw(m).rectangle((5, 5, q.width - 6, q.height - 6), fill=255); im.paste(q, box[:2], m.filter(ImageFilter.GaussianBlur(3)))
L = Image.new("L", (W * K, h * K)); d = ImageDraw.Draw(L); w = round(.0155 * W * K); cy = .178 * h * K; u = .052 * h * K
def P(cx, pts, close=False): p = [(cx + x * u, cy + y * u) for x, y in pts]; p = p + [p[0]] if close else p; d.line(p, fill=255, width=w, joint="curve"); [d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=255) for x, y in p]
def C(cx, x, y, rx, ry): d.ellipse((cx + (x - rx) * u, cy + (y - ry) * u, cx + (x + rx) * u, cy + (y + ry) * u), outline=255, width=w)
X = [(.165 + .134 * i) * W * K for i in range(6)]
P(X[0], [(-.62, -.95), (-.62, .55), (-.35, .9), (.35, .9), (.62, .55), (.62, -.95)]); P(X[0], [(-.95, -.95), (-.62, -.95)]); P(X[0], [(.95, -.95), (.62, -.95)])  # a jar with two handles
t = np.linspace(0, np.pi, 24); up = [(-.62 * np.sin(a) , -.95 + 1.35 * (a / np.pi)) for a in t]; P(X[1], up + [(.45, .95)]); P(X[1], [(-x, y) for x, y in up] + [(-.45, .95)]); P(X[1], [(-.3, -.1), (.3, -.1)])  # a fish
for x in (-.55, 0, .55): P(X[2], [(x, -.75), (x, .75)])  # three strokes
C(X[3], 0, 0, .78, .95); P(X[3], [(0, -.9), (0, .9)]); P(X[3], [(-.7, -.42), (.7, .42)]); P(X[3], [(-.7, .42), (.7, -.42)])  # a wheel
C(X[4], 0, -.78, .24, .24); P(X[4], [(0, -.5), (0, .28)]); P(X[4], [(-.62, .05), (0, -.3), (.62, .05)]); P(X[4], [(-.45, .95), (0, .28), (.45, .95)])  # a man
P(X[5], [(-.6, .9), (-.6, -.8), (.6, -.8), (.6, .9)]); [P(X[5], [(x, -.8), (x, .35)]) for x in (-.2, .2)]  # a comb
L = L.resize((W, h), Image.LANCZOS); a = np.array(im).astype(float); g = np.array(L) / 255.0; li = np.array(L.transform(L.size, Image.AFFINE, (1, 0, -1.3, 0, 1, -1.6))) / 255.0
a[..., :3] = a[..., :3] * (1 - np.clip(li - g, 0, 1)[..., None] * .5) + 250 * np.clip(li - g, 0, 1)[..., None] * .5; a[..., :3] = a[..., :3] * (1 - g[..., None]) + np.array([58, 66, 68]) * g[..., None]
Image.fromarray(a.clip(0, 255).astype("uint8")).save(O, quality=93, method=6); print(W, h)
