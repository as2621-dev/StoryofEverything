"""Compares the pictures of merge_check.js: uv run --no-project --with pillow --with numpy python -X utf8 merge_check.py m1 [m2]. Things that sway all the time stand a little differently (their
swing counts from the start of the project), so only larger differences are listed: the share of pixels that differ by more than 40 of 255."""
import pathlib, sys, tempfile
import numpy as np
from PIL import Image
for g in sys.argv[1:]:
    D = pathlib.Path(tempfile.gettempdir()) / "slp/merge" / g; R = []
    for a in sorted(D.glob("*_a.png")):
        x, y = (np.asarray(Image.open(p).convert("RGB")).astype(int) for p in (a, a.with_name(a.name.replace("_a.png", "_b.png")))); d = np.abs(x - y).max(-1); R.append((round(100 * float((d > 40).mean()), 2), round(float(d.mean()), 2), a.name[:-6]))
    R.sort(reverse=True); print(g, len(R), "pairs; above 1 %:", sum(r[0] > 1 for r in R)); print("   ", " | ".join(f"{n} {p} %" for p, _, n in R[:24]))
