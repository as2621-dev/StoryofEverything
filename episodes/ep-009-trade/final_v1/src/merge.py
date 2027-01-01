"""python -X utf8 merge.py m1 c0 c1 c2      several parts that follow each other as one render project, m1/proj (only one render runs on this PC at a time, so every extra part waits in line again).
Every scene keeps the time of its own part (EPH, EPW: a scene counts from its own start), only its place in the long part moves. The sounds stay with the parts."""
import json, sys
import lib9 as L
from plan9 import P, SFX
name, chs = sys.argv[1], sys.argv[2:]; ids = [c["id"] for c in L.PLAN]; assert name not in ids and [ids.index(c) for c in chs] == list(range(ids.index(chs[0]), ids.index(chs[0]) + len(chs)))
O = L.R / name / "proj"; (O / "compositions").mkdir(parents=True, exist_ok=True); [f.unlink() for f in (O / "compositions").glob("*.html")]
if not (O / "assets").exists(): L.subprocess.run(["cmd", "/c", "mklink", "/J", str(O / "assets"), str(L.R / "shared" / "assets")], check=True, capture_output=True)
for f in ("package.json", "hyperframes.json"): (O / f).write_text((L.R / "proj_base" / f).read_text(encoding="utf-8"), encoding="utf-8")
(O / "meta.json").write_text(json.dumps({"id": f"ep009-v1-{name}", "name": f"ep009-v1-{name}"}), encoding="utf-8")
hosts, divs, words, n, fr = {}, [], {}, 0, sum(c["frames"] for c in L.PLAN if c["id"] in chs)
for ch in chs:
    L.build(ch, P[ch], SFX.get(ch, ())); o = L.START[ch] - L.START[chs[0]]; s = (L.R / ch / "proj/index.html").read_text(encoding="utf-8"); h = json.loads(s[s.index("window.EPH = ") + 13:s.index("; window.EPD")]); hosts |= h; words |= {p["index"]: L.EPW[p["index"]] for p in L.TL if L.CH[p["section"]] == ch}
    for i, (a, b, _) in h.items():
        t = (L.R / ch / "proj/compositions" / f"{i}.html").read_text(encoding="utf-8"); k = 'const PART = "'; assert t.count(k) == 1
        (O / "compositions" / f"{i}.html").write_text(t.replace(k, f'window.EPP = "{ch}"; ' + k), encoding="utf-8"); n += 1
        divs.append(f'      <div id="{i}" data-composition-id="{i}" data-composition-src="compositions/{i}.html"\n        data-start="{round(o + a, 4)}" data-duration="{round(b - a, 4)}" data-track-index="{n}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {n}"></div>')
a, z = s.index("window.EPW = "), s.index("; window.EPH"); s = s[:a] + "window.EPW = " + json.dumps(words, separators=(",", ":"), ensure_ascii=False) + s[z:]
a, z = s.index("window.EPH = "), s.index("; window.EPD"); s = s[:a] + "window.EPH = " + json.dumps(hosts) + s[z:]
a, z = s.index('<div id="root"'), s.index("    <script>\n      window.__timelines"); s = s[:a] + f'<div id="root" data-composition-id="main" data-start="0" data-duration="{round((fr - .5) / L.FPS, 4)}" data-width="1920" data-height="1080">\n' + "\n".join(divs) + "\n    </div>\n" + s[z:]
(O / "index.html").write_text(s, encoding="utf-8", newline="\n"); print(name, "=", " ".join(chs), n, "scenes,", fr, "frames,", round(fr / L.FPS, 2), "s")
