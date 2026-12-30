#!/usr/bin/env python3
"""The narration of cut v1 (take 3): read in one go, never stretched; only silence is shortened (same method as ep-004 build_r5/narration.py).
  uvx --with numpy --with soundfile python -X utf8 build_r1/narration.py   -> final_v1/ep/audio/{narration.wav,timeline.json,words.json}, build_r1/plan.json
Pauses longer than the targets are cut down to them (chapter 3.0, section 1.6, paragraph 1.0, after a chapter title 1.9, sentence 0.9 s; owner's rule
2026-11-18), pauses that are there for effect get their own length. The noise the TTS left after the last word is silenced.
plan.json: the film's parts, each starting LEAD s before its first word, in whole frames.
"""
import json, pathlib, numpy as np, soundfile as sf
R = pathlib.Path(__file__).resolve().parent; EP = R.parent; E = EP / "final_v1" / "ep"; SR, FPS = 48000, 30
T = {"chapter": 3.0, "section": 1.6, "paragraph": 1.0, "sentence": 0.9, "title": 1.9}
HOLD = {"And people made it.": 1.5, "left but water?": 1.5, "A snail is faster.": 1.5, "Not even one.": 1.5, "more below you.": 2.6}  # after these words
INNER = {}  # inside a paragraph: (paragraph, the word before the pause) -> length
LEAD, END = 0.8, 9.0
tl = json.loads((EP / "audio" / "timeline.json").read_text(encoding="utf-8")); chap = {s["id"]: s["chapter"] for s in json.loads((EP / "sections.json").read_text(encoding="utf-8"))}
words = json.loads((EP / "audio" / "words.json").read_text(encoding="utf-8")); inner = {}
for (k, w), v in INNER.items(): inner[next(z["e"] for z in words if z["s"] >= tl[k]["start"] - .1 and z["w"] == w)] = v
x, sr = sf.read(EP / "audio" / "narration.wav", always_2d=True, dtype="float32"); assert sr == SR; x = x.mean(1)
# the same volume for every paragraph: a constant gain each, changed only in the silence between two of them
lev = []
for p in tl: z = x[int(p["start"] * SR):int(p["end"] * SR)]; z = z[np.abs(z) > .008]; lev.append(10 * np.log10((z ** 2).mean()))
gain = np.clip(np.median(lev) - np.array(lev), -2, 2); cut_at = [0] + [round((a["end"] + b["start"]) / 2 * SR) for a, b in zip(tl, tl[1:])] + [len(x)]; x = x.copy()
for g, a, b in zip(gain, cut_at, cut_at[1:]): x[a:b] *= 10 ** (g / 20)
print("paragraph gain dB: min %.1f max %.1f" % (gain.min(), gain.max()))
hop = SR // 100; nh = len(x) // hop; r = np.sqrt((x[:nh * hop].reshape(nh, hop) ** 2).mean(1)); on = np.flatnonzero(r > r.max() * .03); S, s0, pv = [], on[0], on[0]
for k in on[1:]:
    if k - pv > 25: S.append([s0 / 100, (pv + 1) / 100]); s0 = k
    pv = k
S.append([s0 / 100, (pv + 1) / 100])
if S[-1][1] - S[-1][0] < .35 and S[-1][0] - S[-2][1] > .25: print("noise after the last word removed:", S[-1]); x[int((S[-1][0] - .08) * SR):] = 0; S.pop()
para = lambda t: max((p for p in tl if p["start"] <= t + .02), key=lambda p: p["start"], default=tl[0])
cuts, rows = [], []
for (_, g0), (g1, _) in zip(S, S[1:]):
    a, b, gap = para(g0 - .05), para(g1 + .05), g1 - g0
    kind = "sentence" if a is b else "chapter" if chap[a["section"]] != chap[b["section"]] else "section" if a["section"] != b["section"] else "title" if a["text"].startswith("Chapter") else "paragraph"
    want = T[kind]
    forced = a is not b and any(a["text"].endswith(k) for k in HOLD) and kind != "chapter"
    for t, v in inner.items():
        if g0 - .35 < t < g1: want, forced = v, True
    if a is not b: want = next((v for k, v in HOLD.items() if a["text"].endswith(k) and kind != "chapter"), want)
    rem = gap - want; rows.append((kind, gap, min(gap, want), a["index"]))
    if rem >= .03:
        n = round(rem * SR); lo, hi = round((g0 + .03) * SR), round((g1 - .03) * SR) - n; e = np.convolve(np.abs(x[lo:hi + n]), np.ones(480) / 480, "same"); q = lo + 240 * int(np.argmin([max(e[z], e[z + n - 1]) for z in range(0, max(1, hi - lo), 240)])); cuts.append((q, n))
    elif rem < -.05 and (a is not b) and kind != "paragraph" or forced and rem < -.03: cuts.append((round((g0 + g1) / 2 * SR), round(rem * SR)))  # too short: add silence
out, at, kn, sh = [], 0, [(0.0, 0.0)], 0
fd = int(.004 * SR)
for q, n in cuts:
    p = x[at:q].copy(); p[-fd:] *= np.linspace(1, 0, fd); out.append(p); kn.append((q / SR, (q - sh) / SR))
    if n < 0: out.append(np.zeros(-n, np.float32)); at = q
    else: at = q + n
    sh += n; kn.append(((q + max(n, 0)) / SR + 1e-6, (q + max(n, 0) - sh) / SR))
    x[at:at + fd] *= np.linspace(0, 1, fd)
kn.append((len(x) / SR, (len(x) - sh) / SR)); out.append(x[at:].copy()); y = np.concatenate(out); f = lambda t: float(np.interp(t, *zip(*kn)))
new = [dict(p, start=round(f(p["start"]), 3), end=round(f(p["end"]), 3)) for p in tl]; new[-1]["end"] = round(f(S[-1][1]) + .06, 3)
# the parts of the film
ep = json.loads((EP / "episode.json").read_text(encoding="utf-8")); plan, first = [], {}
for p in new: first.setdefault(p["section"], p["start"])
st = [0] + [round((first[c["sections"][0]] - LEAD) * FPS) for c in ep["chapters"][1:]]; pre = 0.0
N = round((new[-1]["end"] + END) * FPS); st.append(N)
for c, a, b in zip(ep["chapters"], st, st[1:]): plan.append(dict(id=c["id"], start=round(a / FPS, 4), duration=round((b - a) / FPS, 4), sections=c["sections"], start_frame=a, frames=b - a))
y = np.pad(y, (0, max(0, N * SR // FPS - len(y))))[:N * SR // FPS]
sf.write(E / "audio" / "narration.wav", np.stack([y, y], 1), SR, subtype="PCM_24"); W = lambda p, d: p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
W(E / "audio" / "timeline.json", new); W(E / "audio" / "words.json", [dict(w, s=round(f(w["s"]), 3), e=round(f(w["e"]), 3)) for w in words]); W(R / "plan.json", plan)
for k in T: v = [z for z in rows if z[0] == k]; print(f"{k:9s} {len(v):3d}  longest {max(z[1] for z in v):.2f} -> {max(z[2] for z in v):.2f}  shortened {sum(z[1] - z[2] > .03 for z in v)}  saved {sum(z[1] - z[2] for z in v):.1f} s")
print("film", N, "frames", N / FPS, "s = %d:%04.1f" % divmod(N / FPS, 60), "| was", round(len(x) / SR, 1)); print([(c["id"], "%d:%04.1f" % divmod(c["start"], 60), c["frames"]) for c in plan])
