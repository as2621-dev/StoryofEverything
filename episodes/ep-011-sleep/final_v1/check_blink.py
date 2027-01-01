"""blink.py video [thr]: parts of the picture that change for 1-5 frames and then are back as they were (a stale picture from another render worker, a flicker).
Works on 12 x 12 px blocks at 192 x 108, so a strip or a label is enough. Wing beats show too; they come as a few blocks round the bird."""
import subprocess, sys
import numpy as np
from collections import defaultdict
v = sys.argv[1]; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 14; w, h, B = 192, 108, 12
r = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vf", f"scale={w}:{h}:flags=area,format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
a = np.frombuffer(r, np.uint8).reshape(-1, h, w, 3).astype(np.int16); n = len(a)
blk = lambda x: np.abs(x).mean(3).reshape(-1, h // B, B, w // B, B).mean((2, 4))
D = blk(np.diff(a, axis=0).astype(np.float32)); hits = defaultdict(lambda: np.zeros((h // B, w // B), bool))
for k in range(1, 6):
    back = blk((a[k + 1:] - a[:-k - 1]).astype(np.float32)) if n > k + 1 else np.zeros((0, h // B, w // B))
    for i in range(len(back)):                       # frame i, then k odd frames i+1..i+k, then i+k+1 like i again
        q = (D[i] > thr) & (D[i + k] > thr) & (back[i] < 0.25 * np.minimum(D[i], D[i + k]))
        if q.any(): hits[(i + 1, k)] |= q
out = sorted((i, k, int(q.sum()), int(np.nonzero(q)[1].mean() * B * 10 + 60), int(np.nonzero(q)[0].mean() * B * 10 + 60), float(D[i - 1][q].max())) for (i, k), q in hits.items())
print(v, n, "frames;", len(out), "blinks; those of 2 blocks or more:")
for i, k, c, x, y, m in out:
    if c >= 2: print(f"   {i / 30:8.3f}s  {k} frame(s)  {c:3d} blocks  round ({x},{y})  change {m:.0f}")
