"""uv run --no-project --with pillow,numpy python -X utf8 motion.py c2: how much moves in each scene, from the frames of `node try.js shot c2 12` (mean change between neighbouring frames, and the share of the picture that changes)"""
import sys, pathlib, collections
import numpy as np
from PIL import Image
D = pathlib.Path(__file__).resolve().parent / "_snap/try" / sys.argv[1]; G = collections.OrderedDict()
for p in sorted(D.glob("*.jpg")): n = p.stem[4:].rsplit("-", 1)[0]; G.setdefault(n, []).append(np.asarray(Image.open(p).convert("L").resize((320, 180), Image.BILINEAR)).astype(float))
R = []
for n, L in G.items(): d = [np.abs(a - b) for a, b in zip(L, L[1:])]; R.append((n, np.mean([x.mean() for x in d]), np.mean([(x > 8).mean() for x in d]), min((x > 8).mean() for x in d)))
for n, m, s, lo in sorted(R, key=lambda r: r[2]): print(f"{n:10s} change {m:5.2f}  moving {s:5.1%}  calmest step {lo:5.1%}")
