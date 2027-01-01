"""The sleeping rhino without its cloth, and the cloth alone, so that the doctors lay it over the eyes on the words "they cover its eyes": build_r1/shared/assets/h8/rhino-sleep.webp -> rhino-bare.webp, rhino-cloth.webp
(same size: one laid on the other gives the first picture again).      uv run --no-project --with pillow --with numpy --with scipy python -X utf8 bare.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from cut1 import OUT, sizes
im = Image.open(OUT / "rhino-sleep.webp").convert("RGBA"); a = np.asarray(im).astype(np.float32); r, g, b, al = [a[..., i] for i in range(4)]; H, W = al.shape
m = (b > r + 9) & (b > 120) & (al > 60); m[:, 440:] = False; m[:520] = False; lab, n = nd.label(nd.binary_dilation(m, iterations=2)); big = np.argmax(nd.sum(m, lab, range(1, n + 1))) + 1; m &= lab == big; m = nd.binary_fill_holes(nd.binary_closing(m, iterations=3))
ys, xs = np.where(m); print("cloth", xs.min(), ys.min(), xs.max(), ys.max())
w = np.clip(nd.gaussian_filter(nd.binary_dilation(m, iterations=4).astype(np.float32), 1.3) * 1.15, 0, 1)  # with the thin dark edge under the cloth
# the skin under the cloth: a piece of the back, mirrored, in the grey of the cheek
p = a[470:600, 480:600, :3]; t = np.concatenate([np.concatenate([p, p[:, ::-1]], 1), np.concatenate([p[::-1], p[::-1, ::-1]], 1)], 0); t = np.tile(t, (H // t.shape[0] + 1, W // t.shape[1] + 1, 1))[:H, :W]; ring = nd.binary_dilation(m, iterations=14) & ~nd.binary_dilation(m, iterations=6) & (al > 200) & (np.abs(r - b) < 14) & (r > 118) & (r < 172)
want = np.median(a[ring][:, :3], 0); t = t - np.median(p.reshape(-1, 3), 0) + want; print("skin", want.round())
f = a.copy(); f[..., :3] = a[..., :3] * (1 - w[..., None]) + t * w[..., None]; bare = Image.fromarray(f.round().clip(0, 255).astype("uint8"), "RGBA")
# lines in the hand of the drawing: the jaw, the closed eye, two folds
k = 4; ov = Image.new("RGBA", (W * k, H * k), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
def curve(P, wd, c):
    P = np.array(P, float); q = [((1 - u) ** 2 * P[0] + 2 * u * (1 - u) * P[1] + u * u * P[2]) * k for u in np.linspace(0, 1, 500)]
    for i, (x, y) in enumerate(q): s = wd * k / 2 * (.35 + .65 * np.sin(np.pi * (i / 499) ** .8)); d.ellipse([x - s, y - s, x + s, y + s], fill=c)
D = (72, 73, 76, 255); L = (112, 113, 113, 255)
curve([(352, 556), (366, 640), (333, 722)], 5, (104, 105, 106, 255)); curve([(214, 634), (236, 654), (262, 630)], 5.5, D)
for x, y, dx, dy in ((224, 643, -6, 8), (237, 646, -1, 9), (250, 642, 5, 8)): d.line([x * k, y * k, (x + dx) * k, (y + dy) * k], fill=D, width=int(2.4 * k))
curve([(206, 616), (236, 602), (268, 612)], 2.6, L); curve([(276, 652), (292, 640), (290, 622)], 2.6, L)
ov = ov.resize((W, H), Image.LANCZOS); o = np.asarray(ov).astype(np.float32); keep = np.asarray(bare)[..., 3:] / 255; o[..., 3:] *= keep; bare.alpha_composite(Image.fromarray(o.round().astype("uint8"), "RGBA")); bare.save(OUT / "rhino-bare.webp", quality=93, method=4)
c = a.copy(); c[..., 3] = al * w; Image.fromarray(c.round().clip(0, 255).astype("uint8"), "RGBA").save(OUT / "rhino-cloth.webp", quality=93, method=4); sizes()
s = Image.new("RGB", (W * 2, H), (214, 200, 160)); s.paste(bare, (0, 0), bare); B = bare.copy(); cl = Image.open(OUT / "rhino-cloth.webp"); B.alpha_composite(cl); s.paste(B, (W, 0), B); s.crop((0, 200, W * 2, H)).save("C:/Users/ash/AppData/Local/Temp/ep8w/look/bare.png"); s.crop((0, 380, 460, H)).resize((1380, 1365), Image.LANCZOS).save("C:/Users/ash/AppData/Local/Temp/ep8w/look/bare2.png")
