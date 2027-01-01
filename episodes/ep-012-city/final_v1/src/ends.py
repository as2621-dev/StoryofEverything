"""uv run --no-project --with pillow python -X utf8 ends.py out_prefix c1 c2 ...: one photo of every scene just before it ends, from the rendered parts, 30 on a page"""
import pathlib, re, subprocess, sys, io
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parent; D = pathlib.Path("C:/Users/ash/_ep012_work/parts"); f = ImageFont.truetype("arial.ttf", 15); L = []
for c in sys.argv[2:]:
    s = (R / c / "proj/index.html").read_text(encoding="utf-8"); S = [(m[1], float(m[2]), float(m[3])) for m in re.finditer(r'data-composition-id="([^"]+)" data-composition-src[^>]*data-start="([\d.]+)"[^>]*data-duration="([\d.]+)"', s)]
    for k, (n, a, d) in enumerate(S):
        t = (S[k + 1][1] if k + 1 < len(S) else a + d) - .12; b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(D / f"{c}.mp4"), "-frames:v", "1", "-vf", "scale=400:225", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        im = Image.open(io.BytesIO(b)).convert("RGB"); g = ImageDraw.Draw(im); g.rectangle([0, 207, 10 + 8 * len(c + n), 225], fill="black"); g.text((3, 208), f"{c} {n}", fill="yellow", font=f); L.append(im)
for p in range(0, len(L), 30):
    q = L[p:p + 30]; o = Image.new("RGB", (2000, 225 * -(-len(q) // 5))); [o.paste(i, (k % 5 * 400, k // 5 * 225)) for k, i in enumerate(q)]; o.save(f"{sys.argv[1]}{p // 30 + 1}.jpg", quality=88); print(f"{sys.argv[1]}{p // 30 + 1}.jpg", o.size)
