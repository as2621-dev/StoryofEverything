#!/usr/bin/env python3
"""ep-011 The Sleep, cut v1: the film's scenes (plan.py) -> cN/proj (index.html, compositions, sfx.json). The builder of ep-007 (build_r3/lib7.py) with this film's paths.

  python -X utf8 build.py c0 [c1 ...]

Every scene is driven by the narration: window.EPW holds the start and end of every script word, in seconds of the part, so a scene asks
W(paragraph, "the words") and never holds a time of its own. A new narration only needs a new build.
  w(p, "words", n=1)   start of the n-th time these words are said in paragraph p, in seconds of its part; we(...) = their end
  N(id, start, wipe=.42, src=None)   one scene; it runs until the next one has covered it. wipe=0: a hard cut (the scene opens as the last one ended)
"""
import difflib, json, pathlib, re, subprocess
R = pathlib.Path(__file__).resolve().parent; EP = R.parent; FPS = 30
J = lambda p: json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
A = EP / "final_v1" / "film"
PLAN, TL, WORDS = J(R / "plan.json"), J(A / "audio" / "timeline.json"), J(A / "audio" / "words.json")
CH = {s: c["id"] for c in PLAN for s in c["sections"]}; START = {c["id"]: c["start_frame"] / FPS for c in PLAN}; LENG = {c["id"]: c["frames"] / FPS for c in PLAN}
tok = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("’", "'").replace("-", " ").replace(",", ""))


SIL = J(R / "silences.json")  # voice_starts.py
SMALL = set("a an the and but to in on he she it we they you for so as at of or if that".split())
def begins(s, e, x=""):
    """Whisper lists the word after a pause at the start of the pause; the voice starts it at the end. A small word (x) belongs to what follows the pause even when its listed end lies inside the pause"""
    return next((q for p, q in SIL if p - .02 <= s < q - .02 or (p - .31 < s < p and (e >= q - .03 or x in SMALL and e > p + .15))), s)
def once(h, two):
    """a word that Whisper wrote twice in a row, said once (two: the words the script itself has twice in a row)"""
    out = []
    for x in h:
        if out and out[-1][0] == x[0] and x[0] not in two:
            if x[1] - out[-1][2] < .05: out[-1] = (x[0], out[-1][1], x[2])
            continue
        out.append(x)
    return out
def align(new=True):
    """{paragraph: [[word, start, end], ...]} in seconds of its part; words Whisper wrote as figures get the time of the figures. new=False: Whisper's own list"""
    heard = [(t, w["s"], w["e"]) for w in WORDS for t in tok(w["w"])]; out, loose = {}, []
    if new: said = [t for p in TL for t in tok(p["text"])]; two = {x for x, y in zip(said, said[1:]) if x == y}; heard = [(t, a, max(z, a + .04)) for t, s, z in once(heard, two) for a in [begins(s, z, t)]]
    for p in TL:
        s = tok(p["text"]); h = [x for x in heard if p["start"] - .35 <= (x[1] + x[2]) / 2 <= p["end"] + .35]; at = [None] * len(s)
        bl = difflib.SequenceMatcher(None, s, [x[0] for x in h], autojunk=False).get_matching_blocks()
        for b in bl:
            for k in range(b.size): at[b.a + k] = h[b.b + k][1:]
        i = 0
        while i < len(s):
            if at[i]: i += 1; continue
            j = i
            while j < len(s) and not at[j]: j += 1
            t0 = at[i - 1][1] if i else p["start"]; t1 = at[j][0] if j < len(s) else p["end"]; mid = [x for x in h if t0 - .01 <= x[1] and x[2] <= t1 + (.08 if new else .01) and (not new or x[1] < t1 - .01)]
            if mid: t0, t1 = mid[0][1], mid[-1][2]
            n = [len(x) + 1 for x in s[i:j]]; c = 0
            for k in range(i, j): a, z = t0 + (t1 - t0) * c / sum(n), t0 + (t1 - t0) * (c + n[k - i]) / sum(n); at[k] = (begins(a, z) if new and not mid else a, z); c += n[k - i]
            loose.append((p["index"], " ".join(s[i:j]))); i = j
        o = START[CH[p["section"]]]; out[p["index"]] = [[x, round(a - o, 3), round(b - o, 3)] for x, (a, b) in zip(s, at)]
    return out, loose
EPW, LOOSE = align()


def _find(p, s, n, end):
    L, q, k = EPW[p], tok(s), 0
    for i in range(len(L) - len(q) + 1):
        if [x[0] for x in L[i:i + len(q)]] == q:
            k += 1
            if k == n: return L[i + len(q) - 1][2] if end else L[i][1]
    raise SystemExit(f"paragraph {p} does not say {s!r} {n} time(s)")
w = lambda p, s, n=1: _find(p, s, n, False)
we = lambda p, s, n=1: _find(p, s, n, True)
def N(id, start, wipe=.42, src=None, own=False): return dict(id=id, src=src or id, start=start, wipe=wipe, own=own)  # own: the scene covers the last one by itself (the channel's sea), no paper wipe


HEAD = (R / "head.html.txt").read_text(encoding="utf-8")
MAN = J(EP.parents[1] / "assets" / "sfx" / "manifest.json"); TRIM = {"radio_ping": .5, "glass_clink": 3, "waves": 4, "key_down": 5, "ui_whoosh_cinematic": 2, "ship_creak": 3, "storm": 5.5, "paper_rustle": 7, "march": 5, "hiss": 3,
        "spark": 2, "clock_tick": 3, "ui_pop": 1, "sputnik_pass": 6, "engine_pass": 5}  # dB on top of plan6.py's, so that each sound is as loud as the Cable's
PRE = 'const PART = "%s", { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4, { W, WE } = GPS, { RED, BLUE, heat } = COLD, [A, B] = window.EPH[PART];\n'


def build(ch, scenes, sfx=()):
    D, frames = LENG[ch], next(c["frames"] for c in PLAN if c["id"] == ch); P = R / ch / "proj"; (P / "compositions").mkdir(parents=True, exist_ok=True)
    if not (P / "assets").exists(): subprocess.run(["cmd", "/c", "mklink", "/J", str(P / "assets"), str(R / "shared" / "assets")], check=True, capture_output=True)
    for f in ("package.json", "hyperframes.json"): (P / f).write_text((R / "proj_base" / f).read_text(encoding="utf-8"), encoding="utf-8")
    (P / "meta.json").write_text(json.dumps({"id": f"ep011-v1-{ch}", "name": f"ep011-v1-{ch}"}), encoding="utf-8")
    for f in (P / "compositions").glob("*.html"):
        if f.stem not in {h["id"] for h in scenes}: f.unlink()
    hosts, divs = {}, []
    for n, h in enumerate(scenes):
        nx = scenes[n + 1] if n + 1 < len(scenes) else None; a = max(0.0, h["start"]); b = min(D, nx["start"] + (nx["wipe"] or 0) + .1) if nx else D
        assert b > a + .5, (ch, h["id"], a, b); hosts[h["id"]] = [round(a, 4), round(b, 4), h["wipe"] if a > 0 and not h["own"] else 0]
        f = R / ch / f"{h['src']}.js"; src = f.read_text(encoding="utf-8").rstrip() if f.exists() else f"const sc = COLD.open(PART), G = sc.world(-1, B + 1); V4.txt(G, {json.dumps('NOT DRAWN YET: ' + h['id'])}, {{ x: 960, y: 540, size: 70, fill: C.red }}); sc.done();"; h["missing"] = not f.exists()
        (P / "compositions" / f"{h['id']}.html").write_text(HEAD.replace("@ID@", h["id"]) + "  <script>\n    (function () {\n" + "\n".join("      " + l if l else "" for l in (PRE % h["id"] + src).split("\n")) + "\n    })();\n  </script>\n</template>\n", encoding="utf-8")
        divs.append(f'      <div id="{h["id"]}" data-composition-id="{h["id"]}" data-composition-src="compositions/{h["id"]}.html"\n        data-start="{round(a, 4)}" data-duration="{round(b - a, 4)}" data-track-index="{n + 1}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {n + 1}"></div>')
        print(f"  {ch} {h['id']:10s} {a:7.2f} - {b:7.2f}  ({b - a:5.2f} s){'   NOT DRAWN YET' * h['missing']}")
    chk = subprocess.run(["node", str(R / "check_syntax.js"), *[(P / "compositions" / f"{h['id']}.html").as_posix() for h in scenes]], capture_output=True, text=True)
    if chk.returncode: raise SystemExit("SYNTAX " + chk.stdout + chk.stderr[:300])
    ps = {p["index"]: EPW[p["index"]] for p in TL if CH[p["section"]] == ch}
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
    <script>window.EPW = {json.dumps(ps, separators=(",", ":"), ensure_ascii=False)}; window.EPH = {json.dumps(hosts)}; window.EPD = {round(D, 4)}; window.EPC0 = {round(LENG["c0"], 4)}; window.EPP = "{ch}";</script>
  </head>
  <body>
    <!-- ep-011 v1 part {ch}: {frames} frames at 30 fps, data-duration = ({frames} - 0.5) / 30. EPW: the words with their times, EPH: the scenes [from, to, wipe] -->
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
    out = []
    for q in sfx:  # (time, name, gain, note[, length])
        t, name, g, note = q[:4]; assert name in MAN and name != "light_run", (ch, q); e = {"t": round(t, 3), "sfx": name, "note": note, "gain_db": g + TRIM.get(name, 0)}
        if len(q) > 4: e["dur"] = round(min(D + .4, t + q[4]) - t, 3)
        assert -.01 <= t < D - .02, (ch, D, q); out.append(e)
    out.sort(key=lambda e: e["t"]); (P / "sfx.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8"); print(f"  {ch} {frames} frames, {D:.2f} s, {len(scenes)} scenes, {len(out)} sounds")
