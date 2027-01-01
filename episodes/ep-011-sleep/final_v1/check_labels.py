"""check_labels.py <part> [step]: every text that sticks out of the picture, second by second, from HyperFrames' own layout inspection. Prints text, side, how far, from when to when."""
import json, pathlib, re, subprocess, sys
c = sys.argv[1]; step = float(sys.argv[2]) if len(sys.argv) > 2 else .25
B = pathlib.Path("E:/Youtube/Story of Everything/episodes/ep-011-sleep/build_r1"); P = B / c / "proj"
D = float(re.search(r'data-duration="([\d.]+)"', (P / "index.html").read_text(encoding="utf-8"))[1]); T = [round(.1 + i * step, 2) for i in range(int((D - .15) / step) + 1)]
seen, iss, oth = {}, 0, {}
for a in range(0, len(T), 150):
    q = T[a:a + 150]; r = subprocess.run("npx --yes hyperframes@0.9.59 inspect --json --no-collapse-static --max-issues 100000 --at " + ",".join(map(str, q)) + " .", cwd=P, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    j = json.loads(r.stdout[r.stdout.index("{"):]); assert j["samples"] and len(j["samples"]) == len(q) and not j["truncated"], (len(j["samples"]), len(q), j["truncated"])
    for x in j["issues"]:
        iss += 1
        if x["code"] != "canvas_overflow": oth.setdefault((x["code"], x.get("selector", "").split(" ")[0], x.get("text", "")[:40]), []).append(x.get("time"))
        if x["code"] == "canvas_overflow":
            for s in x.get("times") or [x["time"]]: seen.setdefault((x["selector"], x.get("text", "")), []).append((s, x["overflow"], x["rect"]))
print(c, f"{len(T)} moments, {iss} notes from the inspection, {len(seen)} texts outside the picture at some moment")
for (sel, text), v in sorted(seen.items(), key=lambda e: e[1][0][0]):
    v.sort(key=lambda e: e[0]); runs = [[v[0]]]
    for e in v[1:]: runs[-1].append(e) if e[0] - runs[-1][-1][0] < step * 1.6 else runs.append([e])
    for r in runs:
        m = max(r, key=lambda e: max(e[1].values())); w = m[2]["width"]
        print(f"   {r[0][0]:7.2f} - {r[-1][0]:7.2f}s  {text[:44]!r:46s} {', '.join(f'{k} {u:.0f}' for k, u in m[1].items())} px of {w:.0f}   {sel.split(' ')[0]}")
for k, t in sorted(oth.items(), key=lambda e: str(e[1][0])): print("   note:", *k, "at", t[:4], f"({len(t)}x)")
