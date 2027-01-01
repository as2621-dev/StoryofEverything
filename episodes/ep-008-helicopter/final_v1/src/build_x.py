"""python -X utf8 build_x.py [c5 c6]      One extra part, cx: the parts named (none: c6) and behind them the changed seconds of the other parts, so that all of it needs only ONE turn at the renderer (many films wait for it).
SPANS: part, from, to (seconds of that part). Every scene that can be seen in a span is taken over as it is: same html, same words, same clock; only its place on the big timeline is new. Earlier groups lie above
later ones, so a scene that began before its span waits unseen below. Writes cx/proj and cx/map.json [{part, frame, n, at}]; ../final_v1/assemble.py cuts the film together from it. Run build.py first."""
import json, math, shutil, subprocess, sys
from lib8 import EPW, FPS, LENG, PLAN, R, TL, CH
from plan8 import P
SPANS = [("c0", 27.7, 31.5), ("c0", 37.7, 40.1), ("c1", 4.0, 9.4), ("c1", 19.4, 23.6), ("c1", 74.8, LENG["c1"]), ("c2", 4.0, 6.4), ("c2", 92.5, 96.6), ("c2", 171.0, LENG["c2"]),
         ("c3", 24.1, 26.2), ("c3", 41.3, 46.2), ("c3", 66.2, 69.7), ("c3", 99.7, 103.7), ("c4", 29.4, 32.8), ("c4", 34.5, 39.4), ("c4", 47.3, 49.4), ("c4", 52.9, 58.9), ("c4", 67.9, 70.1), ("c4", 96.1, 101.95)]
FR = {c["id"]: c["frames"] for c in PLAN}; GAP = 4; X = R / "cx" / "proj"; HOST = {}; FULL = sys.argv[1:] or ["c6"]
for ch, L in P.items():
    for n, h in enumerate(L):
        nx = L[n + 1] if n + 1 < len(L) else None; a = max(0.0, h["start"]); b = min(LENG[ch], nx["start"] + (nx["wipe"] or 0) + .1) if nx else LENG[ch]; HOST[ch, h["id"]] = [round(a, 4), round(b, 4), h["wipe"] if a > 0 and not h["own"] else 0]  # as in lib8.build
if X.exists(): shutil.rmtree(X / "compositions", ignore_errors=True)
(X / "compositions").mkdir(parents=True, exist_ok=True)
if not (X / "assets").exists(): subprocess.run(["cmd", "/c", "mklink", "/J", str(X / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
for f in ("package.json", "hyperframes.json"): shutil.copy(R / "proj_base" / f, X / f)
(X / "meta.json").write_text(json.dumps({"id": "ep008-v1-cx", "name": "ep008-v1-cx"}), encoding="utf-8")
at, divs, MAP, used = 0, [], [], {}
for g, (ch, s, e) in enumerate([(c, 0, LENG[c]) for c in FULL] + SPANS):
    f0, f1 = math.floor(s * FPS + 1e-6), min(FR[ch], math.ceil(e * FPS - 1e-6)); s0, s1 = f0 / FPS, f1 / FPS; MAP.append(dict(part=ch, frame=f0, n=f1 - f0, at=at)); z = 2000 - 40 * g; names = []
    for h in P[ch]:
        a, b, w = HOST[ch, h["id"]]
        if a >= s1 or b <= s0: continue
        i = h["id"]
        while i in used: i += "x"  # the same scene in two spans: a second copy under another name
        used[i] = (ch, h["id"]); names.append(i); start = at / FPS + a - s0; end = at / FPS + min(b, s1 + 2 / FPS) - s0; z += 1; assert start > -1e-6, (ch, h["id"], start)
        divs.append(f'      <div id="{i}" data-composition-id="{i}" data-composition-src="compositions/{i}.html"\n        data-start="{round(max(0, start), 4)}" data-duration="{round(end - max(0, start), 4)}" data-track-index="{len(divs) + 1}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {z}"></div>')
        t = (R / ch / "proj/compositions" / f"{h['id']}.html").read_text(encoding="utf-8").replace(f'data-composition-id="{h["id"]}"', f'data-composition-id="{i}"').replace(f'const PART = "{h["id"]}"', f'const PART = "{i}"'); k = "    (function () {\n"; assert t.count(k) == 1; assert f'const PART = "{i}"' in t and f'data-composition-id="{i}"' in t; (X / "compositions" / f"{i}.html").write_text(t.replace(k, k + f'      window.EPP = "{ch}";\n'), encoding="utf-8")
    print(f"  {ch} {s0:7.2f} - {s1:7.2f}  at {at / FPS:7.2f}  {f1 - f0:5d} frames  {' '.join(names)}"); at += f1 - f0 + GAP
n = at - GAP + 2; EPH = {i: HOST[c] for i, c in used.items()}; txt = (R / "c6/proj/index.html").read_text(encoding="utf-8"); i, j = txt.index("    <script>window.EPW"), txt.index("  </head>"); k, m = txt.index('    <div id="root"'), txt.index("    </div>\n    <script>")
js = lambda o: json.dumps(o, separators=(",", ":"), ensure_ascii=False)
txt = txt[:i] + f'    <script>window.EPW = {js({p["index"]: EPW[p["index"]] for p in TL})}; window.EPH = {json.dumps(EPH)}; window.EPD = {round(n / FPS, 4)}; window.EPC0 = {round(LENG["c0"], 4)}; window.EPP = "c6";</script>\n' + txt[j:k] + f'    <div id="root" data-composition-id="main" data-start="0" data-duration="{round((n - 0.5) / FPS, 4)}" data-width="1920" data-height="1080">\n' + "\n".join(divs) + "\n" + txt[m:]
(X / "index.html").write_text(txt, encoding="utf-8", newline="\n"); (R / "cx/map.json").write_text(json.dumps(MAP, indent=1), encoding="utf-8"); print(f"  cx {n} frames, {n / FPS:.1f} s, {len(divs)} scenes, {sum(q['n'] for q in MAP[len(FULL):])} of them for the other parts")
