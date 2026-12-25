"""python -X utf8 tools/m.py c4 eastern 98 104 [step]   new time -> old time of a span;  -r: old -> new"""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[1]; rev = "-r" in sys.argv; a = [x for x in sys.argv[1:] if x != "-r"]; k = json.loads((R / a[0] / "proj" / "maps.json").read_text())[a[1]]
if rev: k = [[o, n] for n, o in k]
def f(x):
    for p, q in zip(k, k[1:]):
        if x <= q[0]: return p[1] + (q[1] - p[1]) * ((x - p[0]) / (q[0] - p[0]) if q[0] > p[0] else 0)
    return k[-1][1]
t, e, s = float(a[2]), float(a[3]), float(a[4]) if len(a) > 4 else .5
while t <= e + 1e-6: print(f"{t:.2f}->{f(t):.2f}", end="  "); t += s
print()
