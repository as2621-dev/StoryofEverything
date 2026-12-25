"""The score library of Story of Everything: eight pieces, one family.

One tune. Five notes, "low-home-up-up-LEAP-settle" (scale steps 5 1 2 3 6 5), open every piece. It is written once and
retold from a different home note in each mood, so the leap lands on a different colour every time:
  D (warm)  E (curious)  A (bright)  B (sad)  F# (uneasy)  G (wide open)
All pieces use the same seven notes (D E F# G A B C#), so any piece can follow or overlap any other without a clash.

A piece = 8-bar sections (4/4). Each section function takes a variation number v (who carries the tune changes, so a
piece can run for minutes without repeating itself) and tune=False for bars where the tune should stay out.
Notes: (beat, length, midi, velocity, instrument, stem, options); see tools/score_band.py.
"""
import itertools
import re

N = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
CH = {  # chord -> notes, most important first
    "D": "D F# A", "D9": "D F# E A", "D6": "D F# B A", "Em": "E G B", "Em7": "E G D B", "Em9": "E G F# D B",
    "F#m": "F# A C#", "F#m7": "F# A E C#", "G": "G B D", "G6": "G B E D", "Gmaj7": "G B F# D", "Glyd": "G B C# F# D",
    "A": "A C# E", "A7": "A C# G E", "A7sus": "A D G E", "Asus": "A D E", "Bm": "B D F#", "Bm7": "B D A F#",
    "Bm9": "B D C# F#", "C#o": "C# E G B"}


def p(name):
    m = re.fullmatch(r"([A-G]#?)(-?\d)", name)
    return N[m[1]] + 12 * (int(m[2]) + 1)


def name(m): return list(N)[m % 12] + str(m // 12 - 1)


def parse(ch):
    """'A7/G' -> (pitch classes, bass pitch class)"""
    c, _, b = ch.partition("/")
    pcs = [N[x] for x in CH[c].split()]
    return pcs, (N[b] if b else pcs[0])


def line(inst, stem, text, vel=.5, start=0.0, up=0, bar=4, **opt):
    """'E4 F#4/.5 B4/1.5 | -/2 ...' : note/length in beats, '-' rests, '>' accents, "'" short. Bars must add up."""
    out, t = [], start
    for b in text.strip(" |").split("|"):
        t0 = t
        for tok in b.split():
            m = re.fullmatch(r"(-|[A-G]#?-?\d)([>']*)(?:/([\d.]+))?", tok); d = float(m[3] or 1)
            if m[1] != "-":
                n = p(m[1]) + up; n += 12 if inst == "rec" and n < 59 else 0  # below middle C a recorder has no notes
                out.append((t, d * (.45 if "'" in m[2] else 1.0), n, min(1, vel * (1.15 if ">" in m[2] else 1)), inst, stem, dict(opt)))
            t += d
        if bar and abs(t - t0 - bar) > 1e-6: raise ValueError(f"bar adds up to {t - t0}: {b}")
    return out


def spread(chords):
    """[(chord, bars or beats)] in beats -> [(start, length, chord)]"""
    t = 0
    for c in chords:
        c, d = c if isinstance(c, tuple) else (c, 4)
        yield t, d, c
        t += d


def voice(chords, lo, hi, n, first=None):
    """n-note voicings between lo and hi that move as little as possible from chord to chord"""
    lo, hi, prev, out = p(lo), p(hi), first, []
    for t, d, c in spread(chords):
        pcs, _ = parse(c); must = set(pcs[:min(n, 3)]); best = None
        for combo in itertools.combinations([m for m in range(lo, hi + 1) if m % 12 in pcs], n):
            if any(b - a < 2 for a, b in zip(combo, combo[1:])): continue
            mv = sum(abs(a - b) for a, b in zip(combo, prev)) if prev else abs(sum(combo) / n - (lo + hi) / 2) * 2
            mv += 6 * len(must - {m % 12 for m in combo})  # a missing chord note costs more than a jump
            if best is None or mv < best[0]: best = (mv, combo)
        if best is None:  # too narrow for this chord: borrow a third above
            best = (0, voice([c], name(lo), name(hi + 4), n, prev)[0][2])
        prev = best[1]; out.append((t, d, prev))
    return out


def pad(insts, chords, lo, hi, vel=.3, swell=(.75, 1, .8), stem="bed", over=.1):
    """held strings, one instrument per voice from low to high; a note shared by two chords is tied, not bowed again"""
    out, voiced = [], voice(chords, lo, hi, len(insts))
    for k, inst in enumerate(insts):
        ties = []
        for t, d, v in voiced:
            if ties and ties[-1][2] == v[k] and ties[-1][1] + d <= 8: ties[-1][1] += d
            else: ties.append([t, d, v[k]])
        out += [(t, d + over, m, vel, inst, stem, {"swell": swell, "fade": .07}) for t, d, m in ties]
    return out


def arp(inst, chords, lo, hi, n, order, step=.5, vel=.35, stem="bed", bass=None, **opt):
    """broken chords: order indexes the voicing low to high; 'b' = bass note in octave `bass`; None = rest. Several orders
    (a list of lists) take turns, one per chord"""
    out = []
    for j, (t, d, v) in enumerate(voice(chords, lo, hi, n)):
        c = [x for x in spread(chords) if x[0] == t][0][2]; b = parse(c)[1] + 12 * ((bass or 2) + 1)
        for k in range(int(d / step)):
            row = order[j % len(order)] if isinstance(order[0], list) else order; o = row[k % len(row)]
            if o is None: continue
            acc = 1.12 if k == 0 else (1.0 if k % 2 == 0 else .88)
            out.append((t + k * step, step, b if o == "b" else v[o], vel * acc, inst, stem, dict(opt)))
    return out


def stabs(inst, chords, lo, hi, n, beats, length=.5, vel=.35, stem="bed", roll=.0, **opt):
    out = []
    for j, (t, d, v) in enumerate(voice(chords, lo, hi, n)):
        for b in beats[j % len(beats)] if isinstance(beats[0], list) else beats:
            if b < d: out += [(t + b, length, m, vel * (1 if i else .92), inst, stem, {**opt, "late": i * roll}) for i, m in enumerate(v)]
    return out


def bass(inst, chords, pattern, octv=2, vel=.5, stem="bed", length=.9, **opt):
    """pattern: [(beat, 'r' root | '5' fifth above | '5-' fifth below | 'o' octave)]; bass line kept between E1 and D3"""
    out = []
    for t, d, c in spread(chords):
        pcs, b = parse(c); r = b + 12 * (octv + 1); r = r - 12 if r > p("A2") else r
        fifth = next((x for x in pcs if (x - b) % 12 == 7), b)
        for beat, w in pattern:
            if beat >= d: continue
            m = {"r": r, "o": r + 12, "5": r + (fifth - b) % 12, "5-": r - (b - fifth) % 12}[w]
            m = m + 12 if m < p("E1") else m
            out.append((t + beat, length, m, vel * (1 if beat == 0 else .85), inst, stem, dict(opt)))
    return out


def perc(name, beats, bars, vel=.4, step=4, stem="rhythm", first=0):
    return [(b * step + x, .5, None, v if isinstance(v, float) else vel, name, stem, {}) for b in range(first, bars)
            for x, v in [(x if isinstance(x, tuple) else (x, None)) for x in beats]]


def shift(notes, beats): return [(n[0] + beats,) + tuple(n[1:]) for n in notes]
def no_tune(notes, tune): return notes if tune else [n for n in notes if n[5] != "melody"]


# ================================================================ 1. PAGE ONE — the introduction. D, 96 to the minute
T_A = ("E4 F#4/.5 B4/1.5 A4 | F#4/2 - D4/.5 E4/.5 | F#4 E4/.5 D4/1.5 B3 | E4/3 A3/.5 D4/.5 |"
       "E4 F#4/.5 B4/1.5 A4 | C#5/1.5 B4/.5 A4 F#4 | G4 F#4/.5 E4/1.5 C#4 | D4/3 -")
H_A = ["D9", "Bm7", "Gmaj7", "A7sus", "D9", "F#m7", ("Em7", 2), ("A7", 2), "D"]
T_B = ("B4/1.5 A4/.5 G4 D5 | C#5/1.5 B4/.5 A4/2 | A4/1.5 B4/.5 C#5 A4 | B4/3 F#4/.5 A4/.5 |"
       "G4/1.5 A4/.5 B4 E5 | D5/1.5 B4/.5 G4/2 | A4/1.5 B4/.5 D5 E5 | C#5/3 A3/.5 D4/.5")
H_B = ["G", "A/G", "F#m7", "Bm7", "Em7", "G", "A7sus", "A7"]


def theme_A(v=0, tune=True):
    n = arp("felt", H_A, "A3", "F#4", 3, [["b", None, 1, None, 2, None, 1, None], ["b", None, 1, 2, None, 0, 1, None]], vel=.36, bass=2, rel=.9)
    n += arp("stick", H_A, "A3", "F#4", 3, [[None, 0, None, 2, None, 1, None, 2], [None, 1, None, None, 2, None, None, 0]], vel=.32, stem="rhythm")
    n += bass("bass_pz", H_A, [(0, "r"), (2.5, "5-")], vel=.38)
    if v == 0: n += line("felt", "melody", T_A, .56, rel=.8)
    elif v == 1: n += line("rec", "melody", T_A, .5) + pad(["vc", "va"], H_A, "F#3", "D4", .26)
    else:
        n += line("vn", "melody", T_A, .44) + line("rec", "melody", T_A, .42) + line("glock", "melody", T_A, .2, up=24)
        n += pad(["vc", "va"], H_A, "F#3", "D4", .32) + stabs("va_pz", H_A, "A3", "F#4", 2, [[1, 3], [1, 2.5]], vel=.32, stem="rhythm")
        n += perc("frame", [(0, .34), (2.5, .24)], 8) + perc("shaker", [x / 2 for x in range(8)], 8, .24)
    return no_tune(n, tune)


def theme_B(v=0, tune=True):
    n = arp("harp", H_B, "D3", "B4", 4, [[0, 1, 2, 3, None, 2, 1, None], [0, None, 1, 2, 3, None, 2, 1]], vel=.34)
    n += bass("bass_pz", H_B, [(0, "r"), (2.5, "r")], vel=.36)
    n += pad(["vc", "va", "vn"] if v else ["vc", "va"], H_B, "E3", "B4" if v else "F#4", .3)
    n += stabs("felt", H_B, "A3", "A4", 3, [0], 3.5, .3, roll=.02)
    n += line("rec", "melody", T_B, .48) if v % 2 == 0 else line("vc", "melody", T_B, .5, up=-12)
    if v == 2: n += line("vn", "melody", T_B, .4) + perc("frame", [(0, .3), (2.5, .22)], 8)
    return no_tune(n, tune)


def theme_open(v=0):
    """four bars alone at the piano: the tune before the band comes in"""
    n = line("felt", "melody", "E4 F#4/.5 B4/1.5 A4 | F#4/3 D4/.5 E4/.5 | F#4 E4/.5 D4/1.5 B3 | E4/3 A3/.5 D4/.5", .54, rel=1.0)
    for t, chord in ((0, "D2 A2"), (4, "B1 F#2 D3"), (8, "G2 D3"), (12, "A2 E3")):
        n += [(t, 4, p(x), .33, "felt", "bed", {"rel": 1.0, "late": .03 * i}) for i, x in enumerate(chord.split())]
    return n + shift(pad(["vc", "va"], ["Gmaj7", "A7sus"], "F#3", "D4", .18, (.2, .8, 1)), 8)


# ================================================================ 2. EVERYDAY — normal storytelling. D, 96
H_EA = ["D6", "D6", "G6", "G6", "Em7", "A7sus", "D6", "A7sus"]
T_EA = ("-/2 A3/.5 D4/.5 E4 | F#4/1.5 B4/.5 A4/2 | -/2 B3/.5 D4/.5 E4 | G4/1.5 B4/.5 A4/2 |"
        "-/2 G4/.5 F#4/.5 E4 | D4/1.5 E4/.5 A4/2 | -/2 A3/.5 D4/.5 E4 | F#4/1.5 E4/.5 D4/2")
H_EB = ["Bm7", "F#m7", "G", "D/F#", "Em7", "A7sus", "Bm7", "A"]
T_EB = ("D5/1.5 C#5/.5 B4 F#4 | A4/3 - | B4/1.5 A4/.5 G4 D4 | F#4/3 - |"
        "G4/1.5 F#4/.5 E4 B3 | D4 E4 G4 A4 | B4/1.5 A4/.5 F#4 D4 | E4/3 -")
H_EC = ["G6", "D/F#", "Em7", "D", "G6", "D/F#", "Em7", "A7sus"]
T_EC = ("-/4 | -/2 F#4/.5 A4/.5 D5 | -/4 | -/2 A4/.5 D5/.5 F#5 | -/4 | -/2 F#4/.5 A4/.5 D5 | B4 G4/.5 E4/2.5 | -/4")


def _walk(chords, vel=.46):
    return bass("bass_pz", chords, [(0, "r"), (2, "5-")], vel=vel)


def every_A(v=0, tune=True):
    n = _walk(H_EA) + stabs("felt", H_EA, "A3", "F#4", 3, [[1, 3], [1, 2.5]], .6, .34, roll=.008, rel=.25)
    n += arp("va_pz", H_EA, "A3", "D4", 2, [[0, None, 1, None, None, 1, 0, None], [None, None, 1, 0, None, 1, None, None]], vel=.26, stem="rhythm")
    n += line(["felt", "rec", "marimba"][v % 3], "melody", T_EA, [.56, .46, .5][v % 3], up=[0, 0, 12][v % 3], rel=[.7, .14, .5][v % 3])
    if v: n += perc("shaker", [x / 2 for x in range(8)], 8, .2) + perc("wood", [3], 8, .28)
    return no_tune(n, tune)


def every_B(v=0, tune=True):
    n = _walk(H_EB) + arp("felt", H_EB, "F#3", "D4", 3, [[0, None, 2, None, 1, None, 2, None], [0, 1, 2, None, None, 1, None, 2]], vel=.3, rel=.4)
    n += stabs("vc_pz", H_EB, "D3", "B3", 2, [[1, 3], [1, 3.5]], vel=.28, stem="rhythm") + pad(["va"], H_EB, "D4", "B4", .2)
    n += line(["rec", "bsn", "vibes"][v % 3], "melody", T_EB, [.46, .46, .44][v % 3], up=[0, -12, 0][v % 3])
    return no_tune(n, tune)


def every_C(v=0, tune=True):
    n = _walk(H_EC) + stabs("felt", H_EC, "A3", "G4", 3, [[1, 2.5], [1, 3]], .5, .32, roll=.008, rel=.25)
    n += line(["harp", "glock"][v % 2], "melody", T_EC, [.44, .3][v % 2], up=[0, 12][v % 2], ring=True)
    n += arp("stick", H_EC, "A3", "D4", 2, [[None, 0, None, 1], [None, 1, 0, None]], vel=.3, stem="rhythm")
    return no_tune(n, tune)


# ================================================================ 3. HOW COME? — curious, a question in the air. E, 104
H_CA = ["Em7", "A/E", "Em7", "A/E", "G/E", "A/E", "Bm7/E", "Em7"]
T_CA = ("F#4 G4/.5 C#5/1.5 B4 | A4 -/2 B3/.5 E4/.5 | F#4 G4/.5 B4/1.5 A4 | C#4 -/2 E4/.5 G4/.5 |"
        "B4 A4/.5 G4/1.5 D4 | C#5 B4/.5 A4/1.5 E4 | D5 C#5/.5 B4/1.5 F#4 | G4 -/3")
H_CB = ["F#m7", "G", "A", "Em7", "F#m7", "G", "A7sus", "Bm7"]
T_CB = ("F#3/.5 A3/.5 C#4 B3/.5 A3/1.5 | G3/.5 B3/.5 D4 C#4/.5 B3/1.5 | A3/.5 C#4/.5 E4 D4/.5 C#4/1.5 | B3 -/3 |"
        "F#3/.5 A3/.5 C#4 B3/.5 A3/1.5 | G3/.5 B3/.5 D4 C#4/.5 B3/1.5 | D4 E4 G4 A4 | F#4 -/3")
H_CC = ["Em9", "A/E", "Em9", "A/E", "Em9", "A/E", "Bm7", "A"]


def _tresillo(chords, vel=.42):
    """the curious footstep: three uneven plucks a bar, low strings"""
    out = []
    for t, d, c in spread(chords):
        pcs, b = parse(c); r = b + 36; r = r - 12 if r > p("A2") else r
        up = sorted({m for m in range(r + 5, r + 14) if m % 12 in pcs})
        out += [(t, .9, r, vel, "vc_pz", "bed", {}), (t, .9, r - 12 if r - 12 >= p("E1") else r, vel * .8, "bass_pz", "bed", {}),
                (t + 1.5, .9, up[min(1, len(up) - 1)], vel * .8, "vc_pz", "bed", {}), (t + 3, .9, up[0], vel * .75, "vc_pz", "bed", {})]
    return out


def _tick(chords, vel=.36):
    """a small pattern that keeps turning a thing over in its hands"""
    return arp("stick", chords, "B3", "B4", 3, [[0, None, 2, 1, None, 0, 2, None], [0, None, 1, 2, None, 1, None, 2]], vel=vel, stem="rhythm")


def curious_A(v=0, tune=True):
    n = _tresillo(H_CA) + _tick(H_CA) + stabs("va_pz", H_CA, "G3", "E4", 2, [2.5], .4, .26, stem="rhythm")
    n += perc("shaker", [(1, .2), (3, .24)], 8)
    if v == 0: n += line("marimba", "melody", T_CA, .52) + line("vn_pz", "melody", T_CA, .4)
    if v == 1: n += line("rec", "melody", T_CA, .5) + pad(["va"], H_CA, "D4", "B4", .18)
    if v == 2: n += line("vibes", "melody", T_CA, .46) + line("bsn", "melody", T_CA, .32, up=-12) + pad(["va", "vn"], H_CA, "B3", "E5", .18)
    return no_tune(n, tune)


def curious_B(v=0, tune=True):
    n = _tresillo(H_CB) + stabs("felt", H_CB, "C#4", "A4", 2, [[1, 2.5], [1, 3.5]], .4, .3, rel=.2) + stabs("marimba", H_CB, "A4", "E5", 2, [[.5, 3.5], [.5, 2]], .4, .28, stem="rhythm")
    n += line("vc_pz", "melody", T_CB, .56) + (line("bsn_st", "melody", T_CB, .4) if v % 2 else [])
    n += line("rec" if v % 2 == 0 else "vibes", "melody", "-/4 | -/4 | -/4 | -/2 E4/.5 G4/.5 B4 | -/4 | -/4 | -/4 | -/2 F#4/.5 B4/.5 D5", .42)
    n += perc("wood", [(3, .22)], 8) + pad(["va"], H_CB, "D4", "B4", .16)
    return no_tune(n, tune)


def curious_C(v=0, tune=True):
    """thinking out loud: footsteps and a few bright drops, room for the narrator"""
    n = _tresillo(H_CC, .38) + _tick(H_CC, .28) + pad(["va", "vn"], H_CC, "G3", "E5", .18)
    n += line("vibes" if v % 2 == 0 else "harp", "melody", "-/2 B4 F#5 | -/4 | -/2 D5 B4 | E5/2 -/2 | -/2 B4 F#5 | -/4 | -/2 A4 D5 | C#5/2 -/2", .4, ring=True)
    return no_tune(n, tune)


# ================================================================ 4. FULL SAIL — excited, on the move. A, 128
H_FA = ["A", "A", "G", "D", "A", "F#m7", "G", "Asus"]
T_FA = ("B4 C#5/.5 F#5/1.5 E5 | C#5/2 - A4/.5 B4/.5 | D5 C#5/.5 B4/1.5 G4 | A4/3 E4/.5 A4/.5 |"
        "B4 C#5/.5 F#5/1.5 E5 | A5/1.5 F#5/.5 E5 C#5 | D5 C#5/.5 B4/1.5 D5 | E5/3 -")
H_FB = ["D", "A/C#", "Bm7", "G", "D", "A/C#", "G", "A7sus"]
T_FB = ("F#5/1.5 E5/.5 D5 A4 | C#5/3 A4 | D5/1.5 C#5/.5 B4 F#4 | G4/3 B4 |"
        "A4 D5/.5 E5/.5 F#5/2 | E5/1.5 D5/.5 C#5/2 | B4 D5/.5 E5/.5 G5/2 | E5/3 -")
H_FC = ["A", "G/A", "D/A", "A", "A", "G/A", "D/A", "Asus"]


def _drive(chords, vel=.4, drums=True):
    n = arp("vc_sp", chords, "E3", "C#4", 2, ["b", None, 0, "b", None, "b", 0, None], vel=vel, stem="bed", bass=2)
    n += arp("va_sp", chords, "A3", "E4", 2, [None, 0, None, 1, 0, None, 1, 0], vel=vel * .85, stem="rhythm")
    n += bass("bass_pz", chords, [(0, "r"), (1.5, "r"), (3, "5-")], vel=.5)
    if drums:
        n += perc("frame", [(0, .5), (1.5, .34), (3, .42)], 8) + perc("shaker", [(x / 2, .3 if x % 2 == 0 else .2) for x in range(8)], 8)
        n += perc("frame_m", [(1, .3), (2.5, .26), (3.5, .24)], 8)
    return n


def excited_A(v=0, tune=True):
    n = _drive(H_FA) + stabs("felt", H_FA, "C#4", "A4", 3, [[0, 1.5, 3], [0, 2.5]], .5, .36, rel=.2)
    n += line(["rec", "stick", "vn"][v % 3], "melody", T_FA, [.5, .56, .46][v % 3]) + line(["vn", "marimba", "rec"][v % 3], "melody", T_FA, [.38, .44, .44][v % 3])
    if v % 3 == 2: n += line("glock", "melody", T_FA, .22, up=12) + pad(["vc", "va"], H_FA, "C#3", "A4", .28)
    return no_tune(n, tune)


def excited_B(v=0, tune=True):
    n = _drive(H_FB, .36) + pad(["vc", "va"], H_FB, "E3", "A4", .3) + arp("harp", H_FB, "A3", "E5", 4, [[0, None, 1, None, 2, None, 3, None], [0, None, 2, 3, None, 2, None, 1]], vel=.32)
    n += line("vn", "melody", T_FB, .46) + (line("vc", "melody", T_FB, .42, up=-12) if v % 2 == 0 else line("rec", "melody", T_FB, .42))
    return no_tune(n, tune)


def excited_C(v=0, tune=True):
    n = _drive(H_FC, .36, drums=v % 2 == 0) + stabs("vn_pz", H_FC, "A4", "F#5", 2, [.5, 2, 3.5], .4, .32, stem="rhythm")
    n += line("marimba", "melody", "A4/.5 C#5/.5 E5 -/2 | B4/.5 D5/.5 G5 -/2 | A4/.5 D5/.5 F#5 -/2 | E5 C#5 -/2 |" * 2, .44)
    return no_tune(n, tune)


# ================================================================ 5. WHAT WAS LOST — sad. B, 72
H_SA = ["Bm", "Em7", "F#m7", "C#o/E", "Bm", "G", "Em7", "F#m7"]
T_SA = ("C#4 D4/.5 G4/1.5 F#4 | D4/3 F#3/.5 B3/.5 | C#4 D4/.5 A4/1.5 F#4 | E4/3 C#4 |"
        "D4 C#4/.5 B3/1.5 F#3 | G3 B3/.5 D4/1.5 G4 | F#4/1.5 E4/.5 D4 B3 | C#4/3 -")
H_SB = ["G", "A", "F#m7", "Bm", "Em7", "D/F#", "G", "F#m7"]
T_SB = ("D5/1.5 C#5/.5 B4 G4 | C#5/1.5 B4/.5 A4 E4 | A4/1.5 B4/.5 C#5 A4 | B4/2 F#4/2 |"
        "G4/1.5 F#4/.5 E4 G4 | F#4/1.5 E4/.5 D4 A4 | B4/2 A4 G4 | F#4/3 -")


def _hymn(chords, vel=.34):
    """slow rolled chords, then two single notes: piano alone in a quiet room"""
    out = []
    for (t, d, v), (_, _, c) in zip(voice(chords, "F#3", "D4", 3), spread(chords)):
        b = parse(c)[1] + 36; b = b - 12 if b > p("A2") else b
        out += [(t, d, b, vel, "felt", "bed", {"rel": 1.3})] + [(t, d, m, vel * .82, "felt", "bed", {"late": .05 + .045 * i, "rel": 1.3}) for i, m in enumerate(v[:2])]
        out += [(t + 2, d - 2, v[2], vel * .8, "felt", "bed", {"rel": 1.3}), (t + 3, d - 3, v[1], vel * .66, "felt", "bed", {"rel": 1.3})]
    return out


def _low(chords, vel=.3):
    return [(t, d - .1, parse(c)[1] + 24 + (12 if parse(c)[1] + 24 < p("E1") else 0), vel, "bass", "bed", {"swell": (.6, 1, .6), "fade": .3}) for t, d, c in spread(chords)]


def sad_A(v=0, tune=True):
    n = _hymn(H_SA) + _low(H_SA) + pad(["vc", "vc"], H_SA, "B2", "A3", .2, (.5, 1, .6))  # low strings only: no comfort from above
    if v % 3 == 0: n += line("felt", "melody", T_SA, .5, up=12, rel=1.2)
    if v % 3 == 1: n += line("vc", "melody", T_SA, .52, swell=(.8, 1, .75))
    if v % 3 == 2: n += line("rec", "melody", T_SA, .42) + line("vc", "melody", T_SA, .34, up=-12)
    return no_tune(n, tune)


def sad_B(v=0, tune=True):
    n = _hymn(H_SB, .32) + _low(H_SB, .28) + pad(["va", "vn"], H_SB, "B3", "G4", .22, (.6, 1, .7))
    n += line("vc" if v % 2 == 0 else "rec", "melody", T_SB, .5 if v % 2 == 0 else .42, up=-12 if v % 2 == 0 else 0, swell=(.75, 1, .75))
    if v % 2: n += line("vc", "melody", "-/2 D4/2 | -/2 C#4/2 | -/2 A3/2 | -/2 B3/2 | -/2 G3/2 | -/2 A3/2 | -/2 B3/2 | -/2 A3/2", .36)
    return no_tune(n, tune)


# ================================================================ 6. TROUBLE — tense, something is wrong. F#, 96
H_TA = ["F#m", "G/F#", "F#m", "C#o/F#", "F#m", "G/F#", "Em/F#", "C#o/F#"]
T_TA = ("G3 A3/.5 D4/1.5 C#4 | A3/2 -/2 | G3 F#3/.5 C#3/2.5 | - - C#3/.5 F#3/.5 - |"
        "G3 A3/.5 D4/1.5 E4 | D4/2 -/2 | B3 A3/.5 G3/2.5 | -/4")
H_TB = ["F#m", "F#m", "G", "G", "Em", "Em", "C#o", "C#o"]


def _pulse(chords, vel=.3):
    n = arp("vc_sp", chords, "C#3", "A3", 2, [["b", None, "b", 0, None, "b", 1, None], ["b", None, "b", 0, None, 0, "b", None]], vel=vel, stem="bed", bass=2)
    n += [(t, d + .1, parse(c)[1] + 24 + (12 if parse(c)[1] + 24 < p("E1") else 0), .26, "bass", "bed", {"swell": (.5, 1, .7), "fade": .3}) for t, d, c in spread(chords)]
    return n


def tense_A(v=0, tune=True):
    n = _pulse(H_TA) + pad(["vn_tr"], H_TA, "A4", "D5", .2, (.4, 1, .5)) + perc("wood", [(0, .22), (2, .3)], 8) + perc("bdrum", [(0, .5)], 8)
    n += line(["bsn", "vc"][v % 2], "melody", T_TA, .46)
    return no_tune(n, tune)


def tense_B(v=0, tune=True):
    n = _pulse(H_TB, .33) + pad(["va", "vn_tr"], H_TB, "B3", "G5", .26, (.5, 1, .8)) + perc("bdrum", [(0, .5), (2.5, .36)], 8)
    n += stabs("felt", H_TB, "C#3", "E4", 3, [0], 3, .34) + perc("wood", [(x, .24) for x in range(4)], 8)
    n += line("vc" if v % 2 == 0 else "bsn", "melody", "-/4 | -/2 C#4/2 | -/4 | -/2 D4/2 | -/4 | -/2 E4/2 | -/2 G3 B3 | C#4/3 -", .4)
    return no_tune(n, tune)


# ================================================================ 7. THE BIG PICTURE — wonder, the reveal. G, 96
H_WA = ["Gmaj7", "A/G", "Gmaj7", "A/G", "Bm7", "A/C#", "D9", "A7sus"]
T_WA = ("A4 B4/.5 E5/1.5 D5 | C#5/3 - | B4 A4/.5 G4/1.5 D4 | E4/3 D4/.5 G4/.5 |"
        "A4 B4/.5 F#5/1.5 D5 | E5/3 C#5 | D5 C#5/.5 B4/1.5 A4 | G4/2 A4/2")
H_WB = ["G", "A", "F#m7", "Bm7", "Em7", "D/F#", "Glyd", "A7sus"]
T_WB = ("B4/1.5 D5/.5 G5/2 | E5/1.5 C#5/.5 A4/2 | C#5/1.5 E5/.5 A5/2 | F#5/1.5 D5/.5 B4/2 |"
        "G4 B4/.5 E5/2.5 | D5/1.5 A4/.5 F#4/2 | B4 C#5/.5 F#5/2.5 | E5/3 -")


def wonder_A(v=0, tune=True):
    n = arp("harp", H_WA, "D3", "F#4", 5, ["b", 0, 1, 2, 3, 4, 3, 2], vel=.36, bass=2, ring=True)
    n += pad(["vc", "va", "vn"], H_WA, "D3", "D5", .34, (.5, 1, .8)) + bass("bass", H_WA, [(0, "r")], 1, .32, length=4, swell=(.6, 1, .7), fade=.3)
    n += line(["rec", "vc", "vibes"][v % 3], "melody", T_WA, [.5, .5, .46][v % 3], up=[0, -12, 0][v % 3]) + (line("vibes", "melody", T_WA, .32) if v % 3 == 0 else [])
    n += [(b * 8 + 7, .5, p(x), .26, "glock", "rhythm", {"ring": True}) for b, x in enumerate(["D6", "A5", "F#6", "E6"])]
    return no_tune(n, tune)


def wonder_B(v=0, tune=True):
    n = arp("harp", H_WB, "D3", "A4", 5, ["b", 0, 1, 2, 3, 4, 3, 2], vel=.4, bass=2, ring=True)
    n += pad(["vc", "va", "vn"], H_WB, "D3", "D5", .32, (.7, 1, .9)) + bass("bass", H_WB, [(0, "r")], 1, .36, length=4, swell=(.6, 1, .8), fade=.3)
    n += line("vn", "melody", T_WB, .33) + line("rec" if v % 2 == 0 else "vibes", "melody", T_WB, .47)
    n += perc("bdrum", [(0, .4)], 8)
    return no_tune(n, tune)


# ================================================================ 8. LAST PAGE — the ending. D, 80
H_LA = ["D9", "Bm7", "Gmaj7", "A7sus", "D/F#", "G", ("A7sus", 2), ("A7", 2), "D"]
T_LA = ("E4 F#4/.5 B4/1.5 A4 | F#4/2 - D4/.5 E4/.5 | F#4 E4/.5 D4/1.5 B3 | E4/3 A3/.5 D4/.5 |"
        "E4 F#4/.5 B4/1.5 A4 | D5/1.5 B4/.5 A4 G4 | A4 F#4/.5 E4/1.5 C#4 | D4/3 -")


def outro_A(v=0, tune=True):
    n = arp("felt", H_LA, "A3", "F#4", 3, ["b", 0, 1, 2, 1, 0, 1, 0], vel=.33, bass=2, rel=.9)
    n += line("felt" if v == 0 else "vc", "melody", T_LA, .54 if v == 0 else .5, rel=.9 if v == 0 else .5)
    if v: n += pad(["va", "vn"], H_LA, "F#3", "D4", .26) + bass("bass", H_LA, [(0, "r")], 1, .3, length=3.9, swell=(.6, 1, .7), fade=.3)
    if v: n += line("rec", "melody", "-/4 | -/2 F#4 A4 | -/4 | -/2 E4 D4 | -/4 | -/2 B4 D5 | -/4 | F#4/3 -", .34, up=0)
    return no_tune(n, tune)


# ================================================================ joins: the page turn, and the endings
PIVOT = {"theme": "A7sus", "everyday": "A7sus", "curious": "Bm7", "excited": "G/A", "sad": "F#m7", "tense": "G", "wonder": "D/F#", "outro": "A7sus"}
PICKUP = {"theme": ("A3", "D4"), "everyday": None, "curious": ("B3", "E4"), "excited": ("E4", "A4"), "sad": ("F#3", "B3"),
          "tense": ("C#3", "F#3"), "wonder": ("D4", "G4"), "outro": ("A3", "D4")}
LEAD = {"theme": "felt", "curious": "stick", "excited": "rec", "sad": "felt", "tense": "bsn", "wonder": "rec", "outro": "felt"}


def cadence(to, beats=4.0, soft=1.0):
    """the bar before a home note: rhythm stops, the band holds the chord that leans into `to`"""
    c = PIVOT[to]; n = pad(["vc", "va", "vn"], [(c, beats)], "D3", "A4", .3 * soft, (.8, 1, .6), over=.05)
    n += [(0, beats, m, .3 * soft, "felt", "bed", {"rel": .8, "late": .03 * i}) for i, m in enumerate(voice([(c, 4)], "A2", "E4", 3)[0][2])]
    return n + bass("bass_pz", [(c, 4)], [(0, "r")], vel=.42 * soft)


def page_turn(to, beats=4.0, bpm=None):
    """the bar that leads into another piece, played at `bpm`. The old rhythm stops, a note that both chords share is held
    across the bar line, the first two notes of the tune, already in the new mood and the new tempo, lead over it, and the
    players of the next piece start before it does; how, depends on where the story goes"""
    c, new = PIVOT[to], PIECES[to]["bpm"]; bpm = bpm or new; u = bpm / new; end, room = beats, beats / u  # u: a beat of the next piece, in beats of this one
    root = parse(c)[1]; low = root + (36 if root + 36 <= p("A2") else 24); deep = low - 12 if low - 12 >= p("E1") else low

    def lead(k, x, d, v, inst, stem="bed", **o): return [(end - k * u, d * u, p(x) if x else None, v, inst, stem, o)] if k <= room else []  # k beats before the new downbeat

    both = [x for x in parse(c)[0] if x in parse(HOME[to][0])[0]] or [root]
    n = [(0, beats, m, .3, "felt", "bed", {"rel": .8, "late": .03 * i}) for i, m in enumerate(voice([(c, 4)], "A2", "E4", 3)[0][2])]
    n += [(0, beats + 1.5 * u, min((m for m in range(p("G3"), p("G4")) if m % 12 in both), key=lambda m: abs(m - 62)), .3, "va", "bed", {"swell": (.7, 1, .5), "fade": .07})]
    if to not in ("curious", "tense"): n += pad(["vc", "va"] if to in ("everyday", "sad", "outro") else ["vc", "va", "vn"], [(c, beats)], "C#3", "A4", .27, (.8, .9, .7), over=.05)
    if to not in ("tense", "sad", "outro"): n += [(0, 1, low, .42, "bass_pz", "bed", {})]
    if to in ("theme", "wonder"):  # the harp opens the view
        r = max(0, beats - 3 * u); n += [(r + i * .25 * u, 1, m, .27 + .03 * i, "harp", "bed", {"ring": True}) for i, m in enumerate(voice([(c, 4)], "A3", "G5", 5)[0][2])]
        if to == "wonder" and beats * 60 / bpm > 2: n += [(end - 2 * bpm / 60, .5, None, .3, "swell2", "rhythm", {})]
    elif to == "everyday":  # the bass walks on, the plucked strings are already strolling
        n += lead(2, "B2", .9, .4, "bass_pz") + lead(1, "C#3", .9, .44, "bass_pz") + lead(3, "D4", .5, .26, "va_pz") + lead(2.5, "E4", .5, .28, "va_pz")
        n += lead(1.5, "A3", .5, .4, "stick") + lead(1, "B3", .5, .44, "stick") + lead(.5, "C#4", .5, .48, "stick")
    elif to == "curious":  # the footsteps start first, then the question
        n += lead(4, "B2", .9, .32, "vc_pz") + lead(2.5, "F#3", .9, .32, "vc_pz") + lead(1, "D3", .9, .36, "vc_pz") + lead(3, "F#5", 3, .32, "vibes", ring=True)
        n += lead(3.5, "D4", .5, .26, "stick") + lead(2, "B3", .5, .3, "stick") + lead(1.5, "F#4", .5, .32, "stick")
    elif to == "excited":  # strings and drum run up to the downbeat
        k = int(min(6, room) * 2)
        for i in range(k):
            n += lead((k - i) / 2, "A3" if i % 4 else "E3", .5, .2 + .26 * i / k, "vc_sp") + lead((k - i) / 2, None, .5, (.16 + .26 * i / k) * (1 if i % 2 == 0 else .7), "frame", "rhythm")
            if i % 2: n += lead((k - i) / 2, "D4", .5, .2 + .24 * i / k, "va_sp")
        if beats * 60 / bpm > 2: n += [(end - 2 * bpm / 60, .5, None, .3, "swell2", "rhythm", {})]
    elif to == "tense":  # the floor drops: a low note a half step above the new home, trembling
        n += [(0, end, deep, .34, "bass", "bed", {"swell": (.6, .8, 1), "fade": .1}), (0, end, low, .3, "vc_tr", "bed", {"swell": (.35, .7, 1), "fade": .3})]
        n += [(0, end, m, .22, "vn_tr", "bed", {"swell": (.2, .5, 1), "fade": .4}) for m in (p("B4"), p("D5"))] + lead(1, None, .5, .34, "bdrum", "rhythm")
    else: n += [(0, end, deep, .24, "bass", "bed", {"swell": (.9, .8, .4), "fade": .1})]  # sad, outro: low strings, and the piano alone
    if PICKUP[to]: n += lead(1, PICKUP[to][0], .5, .46, LEAD[to], "melody") + lead(.5, PICKUP[to][1], .5, .48, LEAD[to], "melody")
    return n


HOME = {"theme": ("D9", "D"), "everyday": ("D6", "D"), "curious": ("Em9", "E"), "excited": ("A", "A"), "sad": ("Bm9", "B"),
        "tense": ("F#m", "F#"), "wonder": ("Glyd", "G"), "outro": ("D", "D")}


def ending(name, last=False):
    """the last chord: lands on beat 0 and rings into silence"""
    c, root = HOME[name]; r = N[root] + 36; r = r - 12 if r > p("A2") else r; long = {"ring": True}
    n = [(0, 6, r, .42, "felt", "bed", long)] + [(.03 * (i + 1), 6, m, .36, "felt", "bed", long) for i, m in enumerate(voice([(c, 4)], "A3", "A4", 3)[0][2])]
    n += [(0, 1, r - 12 if r - 12 >= p("E1") else r, .46, "bass_pz", "bed", long)]
    if name not in ("tense", "curious"):
        n += pad(["vc", "va", "vn"], [(c, 5)], "D3", "A4", .3, (1, .8, .3), over=0)
        n += [(.12 * i, 6, m, .34, "harp", "bed", long) for i, m in enumerate(voice([(c, 4)], "D4", "A5", 4)[0][2])]
    if name == "curious": n += pad(["vc", "va"], [(c, 5)], "D3", "D4", .22, (1, .8, .3), over=0) + [(0, .5, p("E4"), .46, "va_pz", "melody", long), (1, .5, p("F#5"), .34, "vibes", "melody", long)]
    if name == "tense": n += [(0, 8, r - 12 if r - 12 >= p("E1") else r, .34, "bass", "bed", {"swell": (1, .8, .3), "fade": .1}), (0, 8, r, .3, "vc", "bed", {"swell": (1, .8, .3), "fade": .1}), (0, .5, None, .5, "bdrum", "rhythm", {})] + pad(["vn_tr"], [("F#m", 4)], "C#5", "F#5", .16, (1, .6, .2))
    if name in ("theme", "outro", "wonder"): n += [(1, 1, p({"theme": "A5", "outro": "D6", "wonder": "C#6"}[name]), .28, "glock", "melody", long)]
    if last: n += [(4, 6, p("D3"), .3, "felt", "bed", long), (4, 6, p("A4"), .26, "felt", "melody", long), (5, 6, p("D5"), .24, "felt", "melody", long)]
    return n


# ================================================================ the library
PIECES = {  # tempo (beats a minute), feel (rubato, lilt; see tools/score_band.py), order of sections; the player walks this list and starts again if a scene is longer
    "theme":    dict(title="Page One", mood="introduction", bpm=96, feel=(0.04, 0.02), form=[(theme_A, 0), (theme_B, 0), (theme_A, 2), (theme_B, 1), (theme_A, 1)], open=theme_open),
    "everyday": dict(title="Everyday", mood="normal", bpm=96, feel=(0.02, 0.04), form=[(every_A, 0), (every_B, 0), (every_A, 1), (every_C, 0), (every_B, 1), (every_A, 2), (every_C, 1), (every_B, 2)]),
    "curious":  dict(title="How Come?", mood="curious, interesting", bpm=104, feel=(0.02, 0.045), form=[(curious_A, 0), (curious_B, 0), (curious_C, 0), (curious_A, 1), (curious_B, 1), (curious_A, 2), (curious_C, 1)]),
    "excited":  dict(title="Full Sail", mood="excited", bpm=128, feel=(0.01, 0.015), form=[(excited_A, 0), (excited_B, 0), (excited_C, 0), (excited_A, 1), (excited_B, 1), (excited_A, 2)]),
    "sad":      dict(title="What Was Lost", mood="sad", bpm=72, feel=(0.07, 0.0), form=[(sad_A, 0), (sad_A, 1), (sad_B, 0), (sad_A, 2), (sad_B, 1)]),
    "tense":    dict(title="Trouble", mood="tense, danger", bpm=96, feel=(0.012, 0.0), form=[(tense_A, 0), (tense_B, 0), (tense_A, 1), (tense_B, 1)]),
    "wonder":   dict(title="The Big Picture", mood="wonder, the reveal", bpm=96, feel=(0.03, 0.0), form=[(wonder_A, 0), (wonder_B, 0), (wonder_A, 1), (wonder_B, 1), (wonder_A, 2)]),
    "outro":    dict(title="Last Page", mood="ending", bpm=80, feel=(0.08, 0.02), form=[(outro_A, 0), (outro_A, 1)]),
}


HARM = {theme_A: H_A, theme_B: H_B, every_A: H_EA, every_B: H_EB, every_C: H_EC, curious_A: H_CA, curious_B: H_CB, curious_C: H_CC,
        excited_A: H_FA, excited_B: H_FB, excited_C: H_FC, sad_A: H_SA, sad_B: H_SB, tense_A: H_TA, tense_B: H_TB, wonder_A: H_WA, wonder_B: H_WB, outro_A: H_LA}


def seam(name, f, k):
    """last two beats of a section: a swell into the first chord of the next one, plus a small climb"""
    c = HARM[f][0]; n = [] if name in ("curious", "everyday") else pad(["va", "vn"], [(c, 2)], "F#3", "A4", .26, (.1, .5, .9), over=.6)
    if name in ("sad", "outro"): return n
    if name == "tense": return n + [(0, .5, None, .3, "swell2", "rhythm", {})]
    v = voice([(c, 4)], "A3", "D5", 4)[0][2]; ins = ["harp", "vn_pz"][k % 2] if name in ("curious", "everyday") else "harp"
    n += [(i * .5, .5, m, .3 + .03 * i, ins, "bed", {}) for i, m in enumerate(v)]
    if name in ("excited", "wonder") and f in (excited_B, wonder_B): n += [(0, .5, None, .5, "swell2", "rhythm", {})]
    return n


def bars(name, count, start=0):
    """`count` bars of a piece, entering its form at section `start`. A last fragment keeps the tune in whole 2-bar phrases."""
    form = PIECES[name]["form"]; out, b, k = [], 0, start
    while b < count:
        f, v = form[k % len(form)]; left = count - b; full = f(v, tune=left >= 2)
        keep = min(8, left)
        if left < 8:  # cut at a bar line; the tune stops with a complete phrase, without the pick-up to the next one
            full = [x for x in full if x[0] < keep * 4 and (x[5] != "melody" or x[0] < left // 2 * 8 - 1)]
            full = [(x[0], min(x[1], keep * 4 - x[0] + .1)) + tuple(x[2:]) for x in full]
        if b: full = [(*x[:6], {**x[6], "swell": (.45, .9, x[6]["swell"][2])}) if x[0] == 0 and x[5] == "bed" and "swell" in x[6] else x for x in full]
        out += shift(full, b * 4); b += keep; k += 1
        if b < count: out += shift(seam(name, form[k % len(form)][0], k), b * 4 - 2)
    return out
