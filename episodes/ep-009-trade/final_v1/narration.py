#!/usr/bin/env python3
"""The narration of ep-009 cut v1 (script v1, take 1): read in one go, never stretched; only the silence between the words is set (the method of build_r3/narration.py).
  uv run --no-project --with numpy --with soundfile python -X utf8 final_v1/narration.py [--look]
  final_v1/ep/audio/{narration.wav,timeline.json,words.json}  ->  final_v1/film/audio/{narration.wav,timeline.json,words.json}, build_r1/plan.json
Pauses: chapter 3.0, section 1.6, after a chapter title 1.9, paragraph .8 to 1.0, sentence at most .9 s (owner's rule of 18 November 2026); those that are there for a reason get their own length (HOLD, INNER); fast paragraphs breathe between their sentences (CALM).
plan.json: the film's parts, each starting LEAD s before its first word, in whole frames. --look: only print the sentence pauses."""
import json, pathlib, re, sys, numpy as np, soundfile as sf
R = pathlib.Path(__file__).resolve().parent; EP = R.parent; I, O = R / "ep", R / "film"; SR, FPS = 48000, 30
T = {"chapter": (3.0, 3.0), "section": (1.6, 1.6), "title": (1.9, 1.9), "paragraph": (.8, 1.0), "sentence": (0, .9)}  # (at least, at most)
HOLD = {"live on other planets?": .12 + 4.4 + .55, "were put on ships like this.": 2.4, "One screen after the other goes black.": 2.0, "turns it over, and asks: How did this get here?": 3.0}  # after these words; the first: the channel intro; nobody speaks; the room is dark; the last question before the logo
INNER = {(0, "away."): 1.15, (14, "either."): 1.15, (23, "away."): 1.15, (33, "away."): 1.15, (55, "hours."): 1.15, (42, "name."): 1.3}  # inside a paragraph, after this word: before "How did this get here?" and before the boy's own name
CALM = {2: 1.1, 8: 1.15, 9: 1.1, 12: 1.3, 16: 1.1, 19: 1.05, 39: 1.1, 41: .9, 42: 1.2, 49: 1.2, 58: 1.05}  # paragraphs read fast: the pauses between their sentences are at least this long
LEAD, END = 0.8, 9.0
J = lambda p: json.loads(p.read_text(encoding="utf-8")); tl, words = J(I / "audio/timeline.json"), J(I / "audio/words.json"); chap = {s["id"]: s["chapter"] for s in J(I / "sections.json")}
x, sr = sf.read(I / "audio/narration.wav", always_2d=True, dtype="float32"); assert sr == SR; x = x.mean(1)
# the same volume for every paragraph: a constant gain each, changed only in the silence between two of them
lev = []
for p in tl: z = x[int(p["start"] * SR):int(p["end"] * SR)]; z = z[np.abs(z) > .008]; lev.append(10 * np.log10((z ** 2).mean()))
gain = np.clip(np.median(lev) - np.array(lev), -2, 2); cut_at = [0] + [round((a["end"] + b["start"]) / 2 * SR) for a, b in zip(tl, tl[1:])] + [len(x)]; x = x.copy()
for g, a, b in zip(gain, cut_at, cut_at[1:]): x[a:b] *= 10 ** (g / 20)
print("paragraph gain dB: min %.1f max %.1f" % (gain.min(), gain.max()))
hop = SR // 100; nh = len(x) // hop; r = np.sqrt((x[:nh * hop].reshape(nh, hop) ** 2).mean(1)); on = np.flatnonzero(r > r.max() * .03); S, s0, pv = [], on[0], on[0]
for k in on[1:]:
    if k - pv > 14: S.append([s0 / 100, (pv + 1) / 100]); s0 = k
    pv = k
S.append([s0 / 100, (pv + 1) / 100])
if S[-1][1] - S[-1][0] < .35 and S[-1][0] - S[-2][1] > .25: print("noise after the last word removed:", S[-1]); x[int((S[-1][0] - .08) * SR):] = 0; S.pop()
para = lambda t: max((p for p in tl if p["start"] <= t + .02), key=lambda p: p["start"], default=tl[0])
said = lambda p: [z for z in words if p["start"] - .1 <= z["s"] < p["end"] - .02]
ends = [(p["index"], z["w"], z["e"]) for p in tl for z in said(p)[:-1] if re.search(r"[.?!][\"”’']?$", z["w"])]  # the end of every sentence inside a paragraph
if "--look" in sys.argv:
    L = []
    for k, w, t in ends:
        q = [g1 - g0 for (_, g0), (g1, _) in zip(S, S[1:]) if g0 - .35 < t < g1 + .02]; L.append((round(max(q, default=0), 2), k, w))
    v = [q[0] for q in L]; print(len(L), "sentence ends, pauses: median %.2f, shortest" % np.median(v), sorted(L)[:40]); print("longest", sorted(L)[-12:]); raise SystemExit
cuts, rows, used = [], [], set()
for (_, g0), (g1, _) in zip(S, S[1:]):
    a, b, gap = para(g0 - .05), para(g1 + .05), g1 - g0; kind = "sentence" if a is b else "chapter" if chap[a["section"]] != chap[b["section"]] else "section" if a["section"] != b["section"] else "title" if a["text"].startswith("Chapter") else "paragraph"
    lo, hi = T[kind]
    if a is not b and kind != "chapter": lo, hi = next(((v, v) for k, v in HOLD.items() if a["text"].endswith(k) and not used.add(k)), (lo, hi))
    if a is b and a["index"] in CALM and any(k == a["index"] and g0 - .35 < t < g1 + .02 for k, _, t in ends): lo = CALM[a["index"]]; hi = max(hi, lo)
    for (k, w), v in INNER.items():
        if a is b and k == a["index"] and any(e[:2] == (k, w) and g0 - .35 < e[2] < g1 + .02 for e in ends): lo = hi = v; used.add((k, w))
    want = min(max(gap, lo), hi); rem = gap - want; rows.append((kind, gap, want, a["index"]))
    if rem >= .03:
        n = round(rem * SR); p0, p1 = round((g0 + .03) * SR), round((g1 - .03) * SR) - n; e = np.convolve(np.abs(x[p0:p1 + n]), np.ones(480) / 480, "same"); q = p0 + 240 * int(np.argmin([max(e[z], e[z + n - 1]) for z in range(0, max(1, p1 - p0), 240)])); cuts.append((q, n))
    elif rem < -.03:  # too short: silence goes in where it is quietest
        p0, p1 = round((g0 + .04) * SR), max(round((g0 + .04) * SR) + 1, round((g1 - .04) * SR)); e = np.convolve(np.abs(x[p0 - 480:p1 + 480]), np.ones(960) / 960, "same")[480:-480]; cuts.append((p0 + int(np.argmin(e)), round(rem * SR)))
assert used == set(HOLD) | set(INNER), (set(HOLD) | set(INNER)) - used
out, at, kn, sh, fd = [], 0, [(0.0, 0.0)], 0, int(.004 * SR)
for q, n in cuts:
    p = x[at:q].copy(); p[-fd:] *= np.linspace(1, 0, fd); out.append(p); kn.append((q / SR, (q - sh) / SR))
    if n < 0: out.append(np.zeros(-n, np.float32)); at = q
    else: at = q + n
    sh += n; kn.append(((q + max(n, 0)) / SR + 1e-6, (q + max(n, 0) - sh) / SR)); x[at:at + fd] *= np.linspace(0, 1, fd)
kn.append((len(x) / SR, (len(x) - sh) / SR)); out.append(x[at:].copy()); y = np.concatenate(out); f = lambda t: float(np.interp(t, *zip(*kn)))
new = [dict(p, start=round(f(p["start"]), 3), end=round(f(p["end"]), 3)) for p in tl]; new[-1]["end"] = round(f(S[-1][1]) + .06, 3)
# the parts of the film
ep = J(I / "episode.json"); plan, first = [], {}
for p in new: first.setdefault(p["section"], p["start"])
st = [0] + [round((first[c["sections"][0]] - LEAD) * FPS) for c in ep["chapters"][1:]]; N = round((new[-1]["end"] + END) * FPS); st.append(N)
for c, a, b in zip(ep["chapters"], st, st[1:]): plan.append(dict(id=c["id"], start=round(a / FPS, 4), duration=round((b - a) / FPS, 4), sections=c["sections"], start_frame=a, frames=b - a))
y = np.pad(y, (0, max(0, N * SR // FPS - len(y))))[:N * SR // FPS]; (O / "audio").mkdir(parents=True, exist_ok=True)
sf.write(O / "audio/narration.wav", np.stack([y, y], 1), SR, subtype="PCM_24"); W = lambda p, d: p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
W(O / "audio/timeline.json", new); W(O / "audio/words.json", [dict(w, s=round(f(w["s"]), 3), e=round(f(w["e"]), 3)) for w in words]); W(EP / "build_r1/plan.json", plan)
for n in ("sections.json", "episode.json"): (O / n).write_text((I / n).read_text(encoding="utf-8"), encoding="utf-8")
for k in T: v = [z for z in rows if z[0] == k]; print(f"{k:9s} {len(v):3d}  {min(z[1] for z in v):.2f}..{max(z[1] for z in v):.2f} -> {min(z[2] for z in v):.2f}..{max(z[2] for z in v):.2f}  shortened {sum(z[1] - z[2] > .03 for z in v)}, lengthened {sum(z[2] - z[1] > .03 for z in v)}  changed by {sum(z[2] - z[1] for z in v):+.1f} s")
print("film", N, "frames", N / FPS, "s = %d:%04.1f" % divmod(N / FPS, 60), "| was", round(len(x) / SR, 1)); print([(c["id"], "%d:%04.1f" % divmod(c["start"], 60), c["frames"]) for c in plan])
