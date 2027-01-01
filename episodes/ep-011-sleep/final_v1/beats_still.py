"""Like check_beats.py, but without a render: one still shortly after every word that a scene waits for, straight from the built scenes (build_r1/still.js). Scenes without such a word get one still in their middle.
Run in build_r1 after build.py:  python -X utf8 ../final_v1/beats_still.py <part> <out prefix> [delay .5] [per sheet 30] [cols 5] [width 480] [only scene,scene]"""
import pathlib, re, subprocess, sys
sys.path.insert(0, ".")
from lib import EPW
from plan import P
c, out = sys.argv[1:3]; a = sys.argv[3:]; dl = float(a[0]) if a else .5; per = int(a[1]) if len(a) > 1 else 30; cols = a[2] if len(a) > 2 else "5"; W = a[3] if len(a) > 3 else "480"; only = a[4].split(",") if len(a) > 4 else None
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())


def at(p, s, nth):
    L = EPW.get(p) or []; q = [n(x) for x in s.split() if n(x)]; k = [n(x[0]) for x in L]; f = 0
    for i in range(len(k) - len(q) + 1):
        if k[i:i + len(q)] == q:
            f += 1
            if f == nth: return L[i][1]


S = P[c]; end = [s["start"] for s in S[1:]] + [None]; jobs = []; lab = []
for s, e in zip(S, end):
    i = s["id"]
    if only and i not in only: continue
    f = pathlib.Path(c) / f"{i}.js"; t = f.read_text(encoding="utf-8") if f.exists() else ""; e = e or s["start"] + 4
    B = sorted({(round(x + dl, 2), w) for m in re.finditer(r'\bW\((\d+), ?"([^"]+)"(?:, ?(\d+))?\)', t) for w in [m[2]] for x in [at(int(m[1]), m[2], int(m[3] or 1))] if x is not None and s["start"] <= x + dl <= e + .2}); K = []
    for x, w in B:
        if K and x - K[-1][0] < .45: K[-1] = (K[-1][0], K[-1][1] + " / " + w); continue
        K.append((x, w))
    if not K: K = [(round((s["start"] + e) / 2, 2), "middle")]
    jobs += [(i, x) for x, _ in K]; lab += [f"{i} {x:.2f} {w}" for x, w in K]
for k in range(0, len(jobs), per):
    q = {}
    for i, x in jobs[k:k + per]: q.setdefault(i, []).append(f"{x}")
    r = subprocess.run(["node", "still.js", f"{out}{k // per + 1}.png", cols, W] + [f"{c}/{i}@{','.join(v)}" for i, v in q.items()], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(f"{out}{k // per + 1}.png", len(jobs[k:k + per]), "stills", "\n".join(x for x in (r.stdout + r.stderr).splitlines() if "ERROR" in x or "Error" in x)[:1500])
print(" | ".join(lab))
