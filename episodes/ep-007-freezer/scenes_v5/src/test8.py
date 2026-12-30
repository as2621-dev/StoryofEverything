"""Test clips of cut v2, before the new voice exists.  python -X utf8 test8.py t0 [t4 ...]   then mix8.py lays the sound under them
Lines that did not change have v1's own voice; new lines are silent and stand as captions (clip.json), at the narrator's pace, so every picture already meets its word.
t0 the channel intro and what comes after it   t4 the ice house   t5 the voyage   t7 waiting for the winter   t8 the staircase   t9 the closing card   spans: the living parts of chapter 1"""
import json, re, sys
import lib7
from lib7 import CH, EPW, LENG, N, PLAN, R, START, TL, build, tok, w, we
SFX = json.loads((R.parents[2] / "assets/sfx/manifest.json").read_text(encoding="utf-8"))
SEC = {p["index"]: START[CH[p["section"]]] for p in TL}; TXT = {p["index"]: p["text"] for p in TL}

class Talk:
    """a paragraph list for one clip: .p() a new paragraph, .v() v1's own voice from the first to the last words, .n() a new line, .g() a pause"""
    def __init__(s, t=0): s.t, s.k, s.words, s.voice, s.caps = t, 0, {}, [], []
    def p(s, k=None): s.k = k or s.k + 1; s.words[s.k] = []; return s
    def g(s, sec): s.t += sec; return s
    def v(s, p, first, last):
        L = EPW[p]; ix = lambda q: next(i for i in range(len(L)) if [x[0] for x in L[i:i + len(q)]] == q); i, q = ix(tok(first)), tok(last); j = ix(q) + len(q); a, z = min(L[i][1], L[i + 1][1]), L[j - 1][2]
        s.voice.append([round(s.t - .06, 3), round(SEC[p] + a - .06, 3), round(z - a + .2, 3)]); s.words[s.k] += [[x, round(b - a + s.t, 3), round(e - a + s.t, 3)] for x, b, e in L[i:j]]
        raw = [(x, k, m[0]) for k, m in enumerate(re.finditer(r"\S+", TXT[p])) for x in tok(m[0])]; assert [r[0] for r in raw] == [x[0] for x in L], p
        s.cap([(k, r, b - a + s.t, e - a + s.t) for (_, k, r), (_, b, e) in zip(raw[i:j], L[i:j])], "voice"); s.t += z - a; return s
    def cap(s, words, kind):
        """one caption for every sentence: [from, to, text, kind]"""
        line = []
        for q in words:
            if not line or line[-1][0] != q[0]: line.append(q)
            else: line[-1] = (*line[-1][:3], q[3])
            nxt = words[words.index(q) + 1:][:1]
            if q[1][-1] in ".?!" and not (nxt and nxt[0][0] == q[0]) or not nxt: s.caps.append([round(line[0][2] - .12, 3), round(line[-1][3] + .4, 3), " ".join(x[1] for x in line), kind]); line = []
        for a, b in zip(s.caps, s.caps[1:]): a[1] = min(a[1], b[0] - .02)
    def n(s, text, pace=15.5):
        q = []
        for i, m in enumerate(re.finditer(r"\S+", text)):
            for x in tok(m[0]): d = (len(x) + 1) / pace; s.words[s.k].append([x, round(s.t, 3), round(s.t + d * .92, 3)]); q.append((i, m[0], s.t, s.t + d)); s.t += d
            s.t += .3 if m[0][-1] in ",:" else .62 if m[0][-1] in ".?!" and m.end() < len(text) else 0
        s.cap(q, "new"); return s
    def at(s, k, words, n=1):
        q = tok(words); L = s.words[k]; h = [L[i][1] for i in range(len(L)) if [x[0] for x in L[i:i + len(q)]] == q]; return h[n - 1]

def part(name, sec, epp, scenes, talk=None, sfx=(), music=()):
    """music: [at, from (seconds of film v1, or a wav file), length, dB, fade in, fade out]"""
    assert not (bad := {x[1] for x in sfx} - set(SFX)), bad
    n = round(sec * 30); PLAN.append({"id": name, "frames": n, "start_frame": 0, "sections": []}); LENG[name] = n / 30; START[name] = 0; words = talk.words if talk else {}
    build(name, scenes, sorted(sfx)); f = R / name / "proj/index.html"; t = f.read_text(encoding="utf-8")
    t = t.replace(f'window.EPP = "{name}"', f'window.EPP = "{epp}"').replace("window.EPW = {};", "window.EPW = " + json.dumps(words, separators=(",", ":")) + ";"); f.write_text(t, encoding="utf-8", newline="\n")
    (R / name / "clip.json").write_text(json.dumps({"id": name, "frames": n, "voice": talk.voice if talk else [], "captions": talk.caps if talk else [], "music": list(music)}, indent=1, ensure_ascii=False), encoding="utf-8")
sl = lambda t, note, g=-10: (t, "paper_slide", g, note)
pop = lambda t, note, g=-9: (t, "ui_pop", g, note)
go = lambda t, note, g=-12: (t, "ui_whoosh_short", g, note)

def t0():
    T = Talk(.5).p().v(2, "so how did", "good for"); s = round(T.t + .12, 3); e = s + 4.4; T.g(.12 + 4.4 + .55)
    T.p().v(3, "everything around", "stop moving").g(.75).n("In hot chocolate, they race around. In cold water, they are slower. In an ice cube, they only tremble in their places.").g(.7).n("Hot means fast. Cold means slow."); a = lambda x: T.at(2, x)
    print(f"intro {s} - {e:.3f}, words end {T.t:.2f}")
    fx = [(s, "waves", -9, "the sea rises", 4.6), (s, "ui_whoosh", -9, "the sea rises"), (s + .62, "paper_slide", -9, "the left coast folds up"), (s + .84, "paper_slide", -10, "the right coast folds up"), (s + .72, "wing_flap", -11, "the pelican"), (s + 1.1, "wing_flap", -11, "the pelican"), (s + 1.47, "wing_flap", -12, "the pelican"), (s + 1.8, "wing_flap", -14, "the pelican"),
          (s + 1.66, "stamp", -5, "the ice lands on the compass"), (s + 1.68, "glass_clink", -9, "ice"), (s + 1.86, "ui_whoosh_short", -12, "the name opens"), (s + 2.5, "ui_click_soft", -10, "Interesting"), (s + 2.6, "splash", -6, "the ice falls into the sea"), (s + 3.9, "waves", -8, "the sea rises again", 2.0), (s + 3.95, "ui_whoosh", -11, "the sea rises again"),
          go(a("everything") - .2, "the magnifying glass", -14), go(a("tiny bits") - .3, "over the table", -15), pop(a("in hot") - .1, "the first lens"), (a("they race") - .1, "boil", -15, "the atoms race", 2.2), pop(a("in cold") - .1, "the second lens"), pop(a("in an ice") - .1, "the third lens"), (a("they only"), "ice_crack", -17, "ice"), (a("hot means"), "stamp", -9, "hot = fast"), (a("cold means"), "stamp", -9, "cold = slow")]
    part("t0", T.t + 1.6, "c0", [N("split", 0, src="../c0/split"), N("intro", s, wipe=.5, src="../c0/intro", own=True), N("drinks", e, wipe=0, src="../c0/drinks")], T, fx, [[0, 36.71 - .5 + .5, s + .1, 0, .3, .5], [s, "t0/intro_music.wav", 5.6, 0, 0, 0], [e + .3, 44.6, T.t + 1.6 - e - .3, 0, .8, 1.2]])
    # the words of the closing question belong to paragraph 2 of the film
    f = R / "t0/proj/index.html"; t = f.read_text(encoding="utf-8"); f.write_text(t.replace('window.EPW = {"1":', 'window.EPW = {"2":').replace(',"2":[["everything"', ',"3":[["everything"'), encoding="utf-8", newline="\n")
def t4():
    T = Talk(.55).p(); T.words[1] = [[x, -9, -8.9] for x in tok("tudor was twenty two")]
    T.v(9, "his family", "ice house").g(.32).n("a small building where the winter's ice was kept until the summer.").g(.75).v(9, "so as a boy", "in summer"); a = lambda x: T.at(1, x); cut = a("where the winter's") - .85
    fx = [(.05, "storm", -17, "winter wind", cut + 1.6), (.1, "march", -14, "steps in the snow", cut), pop(a("ice house") - .05, "the ice house", -11), sl(cut + .05, "the house is cut open"), *[(a("where the winter's") - .29 + (a("was kept") - a("where the winter's") + .3) * i / 4.4, "thud", -9 - i % 2, "a row of ice") for i in range(5)],
          *[(a("was kept") + .1 + i * .28, "drip", -11 - i % 3, "the snow melts") for i in range(6)], *[(a("was kept") - .3 + (a("until the summer") + 1.1 - a("was kept")) * (i - .15) / 5, "ui_click_soft", -14, "a new month") for i in range(1, 6)], pop(a("so as a boy") - .1, "the boy"), (a("ice cream"), "glass_clink", -12, "ice cream")]
    part("t4", T.t + 1.7, "c1", [N("storehouse", 0, src="../c1/storehouse"), N("pit", cut, src="../c1/pit")], T, fx, [[0, 121.0, T.t + 1.7, 0, .4, 1.0]])
def t5():
    T = Talk(.5).p(11).v(11, "the ship", "martinique").g(.75).n("Day after day, it got warmer, and the pile of ice got smaller and smaller.", 13.5).g(.95).v(11, "was there", "water").g(1.25).p(12).v(12, "there was", "to sell"); a = lambda x, k=11: T.at(k, x); m, h = a("day after") - .5, a("there was", 12) - .7; d0, d1 = a("day after") - .2, a("was there anything") - .35
    fx = [sl(.05, "the map"), (a("sailed south") - .2, "waves", -13, "three weeks at sea", m - 1), pop(a("three weeks"), "3 weeks", -12), pop(a("martinique"), "Martinique"), (m + .05, "waves", -12, "on the sea", h - m + .4), (m + .3, "ship_creak", -12, "the ship"), (m + 2.6, "ship_creak", -14, "the ship"), *[(d0 + (d1 - d0) * i / 6 + .05, "ui_whoosh_short", -19, "the sun goes over") for i in range(6)], *[(a("it got warmer") + i * .37, "drip", -11 - i % 3, "the ice melts") for i in range(12)],
          *[(a("was there anything") - .2 + .12 * i, "thud", -10 - i % 2, "a plank") for i in range(4)], pop(a("was there anything") + .3, "?", -8), (h + .05, "waves", -17, "the ship", T.t - h + 1), (a("there was", 12) - .1, "thud", -7, "the hatch opens"), (a("there was", 12) + .15, "ship_creak", -12, "the hatch opens"), (a("had melted", 12) - .2, "drip", -9, "it melted"), (a("had melted", 12) + .35, "drip", -11, "it melted"), (a("plenty", 12), "glass_clink", -10, "plenty is left")]
    part("t5", T.t + 1.3, "c1", [N("sail", 0, src="../c1/sail"), N("melt", m, src="../c1/melt"), N("hatch", h, src="../c1/hatch")], T, fx, [[0, 134.7, T.t + 1.3, 0, .4, 1.0]])
def t7():
    T = Talk(.55).p().n("And in Tudor's day, the ice had to come from the winter. And nobody can order a cold winter. You can only wait for one."); a = lambda x: T.at(1, x); T0, T1 = a("in tudor's day") - .1, a("you can only") + .25
    fx = [(.05, "gulls", -22, "summer at the pond", 2.0), *[(T0 + (T1 - T0) * i / 6, "ui_click_soft", -12, "a new month") for i in range(1, 7)], *[(.5 + .5 * i, "clock_tick", -17, "he waits", .4) for i in range(int((T1 - .5) / .5))], (T0 + (T1 - T0) * .3, "storm", -20, "autumn wind", 3.2), (T0 + (T1 - T0) * .68, "storm", -15, "winter wind", T.t + 1.4 - T0 - (T1 - T0) * .68), (T1 - .2, "ice_crack", -10, "the pond is frozen"), pop(T1 + .5, "at last", -9)]
    part("t7", T.t + 1.5, "c1", [N("seasons", 0, src="../c1/seasons")], T, fx, [[0, 243.0, T.t + 1.5, 0, .5, 1.0]])
def t8():
    T = Talk(.6).p().v(4, "so let's build", "every degree").g(.75).n("We start in a warm room, at seventy degrees. Thirty-eight steps down, ice melts. Seventy steps down, there is the freezer in your kitchen. And the bottom, absolute zero, is five hundred and thirty steps down."); a = lambda x: T.at(1, x); r1, r2, wA, w5 = a("thirty eight") - .2, a("seventy steps") - .2, a("absolute zero"), a("five hundred")
    G = [a("staircase") - .45 + (a("every degree") + 1.55 - a("staircase")) * (1 - (1 - i / 26) ** (1 / 1.6)) for i in range(1, 15)]; feet = lambda t0, n: [(round(t0 + (i + 1) / 2.1, 3), "thud", -17, "a step") for i in range(n)]
    fx = [*[(round(t, 3), "stamp", -13 - i % 3, "a step is laid") for i, t in enumerate(G)], (.1, "fire", -20, "the warm room", r1 - .1), *feet(a("we start") - .35, 4), sl(a("at seventy") - .3, "the scale"), pop(a("at seventy"), "a warm room", -12), *feet(a("at seventy") + .7, 3), (r1, "ui_whoosh", -9, "down the stairs"), pop(a("ice melts"), "ice melts", -11), *feet(a("ice melts") - .57, 3), *[(a("ice melts") + .3 + i * .33, "drip", -11 - i % 3, "the ice melts") for i in range(5)],
          (r2, "ui_whoosh", -9, "down the stairs"), *feet(a("there is the freezer") - .5, 3), (a("freezer") + .05, "fridge_door", -9, "the freezer opens"), pop(a("there is the freezer"), "your freezer", -13), (a("and the bottom") - .35, "ui_whoosh", -11, "back, to see all of it"), pop(wA - .1, "the child's place", -11), (wA - .05, "ui_whoosh_short", -10, "the light runs down"), (wA + .95, "stamp", -7, "absolute zero"), (w5 - .2, "ui_whoosh_short", -13, "the arrow"), pop(w5 + .55, "530 steps", -9)]
    part("t8", T.t + 1.7, "c0", [N("walk", 0, src="../c0/walk")], T, fx, [[0, 70.0, T.t + 1.7, 0, .4, 1.2]])
def t9():
    T = Talk(1.0).p(69).v(69, "this is", "for more"); a = lambda x: T.at(69, x); b = a("subscribe")
    fx = [(0, "waves", -9, "the sea sinks", 2.2), (.02, "ui_whoosh", -12, "the sea sinks"), (0, "waves", -17, "the sea to the end", 17.4), (.42, "paper_slide", -11, "the left coast"), (.62, "paper_slide", -12, "the right coast"), (.95, "ui_whoosh_short", -13, "the compass"), (a("interesting"), "ui_click_soft", -10, "Interesting"), pop(a("twice"), "twice a week", -12), *[(b - 1.75 + i * .47, "wing_flap", -14 + i, "the pelican") for i in range(4)], (b, "stamp", -6, "the button"), (b + .75, "ui_click_soft", -9, "the button is pressed"),
          *[(b + .35 + i * .42, "wing_flap", -13 - 2 * i, "the pelican flies home") for i in range(4)], (b + 1.5, "train", -27, "the train", 4.0), (b + 3.2, "rumble", -17, "the rocket", 4.6)]
    part("t9", 17.4, "c6", [N("end2", 0, src="../c6/end2")], T, fx, [[0, 1003.6, 17.2, 0, .5, 1.5]])
def spans():
    """the living parts of chapter 1, rendered from c1 itself (c1/span_a.mp4, span_b.mp4): v1's words did not change there, so v1's own finished sound lies under them"""
    for name, a, b, talk in (("s1", 0, 21.93, [(6, "chapter one", "the ice"), (7, "in the winter", None), (8, "the men cut", "to the harbor")]), ("s2", 114.6, 119.18, [(16, "years later", None)])):
        caps = []
        for p, first, last in talk:
            T = Talk(); T.p(); L = EPW[p]; q = tok(first); i = next(i for i in range(len(L)) if [x[0] for x in L[i:i + len(q)]] == q); T.t = L[i][1] - a; T.v(p, first, last or " ".join(x[0] for x in L[-3:])); caps += [c for c in T.caps if c[0] < b - a]
        for c in caps: c[1] = round(min(c[1], b - a), 3)
        (R / name).mkdir(exist_ok=True); (R / name / "clip.json").write_text(json.dumps({"id": name, "frames": round((b - a) * 30), "video": f"c1/span_{'ab'[name == 's2']}.mp4", "film": round(START["c1"] + a, 3), "captions": caps}, indent=1, ensure_ascii=False), encoding="utf-8"); print(name, caps)
if __name__ == "__main__":
    for x in sys.argv[1:]: globals()[x]()
