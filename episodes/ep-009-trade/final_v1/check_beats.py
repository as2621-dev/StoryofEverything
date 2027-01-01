"""beats.py <part> <video> <out prefix> [delay .4] [per sheet 48] [cols 6] [width 400]: one frame shortly after every word that a scene of the part waits for (the w("...") calls in its files), with the word written over it.
Run in build_r1: uv run --no-project --with pillow python -X utf8 ../final_v1/check_beats.py c2 c2/proj/chapter.mp4 out"""
import os, pathlib, re, subprocess, sys, io
sys.path.insert(0, ".")
from lib9 import EPW
from PIL import Image, ImageDraw, ImageFont
c, v, out = sys.argv[1:4]; dl = float(sys.argv[4]) if len(sys.argv) > 4 else .4; per = int(sys.argv[5]) if len(sys.argv) > 5 else 48; cols = int(sys.argv[6]) if len(sys.argv) > 6 else 6; W = int(sys.argv[7]) if len(sys.argv) > 7 else 400
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); B = []
def at(p, s):
    L = EPW.get(p) or []; q = [n(x) for x in s.split() if n(x)]; k = [n(x[0]) for x in L]
    for i in range(len(k) - len(q) + 1):
        if k[i:i + len(q)] == q or (k[i:i + len(q) - 1] == q[:-1] and k[i + len(q) - 1].startswith(q[-1])): return L[i][1]
for f in sorted(pathlib.Path(c).glob("*.js")):
    t = f.read_text(encoding="utf-8"); d = {m[1]: int(m[2]) for m in re.finditer(r"\b(\w+) = \((?:s|x|q)\) => W\((\d+), (?:s|x|q)\)", t)}
    for m in re.finditer(r'\bW\((\d+), "([^"]+)"', t): B.append((at(int(m[1]), m[2]), f.stem, m[2]))
    for k, p in d.items():
        for m in re.finditer(r'\b' + k + r'\("([^"]+)"', t): B.append((at(p, m[1]), f.stem, m[1]))
bad = [b for b in B if b[0] is None]; B = sorted({(round(b[0], 2), b[1], b[2]) for b in B if b[0] is not None}); L = []
for b in B:
    if L and b[0] - L[-1][0] < .3: L[-1] = (L[-1][0], L[-1][1], L[-1][2] + " / " + b[2]); continue
    L.append(b)
print(c, len(B), "beats,", len(L), "frames; not found:", [(b[1], b[2]) for b in bad][:12])
H = round(W * 9 / 16); F = ImageFont.truetype("arial.ttf", 15)
for s in range(0, len(L), per):
    q = L[s:s + per]; im = Image.new("RGB", (cols * W, -(-len(q) // cols) * (H + 20)), "black"); dr = ImageDraw.Draw(im)
    for i, b in enumerate(q):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{b[0] + dl:.3f}", "-i", v, "-frames:v", "1", "-vf", f"scale={W}:-1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        x, y = (i % cols) * W, (i // cols) * (H + 20)
        if r: im.paste(Image.open(io.BytesIO(r)), (x, y + 20))
        dr.text((x + 3, y + 1), f"{b[0]:.1f} {b[1]}: {b[2]}"[:58], fill="#FFD27A", font=F)
    im.save(f"{out}{s // per + 1}.png"); print(f"{out}{s // per + 1}.png", len(q))
