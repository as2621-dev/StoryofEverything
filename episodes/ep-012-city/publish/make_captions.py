"""English captions for the film: the exact script, numbers as digits, timed by the corrected word times of the voice (build_r1/lib12.py, EPW). Same maker as ep-007's.
From episodes/ep-012-city:  python -X utf8 publish/make_captions.py   -> publish/captions-en.srt, publish/script-en.txt"""
import pathlib, re, sys
sys.path.insert(0, "build_r1")
from lib12 import CH, EPW, PLAN, START, TL, tok
END = sum(c["frames"] for c in PLAN) / 30 - .5; P = pathlib.Path("publish"); norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
DIG = [("twenty-three thousand years ago.", "23,000 years ago."), ("almost fifteen hundred feet up.", "almost 1,500 feet up."), ("Thirty-three million people live here.", "33 million people live here."), ("up to fifteen people a day", "up to 15 people a day"), ("more than a hundred people come", "more than 100 people come"), ("maybe three million.", "maybe 3 million."),
 ("eleven thousand years later.", "11,000 years later."), ("maybe two hundred people.", "maybe 200 people."), ("weighs two hundred pounds.", "weighs 200 pounds."), ("everybody, two hundred people.", "everybody, 200 people."), ("Iraq, five thousand years ago.", "Iraq, 5,000 years ago."), ("About forty thousand people live", "About 40,000 people live"), ("fill eight hundred bathtubs.", "fill 800 bathtubs."),
 ("has more than a hundred jobs,", "has more than 100 jobs,"), ("how forty thousand strangers", "how 40,000 strangers"), ("But all forty thousand people", "But all 40,000 people"), ("it is forty-five hundred years old.", "it is 4,500 years old."), ("around seven hundred wells.", "around 700 wells."), ("more than three hundred miles away,", "more than 300 miles away,"), ("more than a thousand towns", "more than 1,000 towns"),
 ("India, five hundred years ago.", "India, 500 years ago."), ("More than two hundred and fifty thousand people", "More than 250,000 people"), ("About five hundred grains,", "About 500 grains,"), ("as much as twelve people", "as much as 12 people"), ("a thousand miles away.", "1,000 miles away."), ("In a hundred years", "In 100 years"), ("from about a hundred thousand people", "from about 100,000 people"), ("more than four million.", "more than 4 million."),
 ("Seventeen hundred grains,", "1,700 grains,"), ("for seventy loaves", "for 70 loaves"), ("More than eight thousand grains.", "More than 8,000 grains."), ("more than three thousand babies", "more than 3,000 babies"), ("Chapter one,", "Chapter 1:"), ("Chapter two,", "Chapter 2:"), ("Chapter three,", "Chapter 3:"), ("Chapter four,", "Chapter 4:"), ("Chapter five,", "Chapter 5:")]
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
NAME = {"0": "Opening", "1": "Chapter 1: The Baby", "2": "Chapter 2: The Seed", "3": "Chapter 3: The List", "4": "Chapter 4: The Brick", "5": "Chapter 5: The Bread", "6": "The end"}; sec = {}
for p in TL: sec.setdefault(p["section"][0], []).append(p["text"])
(P / "script-en.txt").write_text("\n\n".join(NAME[k] + "\n\n" + "\n\n".join(v) for k, v in sec.items()) + "\n", encoding="utf-8", newline="\n")
full = " ".join(p["text"] for p in TL)
for a, b in DIG: full = full.replace(a, b)
assert " ".join(c[2] for c in out).split() == full.split(), "words lost"; assert all(x[0] < x[1] <= y[0] for x, y in zip(out, out[1:])), "overlap"
print(len(out), "cues; longest line", max(len(l) for c in out for l in two(c[2]).split("\n")), "; fastest chars/s", sorted(((round(len(c[2]) / (c[1] - c[0]), 1), c[2]) for c in out), reverse=True)[:4], "; shortest", round(min(c[1] - c[0] for c in out), 2), "; last ends", round(out[-1][1], 2), "; number words left:", re.findall(r"\b(?:hundred|thousand|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b[^.]{0,30}", full))
