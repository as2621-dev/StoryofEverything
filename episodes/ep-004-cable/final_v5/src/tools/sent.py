"""Sentences with their times, local to the film's part.  python -X utf8 sent.py old|new [c0 ...]"""
import json, pathlib, re, difflib, sys
EP = pathlib.Path(__file__).resolve().parents[2]; N = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("-", " ").replace(",", ""))
def load(which):
    d = EP / ("v4_sources" if which == "old" else "final_v5/ep"); J = lambda f: json.loads((d / f).read_text(encoding="utf-8"))
    tl, w = J("audio/timeline.json"), J("audio/words.json"); plan = json.loads((EP / ("build_r4/plan.json" if which == "old" else "build_r5/plan.json")).read_text(encoding="utf-8")); plan = plan["chapters"] if isinstance(plan, dict) else plan
    return tl, w, plan
def tokens(which):
    """every script token with its paragraph, sentence, clause and spoken time"""
    tl, w, plan = load(which); s = []
    for p in tl:
        for q, sen in enumerate(re.split(r"(?<=[.?!])\s+", p["text"])):
            for r, cl in enumerate(re.split(r"(?<=[,:;])\s+", sen)):
                for t in N(cl): s.append([t, p["index"], q, r, None, None])
    # number words: 'nineteen eighty eight' is written '1988' in the script and in the transcript alike
    h = [(t, k) for k, x in enumerate(w) for t in N(x["w"])]
    # match paragraph by paragraph, so a repeated word cannot jump
    for p in tl:
        ids = [i for i, x in enumerate(s) if x[1] == p["index"]]; hh = [(t, k) for t, k in h if p["start"] - .4 <= w[k]["s"] <= p["end"] + .4]
        for b in difflib.SequenceMatcher(None, [s[i][0] for i in ids], [t for t, _ in hh], autojunk=False).get_matching_blocks():
            for k in range(b.size): x = w[hh[b.b + k][1]]; s[ids[b.a + k]][4:] = [x["s"], x["e"]]
    return s, tl, plan
if __name__ == "__main__":
    s, tl, plan = tokens(sys.argv[1]); want = sys.argv[2:]
    for c in plan:
        if want and c["id"] not in want: continue
        o, D = c["start"], c["duration"]; print(f"\n== {c['id']}  film {o:.2f}  length {D:.2f}  frames {c['frames']}")
        for p in tl:
            if not (o - .3 <= p["start"] < o + D - .3): continue
            sen = {}
            for x in s:
                if x[1] == p["index"]: sen.setdefault((x[2], x[3]), []).append(x)
            cl = [re.split(r"(?<=[,:;])\s+", q) for q in re.split(r"(?<=[.?!])\s+", p["text"])]
            for (q, r), v in sen.items():
                tm = [x for x in v if x[4] is not None]
                a, b = (tm[0][4] - o, tm[-1][5] - o) if tm else (-1, -1); print(f"  p{p['index']:<2d} {a:7.2f} {b:7.2f}  {cl[q][r]}")
