"""The whole part at a glance, straight from the built scenes (no render): one still every <step> seconds, 30 on a sheet.
Run in build_r1 after build.py:  python -X utf8 ../final_v1/overview.py c0 <out prefix> [step 4] [offset 1.3]"""
import pathlib, subprocess, sys
sys.path.insert(0, ".")
from plan import P
c, out = sys.argv[1:3]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 4; off = float(sys.argv[4]) if len(sys.argv) > 4 else 1.3
S = P[c]; T = [s["start"] for s in S]; D = float(__import__("re").search(r'data-duration="([\d.]+)"', pathlib.Path(c, "proj/index.html").read_text(encoding="utf-8"))[1]); J = []; t = off
while t < D: J.append(([s["id"] for s in S if s["start"] <= t][-1], round(t, 2))); t += step
for k in range(0, len(J), 30):
    q = {}
    for i, x in J[k:k + 30]: q.setdefault(i, []).append(str(x))
    r = subprocess.run(["node", "still.js", f"{out}{k // 30 + 1}.png", "6", "320"] + [f"{c}/{i}@{','.join(v)}" for i, v in q.items()], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(f"{out}{k // 30 + 1}.png", len(J[k:k + 30]), "stills", "\n".join(x for x in (r.stdout + r.stderr).splitlines() if "ERROR" in x)[:800], flush=True)
