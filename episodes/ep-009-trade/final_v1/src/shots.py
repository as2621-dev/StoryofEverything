"""python -X utf8 shots.py c2 [n]: times for snap.sh, n in every scene (default 2: at 38% and 88%), 12 on a line"""
import re, subprocess, sys
ch = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 2; F = {1: [.6], 2: [.38, .88], 3: [.22, .55, .9]}[n]
r = subprocess.run([sys.executable, "-X", "utf8", "build.py", ch], capture_output=True, text=True, encoding="utf-8").stdout
T = [(m[1], float(m[2]), float(m[3])) for m in re.finditer(r"^\s*c\d (\S+)\s+([\d.]+) -\s+([\d.]+)", r, re.M)]
L = [(s, round(a + .5 * (i > 0) + (b - a - .5 * (i > 0)) * f, 2)) for i, (s, a, b) in enumerate(T) for f in F]
for k in range(0, len(L), 12): print(",".join(str(x[1]) for x in L[k:k + 12]), "|", " ".join(x[0] for x in L[k:k + 12]))
