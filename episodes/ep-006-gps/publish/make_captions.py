"""English captions for the final cut: the exact script, numbers as digits, timed by the word times of the final narration (local Whisper, final_v2/ep/audio/words.json).
From the episode folder: python -X utf8 publish/make_captions.py   -> publish/captions-en.srt, publish/script-en.txt"""
import difflib, json, pathlib, re
A = pathlib.Path("final_v2/ep/audio"); END = 792.7
DIG = [("within sixteen feet, about", "within 16 feet, about"), ("twelve and a half thousand miles up", "12,500 miles up"), ("about three hundred years to get", "about 300 years to get"), ("Three hundred years ago", "300 years ago"),
 ("three thousand miles apart", "3,000 miles apart"), ("a hundred and twenty miles", "120 miles"), ("about a hundred miles", "about 100 miles"), ("More than thirteen hundred men", "More than 1,300 men"), ("up to twenty thousand pounds", "up to £20,000"),
 ("Three hours out of twenty-four", "Three hours out of 24"), ("seventeen miles off", "17 miles off"), ("After forty-seven days", "After 47 days"), ("thirty-nine seconds off", "39 seconds off"), ("about ten miles", "about 10 miles"), ("A hundred miles had become ten.", "100 miles had become 10."),
 ("about a thousand feet in", "about 1,000 feet in"), ("about seventy stations", "about 70 stations"), ("about six hundred feet", "about 600 feet"), ("about thirty satellites", "about 30 satellites"), ("a hundred and eighty-six miles", "186 miles"),
 ("the second of May", "the 2nd of May"), ("about sixty feet", "about 60 feet"), ("usually about sixteen.", "usually about 16."), ("call nine one one", "call 911"), ("to two hundred feet above", "to 200 feet above"), ("At sixteen feet", "At 16 feet"),
 ("up to a hundred times stronger", "up to 100 times stronger"), ("two hundred and twenty-five thousand miles", "225,000 miles"),
 ("Chapter one,", "Chapter 1:"), ("Chapter two,", "Chapter 2:"), ("Chapter three,", "Chapter 3:"), ("Chapter four,", "Chapter 4:"), ("Chapter five,", "Chapter 5:")]
def digits(t):
    for a, b in DIG: t = t.replace(a, b)
    return t
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
tl = json.loads((A / "timeline.json").read_text(encoding="utf-8")); full = " ".join(p["text"] for p in tl)
assert not [a for a, _ in DIG if a not in full], [a for a, _ in DIG if a not in full]
W = json.loads((A / "words.json").read_text(encoding="utf-8")); cues, low = [], []
def split(ws):
    """Two lines of 42 at most; break at a sentence end, else at a comma, else before a joining word, nearest the middle."""
    n = lambda x: len(" ".join(w[0] for w in x))
    ends = [i + 1 for i, w in enumerate(ws[:-1]) if re.search(r"[.?!][\"”]?$", w[0])]
    if ends:
        i = min(ends, key=lambda i: abs(n(ws[:i]) - n(ws) / 2)); return split(ws[:i]) + split(ws[i:])
    if n(ws) <= 80: return [ws]
    def cost(i):
        w = ws[i - 1][0]; nx = norm(ws[i][0]); c = abs(n(ws[:i]) - n(ws) / 2)
        if min(n(ws[:i]), n(ws[i:])) < 16: c += 100
        return c + (0 if re.search(r"[,:;]$", w) else 12 if nx in "and but or who which that with to in on from for of by so when until".split() else 40)
    i = min(range(1, len(ws)), key=cost); return split(ws[:i]) + split(ws[i:])
for p in tl:
    hw = [w for w in W if p["start"] - .25 <= (w["s"] + w["e"]) / 2 <= p["end"] + .25]; sw = digits(p["text"]).split()
    S, H = [norm(w) for w in sw], [norm(w["w"]) for w in hw]; t = [None] * len(sw); sm = difflib.SequenceMatcher(None, S, H, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1): t[i1 + k] = [hw[j1 + k]["s"], hw[j1 + k]["e"]]
        elif op == "replace":
            b, e = hw[j1]["s"], hw[j2 - 1]["e"]
            for k in range(i2 - i1): t[i1 + k] = [b + (e - b) * k / (i2 - i1), b + (e - b) * (k + 1) / (i2 - i1)]
    if sm.ratio() < .85: low.append((p["index"], round(sm.ratio(), 2), " ".join(H)))
    for i, x in enumerate(t):
        if x is None:
            b = t[i - 1][1] if i else p["start"]; e = next((y[0] for y in t[i + 1:] if y), p["end"]); t[i] = [b, max(b, e)]
    t[0][0] = max(t[0][0], p["start"])
    cues += [[c[0][1], c[-1][2], " ".join(w[0] for w in c)] for c in split([(w, *x) for w, x in zip(sw, t)])]
out = []                                              # join very short sentences to a neighbour within the same breath
for c in cues:
    if out and c[0] - out[-1][1] < .7 and len(out[-1][2]) + len(c[2]) < 80 and (c[1] - c[0] < 1.3 or out[-1][1] - out[-1][0] < 1.3): out[-1][1] = c[1]; out[-1][2] += " " + c[2]
    else: out.append(c)
for i, c in enumerate(out):
    nxt = out[i + 1][0] if i + 1 < len(out) else END; c[1] = min(max(c[1] + .35, c[0] + 1.2), nxt - .04)
def two(t):
    if len(t) <= 42: return t
    sp = [i for i, ch in enumerate(t) if ch == " "]
    return (lambda i: t[:i] + "\n" + t[i + 1:])(min(sp, key=lambda i: max(i, len(t) - i) - (3 if t[i - 1] in ",.;:?!" else 0)))
def ts(s): m = round(s * 1000); return "%02d:%02d:%02d,%03d" % (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000)
P = pathlib.Path("publish"); (P / "captions-en.srt").write_text("\n".join(f"{i}\n{ts(c[0])} --> {ts(c[1])}\n{two(c[2])}\n" for i, c in enumerate(out, 1)), encoding="utf-8", newline="\n")
CH = {"0": "Opening", "1": "Chapter 1: The star", "2": "Chapter 2: The clock", "3": "Chapter 3: The radio", "4": "Chapter 4: The satellite", "5": "Chapter 5: The dot", "6": "The end"}; sec = {}
for p in tl: sec.setdefault(p["section"][0], []).append(p["text"])
(P / "script-en.txt").write_text("\n\n".join(CH[k] + "\n\n" + "\n\n".join(v) for k, v in sec.items()) + "\n", encoding="utf-8", newline="\n")
assert " ".join(c[2] for c in out).split() == digits(full).split(), "words lost"
assert all(x[0] < x[1] <= y[0] for x, y in zip(out, out[1:])), "overlap"
print(len(out), "cues; longest line", max(len(l) for c in out for l in two(c[2]).split("\n")), "; fastest chars/s", sorted(((round(len(c[2]) / (c[1] - c[0]), 1), c[2]) for c in out), reverse=True)[:4], "; shortest", round(min(c[1] - c[0] for c in out), 2), "; last ends", round(out[-1][1], 2))
print("weak matches", low)
