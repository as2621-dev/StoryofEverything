"""python -X utf8 t_make.py scene.js seconds : a test part t1 with one scene (id "test"), to look at with snap.sh t1 ..."""
import json, pathlib, subprocess, sys
import lib9 as L
R = L.R; src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"); D = float(sys.argv[2]); P = R / "t1" / "proj"; (P / "compositions").mkdir(parents=True, exist_ok=True)
if not (P / "assets").exists(): subprocess.run(["cmd", "/c", "mklink", "/J", str(P / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
for f in ("package.json", "hyperframes.json"): (P / f).write_text((R / "proj_base" / f).read_text(encoding="utf-8"), encoding="utf-8")
(P / "meta.json").write_text(json.dumps({"id": "ep009-t1", "name": "ep009-t1"}), encoding="utf-8")
(P / "compositions" / "test.html").write_text(L.HEAD.replace("@ID@", "test") + "  <script>\n    (function () {\n" + L.PRE % "test" + src + "\n    })();\n  </script>\n</template>\n", encoding="utf-8")
ix = (R / "c0" / "proj" / "index.html").read_text(encoding="utf-8"); a, b = ix.index('<div id="root"'), ix.index("    <script>\n      window.__timelines"); i, j = ix.index("window.EPH = "), ix.index("; window.EPD")
ix = ix[:i] + 'window.EPH = {"test": [0, %s, 0]}' % D + ix[j:a] + f'<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1920" data-height="1080">\n<div id="test" data-composition-id="test" data-composition-src="compositions/test.html" data-start="0" data-duration="{D}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: 1"></div>\n</div>\n' + ix[b:]
(P / "index.html").write_text(ix, encoding="utf-8", newline="\n"); print("t1 ready")
