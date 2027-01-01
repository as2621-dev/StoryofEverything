"""The script's own words on the times that Whisper heard: Whisper writes "39" for "thirty-nine" and leaves full stops out, and then neither the pauses between sentences nor a word looked up by its spelling are found.
  python -X utf8 final_v1/script_words.py     ep/audio/words.json (kept as words.heard.json) + the text in timeline.json -> ep/audio/words.json"""
import difflib, json, pathlib, re
A = pathlib.Path(__file__).resolve().parent / "ep/audio"; J = lambda p: json.loads(p.read_text(encoding="utf-8")); H = A / "words.heard.json"
if not H.exists(): H.write_text((A / "words.json").read_text(encoding="utf-8"), encoding="utf-8")
heard, tl, out, n = J(H), J(A / "timeline.json"), [], lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
for p in tl:
    S = p["text"].split(); W = [w for w in heard if p["start"] - .1 <= w["s"] < p["end"] - .02]
    for op, a, b, c, d in difflib.SequenceMatcher(None, [n(s) for s in S], [n(w["w"]) for w in W], autojunk=False).get_opcodes():
        if op == "equal": out += [dict(w, w=s) for s, w in zip(S[a:b], W[c:d])]; continue
        t0 = W[c]["s"] if d > c else (W[c - 1]["e"] if c else p["start"]); t1 = W[d - 1]["e"] if d > c else (W[c]["s"] if c < len(W) else p["end"]); L = [len(s) for s in S[a:b]]; t = t0
        print(p["index"], op, "script:", " ".join(S[a:b]) or "-", "| heard:", " ".join(w["w"] for w in W[c:d]) or "-", round(t0, 2), round(t1, 2))
        for s, l in zip(S[a:b], L): e = t + (t1 - t0) * l / sum(L); out.append({"w": s, "s": round(t, 3), "e": round(e, 3)}); t = e
assert [w["w"] for w in out] == [s for p in tl for s in p["text"].split()] and all(a["s"] <= b["s"] + .001 for a, b in zip(out, out[1:]))
(A / "words.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8"); print(len(heard), "heard ->", len(out), "words of the script")
