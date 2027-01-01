"""flash.py <video> [start] [length]: general flashes as WCAG 2.3.1 / ITU-R BT.1702 count them: pairs of opposite changes of relative luminance of 10% or more
(the darker one below 0.80) on more than a quarter of the picture; more than three flashes inside one second is a risk."""
import subprocess, sys
import numpy as np
v = sys.argv[1]; pre = ["-ss", sys.argv[2], "-t", sys.argv[3]] if len(sys.argv) > 3 else []; off = float(sys.argv[2]) if pre else 0
w, h = 64, 36; W = 0.2126, 0.7152, 0.0722
p = subprocess.Popen(["ffmpeg", "-v", "error", *pre, "-i", v, "-vf", f"scale={w}:{h}:flags=area,format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
a = np.frombuffer(p.stdout.read(), np.uint8).reshape(-1, h, w, 3) / 255.0
L = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ np.array(W); n = len(L)
ref = L[0].copy(); sgn = np.zeros((h, w), int); ev = []            # per cell: last extreme, direction of the last counted change
for i in range(1, n):
    up, dn = L[i] - ref >= .1, ref - L[i] >= .1; ok = np.minimum(L[i], ref) < .8
    nu, nd = up & ok & (sgn != 1), dn & ok & (sgn != -1)
    for q, s in ((nu, 1), (nd, -1)):
        if q.mean() > .25: ev.append((off + i / 30, s, float(q.mean())))
    sgn = np.where(nu, 1, np.where(nd, -1, sgn))
    ref = np.where(up | dn, L[i], np.where(sgn == 1, np.maximum(ref, L[i]), np.where(sgn == -1, np.minimum(ref, L[i]), ref)))
print(v, n, "frames;", len(ev), "large changes")
t = [e[0] for e in ev]; worst = max(((sum(1 for x in t if s <= x < s + 1), s) for s in t), default=(0, 0))
print("most large changes in one second:", worst[0], f"(= {worst[0] / 2:.1f} flashes) at {worst[1]:.2f}s;", "RISK" if worst[0] > 6 else "ok")
if pre:
    for x in ev: print(f"   {x[0]:8.3f}s {'up  ' if x[1] > 0 else 'down'} {x[2] * 100:3.0f}% of the picture")
    print("mean luminance per frame:", " ".join(f"{x:.2f}" for x in L.mean((1, 2))))
