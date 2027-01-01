"""English captions for the final cut: the exact script, numbers as digits, timed by the corrected word times of the voice (build_r1/lib9.py, EPW). As in episodes/ep-007-freezer/publish.
From the episode folder: python -X utf8 publish/make_captions.py   -> publish/captions-en.srt, publish/script-en.txt"""
import os, pathlib, re, sys
sys.path.insert(0, "build_r1")
from lib9 import CH, EPW, PLAN, START, TL, tok
END = sum(c["frames"] for c in PLAN) / 30 - .5; P = pathlib.Path("publish"); norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
DIG = [("three hundred thousand years ago.", "300,000 years ago."), ("from fifty-five miles away.", "from 55 miles away."), ("thirty-three thousand years old,", "33,000 years old,"), ("more than two hundred miles away.", "more than 200 miles away."), ("that are forty-five hundred years old.", "that are 4,500 years old."),
 ("about fourteen hundred miles away.", "about 1,400 miles away."), ("needs thirty months", "needs 30 months"), ("about two thousand years old.", "about 2,000 years old."), ("more than sixteen pounds", "more than 16 pounds"), ("almost three thousand miles away.", "almost 3,000 miles away."),
 ("about forty days.", "about 40 days."), ("later, a hundred and twenty ships", "later, 120 ships"), ("as seven thousand soldiers", "as 7,000 soldiers"), ("once sixteen feet up.", "once 16 feet up."), ("more than five thousand miles from", "more than 5,000 miles from"),
 ("Almost seven thousand Roman", "Almost 7,000 Roman"), ("in the fifteen hundreds.", "in the 1500s."), ("more than ten thousand miles away.", "more than 10,000 miles away."), ("about thirty miles by", "about 30 miles by"), ("more than a thousand miles by", "more than 1,000 miles by"),
 ("as ten thousand trucks,", "as 10,000 trucks,"), ("only twenty-five people.", "only 25 people."), ("as two thousand camels.", "as 2,000 camels."), ("almost thirty years,", "almost 30 years,"), ("More than twelve million", "More than 12 million"),
 ("for twenty-four thousand metal", "for 24,000 metal"), ("be ninety miles long.", "be 90 miles long."), ("about a hundred and fifty copies.", "about 150 copies."), ("is two hundred thirty-nine thousand miles", "is 239,000 miles"), ("every twenty-six months.", "every 26 months."),
 ("in fifty-five languages.", "in 55 languages."), ("Chapter one,", "Chapter 1:"), ("Chapter two,", "Chapter 2:"), ("Chapter three,", "Chapter 3:"), ("Chapter four,", "Chapter 4:"),
 ("Chapter five,", "Chapter 5:")]
used = set()


def timed(p):
    """the paragraph's words as they are shown, each with its start and end in film seconds"""
    i, o, L = 0, START[CH[p["section"]]], []
    for x in p["text"].split():
        k = len(tok(x)); q = EPW[p["index"]][i:i + k]; i += k
        if q: L.append([x, o + q[0][1], o + q[-1][2]])
        else: L[-1][0] += " " + x
    for a, b in DIG:
        A, B, j = a.split(), b.split(), 0
        while j <= len(L) - len(A):
            if [w[0] for w in L[j:j + len(A)]] == A:
                s = L[j:j + len(A)]; n = 0; m = 0
                while n < min(len(A), len(B)) and A[n] == B[n]: n += 1
                while m < min(len(A), len(B)) - n and A[-1 - m] == B[-1 - m]: m += 1
                mid, new = s[n:len(A) - m], B[n:len(B) - m]; t0, t1 = mid[0][1], mid[-1][2]
                L[j:j + len(A)] = s[:n] + [[x, t0 + (t1 - t0) * k / len(new), t0 + (t1 - t0) * (k + 1) / len(new)] for k, x in enumerate(new)] + s[len(A) - m:]; used.add(a); j += len(B)
            else: j += 1
    return L


def split(ws):
    """Two lines of 42 at most; break at a sentence end, else at a comma, else before a joining word, nearest the middle."""
    n = lambda x: len(" ".join(w[0] for w in x)); ends = [i + 1 for i, w in enumerate(ws[:-1]) if re.search(r"[.?!][\"”]?$", w[0])]
    if ends: i = min(ends, key=lambda i: abs(n(ws[:i]) - n(ws) / 2)); return split(ws[:i]) + split(ws[i:])
    if n(ws) <= 80: return [ws]
    def cost(i):
        w = ws[i - 1][0]; nx = norm(ws[i][0]); c = abs(n(ws[:i]) - n(ws) / 2) + (100 if min(n(ws[:i]), n(ws[i:])) < 16 else 0)
        return c + (0 if re.search(r"[,:;]$", w) else 12 if nx in "and but or who which that with to in on from for of by so when until".split() else 40)
    i = min(range(1, len(ws)), key=cost); return split(ws[:i]) + split(ws[i:])


T = [timed(p) for p in TL]; assert used == {a for a, _ in DIG}, {a for a, _ in DIG} - used
out = []                                              # join very short sentences to a neighbour within the same breath
for c in ([c[0][1], c[-1][2], " ".join(w[0] for w in c)] for L in T for c in split(L)):
    if out and c[0] - out[-1][1] < .7 and len(out[-1][2]) + len(c[2]) < 80 and (c[1] - c[0] < 1.3 or out[-1][1] - out[-1][0] < 1.3): out[-1][1] = c[1]; out[-1][2] += " " + c[2]
    else: out.append(c)
for i, c in enumerate(out):                           # a line that is spoken fast comes up a little earlier, in the pause before it
    if len(c[2]) > 19 * (c[1] - c[0] + .35): lo = max(out[i - 1][1] + .3, out[i - 1][0] + max(1.2, len(out[i - 1][2]) / 19)) if i else 0; c[0] = min(c[0], max(lo, c[0] - .5))
for i, c in enumerate(out): c[1] = min(max(c[1] + .35, c[0] + 1.2), (out[i + 1][0] if i + 1 < len(out) else END) - .04)


def two(t):
    if len(t) <= 42: return t
    sp = [i for i, ch in enumerate(t) if ch == " "]
    return (lambda i: t[:i] + "\n" + t[i + 1:])(min(sp, key=lambda i: max(i, len(t) - i) - (3 if t[i - 1] in ",.;:?!" else 0)))


def ts(s): m = round(s * 1000); return "%02d:%02d:%02d,%03d" % (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000)


(P / "captions-en.srt").write_text("\n".join(f"{i}\n{ts(c[0])} --> {ts(c[1])}\n{two(c[2])}\n" for i, c in enumerate(out, 1)), encoding="utf-8", newline="\n")
NAME = {"0": "Opening", "1": "Chapter 1: The Stone", "2": "Chapter 2: The Bead", "3": "Chapter 3: The Peppercorn", "4": "Chapter 4: The Chili", "5": "Chapter 5: The Grain of Rice", "6": "The end"}; sec = {}
for p in TL: sec.setdefault(p["section"][0], []).append(p["text"])
(P / "script-en.txt").write_text("\n\n".join(NAME[k] + "\n\n" + "\n\n".join(v) for k, v in sec.items()) + "\n", encoding="utf-8", newline="\n")
full = " ".join(p["text"] for p in TL)
for a, b in DIG: full = full.replace(a, b)
assert " ".join(c[2] for c in out).split() == full.split(), "words lost"; assert all(x[0] < x[1] <= y[0] for x, y in zip(out, out[1:])), "overlap"
print(len(out), "cues; longest line", max(len(l) for c in out for l in two(c[2]).split("\n")), "; fastest chars/s", sorted(((round(len(c[2]) / (c[1] - c[0]), 1), c[2]) for c in out), reverse=True)[:4], "; shortest", round(min(c[1] - c[0] for c in out), 2), "; last ends", round(out[-1][1], 2), "; number words left:", re.findall(r"\b(?:hundred|thousand|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b[^.]{0,30}", full))
