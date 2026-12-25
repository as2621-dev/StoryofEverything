"""English captions for the v5 cut: the exact script, numbers as digits, timed by local Whisper on the final narration.
From the repo root: uvx --with faster-whisper --with numpy --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" python -X utf8 <this file>"""
import difflib, glob, json, os, pathlib, re, site, subprocess
for sp in site.getsitepackages():
    for b in glob.glob(os.path.join(sp, "nvidia", "*", "bin")):
        os.environ["PATH"] = b + os.pathsep + os.environ["PATH"]; os.add_dll_directory(b)
import numpy as np
from faster_whisper import WhisperModel
EP = pathlib.Path("episodes/ep-004-cable"); A = EP / "final_v5/ep/audio"; END = 782.5
DIG = [("about eight hours", "about 8 hours"), ("The bird took about two.", "The bird took about 2."), ("ninety-nine percent", "99 percent"),
 ("more than eleven thousand", "more than 11,000"), ("about seventy-five miles", "about 75 miles"), ("forty-five pigeons", "45 pigeons"),
 ("about forty miles", "about 40 miles"), ("ten days", "10 days"), ("about twenty miles", "about 20 miles"), ("is about two thousand.", "is about 2,000."),
 ("the sixteenth of August", "the 16th of August"), ("ninety-eight words", "98 words"), ("sixteen hours", "16 hours"), ("about ten minutes", "about 10 minutes"),
 ("the first of September", "the 1st of September"), ("two thousand volts", "2,000 volts"), ("twelve days", "12 days"), ("twelve minutes", "12 minutes"),
 ("more than a hundred years", "more than 100 years"), ("sixty-five feet", "65 feet"), ("for sixty miles", "for 60 miles"), ("forty thousand phone calls", "40,000 phone calls"),
 ("every forty or fifty miles", "every 40 or 50 miles"), ("about six hundred cables", "about 600 cables"), ("About a hundred thousand people", "About 100,000 people"),
 ("fifty-seven miles", "57 miles"), ("thirty-eight days", "38 days"), ("three hundred miles up", "300 miles up"), ("four hundred and fifty trillion", "450 trillion"),
 ("four hundred and eighty", "480"), ("Chapter one,", "Chapter 1:"), ("Chapter two,", "Chapter 2:"), ("Chapter three,", "Chapter 3:"),
 ("Chapter four,", "Chapter 4:"), ("Chapter five,", "Chapter 5:")]
def digits(t):
    for a, b in DIG: t = t.replace(a, b)
    return t
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
tl = json.loads((A / "timeline.json").read_text(encoding="utf-8")); full = " ".join(p["text"] for p in tl)
assert not [a for a, _ in DIG if a not in full], [a for a, _ in DIG if a not in full]
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / "narration.wav"), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
a = np.frombuffer(pcm, np.float32); m = WhisperModel("large-v3", device="cuda", compute_type="float16")
cues, low = [], []
def split(ws):
    """Two lines of 42 at most; break at a sentence end, else at a comma, else before a joining word, nearest the middle."""
    n = lambda x: len(" ".join(w[0] for w in x))
    ends = [i + 1 for i, w in enumerate(ws[:-1]) if re.search(r"[.?!][\"”]?$", w[0])]
    if ends:
        i = min(ends, key=lambda i: abs(n(ws[:i]) - n(ws) / 2)); L, R = split(ws[:i]), split(ws[i:])
        return L + R
    if n(ws) <= 80: return [ws]
    def cost(i):
        w = ws[i - 1][0]; nx = norm(ws[i][0])
        c = abs(n(ws[:i]) - n(ws) / 2)
        if min(n(ws[:i]), n(ws[i:])) < 16: c += 100
        return c + (0 if re.search(r"[,:;]$", w) else 12 if nx in "and but or who which that with to in on from for of by worth".split() else 40)
    i = min(range(1, len(ws)), key=cost); return split(ws[:i]) + split(ws[i:])
for p in tl:
    s0 = max(0, p["start"] - .2); seg = a[int(s0 * 16000):int((p["end"] + .3) * 16000)]
    hw = [w for s in m.transcribe(seg, language="en", beam_size=5, word_timestamps=True)[0] for w in s.words]
    sw = digits(p["text"]).split()
    S, H = [norm(w) for w in sw], [norm(w.word) for w in hw]
    t = [None] * len(sw); sm = difflib.SequenceMatcher(None, S, H, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1): t[i1 + k] = [s0 + hw[j1 + k].start, s0 + hw[j1 + k].end]
        elif op == "replace":
            b, e = s0 + hw[j1].start, s0 + hw[j2 - 1].end
            for k in range(i2 - i1): t[i1 + k] = [b + (e - b) * k / (i2 - i1), b + (e - b) * (k + 1) / (i2 - i1)]
    if sm.ratio() < .85: low.append((p["index"], round(sm.ratio(), 2), " ".join(H)))
    for i, x in enumerate(t):
        if x is None:
            b = t[i - 1][1] if i else p["start"]; e = next((y[0] for y in t[i + 1:] if y), p["end"]); t[i] = [b, max(b, e)]
    t[0][0] = min(t[0][0], p["start"] + .1) if t[0][0] < p["start"] else t[0][0]
    cues += [[c[0][1], c[-1][2], " ".join(w[0] for w in c)] for c in split([(w, *x) for w, x in zip(sw, t)])]
# join very short sentences to a neighbour within the same breath
out = []
for c in cues:
    if out and c[0] - out[-1][1] < .7 and len(out[-1][2]) + len(c[2]) < 80 and (c[1] - c[0] < 1.3 or out[-1][1] - out[-1][0] < 1.3):
        out[-1][1] = c[1]; out[-1][2] += " " + c[2]
    else: out.append(c)
for i, c in enumerate(out):
    nxt = out[i + 1][0] if i + 1 < len(out) else END
    c[1] = min(max(c[1] + .35, c[0] + 1.2), nxt - .04)
def two(t):
    if len(t) <= 42: return t
    sp = [i for i, ch in enumerate(t) if ch == " "]
    return (lambda i: t[:i] + "\n" + t[i + 1:])(min(sp, key=lambda i: max(i, len(t) - i) - (3 if t[i - 1] in ",.;:?!" else 0)))
ts = lambda s: "%02d:%02d:%02d,%03d" % (s // 3600, s % 3600 // 60, s % 60, round(s % 1 * 1000) % 1000)
f = EP / "publish/captions-en.srt"
f.write_text("\n".join(f"{i}\n{ts(c[0])} --> {ts(c[1])}\n{two(c[2])}\n" for i, c in enumerate(out, 1)), encoding="utf-8", newline="\n")
assert " ".join(c[2] for c in out).split() == digits(" ".join(p["text"] for p in tl)).split(), "words lost"
assert all(x[0] < x[1] <= y[0] for x, y in zip(out, out[1:])), "overlap"
print(len(out), "cues; longest line", max(len(l) for c in out for l in two(c[2]).split("\n")), "; fastest chars/s", sorted(((round(len(c[2]) / (c[1] - c[0]), 1), c[2]) for c in out), reverse=True)[:4], "; shortest", round(min(c[1] - c[0] for c in out), 2))
print("weak matches", low)
