"""The test bench: one drawing or scene by itself.  python -X utf8 tst.py <file.js> <seconds, seconds, ...> <out.png> [cols] [width] [theme]
The file is a scene like those of the film; it runs from 0 to 20 s and has no words of its own (GPS.W works on the film's words when final_v1/film exists: give the part as EPP in the first line: // part c1)."""
import json, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent; src, at, out = sys.argv[1:4]; rest = sys.argv[4:]; P = R / "tst" / "proj"; (P / "compositions").mkdir(parents=True, exist_ok=True)
if not (P / "assets").exists(): subprocess.run(["cmd", "/c", "mklink", "/J", str(P / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
for f in ("package.json", "hyperframes.json"): (P / f).write_text((R / "proj_base" / f).read_text(encoding="utf-8"), encoding="utf-8")
(P / "meta.json").write_text('{"id": "tst", "name": "tst"}', encoding="utf-8")
PRE = 'const PART = "tst", { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4, { W, WE } = GPS, { RED, BLUE } = COLD, M = MAPS, [A, B] = window.EPH[PART];\n'
js = pathlib.Path(src).read_text(encoding="utf-8"); (P / "compositions/tst.html").write_text((R / "head.html.txt").read_text(encoding="utf-8").replace("@ID@", "tst") + "  <script>\n    (function () {\n" + PRE + js + "\n    })();\n  </script>\n</template>\n", encoding="utf-8")
chk = subprocess.run(["node", str(R / "check_syntax.js"), (P / "compositions/tst.html").as_posix()], capture_output=True, text=True)
if chk.returncode: raise SystemExit("SYNTAX " + chk.stdout + chk.stderr[:400])
(P / "index.html").write_text('''<!doctype html><html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" /><script src="assets/vendor/gsap.min.js"></script>
<style>html, body { margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #E7DEC8; } #root { position: absolute; inset: 0; }</style>
<script>window.EPW = {}; window.EPH = {"tst": [0, 20, 0]}; window.EPD = 20; window.EPC0 = 40; window.EPP = "c1";</script></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="20" data-width="1920" data-height="1080"><div id="tst" data-composition-id="tst" data-composition-src="compositions/tst.html" data-start="0" data-duration="20" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080"></div></div>
<script>window.__timelines = window.__timelines || {}; window.__timelines["main"] = gsap.timeline({ paused: true });</script></body></html>''', encoding="utf-8")
subprocess.run(["node", str(R / "look.js"), "tst", at, out, *rest])
