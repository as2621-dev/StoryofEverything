"""uv run --no-project --with numpy python -X utf8 patch_batch.py c2:4.6-9.2 c6:10.2-12.0 c6:86.2-88.9 [--render]
Changed seconds of several finished parts, rendered in one turn of the renderer. Each span is widened to the key frames of the finished part (as in patch7.py) and becomes one row of a batch: every row
starts at second 20 of the page, so that a scene which began before the span has room. The pieces go to C:/Users/ash/_ep012_work/patch/<part>/new<i>.mp4; patch7.py --reuse puts them into the parts."""
import json, pathlib, re, shutil, subprocess, sys
R = pathlib.Path(__file__).resolve().parent
D, W0 = pathlib.Path("C:/Users/ash/_ep012_work/parts"), pathlib.Path("C:/Users/ash/_ep012_work/patch")
S, P = 20, R / "pp/proj"
spans = {}
for q in sys.argv[1:]:
    if ":" in q:
        c, t = q.split(":")
        spans.setdefault(c, []).append(tuple(float(v) for v in t.split("-")))


def packets(f):
    o = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time,flags", "-of", "json", str(f)], capture_output=True, text=True, check=True).stdout)["packets"]
    return len(o), sorted(round(float(x["pts_time"]) * 30) for x in o if "K" in x["flags"])


rows = []  # part, index of the piece in the part, first frame, last frame + 1
for c, L in spans.items():
    n0, key = packets(D / f"{c}.mp4")
    key.append(n0)
    Q = []
    for a, b in sorted(L):
        ks, ke = max(k for k in key if k <= int(a * 30)), min(k for k in key if k >= min(n0, int(b * 30 + 1)))
        if Q and ks <= Q[-1][1]: Q[-1][1] = max(ke, Q[-1][1])
        else: Q.append([ks, ke])
    rows += [(c, i, *q) for i, q in enumerate(Q)]
top = S * 30 + max(b - a for *_, a, b in rows)
if "--join" not in sys.argv:
    shutil.rmtree(P / "compositions", ignore_errors=True)
    (P / "compositions").mkdir(parents=True)
    if not (P / "assets").exists():
        subprocess.run(["cmd", "/c", "mklink", "/J", str(P / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
    W, H, divs, n, INC, SRC = {}, {}, [], 0, None, re.compile(r'  <script src="[^"]+"></script>\n')
    for r, (c, _, ks, ke) in enumerate(rows):
        s = (R / c / "proj/index.html").read_text(encoding="utf-8")
        g = re.search(r'<script>window\.EPW = (\{.*?\}); window\.EPH = (\{.*?\}); window\.EPD = ([\d.]+); window\.EPC0 = ([\d.]+); window\.EPS = ([\d.]+); window\.EPP = "(\w+)";</script>', s)
        h = json.loads(g[2])
        W.update(json.loads(g[1]))
        for d in re.finditer(r'<div id="([^"]+)" data-composition-id="[^"]+" data-composition-src="[^"]+"\s+data-start="([\d.]+)" data-duration="([\d.]+)"', s):
            i, a, l = d[1], float(d[2]), float(d[3])
            if a >= ke / 30 or a + l <= ks / 30: continue
            n += 1
            new, st = f"r{r}-{i}", a - ks / 30 + S
            assert st >= 0, (new, st)
            H[new] = h[i]
            t = (R / c / f"proj/compositions/{i}.html").read_text(encoding="utf-8")
            INC = SRC.findall(t)
            t = SRC.sub("", t)
            k = "    (function () {\n"
            for q in (k, f'data-composition-id="{i}"', f'const PART = "{i}"'): assert t.count(q) == 1, (i, q)
            t = t.replace(f'data-composition-id="{i}"', f'data-composition-id="{new}"').replace(f'const PART = "{i}"', f'const PART = "{new}"')
            skip = f'      if (((window.__hfVariables || {{}}).part || "r0") !== "r{r}") {{ window.__timelines = window.__timelines || {{}}; window.__timelines["{new}"] = gsap.timeline({{ paused: true }}); return; }}\n'
            (P / "compositions" / f"{new}.html").write_text(t.replace(k, k + skip + f'      window.EPD = {g[3]}; window.EPS = {g[5]}; window.EPP = "{c}";\n'), encoding="utf-8")
            divs.append(f'      <div id="{new}" data-composition-id="{new}" data-composition-src="compositions/{new}.html"\n        data-start="{st:.4f}" data-duration="{min(l, top / 30 - st):.4f}" data-track-index="{n}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {n}"></div>')
    head = re.sub(r"<script>window\.EPW = .*?</script>", lambda m: f'<script>window.EPW = {json.dumps(W, separators=(",", ":"), ensure_ascii=False)}; window.EPH = {json.dumps(H)}; window.EPD = {g[3]}; window.EPC0 = {g[4]}; window.EPS = {g[5]}; window.EPP = "{rows[0][0]}";</script>', s, flags=re.S)
    one, v = '    <script src="assets/vendor/gsap.min.js"></script>\n', '"default":"STORY OF EVERYTHING INTERESTING"}]'
    assert head.count(one) == 1 and head.count(v) == 1
    head = head.replace(one, "".join("  " + x for x in INC)).replace(v, v[:-1] + ',{"id":"part","type":"string","label":"Part","default":"r0"}]')
    a = head.index('    <div id="root"')
    b = head.index("    </div>\n    <script>", a)
    head = re.sub(r"<!-- ep-012.*?-->", "<!-- ep-012 v1, changed seconds -->", head[:a], flags=re.S) + f'    <div id="root" data-composition-id="main" data-start="0" data-duration="{top / 30 - .0167:.4f}" data-width="1920" data-height="1080">\n' + "\n".join(divs) + "\n" + head[b:]
    (P / "index.html").write_text(head, encoding="utf-8", newline="\n")
    for f in ("package.json", "hyperframes.json"): shutil.copy(R / "c2/proj" / f, P / f)
    (P / "meta.json").write_text(json.dumps({"id": "ep012-v1-pp", "name": "ep012-v1-pp"}))
    (R / "pp/rows.json").write_text(json.dumps([{"part": f"r{r}"} for r in range(len(rows))]))
    print(rows, top - S * 30, "frames at most in a row;", n, "scenes", flush=True)
cmd = f'npx --yes hyperframes@0.9.59 render -q looks -w 8 --start={S} --end={top / 30:.6f} --batch ../rows.json -o "{W0.as_posix()}/r/{{part}}.mp4"'
if "--render" in sys.argv:
    with open(P / "render.log", "w", encoding="utf-8") as f: x = subprocess.run(cmd, shell=True, cwd=P, stdout=f, stderr=subprocess.STDOUT).returncode
    print("render: exit", x, flush=True)
if "--render" in sys.argv or "--join" in sys.argv:
    for r, (c, i, ks, ke) in enumerate(rows):
        src, out = W0 / f"r/r{r}.mp4", W0 / c / f"new{i}.mp4"
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-map", "0:v:0", "-c", "copy", "-t", f"{(ke - ks - .5) / 30:.5f}", str(out)], check=True)
        print(c, i, f"{ks / 30:.2f}-{ke / 30:.2f}", packets(out)[0], "of", ke - ks, "frames", flush=True)
    for c, L in spans.items():
        q = subprocess.run([sys.executable, "-X", "utf8", str(R / "patch7.py"), c, "--reuse", *[f"{a}-{b}" for a, b in L]], capture_output=True, text=True, encoding="utf-8")
        print((q.stdout + q.stderr).strip()[-900:], flush=True)
else: print(cmd)
