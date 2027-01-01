"""python -X utf8 batch.py c2 c3 c4 c5 c6 c0      several parts in one turn of the renderer: one project (all/proj) with the scenes of every part, each part from second 0; a page builds only the
scenes of the part that its variable "part" names, so it stays light. all/rows.json has one row for each part. Render:
  cd all/proj; npx --yes hyperframes@0.9.59 render -q looks -w 8 --batch ../rows.json -o "C:/Users/ash/_ep012_work/parts/{part}.long.mp4"
Every film is as long as the longest part: after its own last frame there is only the empty page. cut_long.py takes that away.
The shared code (kit, maps, sizes) is loaded once, in the head of the page: with 110 scenes that each load it again a page needs minutes to start."""
import json, pathlib, re, shutil, subprocess, sys
R = pathlib.Path(__file__).resolve().parent
parts = sys.argv[1:]
P = R / "all/proj"
shutil.rmtree(P / "compositions", ignore_errors=True)
(P / "compositions").mkdir(parents=True)
if not (P / "assets").exists():
    subprocess.run(["cmd", "/c", "mklink", "/J", str(P / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
W, H, divs, n, I, INC = {}, {}, [], 0, {}, None
SRC = re.compile(r'  <script src="[^"]+"></script>\n')
for c in parts:
    s = (R / c / "proj/index.html").read_text(encoding="utf-8")
    g = re.search(r'<script>window\.EPW = (\{.*?\}); window\.EPH = (\{.*?\}); window\.EPD = ([\d.]+); window\.EPC0 = ([\d.]+); window\.EPS = ([\d.]+); window\.EPP = "(\w+)";</script>', s)
    w, h = json.loads(g[1]), json.loads(g[2])
    assert not set(w) & set(W)
    W.update(w)
    I[c] = int(re.search(r"part \w+: (\d+) frames", s)[1])
    for d in re.finditer(r'<div id="([^"]+)" data-composition-id="[^"]+" data-composition-src="[^"]+"\s+data-start="([\d.]+)" data-duration="([\d.]+)"', s):
        n += 1
        i, a, l = d[1], d[2], d[3]
        new = f"{c}-{i}"
        H[new] = h[i]
        t = (R / c / f"proj/compositions/{i}.html").read_text(encoding="utf-8")
        inc = SRC.findall(t)
        assert INC is None or inc == INC, i
        INC = inc
        t = SRC.sub("", t)
        k = "    (function () {\n"
        for q in (k, f'data-composition-id="{i}"', f'const PART = "{i}"'):
            assert t.count(q) == 1, (i, q)
        t = t.replace(f'data-composition-id="{i}"', f'data-composition-id="{new}"').replace(f'const PART = "{i}"', f'const PART = "{new}"')
        skip = f'      if (((window.__hfVariables || {{}}).part || "{parts[0]}") !== "{c}") {{ window.__timelines = window.__timelines || {{}}; window.__timelines["{new}"] = gsap.timeline({{ paused: true }}); return; }}\n'
        (P / "compositions" / f"{new}.html").write_text(t.replace(k, k + skip + f'      window.EPD = {g[3]}; window.EPS = {g[5]}; window.EPP = "{c}";\n'), encoding="utf-8")
        divs.append(f'      <div id="{new}" data-composition-id="{new}" data-composition-src="compositions/{new}.html"\n        data-start="{a}" data-duration="{l}" data-track-index="{n}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {n}"></div>')
top = max(I.values())
head = re.sub(r"<script>window\.EPW = .*?</script>", lambda m: f'<script>window.EPW = {json.dumps(W, separators=(",", ":"), ensure_ascii=False)}; window.EPH = {json.dumps(H)}; window.EPD = {g[3]}; window.EPC0 = {g[4]}; window.EPS = {g[5]}; window.EPP = "{parts[0]}";</script>', s, flags=re.S)
one = '    <script src="assets/vendor/gsap.min.js"></script>\n'
assert head.count(one) == 1
head = head.replace(one, "".join("  " + x for x in INC))
v = '"default":"STORY OF EVERYTHING INTERESTING"}]'
assert head.count(v) == 1
head = head.replace(v, v[:-1] + f',{{"id":"part","type":"string","label":"Part","default":"{parts[0]}"}}]')
a = head.index('    <div id="root"')
b = head.index("    </div>\n    <script>", a)
head = re.sub(r"<!-- ep-012.*?-->", f"<!-- ep-012 v1, one of the parts {' '.join(parts)} -->", head[:a], flags=re.S) + f'    <div id="root" data-composition-id="main" data-start="0" data-duration="{round((top - .5) / 30, 4)}" data-width="1920" data-height="1080">\n' + "\n".join(divs) + "\n" + head[b:]
(P / "index.html").write_text(head, encoding="utf-8", newline="\n")
for f in ("package.json", "hyperframes.json"):
    shutil.copy(R / parts[0] / "proj" / f, P / f)
(P / "meta.json").write_text(json.dumps({"id": "ep012-v1-all", "name": "ep012-v1-all"}))
(R / "all/rows.json").write_text(json.dumps([{"part": c} for c in parts]))
(R / "all/frames.json").write_text(json.dumps(I))
print(I, "longest", top, "frames;", n, "scenes;", len(INC), "shared scripts, loaded once")
