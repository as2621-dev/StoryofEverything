"""Snapshot chapter frames into one contact sheet: python -X utf8 snap.py c0 1.5,4.2,... out.png [cols] [width]"""
import pathlib, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).parent; ch, at, out = sys.argv[1:4]; cols = int(sys.argv[4]) if len(sys.argv) > 4 else 3; w = int(sys.argv[5]) if len(sys.argv) > 5 else 640
P, D = R / ch / "proj", pathlib.Path(tempfile.mkdtemp(prefix=ch + "-", dir=pathlib.Path(tempfile.gettempdir()) / "ep8w" / "snap"))  # on drive C: E is nearly full
r = subprocess.run(f'npx --yes hyperframes@0.9.59 snapshot --no-end --at {at} -o "{D}" .', cwd=P, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
fs = sorted(D.rglob("*.png"), key=lambda p: p.stat().st_mtime)
if not fs: print(r.stdout[-3000:], r.stderr[-3000:]); sys.exit(1)
fs = [f for f in sorted(D.rglob("*.png")) if "sheet" not in f.name and "contact" not in f.name]
ts = at.split(","); h = round(w * 9 / 16); font = ImageFont.truetype("arial.ttf", 20)
sh = Image.new("RGB", (cols * w, -(-len(fs) // cols) * h), "black")
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); lab = ts[i] if i < len(ts) else f.stem; d.rectangle([0, h - 26, 12 + 11 * len(lab), h], fill="black"); d.text((5, h - 24), lab, fill="yellow", font=font); sh.paste(im, ((i % cols) * w, (i // cols) * h))
sh.save(out); print(len(fs), "frames ->", out, sh.size, [f.name for f in fs[:3]])
for l in (r.stdout + r.stderr).splitlines():
    if any(k in l.lower() for k in ("error", "fail", "exception", "undefined", "404")): print("LOG", l[:300])
