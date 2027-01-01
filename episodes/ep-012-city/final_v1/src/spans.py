"""python -X utf8 spans.py c0 [scene ...]: from when to when each scene runs in its part (seconds)"""
import re, sys, pathlib
i = pathlib.Path(sys.argv[1], "proj/index.html").read_text(encoding="utf-8"); L = [(m[1], float(m[2]), float(m[3])) for m in re.finditer(r'data-composition-id="([^"]+)" data-composition-src[^>]*data-start="([\d.]+)"[^>]*data-duration="([\d.]+)"', i)]
print("; ".join(f"{n} {a:.2f}-{a + d:.2f}" for n, a, d in L if len(sys.argv) < 3 or n in sys.argv[2:]))
