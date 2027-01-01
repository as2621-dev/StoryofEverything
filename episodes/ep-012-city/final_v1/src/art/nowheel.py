"""uv run --no-project --with pillow --with numpy --with scipy python -X utf8 nowheel.py: the reaping machine without its painted wheel (reaper0.webp): the wheel in the film turns and is drawn by CITY.wheel; behind it the wooden box is closed with a piece of its own wood"""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; im = Image.open(O / "reaper.webp").convert("RGBA"); W, H = im.size; a = np.array(im); P = lambda L: [(x * W, y * H) for x, y in L]
cx, cy, r = 0.49 * W, 0.713 * H, 0.131 * W * 1.05; yy, xx = np.mgrid[0:H, 0:W]; hole = (xx - cx) ** 2 + (yy - cy) ** 2 < r * r
wood = im.crop((int(.275 * W), int(.545 * H), int(.352 * W), int(.64 * H))).convert("RGB"); tile = Image.new("RGB", (W, H)); w, h = wood.size
for j in range(H // h + 1):
    for i in range(W // w + 1): q = wood.transpose(Image.FLIP_LEFT_RIGHT) if i % 2 else wood; q = q.transpose(Image.FLIP_TOP_BOTTOM) if j % 2 else q; tile.paste(q, (i * w, j * h))
tile = tile.filter(ImageFilter.GaussianBlur(0.8)); m = Image.new("L", (W * 3, H * 3)); ImageDraw.Draw(m).polygon([(x * 3, y * 3) for x, y in P([(.335, .515), (.365, .50), (.40, .445), (.45, .405), (.50, .392), (.56, .405), (.60, .40), (.625, .45), (.637, .505), (.655, .505), (.668, .68), (.335, .725)])], fill=255); m = np.array(m.resize((W, H), Image.LANCZOS)) / 255.0
out = a.copy().astype(float); t = np.array(tile).astype(float); out[..., 3] = np.where(hole, 0, out[..., 3]); k = np.where(hole, m, 0); out[..., :3] = np.where(k[..., None] > 0, t * (1 - 0.10 * (yy / H)[..., None]), out[..., :3]); out[..., 3] = np.maximum(out[..., 3], k * 255)
q = Image.fromarray(out.clip(0, 255).astype("uint8")); d = ImageDraw.Draw(q); d.line(P([(.345, .518), (.655, .518)]), fill=(96, 58, 34, 255), width=2); d.line(P([(.34, .722), (.667, .682)]), fill=(80, 48, 30, 255), width=3); q.save(O / "reaper0.webp", quality=92, method=6); print(q.size)
