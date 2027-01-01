"""Counts leftover green in the cut-outs:  uv run --no-project --with pillow --with numpy python -X utf8 green.py"""
import pathlib
import numpy as np
from PIL import Image
S = pathlib.Path(__file__).resolve().parent.parent / "build_r1/shared/assets/s"
R = []
for f in sorted(S.glob("*.webp")):
    a = np.asarray(Image.open(f).convert("RGBA")).astype(int); r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    m = (al > 60) & (g - np.maximum(r, b) > 26); R.append((int(m.sum()), f.stem, [int(v) for v in (np.argwhere(m).mean(0)[::-1] if m.any() else (0, 0))]))
for n, s, c in sorted(R, reverse=True)[:45]: print(f"{s:16s} {n:6d} px around {c}")
