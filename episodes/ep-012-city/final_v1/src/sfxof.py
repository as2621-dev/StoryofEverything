"""python -X utf8 sfxof.py c3 dirty [tablet ...]: the sounds of a scene, in seconds of the scene"""
import json, re, sys, pathlib
ch = sys.argv[1]; idx = pathlib.Path(ch, "proj/index.html").read_text(encoding="utf-8"); S = json.load(open(f"{ch}/proj/sfx.json", encoding="utf-8"))
for m in re.finditer(r'data-composition-id="([^"]+)"[^>]*data-start="([\d.]+)"[^>]*data-duration="([\d.]+)"', idx):
    n, a, d = m[1], float(m[2]), float(m[3])
    if n in sys.argv[2:]: print(f"== {n} {a:.2f}-{a + d:.2f}:", "; ".join(f"{s['t'] - a:.2f} {s['sfx']} {s.get('gain_db')} ({s['note']})" for s in S if a - 0.02 <= s["t"] < a + d - 0.01))
