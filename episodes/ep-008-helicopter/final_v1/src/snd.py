"""The sounds of ep-008 cut v1. Every scene has its own list: a function of A (its start), B (where the next scene starts), W("words", n) and E("words", n) = start and end of
words that are said from this scene on. A sound is (time, name, level, note) = one hit, its loudest moment at that time, or (time, name, level, note, seconds) = a sound that
goes on. bed(from, name, level, note, to) writes the second kind. The lists stand in snd_a.py (c0, c1, c2), snd_b.py (c3, c4), snd_c.py (c5, c6); build.py puts them together.
Levels as in ep-007: labels -12, dots -9, numbers -8, paper -10; blades under the voice about -6 to -4, louder where nobody speaks."""
from lib8 import EPW, LENG, tok
from plan8 import P
tag = lambda t, note, g=-12: (t, "ui_click_soft", g, note)
dot = lambda t, note, g=-9: (t, "ui_pop", g, note)
num = lambda t, note, g=-8: (t, "stamp", g, note)
turn = lambda t, note, g=-11: (t, "paper_slide", g, note)
go = lambda t, note, g=-12: (t, "ui_whoosh_short", g, note)
bed = lambda t, name, g, note, end: (t, name, g, note, round(end - t, 3))
run = lambda t, n, step, name, g, note: [(t + i * step, name, g - (i % 3), note) for i in range(n)]
def card(W, name): return [turn(.32, "chapter card", -8), tag(W("chapter"), "chapter"), num(W(name), name, -10)]


def world(t0, fast=1.0, g=0):
    """the world of the banner jumps up sheet by sheet: a soft pop for every group of sheets, at the times of BAN.POP (as in ep-007)"""
    L = [(0, "paper_slide", -11, "the shore"), (.16, "paper_slide", -14, "the hills"), (.42, "paper_slide", -13, "the dunes"), (.46, "ui_pop", -16, "the city"), *[(.6 + .15 * i, "ui_pop", -18 + i % 2, "a tower") for i in range(5)], (.8, "ui_pop", -15, "the stone man"), (.86, "ui_pop", -15, "the elephant"), (.93, "ui_pop", -16, "the igloo"), (1.0, "ui_pop", -16, "the sphinx"), *[(1.1 + .12 * i, "ui_pop", -17, "a pyramid") for i in range(4)], (1.22, "ui_pop", -14, "the moon"), (1.5, "ui_pop", -16, "the satellite"), (1.62, "ui_pop", -13, "the rocket"), *[(1.58 + .1 * i, "ui_pop", -17, "a windmill") for i in range(3)]]
    return [(round(t0 + t / fast, 3), n, v + g, note) for t, n, v, note in L]


_flat = {}
def words(ch, first):
    """W and E for the scene that starts at `first`: words said from .9 s before it on (a word can start its scene)"""
    if ch not in _flat:
        import lib8; _flat[ch] = [x for p in lib8.TL if lib8.CH[p["section"]] == ch for x in EPW[p["index"]]]
    L = [x for x in _flat[ch] if x[1] > first - .9]
    def find(s, n, end):
        q, k = tok(s), 0
        for i in range(len(L) - len(q) + 1):
            if [x[0] for x in L[i:i + len(q)]] == q:
                k += 1
                if k == n: return L[i + len(q) - 1][2] if end else L[i][1]
        raise SystemExit(f"{ch} from {first:.2f}: nobody says {s!r} {n} time(s)")
    return (lambda s, n=1: find(s, n, False)), (lambda s, n=1: find(s, n, True))


def assemble(S):
    out = {}
    for ch, D in S.items():
        ids = [h["id"] for h in P[ch]]; miss, extra = [i for i in ids if i not in D], [i for i in D if i not in ids]
        assert not extra, (ch, "no such scene", extra)
        if miss: print("  no sounds yet:", ch, *miss)
        L = []
        for i, h in enumerate(P[ch]):
            if h["id"] not in D: continue
            A, B = h["start"], P[ch][i + 1]["start"] if i + 1 < len(ids) else LENG[ch]; W, E = words(ch, A)
            for q in D[h["id"]](A, B, W, E):
                if not A - .6 <= q[0] <= B + .5: print(f"  CHECK {ch} {h['id']}: {q} lies outside {A:.2f} - {B:.2f}")
                L.append((max(0.0, q[0]), *q[1:]))
        out[ch] = L
    return out
