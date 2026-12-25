"""Word times on the real onsets: Whisper folds a pause into the word after (or before) it, so a word that spans a silence is moved to its own side.
  uvx --with numpy --with soundfile python -X utf8 build_r5/tools/refine.py   -> build_r5/words_old.json, build_r5/words_new.json (and final_v5/ep/audio/words.json)"""
import json, pathlib, numpy as np, soundfile as sf
EP = pathlib.Path(__file__).resolve().parents[2]
def segs(f):
    x, sr = sf.read(f, always_2d=True, dtype="float32"); x = x.mean(1); hop = sr // 100; n = len(x) // hop; r = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)); on = np.flatnonzero(r > r.max() * .03); S, s0, pv = [], on[0], on[0]
    for k in on[1:]:
        if k - pv > 18: S.append((s0 / 100, (pv + 1) / 100)); s0 = k
        pv = k
    S.append((s0 / 100, (pv + 1) / 100)); return S
def refine(w, S):
    w = [dict(x) for x in w]; gaps = [(a[1], b[0]) for a, b in zip(S, S[1:])]; n = 0
    for x in w:
        for g0, g1 in gaps:
            if g1 <= x["s"] or g0 >= x["e"]: continue
            before, after = max(0, g0 - x["s"]), max(0, x["e"] - g1); n += 1
            if not before and not after:  # wholly inside the silence: to its nearer side
                if g1 - x["e"] <= x["s"] - g0 + .3: x["s"], x["e"] = g1, max(x["e"], g1 + .04)
                else: x["s"], x["e"] = g0 - .06, g0
            elif after > before: x["s"] = g1
            else: x["e"] = max(g0, x["s"] + .05)
    for a, b in zip(w, w[1:]):
        if b["s"] < a["s"]: b["s"] = a["s"] + .02
        if a["e"] > b["s"]: a["e"] = max(a["s"] + .02, b["s"])
    return w, n
for name, d in (("old", EP / "v4_sources" / "audio"), ("new", EP / "final_v5" / "ep" / "audio")):
    src = d / "words.json"; raw = EP / "build_r5" / f"words_{name}_raw.json"
    if name == "old" or not raw.exists() or raw.stat().st_mtime < (d / "narration.wav").stat().st_mtime:
        if name == "new": raw = EP / "build_r5" / "heard_final.json"  # heard on the final file itself
        else: raw = src
    w, n = refine(json.loads(raw.read_text(encoding="utf-8")), segs(d / "narration.wav")); (EP / "build_r5" / f"words_{name}.json").write_text(json.dumps([dict(x, s=round(x["s"], 3), e=round(x["e"], 3)) for x in w]), encoding="utf-8")
    if name == "new": (d / "words.json").write_text(json.dumps([dict(x, s=round(x["s"], 3), e=round(x["e"], 3)) for x in w]), encoding="utf-8")
    print(name, len(w), "words,", n, "moved off a silence")
