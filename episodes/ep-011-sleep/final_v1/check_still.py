"""Where does the film stand still? For every scene: how much of the picture changes within half a second (share of blocks of 12 x 12 px at 192 x 108 that change by more than 6 of 255), and the longest stretch with almost no change.
Run in build_r1:  uv run --no-project --with numpy python -X utf8 ../final_v1/check_still.py <video> c0=0 [c1=102.6 ...]     (the numbers: where each part starts in the video, seconds)"""
import subprocess, sys
import numpy as np
sys.path.insert(0, ".")
from plan import P
from lib import LENG
v = sys.argv[1]; O = [(c, float(s)) for c, s in (a.split("=") for a in sys.argv[2:])]; w, h, F = 192, 108, 6
r = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vf", f"fps={F},scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout; a = np.frombuffer(r, np.uint8).reshape(-1, h, w).astype(np.int16)
d = np.abs(a[F // 2:] - a[:-F // 2]); b = d.reshape(len(d), h // 12, 12, w // 12, 12).max((2, 4)) > 6; m = b.mean((1, 2)); R = []
for c, o in O:
    S = P[c]
    for s, e in zip(S, [x["start"] for x in S[1:]] + [LENG[c]]):
        q = m[round((o + s["start"] + .6) * F):round((o + e) * F)]
        if len(q) < 3: continue
        best = run = at = 0
        for i, x in enumerate(q): run = run + 1 if x < .035 else 0; best, at = (run, i - run + 1) if run > best else (best, at)
        R.append((best / F, q.mean(), f"{c}/{s['id']}", e - s["start"], o + s["start"] + .6 + at / F))
R.sort(reverse=True); print("longest almost still stretch per scene (s) | mean share of the picture that moves | scene (length) | from, in the video")
for b_, q, n, L, t in R[:26]: print(f"{b_:5.1f}  {100 * q:4.1f} %  {n:16s} ({L:4.1f} s)  {t:7.1f}")
