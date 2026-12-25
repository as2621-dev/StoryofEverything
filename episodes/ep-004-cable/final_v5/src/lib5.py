#!/usr/bin/env python3
"""Cut v5: the film's parts from plan5.py -> cN/proj (index.html, compositions, sfx.json).

  python -X utf8 build.py c1 [c2 ...] [-v]

A scene made for cut v4 is written in the times of the v4 narration. It is shown here through a clock map: at every word the new
narration has in common with the old one, the picture is where it was at that word. The map is smoothed, so the picture never jerks.
H(id, src, z, old=(a, b), new=(c, d), pairs=[(old paragraph, new paragraph), ...], pins=[(old, new), ...]) mounts the span a..b of
cN/<src>.js as <id> from c to d (seconds of this part of the film). N(id, z, new=(c, d)) mounts a scene written in the new times.
A pin with a third item, (old, new, 1), is soft: it is smoothed like a word. wipe: this span comes in behind the edge of a paper sheet. sub: [(text, text)] replaced in the source (ids that must stay unique).
"""
import difflib, json, math, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent; EP = R.parent; FPS = 30
J = lambda p: json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
N_ = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("-", " ").replace(",", ""))
OLDP, NEWP = J(R.parent / "build_r4" / "plan.json"), J(R / "plan.json"); OLDP = OLDP["chapters"] if isinstance(OLDP, dict) else OLDP
OLD0, NEW0 = {c["id"]: c["start_frame"] / FPS for c in OLDP}, {c["id"]: c["start_frame"] / FPS for c in NEWP}


def H(id, src, z, old, new, pairs=(), pins=(), wipe=0, sub=(), sig=0.3): return dict(id=id, src=src, z=z, old=old, new=new, pairs=list(pairs), pins=list(pins), wipe=wipe, sub=list(sub), sig=sig)
def N(id, z, new, src=None, wipe=0, sub=()): return dict(id=id, src=src or id, z=z, old=None, new=new, pairs=[], pins=[], wipe=wipe, sub=list(sub))


def paras(which):
    d = EP / ("v4_sources" if which == "old" else "final_v5/ep") / "audio"; tl, w = J(d / "timeline.json"), J(R / f"words_{which}.json"); h = [(t, k) for k, x in enumerate(w) for t in N_(x["w"])]; out = {}
    for p in tl:
        s = N_(p["text"]); hh = [(t, k) for t, k in h if p["start"] - .4 <= w[k]["s"] <= p["end"] + .4]; at = [None] * len(s)
        for b in difflib.SequenceMatcher(None, s, [t for t, _ in hh], autojunk=False).get_matching_blocks():
            for k in range(b.size): at[b.a + k] = w[hh[b.b + k][1]]["s"]
        out[p["index"]] = (s, at)
    return out
OLDW, NEWW = paras("old"), paras("new")


def interp(x, kn, a=0, b=1):
    if x <= kn[0][a]: return kn[0][b]
    for p, q in zip(kn, kn[1:]):
        if x <= q[a]: return p[b] + (q[b] - p[b]) * ((x - p[a]) / (q[a] - p[a]) if q[a] > p[a] else 0)
    return kn[-1][b]


def clock(ch, h, say=False):
    """[[new, old], ...] every 0.1 s, new and old in seconds of the part"""
    (a, b), (c, d) = h["old"], h["new"]; pts = []
    for po, pn in h["pairs"]:
        so, ao = OLDW[po]; sn, an = NEWW[pn]
        for m in difflib.SequenceMatcher(None, so, sn, autojunk=False).get_matching_blocks():
            if m.size < 2 and len(sn) > 6: continue
            for k in range(m.size):
                if ao[m.a + k] is not None and an[m.b + k] is not None: pts.append((an[m.b + k] - NEW0[ch], ao[m.a + k] - OLD0[ch], sn[m.b + k]))
    words = [p for p in pts if a + .15 < p[1] < b - .15 and c + .15 < p[0] < d - .15]
    hard = sorted([(p[1], p[0], "*") for p in h["pins"] if len(p) == 2] + [(c, a, "*"), (d, b, "*")])
    kn = sorted(hard + [(p[1], p[0], "~") for p in h["pins"] if len(p) == 3])
    for p in sorted(words):  # keep what stays in order and at a sane speed
        i = next(k for k, q in enumerate(kn) if q[0] > p[0]) if p[0] < kn[-1][0] else len(kn); l, r = kn[i - 1], kn[i]
        if p[0] - l[0] < .12 or r[0] - p[0] < .12 or p[1] - l[1] < .02 or r[1] - p[1] < .02: continue
        kn.insert(i, p)
    n = max(2, round((d - c) * 50)); xs = [c + (d - c) * i / n for i in range(n + 1)]; f = [interp(x, kn) for x in xs]
    # smooth between the pins
    s = h["sig"] * 50; w = [math.exp(-.5 * (k / s) ** 2) for k in range(-int(3 * s), int(3 * s) + 1)]; W = sum(w); q = len(w) // 2; g = list(f)
    for (x0, _, _), (x1, _, _) in zip(hard, hard[1:]):
        i0, i1 = round((x0 - c) / (d - c) * n), round((x1 - c) / (d - c) * n)
        if i1 - i0 < 8: continue
        F = f[i0:i1 + 1]; L = len(F) - 1; ext = lambda k: F[k] if 0 <= k <= L else 2 * F[0] - F[min(L, -k)] if k < 0 else 2 * F[L] - F[max(0, 2 * L - k)]
        G = [sum(w[j] * ext(k + j - q) for j in range(len(w))) / W for k in range(L + 1)]; e0, e1 = F[0] - G[0], F[L] - G[L]
        for k in range(L + 1): g[i0 + k] = G[k] + e0 * (1 - k / L) + e1 * k / L
    for i in range(1, len(g)): g[i] = max(g[i], g[i - 1])
    kn2 = [[round(xs[i], 3), round(g[i], 3)] for i in range(0, n + 1, 5)]
    if kn2[-1][0] < round(d, 3): kn2.append([round(d, 3), round(b, 3)])
    sp = [(q1[1] - q0[1]) / (q1[0] - q0[0]) for q0, q1 in zip(kn2, kn2[1:]) if q1[0] - q0[0] > .05]; err = sorted(((interp(p[1], [[y, x] for x, y in kn2]) - p[0], p[2], round(p[0], 2)) for p in words), key=lambda e: -abs(e[0]))
    print(f"  {h['id']:10s} old {a:7.2f}-{b:7.2f} -> new {c:7.2f}-{d:7.2f}  speed mean {(b - a) / (d - c):.2f} min {min(sp):.2f} max {max(sp):.2f}  words {len(words)}  off by more than 0.2 s: {[(round(e, 2), w_, t) for e, w_, t in err[:6] if abs(e) > .2]}")
    if say: print("     speed every second:", " ".join(f"{(interp(c + i + 1, kn2) - interp(c + i, kn2)):.2f}" for i in range(int(d - c))))
    return kn2


HEAD = (R / "head.html.txt").read_text(encoding="utf-8")
MAN = J(EP.parents[1] / "assets" / "sfx" / "manifest.json"); TRIM = {"radio_ping": -1.5}
def sounds(ch, hosts, maps, D):
    """cN/sfx.txt: '@id' = the lines below are in the old times of that span, '@new' = in the new times of this part"""
    out, cur = [], None
    for ln in (R / ch / "sfx.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.split("#")[0].strip()
        if not ln: continue
        if ln.startswith("@"): cur = ln[1:].strip(); assert cur == "new" or cur in maps, (ch, cur); continue
        inv = (lambda t: t) if cur == "new" else (lambda t, k=[[o, n] for n, o in maps[cur]]: interp(t, k)); w = ln.split()
        if w[0] == "flaps":
            a, b, n, g = map(float, w[1:5]); k = 0
            while a + k / n < b: out.append({"t": round(inv(a + k / n), 3), "sfx": "wing_flap", "note": "wing beat", "gain_db": g - (k % 2) * 1.5}); k += 1
            continue
        t, name, g = float(w[0]), w[1], float(w[2]); dur = float(w[-1][4:]) if w[-1].startswith("dur=") else None; note = " ".join(w[3:-1] if dur else w[3:]); assert name in MAN, (ch, name); assert name != "light_run", (ch, ln)
        e = {"t": round(inv(t), 3), "sfx": name, "note": note, "gain_db": g + TRIM.get(name, 0)}
        if dur: e["dur"] = round(min(D + .4, inv(t + dur)) - e["t"], 3)
        assert -.01 <= e["t"] < D - .02, (ch, e); out.append(e)
    out.sort(key=lambda e: e["t"]); return out


def build(ch, hosts, say=False):
    row = next(c for c in NEWP if c["id"] == ch); frames, D = row["frames"], row["frames"] / FPS; P = R / ch / "proj"; (P / "compositions").mkdir(parents=True, exist_ok=True)
    print(ch, "frames", frames, "length", round(D, 3)); assert abs(max(h["new"][1] for h in hosts) - D) < .05, (ch, "the last scene ends at", max(h["new"][1] for h in hosts), "not at", D)
    if not (P / "assets").exists(): subprocess.run(["cmd", "/c", "mklink", "/J", str(P / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
    for f in ("package.json", "hyperframes.json"): (P / f).write_text((R / "proj_base" / f).read_text(encoding="utf-8"), encoding="utf-8")
    (P / "meta.json").write_text(json.dumps({"id": f"ep004-v5-{ch}", "name": f"ep004-v5-{ch}"}), encoding="utf-8")
    maps, js, divs = {}, {}, []
    for f in (P / "compositions").glob("*.html"):
        if f.stem not in {h["id"] for h in hosts}: f.unlink()
    for n, h in enumerate(hosts):
        c, d = h["new"]; d = min(d, D); i = h["id"]
        if h["old"]: maps[i] = clock(ch, h, say); js[i] = {"k": [[round(x - c, 3), y] for x, y in maps[i]], "L": round(d - c, 4)}
        if h["wipe"]: js.setdefault(i, {})["wipe"] = h["wipe"]
        src = (R / ch / f"{h['src']}.js").read_text(encoding="utf-8").rstrip()
        if h["src"] != i: assert f'V4.scene("{h["src"]}"' in src, (ch, i); src = src.replace(f'V4.scene("{h["src"]}"', f'V4.scene("{i}"')
        for x, y in h["sub"]: assert x in src, (ch, i, x); src = src.replace(x, y)
        body = f'const PART = "{i}";\n' + src
        (P / "compositions" / f"{i}.html").write_text(HEAD.replace("@ID@", i) + "  <script>\n    (function () {\n" + "\n".join("      " + l if l else "" for l in body.split("\n")) + "\n    })();\n  </script>\n</template>\n", encoding="utf-8")
        divs.append(f'      <div id="{i}" data-composition-id="{i}" data-composition-src="compositions/{i}.html"\n        data-start="{round(c, 4)}" data-duration="{round(d - c, 4)}" data-track-index="{n+1}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {h["z"]}"></div>')
    (P / "index.html").write_text(f'''<!doctype html>
<html lang="en" data-composition-variables='[{{"id":"channel","type":"string","label":"Channel wordmark","default":"STORY OF EVERYTHING INTERESTING"}}]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #E7DEC8; }}
      #root {{ position: absolute; inset: 0; }}
    </style>
    <script>window.V4MAPS = {json.dumps(js, separators=(",", ":"))};</script>
  </head>
  <body>
    <!-- ep-004 v5 part {ch}: {frames} frames at 30 fps, data-duration = ({frames} - 0.5) / 30; V4MAPS: the clock of each scene that was made for the v4 narration -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{round((frames - 0.5) / FPS, 4)}" data-width="1920" data-height="1080">
''' + "\n".join(divs) + '''
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
''', encoding="utf-8", newline="\n")
    s = sounds(ch, hosts, maps, D); (P / "sfx.json").write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8"); print("   sounds", len(s), "| without wing beats", sum(e["sfx"] != "wing_flap" for e in s))
    json.dump({k: v for k, v in maps.items()}, open(P / "maps.json", "w"))
