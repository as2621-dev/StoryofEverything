"""python -X utf8 merge.py m1 c2 c3 c4      several finished parts as one project, so that they need only one place in the line for rendering: m1/proj
Every scene keeps the clock of its own part; only its place in the whole changes. m1/parts.json says which frames belong to which part. Render: bash render_all.sh m1"""
import json, pathlib, re, shutil, subprocess, sys
R = pathlib.Path(__file__).resolve().parent; name, parts = sys.argv[1], sys.argv[2:]; P = R / name / "proj"; shutil.rmtree(P / "compositions", ignore_errors=True); (P / "compositions").mkdir(parents=True)
if not (P / "assets").exists(): subprocess.run(["cmd", "/c", "mklink", "/J", str(P / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
W, H, divs, frames, seen, info, n = {}, {}, [], 0, set(), [], 0
for c in parts:
    s = (R / c / "proj/index.html").read_text(encoding="utf-8"); g = re.search(r"<script>window\.EPW = (\{.*?\}); window\.EPH = (\{.*?\}); window\.EPD = ([\d.]+); window\.EPC0 = ([\d.]+); window\.EPS = ([\d.]+); window\.EPP = \"(\w+)\";</script>", s); w, h = json.loads(g[1]), json.loads(g[2]); assert not set(w) & set(W) and not set(h) & set(H), c; W.update(w); H.update(h); fr = int(re.search(r"part \w+: (\d+) frames", s)[1]); off = frames / 30
    for d in re.finditer(r'<div id="([^"]+)" data-composition-id="[^"]+" data-composition-src="[^"]+"\s+data-start="([\d.]+)" data-duration="([\d.]+)"', s):
        n += 1; i, a, l = d[1], float(d[2]), float(d[3]); t = (R / c / f"proj/compositions/{i}.html").read_text(encoding="utf-8"); k = "    (function () {\n"; assert t.count(k) == 1, i
        (P / "compositions" / f"{i}.html").write_text(t.replace(k, k + f'      window.EPD = {g[3]}; window.EPS = {g[5]}; window.EPP = "{g[6]}";\n'), encoding="utf-8")
        divs.append(f'      <div id="{i}" data-composition-id="{i}" data-composition-src="compositions/{i}.html"\n        data-start="{round(off + a, 4)}" data-duration="{l}" data-track-index="{n}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {n}"></div>')
    info.append([c, frames, fr]); frames += fr
head = re.sub(r"<script>window\.EPW = .*?</script>", lambda m: f"<script>window.EPW = {json.dumps(W, separators=(',', ':'), ensure_ascii=False)}; window.EPH = {json.dumps(H)}; window.EPD = {g[3]}; window.EPC0 = {g[4]}; window.EPS = {g[5]}; window.EPP = \"{parts[0]}\";</script>", s, flags=re.S)
a = head.index('    <div id="root"'); b = head.index("    </div>\n    <script>", a); head = re.sub(r"<!-- ep-012.*?-->", f"<!-- ep-012 v1 parts {' '.join(parts)}: {frames} frames -->", head[:a], flags=re.S) + f'    <div id="root" data-composition-id="main" data-start="0" data-duration="{round((frames - .5) / 30, 4)}" data-width="1920" data-height="1080">\n' + "\n".join(divs) + "\n" + head[b:]
(P / "index.html").write_text(head, encoding="utf-8", newline="\n"); [shutil.copy(R / parts[0] / "proj" / f, P / f) for f in ("package.json", "hyperframes.json")]; (P / "meta.json").write_text(json.dumps({"id": f"ep012-v1-{name}", "name": f"ep012-v1-{name}"})); (R / name / "parts.json").write_text(json.dumps(info)); print(name, info, frames, "frames,", n, "scenes")
