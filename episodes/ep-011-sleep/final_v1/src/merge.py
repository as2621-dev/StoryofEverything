"""Several built parts as ONE HyperFrames project, so that they need only one place in the line of renders (HyperFrames lets one render run at a time on this PC):
  python -X utf8 merge.py m1 c0 c1 c2        -> m1/proj (after build.py; build the parts again first when a scene changed)
Only the place of a scene in the project moves (data-start). Inside, it keeps the clock of its own part (EPH, EPW), so every picture is exactly the one of the part. patch7.py works with m1 like with a part (its seconds count from the start of m1).
+c6: this part does not follow in the film; empty frames stand before it, so its first frame is a hard cut and becomes a key frame: it can be cut off without encoding again.
+c5:1822-2322: only these frames of a part, to put a corrected scene into a film that is rendered already. Both numbers are key frames of the finished film. An empty sheet covers everything until the first of these frames, so that it is a hard cut and a key frame here, too.
The film: m1 = c0 c1 c2, m2 = c3 c4, m3 = c6 and the corrected pieces, and c5 alone; split.py takes them apart. Every scene in a project makes each frame a little slower (40 scenes: 4.6 frames a second, 11 scenes: 14)."""
import json, pathlib, re, shutil, subprocess, sys
R = pathlib.Path(__file__).resolve().parent; FPS = 30; g, parts = sys.argv[1], sys.argv[2:]; PLAN = json.loads((R / "plan.json").read_text(encoding="utf-8")); LEN = {c["id"]: c["frames"] for c in PLAN}
P = R / g / "proj"; (P / "compositions").mkdir(parents=True, exist_ok=True)
if not (P / "assets").exists(): subprocess.run(["cmd", "/c", "mklink", "/J", str(P / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
for f in ("package.json", "hyperframes.json"): shutil.copyfile(R / "proj_base" / f, P / f)
(P / "meta.json").write_text(json.dumps({"id": f"ep011-v1-{g}", "name": f"ep011-v1-{g}"}), encoding="utf-8")
for f in (P / "compositions").glob("*.html"): f.unlink()
words, hosts, seen, divs, o, head = {}, {}, set(), [], 0, None
at, covers, end_ = {}, [], 0
for n, c in enumerate(parts):
    free = c[0] == "+"; c = c.lstrip("+"); lo, hi = 0, None
    if ":" in c: c, q = c.split(":"); lo, hi = map(int, q.split("-"))
    parts[n] = c; F = R / c / "proj" if (R / c / "proj").exists() else R / c / "proj_off"; t = (F / "index.html").read_text(encoding="utf-8"); v = re.search(r"window\.EPW = (\{.*?\}); window\.EPH = (\{.*?\}); window\.EPD", t, re.S); W, H = json.loads(v[1]), json.loads(v[2]); head = head or t
    if free:   # the first scene of a piece may have begun long before the piece: all of that has to lie under the empty sheet
        early = lo - FPS * min(h[0] for h in H.values() if h[1] > lo / FPS); o = -(-(end_ + max(2, early + 2)) // 250) * 250
        covers.append(f'      <div id="cover{n}" class="clip" data-start="{round(end_ / FPS, 4)}" data-duration="{round((o - end_) / FPS - .004, 4)}" data-track-index="{900 + n}" data-track-kind="graphics" style="position: absolute; inset: 0; background: #E7DEC8; z-index: {900 + n}"></div>')
    o = int(o); at[c] = o; N = (hi or LEN[c]) - lo; s = (o - lo) / FPS; end = (o + N) / FPS; last = n + 1 == len(parts)
    words.update(W); hosts.update(H)
    for d in re.finditer(r'<div id="([^"]+)" data-composition-id="[^"]+" data-composition-src="[^"]+"\s+data-start="([\d.]+)" data-duration="([\d.]+)"', t):
        i, a, b = d[1], float(d[2]), float(d[2]) + float(d[3]); assert i not in seen, i
        if b <= lo / FPS or a >= (hi or 1e9) / FPS: continue
        # a part begins exactly on a frame: its first scene comes 4 ms earlier, so that no rounding shows the old one for a frame
        a2 = round(a + s - (.004 if a == 0 and n else 0), 4); b2 = round(end - (0 if last else .004), 4) if abs(b - LEN[c] / FPS) < .002 or hi and b >= hi / FPS else round(b + s, 4); seen.add(i)
        q = (F / "compositions" / f"{i}.html").read_text(encoding="utf-8"); k = "    (function () {\n"; assert q.count(k) == 1, i
        (P / "compositions" / f"{i}.html").write_text(q.replace(k, k + f'      window.EPP = "{c}";   // the chapter of this scene, for the squares at the top right\n'), encoding="utf-8", newline="\n")
        divs.append(f'      <div id="{i}" data-composition-id="{i}" data-composition-src="compositions/{i}.html"\n        data-start="{a2}" data-duration="{round(b2 - a2, 4)}" data-track-index="{len(divs) + 1}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {len(divs) + 1}"></div>')
    o += N; end_ = o
i = head.index('      <div id="'); j = head.rindex("</div>", 0, head.index("<script>\n      window.__timelines")); x = head[:i] + "\n".join(divs + covers) + "\n    " + head[j:]
x = re.sub(r"window\.EPW = .*?(?=</script>)", lambda _: f'window.EPW = {json.dumps(words, separators=(",", ":"), ensure_ascii=False)}; window.EPH = {json.dumps(hosts)}; window.EPD = {round(o / FPS, 4)}; window.EPC0 = {round(LEN["c0"] / FPS, 4)}; window.EPP = "{parts[0]}";', x, count=1, flags=re.S)
x, m = re.subn(r'(<div id="root" data-composition-id="main" data-start="0" data-duration=")[\d.]+', lambda q: q[1] + str(round((o - .5) / FPS, 4)), x); assert m == 1
x = re.sub(r"<!-- ep-011 v1 part .*?-->", f"<!-- ep-011 v1, {' + '.join(parts)} in one project (merge.py): {o} frames at 30 fps -->", x, flags=re.S)
(P / "index.html").write_text(x, encoding="utf-8", newline="\n"); print(g, "=", " + ".join(parts), f": {o} frames, {o / FPS:.2f} s, {len(divs)} scenes; parts start at", at)
