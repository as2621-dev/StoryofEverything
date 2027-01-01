"""The drawings on the outline page, plain SVG. Small ones are 240 by 170, the two big ones 400 by 340.
The girl is the same in every picture: round face, dark bun, red band."""
from math import cos, pi, sin
from random import Random

n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
rect = lambda x, y, w, h, f, r=0, c="": f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{f}"' + (f' rx="{n(r)}"' if r else "") + (f' class="{c}"' if c else "") + "/>"
circ = lambda x, y, r, f, c="", o=1: f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"' + (f' class="{c}"' if c else "") + (f' opacity="{o}"' if o != 1 else "") + "/>"
oval = lambda x, y, a, b, f, c="", o=1: f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(a)}" ry="{n(b)}" fill="{f}"' + (f' class="{c}"' if c else "") + (f' opacity="{o}"' if o != 1 else "") + "/>"
path = lambda d, f="none", s="", w=2, c="ln", o=1: f'<path d="{d}" fill="{f}"' + (f' stroke="{s}" stroke-width="{n(w)}" class="{c}"' if s else "") + (f' opacity="{o}"' if o != 1 else "") + "/>"
cut = lambda d, f: f'<path d="{d}" fill="{f}" class="k"/>'
at = lambda x, y, what, s=1, flip=1, turn=0: f'<g transform="translate({n(x)} {n(y)}){f" rotate({turn})" if turn else ""} scale({s * flip:.3g} {s:.3g})">{what}</g>'
dots = lambda pts, c="#ffd873", w=2, o=1: path("".join(f"M{n(x)} {n(y)}h.01" for x, y in pts), s=c, w=w, o=o)
limb = lambda d, c, w: path(d, s=INK, w=w + 2.8) + path(d, s=c, w=w)
INK, SKIN, HAIR, GRAY, RED = "#2a2320", "#c98f62", "#2b1d17", "#cfc8bd", "#e2402f"
CAP = '<path d="M-5-44Q-5-50 2-50Q8-49 7-45L11-44Z" fill="#6b4a2c"/>'
TOPHAT = '<path d="M-6-46H9M-3-46V-57H6V-46Z" fill="#2a2320" stroke="#2a2320" stroke-width="2"/>'
LEATHER = ("#9a6b42", "#7f5636", "#b98a5a", "#a8764a", "#8f7a5a", "#6e4a30", "#c29a68")
CLOTH = ("#d9563b", "#3f8f9c", "#e2a33a", "#7a5ba8", "#5d9a4a", "#4a72b0", "#e58aa0")


def wave(y, c, w=2, x0=0, x1=240, a=4):
    step = (x1 - x0) / 16
    return path(f"M{x0} {n(y)}q{n(step / 2)} -{a} {n(step)} 0" + f"t{n(step)} 0" * 15, s=c, w=w)


# ---------- people ----------
def head(hair=HAIR, skin=SKIN, hat=""):
    return circ(1, -42, 5.6, skin, "k") + (hat or path("M-5-42Q-6-50 2-49Q8-48 7-44Q1-46-2-43L-4-39Z", hair))


def person(coat="#b5482f", arm=(13, -24), legs=(-5, 6), hair=HAIR, hat="", trousers="#3b3f4c", skin=SKIN):
    """About 46 high, feet at 0,0, looks to the right. arm: where the hand is."""
    return (path(f"M-1-17L{legs[0]} 0M1-17L{legs[1]} 0", s=trousers, w=4.6) + cut("M-6-35Q0-39 6-35L7-15H-7Z", coat)
            + path(f"M2-32L{arm[0]} {arm[1]}", s=coat, w=4.2) + circ(arm[0], arm[1], 2.3, skin) + head(hair, skin, hat))


def sitter(coat, arm=(11, -14), hair=HAIR, skin=SKIN):
    """Somebody who sits on the ground, about 40 high."""
    return cut("M-9 0Q-10-10-2-12H5Q15-8 14 0Z", coat) + cut("M-6-27Q0-31 6-27L7-9H-8Z", coat) + path(f"M2-24L{arm[0]} {arm[1]}", s=coat, w=4.2) + circ(arm[0], arm[1], 2.3, skin) + at(0, 8, head(hair, skin))


def girl(dress="#b98a5a", arm=(9, -13), arm2=None, legs=(-3, 4), leg=SKIN, fingers=False, up=False, sit=False, other=False):
    """A child of about ten, 41 high, looks to the right. other: any other child, without the bun and the red band."""
    o = cut("M-8 0Q-9-8-2-10H5Q13-7 12 0Z", dress) if sit else path(f"M-2-10L{legs[0]} 0M2-10L{legs[1]} 0", s=leg, w=3.4)
    if arm2:
        o += path(f"M-2-21L{arm2[0]} {arm2[1]}", s=dress, w=3.4) + circ(arm2[0], arm2[1], 1.9, SKIN)
    o += cut("M-5-24Q0-27 5-24L8-8H-8Z", dress) + path(f"M3-21L{arm[0]} {arm[1]}", s=dress, w=3.4) + circ(arm[0], arm[1], 2, SKIN)
    if fingers:
        o += path("".join(f"M{arm[0]} {arm[1]}l{a} {b}" for a, b in ((-2.6, -3.6), (-.8, -5), (1.4, -4.9), (3.4, -3.8), (4.2, -1))), s=SKIN, w=1.4)
    h = ("" if other else circ(-8, -38, 3.9, HAIR)) + circ(0, -32, 7.4, SKIN, "k") + path("M-7.6-30Q-9-41 1-40.4Q9-40 7.6-33Q3-37-2-36.4Q-4-33-5-27Q-7-28-7.6-30Z", HAIR) + ("" if other else path("M-7.4-35.4Q-1-41.4 7.2-36", s=RED, w=2.3)) + circ(3.1, -31.8, 1, INK) + path("M.8-28.6Q2.6-26.9 4.4-28.7", s=INK, w=1)
    return o + (f'<g transform="rotate(-16 0 -30)">{h}</g>' if up else h)


mini = lambda x, y, c: path(f"M{n(x - 3)} {n(y)}v-8q3-4 6 0v8Z", c) + circ(x, y - 12.4, 2.7, SKIN)
BABY = cut("M-9 4Q-12-5-3-7Q9-8 11 0Q10 7 0 7Q-6 8-9 4Z", "#f4e6c8") + circ(-7, -2, 5, SKIN, "k") + path("M-10-2q1.2 1 2.4 0M-6-2q1.2 1 2.4 0", s=INK, w=.9)


# ---------- things ----------
def hut(glow="#2b1a10", c="#7a5a35", w=60, h=42):
    o = cut(f"M{-w / 2} 0Q{-w / 2 - 1} {-h} 0 {-h}Q{w / 2 + 1} {-h} {w / 2} 0Z", c)
    o += path("".join(f"M{x} -1Q{n(x * .95)} {-h * .75} {n(x * .25)} {-h - 5}" for x in range(-24, 25, 8)), s="#5a3f24", w=1.7) + path(f"M{-w / 2 + 2} -13Q0 -19 {w / 2 - 2} -13M{-w / 2 + 6} -26Q0 -31 {w / 2 - 6} -26", s="#a5814e", w=1.5)
    return o + cut("M-9 0V-15Q0-27 9-15V0Z", glow)


def fire(glow=1):
    o = (circ(0, -10, 44, "#ffb347", o=.16) + circ(0, -10, 26, "#ffb347", o=.26)) if glow else ""
    return o + path("M-13 0L13-5M-13-5L13 0", s="#4a2f1c", w=4) + path("M-10-3Q-13-14-4-22Q-4-14 1-14Q0-26 6-32Q5-20 10-15Q14-8 9-3Z", "#ff8a2a") + path("M-5-3Q-7-10-1-16Q1-9 5-12Q8-7 5-3Z", "#ffe08a")


LAMP = circ(0, 0, 40, "#ffd873", o=.16) + circ(0, 0, 22, "#ffd873", o=.3) + rect(-6, 6, 12, 5, "#7c5a35", 1, "k") + rect(-5, -8, 10, 14, "#fff0b8", 3, "k") + path("M-4-8Q0-15 4-8", s=INK, w=1.6)


def windows(x, y, w, h, seed, p=.55, sx=8, sy=9, size=3.4):
    r, lit = Random(seed), {"#ffe08a": "", "#fff3c4": "", "#ffb86b": ""}
    for yy in range(int(y + 7), int(y + h - 3), sy):
        for xx in range(int(x + 4), int(x + w - 5), sx):
            if r.random() < p:
                lit[r.choice(list(lit))] += f"M{xx} {yy}h{size}"
    return "".join(f'<path d="{d}" stroke="{c}" stroke-width="{size + .6:.1f}"/>' for c, d in lit.items() if d)


tower = lambda x, base, w, h, c, seed, p=.55: rect(x, base - h, w, h, c) + windows(x, base - h, w, h, seed, p)


def night(w, h, seed, k=40, sky="#1b2745", low=.42):
    r = Random(seed)
    return rect(0, 0, w, h, sky) + dots([(r.uniform(4, w - 4), r.uniform(4, h * low)) for _ in range(k)], "#dfe6ff", 1.6, .8)


def ear(k=6, gone=(), c="#e2a93a", stem=60):
    """An ear of wheat, from 0,0 upward. gone: grains that are missing, as (row, side)."""
    o = path(f"M0 {stem}V{-11 * k}", s="#b98526", w=2.6)
    for i in range(k):
        y = -4 - i * 11
        o += "".join(path(f"M{s * 8} {y - 14}L{s * 14} {y - 30}", s="#b98526", w=1.1) + cut(f"M0 {y}Q{s * 12} {y - 3} {s * 8} {y - 15}Q{s} {y - 12} 0 {y}Z", c) for s in (-1, 1) if (i, s) not in gone)
    return o + path(f"M0 {-11 * k - 12}V{-11 * k - 28}", s="#b98526", w=1.1) + cut(f"M0 {-11 * k + 2}Q-6 {-11 * k - 6} 0 {-11 * k - 15}Q6 {-11 * k - 6} 0 {-11 * k + 2}Z", c)


GRAIN = cut("M0 5Q-5 0 0-6Q5 0 0 5Z", "#e2a93a")


def roundhouse(x, y, s=1):
    return at(x, y, cut("M-22 0V-18H22V0Z", "#d3c5a6") + path("M-22-9H22M-12-18V-9M2-18V-9M14-18V-9M-17-9V0M-7-9V0M9-9V0", s="#9a8a6b", w=1.2) + cut("M-27-17L0-42L27-17Z", "#b08a4c") + path("M-14-19L-2-38M0-19V-39M14-19L3-37", s="#7f6130", w=1.3) + path("M-5 0V-12Q0-17 5-12V0Z", "#3a2a1c"), s)


def signs(seed, w, h):
    """Rows of signs pressed into clay: strokes, round holes, an ear of barley."""
    r, o = Random(seed), ""
    for y in range(8, h - 4, 14):
        o += path(f"M2 {y + 9}H{w - 2}", s="#a56c42", w=1)
        for x in range(8, w - 6, 13):
            k = r.randrange(4)
            o += circ(x, y, 3, "#7d4c2b") if k == 0 else path(f"M{x - 3} {y - 4}V{y + 4}M{x + 1} {y - 4}V{y + 4}", s="#7d4c2b", w=2) if k == 1 else path(f"M{x} {y + 5}V{y - 5}M{x - 4} {y - 3}L{x} {y}L{x + 4} {y - 3}M{x - 4} {y + 1}L{x} {y + 4}L{x + 4} {y + 1}", s="#7d4c2b", w=1.3) if k == 2 else path(f"M{x - 4} {y + 3}L{x} {y - 4}L{x + 4} {y + 3}Z", "#7d4c2b")
    return o


tablet = lambda w, h, seed: rect(0, 0, w, h, "#d39a68", 9, "k") + signs(seed, w, h)
LOAF = cut("M-20 6Q-24-10-8-13H10Q24-10 20 6Q18 10 0 10Q-18 10-20 6Z", "#c98545") + path("M-11-8L-6 3M0-10L4 3M10-9L14 1", s="#f3d9a6", w=3)
SACK = cut("M-8 0Q-11-10-5-15L-7-19H7L5-15Q11-10 8 0Z", "#e3c48e") + path("M-5-15H5", s="#8a6436", w=1.6)
palm = lambda x, y, s=1: at(x, y, path("M0 0Q-3-20 2-42", s="#8a5f35", w=5) + path("M2-42Q-14-54-24-40M2-42Q-8-62-22-60M2-42Q6-64 20-60M2-42Q18-54 27-39M2-42Q2-58 0-64", s="#4f8a4a", w=5.4), s)
smoke = lambda x, y, s=1: at(x, y, circ(0, 0, 4, "#c9c2ba", o=.85) + circ(4, -8, 5.4, "#d5cfc8", o=.75) + circ(0, -18, 7, "#e2ddd7", o=.65), s)
cow = lambda c, spot: path("M-15-9V0M-10-9V0M9-9V0M14-9V0", s=c, w=3.4) + cut("M-18-24H13L16-7H-18Z", c) + path("M-10-24Q-4-12 4-24Z", spot) + cut("M12-24L22-29L30-20L27-14L17-15Z", c) + path("M20-29L18-34M25-27L28-32", s=INK, w=1.6) + path("M-18-23Q-23-16-21-8", s=c, w=1.8)
horse = '<path d="M-13-18H8L14-29L21-25L19-20L14-19L11-10V0H8V-9H-8V0H-11V-10Z" fill="#7a4e2b" class="k"/>'


# ---------- the two big pictures: the same place in the picture, once a camp and once Tokyo ----------
SEATS = [(146, 266, 1), (178, 247, 1), (250, 247, -1), (282, 266, -1), (166, 292, 1), (262, 292, -1), (214, 238, 1)]
CRESCENT = lambda sky: circ(336, 46, 17, "#f7efd0") + circ(328, 41, 15, sky)


def camp():
    o = night(400, 340, 3, 46) + CRESCENT("#1b2745") + path("M0 150Q50 116 110 140T230 138T330 128T400 146V190H0Z", "#141d36") + rect(0, 168, 400, 46, "#31507f")
    o += wave(180, "#5f83b5", 1.6, 10, 180, 2) + wave(194, "#5f83b5", 1.6, 120, 310, 2) + path("M322 174H352M316 182H346M326 190H350M320 198H342", s="#dfe6ff", w=1.8, o=.7)
    o += path("M0 214Q90 200 200 206T400 208V340H0Z", "#43343a") + oval(212, 266, 158, 50, "#6e4a38") + oval(212, 268, 100, 32, "#94603c")
    o += circ(66, 214, 44, "#ffc65c", o=.16) + at(62, 230, hut("#ffcf6b"), 1.55) + at(338, 226, hut(), 1.35) + at(396, 214, hut(), .9)
    o += at(106, 236, person(LEATHER[0], (10, -20), trousers=LEATHER[0])) + at(124, 240, person(LEATHER[4], (-9, -22), trousers=LEATHER[4]), 1, -1) + at(312, 254, person(LEATHER[1], (13, -30), trousers=LEATHER[5]), 1.05, -1) + path("M298 196V258", s="#c9a56a", w=2)
    o += at(214, 238, sitter(LEATHER[5]), .92) + at(178, 247, sitter(LEATHER[2], hair=GRAY)) + at(250, 247, sitter(LEATHER[3]), 1, -1) + at(212, 270, fire(), 1.45)
    o += at(146, 266, sitter(LEATHER[1])) + at(282, 266, sitter(LEATHER[6]), 1, -1) + at(166, 292, sitter(LEATHER[3])) + at(262, 292, sitter(LEATHER[0]), 1, -1) + at(196, 296, sitter(LEATHER[2]), .66) + at(236, 298, sitter(LEATHER[6]), .6, -1)
    o += "".join(circ(x, y, r, "#ffcf5c") for x, y, r in ((214, 214, 2.4), (222, 192, 2.2), (213, 168, 2.1), (223, 144, 2), (216, 118, 1.9), (226, 92, 1.9), (219, 66, 2))) + circ(222, 40, 11, "#ffe08a", o=.3) + circ(222, 40, 4, "#fff3c4")
    return o + at(80, 332, girl("#c29a68", (12, -24), (10, -17), fingers=True), 2.8)


def tokyo():
    sky = "#161d3c"
    o = night(400, 340, 3, 14, sky) + CRESCENT(sky) + rect(0, 112, 400, 90, "#2e2f5c") + path("M84 192L164 104Q176 94 188 104L272 192Z", "#4d4f86") + path("M146 124L164 104Q176 94 188 104L207 124L196 119L186 128L175 119L163 128Z", "#dfe6ff")
    o += "".join(tower(x, 194, w, h, c, i, .5) for i, (x, w, h, c) in enumerate(((112, 22, 40, "#252c56"), (134, 26, 58, "#2a3263"), (162, 20, 34, "#252c56"), (240, 24, 50, "#2a3263"), (-4, 44, 122, "#33407a"), (40, 34, 154, "#2b3668"), (74, 40, 98, "#3b4a86"), (262, 34, 90, "#33407a"), (296, 42, 138, "#2b3668"), (338, 36, 106, "#3b4a86"), (374, 30, 158, "#33407a"))))
    o += path("M202 194Q216 144 220 94L222 46L224 94Q228 144 242 194M207 176H237M211 156H233M215 134H229M217 112H227", s="#ff7a45", w=3) + rect(212, 131, 20, 6, "#ffd0a8", 1) + circ(222, 40, 11, "#ff9a6b", o=.35) + circ(222, 40, 4, "#ffe9dc")
    o += rect(0, 192, 400, 24, "#27406e") + path("".join(f"M{x} {198 + (x * 7) % 11}h8" for x in range(6, 396, 17)), s="#ffcf8a", w=2, o=.75) + path("M0 214Q90 200 200 206T400 208V340H0Z", "#3b3a55") + oval(212, 266, 158, 50, "#634a5a") + oval(212, 268, 100, 32, "#9a6450")
    o += "".join(mini(x + (i % 2) * 5, y, CLOTH[(i * 3 + y) % 7]) for y in (222, 234) for i, x in enumerate(range(104, 396, 12)) if not (y == 234 and 150 < x < 276))
    stall = circ(0, -34, 66, "#ffb347", o=.14) + rect(-34, -64, 4, 50, "#5a3a22") + rect(30, -64, 4, 50, "#5a3a22") + rect(-30, -46, 60, 30, "#ffd98a") + cut("M-46-60L-38-78H38L46-60Z", "#c9392c") + "".join(rect(-33 + i * 16.5, -60, 15.5, 15, ("#e2402f", "#f4e6c8")[i % 2], 1, "k") for i in range(4)) + rect(-38, -20, 76, 20, "#8a5a34", 2, "k")
    stall += "".join(circ(x, -40, 11, "#ffb347", o=.4) + circ(x, -40, 6.5, "#ffb04a", "k") for x in (-46, 46)) + "".join(cut(f"M{x - 7}-26H{x + 7}Q{x + 5}-19 {x}-19Q{x - 5}-19 {x - 7}-26Z", "#fff") + path(f"M{x} -30q-3-4 0-7t0-7", s="#fff", w=1.6, o=.8) for x in (-20, 2, 22))
    o += at(212, 276, stall, .84) + "".join(at(x, y, sitter(CLOTH[(i * 2 + 1) % 7]), 1, f) for i, (x, y, f) in enumerate(SEATS[:6]) if y > 250) + at(196, 296, sitter("#e58aa0"), .66) + at(236, 298, sitter("#5d9a4a"), .6, -1)
    o += "".join(at(x, y, person(c, trousers=t), s, f) for x, y, c, t, s, f in ((318, 292, "#4a72b0", "#2a2f45", 1.1, 1), (346, 312, "#e2a33a", "#3b3f4c", 1.2, -1), (382, 300, "#7a5ba8", "#2a2f45", 1.15, 1), (300, 324, "#3f8f9c", "#3b3f4c", 1.2, 1), (372, 334, "#d9563b", "#2a2f45", 1.3, -1)))
    return o + at(80, 332, girl("#f2c14e", (12, -26), (-10, -12), leg="#3f5f8c", up=True), 2.8)


# ---------- the opening ----------
def fingers():
    o = night(240, 170, 5, 30) + path("M0 84Q50 64 110 78T240 74V110H0Z", "#141d36") + rect(0, 92, 240, 24, "#31507f") + wave(102, "#5f83b5", 1.6, 8, 150, 2) + path("M0 116Q90 106 240 112V170H0Z", "#43343a") + oval(150, 146, 92, 26, "#6e4a38") + oval(152, 148, 56, 16, "#94603c")
    o += circ(208, 104, 30, "#ffc65c", o=.16) + at(208, 120, hut("#ffcf6b"), 1.05) + at(180, 124, person(LEATHER[4], (10, -20), trousers=LEATHER[4]), .72) + at(124, 130, sitter(LEATHER[1]), .8) + at(184, 146, sitter(LEATHER[2], hair=GRAY), .95, -1) + at(216, 154, sitter(LEATHER[5]), .95, -1) + at(150, 150, fire(), 1.15)
    return o + at(54, 170, girl("#c29a68", (13, -24), (11, -17), fingers=True), 3.3)


def spark():
    o = night(240, 170, 8, 64, low=.7) + path("M0 128Q70 110 140 124T240 120V170H0Z", "#141d36") + path("M92 152Q130 134 190 140T240 150V170H76Z", "#31507f")
    o += circ(56, 144, 20, "#ffb347", o=.25) + oval(56, 146, 9, 4, "#ff9a3a") + dots([(56 + 15 * cos(a), 146 + 6.5 * sin(a)) for a in [2 * pi * k / 15 for k in range(15)]], "#ffd873", 2.4)
    o += path("M56 138Q66 96 112 92T176 36", s="#ffcf5c", w=1.4, o=.45) + "".join(circ(x, y, r, "#ffcf5c") for x, y, r in ((60, 122, 1.4), (72, 104, 1.6), (94, 94, 1.8), (120, 90, 2), (146, 76, 2.2), (164, 54, 2.5)))
    return o + circ(176, 36, 18, "#ffe08a", o=.22) + circ(176, 36, 9, "#ffe08a", o=.45) + circ(176, 36, 3.6, "#fff")


def window():
    o = rect(0, 0, 240, 170, "#161d3c")
    for i, (x, w, h, c) in enumerate(((72, 40, 96, "#252c56"), (208, 40, 118, "#2a3263"), (6, 62, 146, "#33407a"), (104, 34, 124, "#3b4a86"), (142, 68, 164, "#2b3668"))):
        o += rect(x, 170 - h, w, h, c) + windows(x, 170 - h, w, h, i + 20, .62, 11, 12, 5.4)
    return o + circ(176, 36, 30, "#ffe08a", o=.22) + circ(176, 36, 17, "#ffe08a", o=.4) + rect(168, 28, 16, 16, "#fffbe6", 1, "k")


def house(x=0, y=0, s=1):
    return at(x, y, cut("M-20 0L-14-9H26L20 0Z", "#fffaf0") + rect(-20, 0, 40, 22, "#efe0c4", 0, "k") + cut("M-2-3L1-7H11L8-3Z", "#3a2a1c") + path("M2-4L-3-24M8-4L3-24M1-9H7M0-14H6M-1.4-19H4.6", s="#7a4e2b", w=1.8), s)


def five():
    o = night(240, 170, 12, 20, low=.9) + oval(120, 176, 130, 44, "#6e4a38") + oval(120, 178, 80, 28, "#94603c")
    for (x, y), what in zip([(42, 52), (120, 42), (198, 52), (76, 118), (164, 118)], [at(0, 3, BABY, 2), at(0, 14, ear(4, stem=20), .58), at(-2, -2, house(), .95), at(-16, -20, tablet(32, 40, 5), 1), at(0, 2, LOAF, 1)]):
        o += circ(x, y, 37, "#ffb347", o=.2) + circ(x, y, 31, "#fbe9c6", "k") + at(x, y, what)
    return o


OPENING = [fingers(), spark(), window(), five()]


# ---------- the five chapters ----------
def baby():
    o = rect(0, 0, 240, 170, "#d9e0ef") + rect(0, 36, 240, 40, "#f6d9cd") + circ(170, 72, 24, "#fff0b8", o=.6) + circ(170, 72, 15, "#ffd873") + path("M0 72Q40 52 84 66T160 64T240 60V84H0Z", "#aab4cf") + rect(0, 74, 240, 26, "#9fc0dc") + path("M158 79H184M154 85H180M162 91H190", s="#fff0b8", w=2.4) + path("M0 100Q80 90 240 98V170H0Z", "#dcc79c") + wave(98, "#fff", 1.6, 100, 236, 2)
    o += at(42, 130, hut("#5a3a22"), 1.65) + at(212, 112, person(LEATHER[5], (12, -28), trousers=LEATHER[5]), .7) + path("M221 70V114", s="#7a5a35", w=1.6)
    o += at(160, 146, sitter(LEATHER[4], (9, -16)), 1.2, -1) + at(192, 156, person(LEATHER[2], (12, -20), hair=GRAY, trousers=LEATHER[2]), 1.15, -1) + cut("M208 156L205 143H229L226 156Z", "#a5814e") + path("M209 143l3-9M215 143l-1-11M220 143l4-9", s="#8a5f35", w=3.4)
    return o + at(124, 158, sitter(LEATHER[1], (10, -17)), 1.35, -1) + at(112, 136, BABY, 1.05) + at(84, 164, girl("#c29a68", (13, -18)), 1.5)


def seed():
    o = rect(0, 0, 240, 170, "#fbe7ae") + circ(206, 28, 15, "#fff8dc") + path("M0 74Q60 50 130 62T240 52V110H0Z", "#cdbb68") + path("M150 78Q190 68 240 74V92H140Z", "#8fb9cc") + path("M0 92Q80 74 240 88V170H0Z", "#dba83e") + path("".join(f"M{x} {96 + (x * 5) % 9}v14" for x in range(4, 240, 7)), s="#b98526", w=1.5, o=.7)
    o += roundhouse(34, 78, .85) + roundhouse(76, 72, .7) + roundhouse(110, 76, .6) + at(134, 84, person(LEATHER[3], trousers=LEATHER[3]), .42) + at(146, 85, person(LEATHER[1], trousers=LEATHER[1]), .42, -1)
    o += '<g transform="rotate(14 96 168)">' + at(96, 146, ear(7, {(3, 1), (4, 1), (5, 1), (4, -1), (6, 1)}), 1.35) + "</g>" + "".join(at(x, y, GRAIN, 1.3, 1, a) for x, y, a in ((170, 104, 30), (186, 128, 70), (160, 134, 10), (196, 152, 50), (174, 156, 100)))
    return o + limb("M240 60L186 62", "#b5482f", 20) + limb("M190 62L166 66", SKIN, 17) + limb("M168 60L140 52", SKIN, 6) + limb("M167 65L136 62", SKIN, 6) + limb("M168 70L138 72", SKIN, 6) + limb("M174 58L156 40", SKIN, 6) + path("M182 60L168 64", s=SKIN, w=16)


def block(x, y, w, h, wall="#efe0c4", d=13):
    return cut(f"M{x} {y}L{x + 7} {y - d}H{x + w + 7}L{x + w} {y}Z", "#fffaf0") + rect(x, y, w, h, wall, 0, "k")


HATCH = cut("M-8 0L-5-6H9L6 0Z", "#3a2a1c") + path("M-2-1L-7-22M4-1L-1-22M-3-6H3M-4.4-12H1.6M-5.6-17H.4", s="#7a4e2b", w=1.8)


def roof():
    o = rect(0, 0, 240, 170, "#bfe0f0") + circ(28, 24, 13, "#fff6cf") + path("M96 74L140 26L156 42L172 22L226 74Z", "#a7a9bf") + path("M128 39L140 26L156 42L172 22L186 36L174 34L166 42L156 48L146 40L138 42Z", "#fff") + rect(0, 66, 240, 30, "#cdbb82")
    for y, h, xs, wall in ((82, 40, (-14, 30, 78, 118, 164, 206), "#e6d5b6"), (112, 40, (-24, 20, 72, 116, 170), "#efe0c4"), (148, 30, (-10, 46, 100, 152, 200), "#f4e8d0")):
        for i, x in enumerate(xs):
            w = (xs[i + 1] if i + 1 < len(xs) else 250) - x
            o += block(x, y + (i * 5) % 7 - 3, w, h, wall)
    o += at(54, 76, HATCH, .7) + smoke(58, 62, .6) + at(192, 77, HATCH, .7) + smoke(196, 62, .6) + at(34, 104, HATCH, .9) + smoke(42, 88, .8) + at(84, 142, HATCH) + smoke(92, 122, .9) + at(222, 142, HATCH)
    friend = at(192, 108, girl("#7f9a5a", (10, -31), other=True), 1.15, -1)
    return o + at(192, 108, cut("M-10 0L-6-6H12L8 0Z", "#3a2a1c")) + f'<svg aria-hidden="true" x="160" y="50" width="70" height="55" viewBox="160 50 70 55">{friend}</svg>' + at(134, 106, girl("#c9743f", (12, -20), (-11, -18), (-10, 9)), 1.35)


def clay():
    o = rect(0, 0, 240, 170, "#f1dfab") + circ(34, 26, 14, "#fff6cf") + cut("M128 76V40H140V30H222V40H236V76Z", "#dba869") + "".join(rect(x, 42, 6, 34, "#c08a4f") for x in range(134, 234, 13)) + rect(154, 14, 54, 17, "#f7efdc", 0, "k") + "".join(rect(x, 18, 4, 12, "#dcc9a5") for x in range(160, 206, 9)) + rect(0, 74, 240, 96, "#b9a55e")
    o += path("M0 84Q60 76 120 84T240 82V112Q160 104 110 110T0 108Z", "#3f8f86") + wave(92, "#9fd3c8", 1.6, 6, 120, 2) + wave(102, "#9fd3c8", 1.6, 60, 236, 2) + palm(20, 82, .95) + palm(112, 78, .75) + cut("M44 94Q42 84 36 80Q58 90 82 90Q94 90 104 80Q100 92 94 98Q68 104 44 94Z", "#cfa75a") + at(70, 92, person("#f4e6c8", (12, -14), trousers=SKIN), .6) + at(88, 91, SACK, .7)
    o += at(58, 112, tablet(110, 66, 3), 1, 1, -5) + limb("M240 140L204 128", SKIN, 21) + limb("M208 122L178 112", SKIN, 7.4) + limb("M206 130L172 124", SKIN, 7.4) + limb("M208 137L178 137", SKIN, 7.4) + path("M224 134L202 128", s=SKIN, w=20)
    return o + limb("M194 98L160 136", "#e2c98a", 4.4) + limb("M206 124L182 118", SKIN, 7.4)


def bread():
    o = rect(0, 0, 240, 170, "#f4b07c") + rect(0, 44, 240, 50, "#ea8658") + circ(120, 88, 24, "#ffe0a0", o=.5) + circ(120, 88, 16, "#ffe0a0") + rect(0, 92, 240, 46, "#8d4b55") + path("M104 98H138M98 106H132M110 114H142M100 122H134", s="#ffc98a", w=2.4)
    for x, w, h, c in ((-4, 34, 96, "#a8452f"), (30, 30, 76, "#c0603f"), (60, 26, 88, "#96402f")):
        o += rect(x, 138 - h, w, h, c, 0, "k") + "".join(rect(x + 6 + k * 10, 146 - h + r * 15, 5, 8, ("#5a2219", "#ffd27a")[(k + r) % 3 == 0]) for r in range(h // 16) for k in range((w - 6) // 10)) + cut(f"M{x - 3} {138 - h}L{x + w / 2} {130 - h}L{x + w + 3} {138 - h}Z", "#7d3322")
    o += path("M184 128V24", s="#5a2f1c", w=4) + cut("M146 34H222Q230 62 220 92H148Q156 62 146 34Z", "#f6e6c6") + path("M172 34Q180 62 172 92M197 34Q206 62 196 92M150 62H226", s="#d9bd8c", w=1.6) + path("M142 34H226", s="#5a2f1c", w=3.4) + cut("M124 104Q132 138 154 140H214Q236 134 240 98L226 112H138Z", "#7a4026") + path("M134 120H232", s="#c98a5e", w=2.4) + path("M122 104Q114 96 118 86", s="#7a4026", w=5)
    o += rect(0, 136, 240, 34, "#c99a78") + path("M0 146H240M0 158H240M40 136V146M110 136V146M180 136V146M76 146V158M150 146V158M214 146V158", s="#a5765a", w=1.4) + path("M166 134L104 156", s="#8a5f35", w=6)
    o += "".join(at(x, y, SACK, 1.1) for x, y in ((20, 164), (40, 165), (30, 147))) + at(92, 164, person("#f4e6c8", (8, -36), trousers=SKIN), 1.05, -1) + at(94, 126, SACK, .8, 1, 80) + at(140, 142, person("#d9a05f", (8, -36), trousers=SKIN), 1, -1) + at(142, 106, SACK, .8, 1, 80)
    return o + at(198, 168, girl("#f7efe0", (13, -22)), 1.35, -1)


STEPS = dict(baby=baby(), seed=seed(), roof=roof(), clay=clay(), bread=bread())
FIRST = dict(baby="By the lake, 23,000 years ago", seed="By the same lake, 11,000 years later", roof="Çatalhöyük, about 9,000 years ago", clay="Uruk, about 5,000 years ago", bread="Rome, almost 2,000 years ago")


# ---------- more pictures beside the chapters ----------
def walk():
    o = rect(0, 0, 240, 170, "#cfe3f0") + circ(202, 28, 14, "#fff6cf") + path("M0 82Q50 54 104 74T240 62V104H0Z", "#a9b98a") + rect(0, 88, 240, 24, "#8fb9d6") + wave(98, "#fff", 1.6, 10, 230, 2) + path("M0 112Q120 98 240 110V170H0Z", "#dcc79c") + dots([(x, 162 + (x // 9 % 2) * 4) for x in range(6, 60, 9)], "#b59a68", 3)
    bundle = cut("M-16-26Q-18-38-9-38Q-2-36-6-24Z", "#a5814e")
    who = ((208, person(LEATHER[1], (13, -28), (-8, 9), trousers=LEATHER[5]), 1.15), (170, bundle + person(LEATHER[4], (9, -20), (-7, 8), trousers=LEATHER[4]), 1.1), (134, person(LEATHER[2], (13, -22), (-5, 7), hair=GRAY, trousers=LEATHER[2]), 1.05), (62, bundle + person(LEATHER[3], (10, -22), (-8, 9), trousers=LEATHER[3]), 1.15), (28, person(LEATHER[6], (10, -20), (-7, 8), trousers=LEATHER[6]), .8))
    o += "".join(at(x, 154, w, s) for x, w, s in who) + path("M223 100V156", s="#7a5a35", w=2) + path("M148 126V156", s="#7a5a35", w=2.2)
    return o + at(158, 116, circ(0, 0, 5, SKIN, "k") + path("M-4-2Q-2-7 4-3", s=HAIR, w=2.4), 1) + at(98, 156, girl("#c29a68", (11, -17), (-9, -14), (-7, 7)), 1.35)


def family():
    o = rect(0, 0, 240, 170, "#fbe7ae") + path("M0 60Q90 36 240 54V100H0Z", "#cdbb68")
    for i in range(6):
        y = 66 + i * 9
        o += path(f"M106 {y}H240", s="#a5854a", w=2) + path("".join(f"M{x} {y - 1}v-8" for x in range(108 + i % 2 * 3, 240, 6)), s=("#d99a2b", "#c98a24")[i % 2], w=3)
    o += path("M0 122H240V170H0Z", "#c9ac6c") + roundhouse(48, 126, 1.75) + at(206, 104, person(LEATHER[1], (12, -14), (-7, 7), trousers=LEATHER[1]), .8) + path("M214 106L222 82", s="#7a5a35", w=2) + at(150, 84, person(LEATHER[4], (12, -12), trousers=LEATHER[4]), .62, -1)
    o += at(104, 158, person("#b5482f", (11, -25), trousers="#b5482f"), 1.3) + at(119, 122, BABY, .95, -1)
    return o + at(140, 162, girl("#c9743f", (-10, -20), (11, -14)), 1.35) + at(168, 163, girl("#8f7a5a", (11, -20), other=True), 1.08) + at(192, 164, girl("#7f9a5a", (-11, -20), other=True), .86) + at(212, 165, girl("#c29a68", (-10, -18), other=True), .64)


def inside():
    o = rect(0, 0, 240, 170, "#bfe0f0") + rect(0, 26, 240, 144, "#cbb086") + rect(18, 40, 204, 118, "#fbf2df", 0, "k") + rect(0, 158, 240, 12, "#a98d63") + path("M0 26H150L156 40H18V26M186 26H240V40H180Z", "#e6d5b6") + path("M0 26H150M186 26H240", s=INK, w=2)
    bull = cut("M-40 4Q-44-20-14-20H20L34-30L44-20L36-8L22-4V14H14V0H-18V14H-26V0Z", "#b5402c") + path("M34-30L30-40M42-22L52-28", s="#b5402c", w=3)
    o += at(74, 80, bull, .82) + "".join(at(x, y, path("M0 0V-9M0-9L-4-3M0-9L5-4M0 0L-3 7M0 0L3 7", s="#5a2a1c", w=1.7) + circ(0, -12, 2, "#5a2a1c")) for x, y in ((28, 68), (120, 60), (126, 88), (30, 98)))
    o += rect(18, 124, 78, 34, "#ead9b8", 0, "k") + rect(22, 118, 58, 8, "#c9743f", 3, "k") + cut("M176 158V132Q178 112 198 112Q218 112 220 132V158Z", "#d9b98c") + path("M188 158V142Q198 128 208 142V158Z", "#3a2a1c") + path("M191 157Q192 146 198 142Q205 147 205 157Z", "#ff8a2a") + smoke(192, 100, .9) + smoke(178, 72, 1) + smoke(168, 44, .9)
    o += limb("M136 158L158 14", "#8a5f35", 3) + limb("M154 158L176 14", "#8a5f35", 3) + "".join(path(f"M{n(138 + i * 2.3)} {n(148 - i * 15)}h17", s="#8a5f35", w=3.4) for i in range(9))
    return o + at(112, 156, person("#b5482f", (13, -20), trousers="#b5482f"), 1.05) + at(131, 132, LOAF, .34) + at(150, 104, girl("#c9743f", (9, -30), (3, -33), (-3, 6)), 1.25)


def potter():
    o = rect(0, 0, 240, 170, "#f1dfab") + cut("M126 118V34H236V118Z", "#dba869") + "".join(rect(x, 38, 6, 80, "#c08a4f") for x in range(132, 234, 17)) + cut("M150 118V72Q172 48 194 72V118Z", "#4a321c") + path("M146 118Q156 92 172 82Q190 92 200 118Z", "#e8bd5a") + dots([(156 + (i * 13) % 36, 98 + (i * 7) % 18) for i in range(18)], "#b98526", 2.4) + rect(0, 116, 240, 54, "#c9ac6c") + palm(18, 116, 1.1)
    bowl = cut("M-11-10H11L7 0H-7Z", "#c9743f")
    o += "".join(at(x, y, bowl, .95) for x, y in ((18, 164), (18, 156), (18, 148), (18, 140), (40, 165), (40, 157), (40, 149))) + rect(56, 146, 34, 6, "#8a5f35", 2, "k") + rect(70, 150, 6, 16, "#8a5f35") + at(73, 146, bowl, 1.05) + at(100, 166, sitter("#a8764a", (17, -22)), 1.3, -1)
    o += at(212, 158, person("#f7efe0", (12, -24), trousers="#f7efe0"), 1.25, -1) + at(182, 112, tablet(26, 24, 7), .78)
    return o + at(142, 166, girl("#3f8f86", (12, -21)), 1.55) + at(163, 134, bowl, .85)


def cows():
    o = rect(0, 0, 240, 170, "#dbe7dc") + path("M0 78Q60 52 130 66T240 56V120H0Z", "#a9bf8a") + path("M0 98Q100 84 240 96V170H0Z", "#86ad5c")
    col = rect(-6, -76, 12, 76, "#f4ead8", 0, "k") + path("M-2-74V-2M2-74V-2", s="#cdbfa6", w=1.2) + rect(-9, -82, 18, 7, "#f4ead8", 1, "k") + rect(-9, -4, 18, 6, "#f4ead8", 1, "k")
    o += "".join(at(x, 114, col) for x in (44, 72, 100)) + cut("M32 32H112V22H98L94 27L84 21H32Z", "#f4ead8") + path("M34 28H88", s="#cdbfa6", w=1.4) + at(196, 120, rect(-6, -34, 12, 34, "#f4ead8", 0, "k") + cut("M-6-34L0-41L6-36V-32H-6Z", "#f4ead8")) + '<g transform="rotate(84 150 122)">' + rect(146, 96, 9, 46, "#e6dac4", 0, "k") + "</g>"
    o += path("M30 116q3-9 6-1M112 118q3-10 7-1M206 122q4-10 8-1", s="#5d8a3c", w=2.4) + at(84, 138, cow("#f7f0e2", "#b0683f"), 1.05) + at(174, 146, cow("#b0683f", "#f7f0e2"), 1.25, -1) + at(40, 160, cow("#f7f0e2", "#6b4a34"), 1.2)
    return o + at(220, 164, person("#7a5ba8", (12, -24), hat=CAP), 1.05, -1) + path("M207 118V166", s="#7a5a35", w=2)


def reaper():
    o = rect(0, 0, 240, 170, "#cfe6f0") + path("M0 62Q70 34 140 52T240 42V90H0Z", "#8fae7a") + rect(0, 74, 240, 96, "#ecc65c") + path("".join(f"M{x} {84 + (x * 7) % 12}v18" for x in range(3, 240, 6)), s="#c9962f", w=2) + path("M0 126H128L150 112H240V170H0Z", "#d8b46a") + path("".join(f"M{x} {140 + (x * 5) % 24}v-6" for x in range(5, 236, 12)), s="#b08a40", w=2)
    o += at(204, 142, horse, 1.5) + at(180, 146, horse, 1.5) + path("M168 124L112 130", s="#5a3a22", w=3) + rect(58, 120, 62, 12, "#b5402c", 2, "k") + path("M50 134H126", s="#6c757c", w=5) + "".join(path(f"M{x} 134l5 7l5-7Z", "#c3c8cc", INK, 1, "k") for x in range(52, 122, 10))
    wheel = circ(0, 0, 21, "none") + "".join(path(f"M0 0L{n(26 * cos(a))} {n(26 * sin(a))}", s="#8a5f35", w=2.4) for a in [pi * k / 3 for k in range(6)]) + "".join(path(f"M{n(26 * cos(a) - 8)} {n(26 * sin(a))}h16", s="#d9b06a", w=4) for a in [pi * k / 3 for k in range(6)])
    o += at(88, 106, wheel) + circ(110, 138, 13, "#4a321c") + circ(110, 138, 9, "#d8b46a") + path("M110 129V147M101 138H119", s="#4a321c", w=2)
    return o + at(30, 160, person("#f4e6c8", (13, -22), (-7, 8), skin="#7d5033", trousers="#5d5a48"), 1.25) + at(148, 164, person("#3f5f8c", (13, -30), (-5, 7), hat=TOPHAT), 1.2)


def train():
    o = rect(0, 0, 240, 170, "#e3cfc0") + path("M0 72H240V170H0Z", "#c9a58c")
    r = Random(4)
    for i in range(17):
        x, h = i * 15 - 6, 26 + r.randrange(26)
        o += rect(x, 104 - h, 16, h + 4, ("#a8553c", "#8c4a3a", "#b9785a", "#7d5a52")[i % 4], 0, "k") + rect(x + 3, 98 - h, 4, 7, "#5a2f26") + rect(x + 4, 111 - h, 3, 5, "#ffe08a") + rect(x + 9, 111 - h, 3, 5, "#ffe08a") + (smoke(x + 5, 92 - h, .55) if i % 3 == 0 else "")
    o += cut("M96 60Q98 32 118 28Q138 32 140 60Z", "#9fb0b8") + rect(92, 58, 52, 14, "#d9cbb8", 0, "k") + rect(115, 16, 6, 13, "#d9cbb8", 1, "k") + rect(0, 104, 240, 10, "#8a5f4c", 0, "k") + "".join(path(f"M{x} 170V136Q{x + 20} 112 {x + 40} 136V170Z", "#6e4638") for x in range(-10, 240, 52))
    o += rect(0, 110, 240, 7, "#6e4638", 0, "k") + rect(150, 78, 52, 20, "#2f5b46", 5, "k") + rect(190, 66, 24, 34, "#2f5b46", 2, "k") + rect(195, 71, 13, 11, "#ffe9b0", 1, "k") + rect(158, 62, 8, 17, "#2a2320", 1, "k") + circ(162, 52, 7, "#f4ede6", o=.95) + circ(174, 40, 10, "#f4ede6", o=.9) + circ(192, 28, 13, "#f4ede6", o=.8)
    o += "".join(circ(x, 102, 7.5, "#b5402c", "k") + circ(x, 102, 2, INK) for x in (158, 176, 202)) + "".join(rect(x, 82, 44, 18, "#8a5f35", 1, "k") + circ(x + 9, 103, 6, "#3b2a1c", "k") + circ(x + 35, 103, 6, "#3b2a1c", "k") + "".join(rect(x + 5 + k * 12, 70, 9, 14, "#d5dde0", 2, "k") for k in range(3)) for x in (100, 52, 4))
    return o + "".join(at(x, 168, person(c, (10, -20), hat=h), .72, f) for x, c, h, f in ((22, "#7a5ba8", "", 1), (74, "#3f6f8c", TOPHAT, 1), (126, "#5d7a4a", CAP, -1), (212, "#a8552f", TOPHAT, -1))) + at(178, 169, girl("#d9956b", (10, -26), leg="#4a321c", up=True), .98)


def lunch():
    o = rect(0, 0, 240, 170, "#fbe3b4") + "".join(tower(x, 96, w, h, c, i + 40, .0) + "".join(rect(x + 5 + (k % 3) * (w - 12) / 2.4, 102 - h + k // 3 * 11, 5, 6, "#fff6dc") for k in range(3 * ((h - 10) // 11))) for i, (x, w, h, c) in enumerate(((4, 34, 60, "#e59a6b"), (42, 28, 82, "#8fb0b8"), (74, 36, 52, "#d9b06a"), (170, 30, 74, "#c98a9c"), (204, 34, 56, "#8fb58a"))))
    o += rect(0, 88, 240, 14, "#b9785a", 0, "k") + rect(26, 66, 176, 25, "#7a4a8c", 3, "k") + rect(26, 82, 176, 5, "#f2c14e") + "".join(rect(34 + i * 21, 70, 13, 10, "#fff3d0", 1, "k") for i in range(8)) + "".join(circ(x, 91, 4, INK) for x in (40, 58, 104, 122, 170, 188)) + rect(0, 102, 240, 68, "#d9b98c") + path("M0 158H240", s="#b9966a", w=2)
    box = cut("M-6 0V-17H6V0Z", "#e3e8ea") + path("M-6-6H6M-6-12H6M-3-17Q0-24 3-17", s="#8a969c", w=1.6)
    rider = path("M-4-34L10-18L3-2", s="#3b3f4c", w=5) + cut("M-12-58Q-4-63 1-58L2-32H-10Z", "#fbfbf6") + path("M-3-54L20-44", s="#fbfbf6", w=4.4) + circ(20, -44, 2.4, "#9a6440") + circ(-3, -67, 6.4, "#9a6440", "k") + cut("M-9-69Q-8-77-1-76L7-73L5-69Z", "#fff")
    o += at(120, 164, circ(-30, -15, 15, "none") + path("M-45-15a15 15 0 1 0 30 0a15 15 0 1 0-30 0M17-15a15 15 0 1 0 30 0a15 15 0 1 0-30 0", s=INK, w=2.6) + path("M-30-15L-10-34L20-34L32-15M-30-15H2L20-34L17-44H24M2-15L-10-34L-13-38H-4", s="#2f6f6a", w=3.2) + "".join(at(x, y, box) for x, y in ((-40, -32), (-27, -32), (-33, -50))) + rider, 1.05)
    return o + at(214, 160, girl("#e58aa0", (-3, -30), leg="#3f5f8c"), 1.4, -1)


def marsnight():
    o = rect(0, 0, 240, 170, "#3a2430") + cut("M14 128V70Q18 16 120 12Q222 16 226 70V128Z", "#231a30") + dots([(x, y) for x, y in ((Random(i).uniform(30, 212), Random(i + 99).uniform(20, 88)) for i in range(38)) if y > 24 + abs(x - 120) * .2], "#fff", 1.6, .8) + circ(62, 38, 4.4, "#8fc4f0") + circ(62, 38, 9, "#8fc4f0", o=.25) + path("M22 106Q60 74 98 96T170 88T226 104V128H14V112Z", "#8a3a24") + path("M14 118Q90 100 226 116V128H14Z", "#a94a2a") + path("M78 13V128M160 13V128M14 70H226", s="#6a4a5a", w=4)
    o += rect(0, 126, 240, 44, "#6e4a4a") + oval(150, 148, 92, 22, "#8f6250") + oval(152, 149, 56, 14, "#b98058") + rect(186, 64, 34, 64, "#e6dfd6", 4, "k") + rect(191, 70, 24, 58, "#ffd98a", 3) + circ(204, 96, 34, "#ffd98a", o=.2)
    o += at(178, 132, person("#5f8f9c", (10, -20)), .75) + at(122, 132, sitter("#d9563b"), .8) + at(186, 150, sitter("#e2a33a", hair=GRAY), .95, -1) + at(218, 158, sitter("#7a5ba8"), .95, -1) + at(150, 146, LAMP, 1)
    return o + at(54, 170, girl("#4a72b0", (13, -24), (11, -17), leg="#4a72b0", fingers=True), 3.3)


MORE = dict(
    baby=[(walk(), "A line of people walks along the lake with bundles. A woman carries a child on her back, the girl walks in the middle.", "When the food is gone, everybody walks on")],
    seed=[(family(), "A round stone house. In front a mother with a baby and four children, behind them people work in rows of wheat.", "More children, more fields")],
    roof=[(inside(), "A house cut open: the girl climbs up a ladder to the hole in the ceiling. Below are an oven, a bed and a painted red bull on the wall.", "Inside one house")],
    clay=[(potter(), "A potter with stacks of bowls. His daughter holds out an empty bowl to a man with a clay tablet. Behind him is a store full of barley.", "The potter has bowls, but no barley")],
    bread=[(cows(), "Cows eat grass between old columns.", "The middle of Rome, centuries later"), (reaper(), "Two horses pull a red machine with a turning wheel through the wheat. Two men walk beside it.", "Virginia, 1831"), (train(), "A steam train with milk cans rolls over a bridge into a city of brick houses. The girl looks up.", "London, about 1850")],
    end=[(lunch(), "A man on a bicycle with lunch boxes. Behind him a train and high houses. The girl waves.", "Mumbai, today"), (marsnight(), "The first picture again, but on Mars: the girl counts on her fingers, people sit around a lamp, and light comes out of a door.", "The last picture")],
)


# ---------- the spare chapters ----------
def stones():
    o = rect(0, 0, 240, 170, "#f3dcae") + circ(200, 30, 14, "#fff6cf") + path("M0 92Q70 58 150 74T240 78V170H0Z", "#cda765") + path("M0 124Q120 104 240 122V170H0Z", "#b98f52")
    tee = cut("M-20-88H20V-70H9V0H-9V-70H-20Z", "#e6dac4")
    o += "".join(at(x, y, tee, s) for x, y, s in ((26, 116, .62), (62, 108, .55), (196, 112, .6), (226, 118, .62))) + at(46, 132, path("M0 0q6-9 14-4l6 4", s="#a58a60", w=2))
    o += at(112, 152, tee + path("M-6-52l5-6l6 4l5-5M-5-40q6 5 11 0", s="#a58a60", w=2.4), 1.25, 1, 27) + path("M170 46L214 142M164 60L190 150", s="#8a5f35", w=2)
    return o + "".join(at(x, y, person(LEATHER[i], (-13, -28), (-3, 11), trousers=LEATHER[(i + 2) % 7]), 1) for i, (x, y) in enumerate(((190, 158), (206, 160), (222, 162)))) + at(84, 162, person(LEATHER[4], (13, -30), (-9, 4), trousers=LEATHER[1])) + at(68, 164, person(LEATHER[3], (13, -28), (-9, 4), trousers=LEATHER[5]))


def coin():
    o = rect(0, 0, 240, 170, "#cfe3e6") + rect(0, 112, 240, 58, "#d9b98c")
    for x, c in ((2, "#d9563b"), (66, "#3f8f9c"), (178, "#e2a33a")):
        o += rect(x + 4, 62, 3, 60, "#7a4e2b") + rect(x + 53, 62, 3, 60, "#7a4e2b") + "".join(cut(f"M{x + k * 12} 52H{x + k * 12 + 12}V68Q{x + k * 12 + 6} 76 {x + k * 12} 68Z", (c, "#fff6e4")[k % 2]) for k in range(5)) + rect(x + 2, 96, 56, 26, "#a5764a", 1, "k") + "".join(circ(x + 10 + k * 10, 92, 5, ("#e2a93a", "#b5402c", "#5d9a4a")[k % 3], "k") for k in range(5))
    lion = "".join(f'<path d="M0 0L{n(46 * cos(a - .16))} {n(46 * sin(a - .16))}L{n(53 * cos(a))} {n(53 * sin(a))}L{n(46 * cos(a + .16))} {n(46 * sin(a + .16))}Z" fill="#b98526"/>' for a in [2 * pi * k / 18 for k in range(18)]) + circ(0, 0, 45, "#b98526") + circ(-22, -28, 8, "#e2b64a", "k") + circ(22, -28, 8, "#e2b64a", "k") + circ(0, 2, 31, "#efcf6a", "k") + circ(-11, -5, 3.4, INK) + circ(11, -5, 3.4, INK) + cut("M-7 6H7L0 14Z", "#7a4e1c") + path("M0 14V20M0 20Q-8 27-14 20M0 20Q8 27 14 20M-14 12L-29 9M-14 15L-28 17M14 12L29 9M14 15L28 17", s="#7a4e1c", w=2)
    return o + circ(122, 100, 66, "#c99a35", "k") + circ(122, 98, 62, "#e9c45a", "k") + at(122, 98, lion, .98)


def up():
    o = rect(0, 0, 240, 170, "#cfe3e6") + "".join(path(f"M{x} 170Q120 -60 {240 - x} 170", s="#9fbfc4", w=3) for x in (0, 30, 60)) + rect(74, 0, 9, 170, "#7a4e2b", 0, "k") + rect(157, 0, 9, 170, "#7a4e2b", 0, "k") + "".join(path(f"M83 {y}h6l-6 7M157 {y}h-6l6 7", "#5b3a2c") for y in range(6, 170, 10))
    o += rect(80, 100, 80, 9, "#c99a5a", 0, "k") + path("M86 100V52H154V100", s="#c99a5a", w=5) + path("M120 52V42Q126 38 122 32", s="#a07a3c", w=4) + path("M119 0V12Q113 17 120 22", s="#a07a3c", w=4) + rect(92, 84, 18, 16, "#b5482f", 0, "k") + at(126, 100, person("#2f3340", (14, -20), hat=TOPHAT), .8)
    return o + "".join(at(x, 172, person(c, (9, -44), hat=h), .8) for x, c, h in ((26, "#7a5ba8", TOPHAT), (52, "#a8552f", ""), (186, "#2f7f6f", ""), (212, "#3f6f8c", TOPHAT)))


def giant():
    o = rect(0, 0, 118, 170, "#cfe6d8") + rect(122, 0, 118, 170, "#a9d3ea") + path("M0 92Q30 62 66 78T118 70V124H0Z", "#7fae78") + path("M122 92Q160 66 196 80T240 72V124H122Z", "#7fae78")
    o += "".join(rect(x, y, 24, 17, "#f4e6c8", 0, "k") + cut(f"M{x - 4} {y}L{x + 12} {y - 11}L{x + 28} {y}Z", "#7a5a52") + rect(x + 9, y + 6, 6, 11, "#5a3a22") for x, y in ((12, 96), (46, 101), (80, 95)))
    for i, (x, w, h, c) in enumerate(((126, 18, 62, "#5f8fb0"), (142, 20, 88, "#3f6f94"), (160, 16, 72, "#7fb0c9"), (174, 18, 108, "#2f5f86"), (190, 20, 80, "#5f8fb0"), (208, 16, 96, "#3f6f94"), (222, 18, 68, "#7fb0c9"))):
        o += rect(x, 122 - h, w, h, c, 0, "k") + path("".join(f"M{x + 3} {y}H{x + w - 3}" for y in range(128 - h, 120, 7)), s="#d8eef7", w=1.8)
    o += path("M183 14V2", s=INK, w=2) + rect(0, 120, 118, 50, "#5fa0a8") + rect(122, 120, 118, 50, "#4a8fb5") + wave(134, "#bfe3e2", 1.8, 4, 114, 2) + wave(150, "#bfe3e2", 1.8, 4, 114, 2) + wave(134, "#cfeaf7", 1.8, 126, 236, 2) + wave(152, "#cfeaf7", 1.8, 126, 236, 2)
    boat = cut("M-20-6Q-16 6 0 6Q16 6 20-6Z", "#8a5f35") + path("M0-6V-28", s="#5a3a22", w=2) + cut("M2-28L18-10H2Z", "#f4e6c8")
    return o + at(58, 146, boat) + cut("M140 144H214L206 158H148Z", "#b5402c") + "".join(rect(150 + (i % 5) * 11, 134 - i // 5 * 9, 10, 9, CLOTH[i % 7], 0, "k") for i in range(10)) + rect(116, 0, 8, 170, "#fffdf6")


SPARE = dict(stones=stones(), coin=coin(), up=up(), giant=giant())


# ---------- the structure: eight places at night from above, every person a light; 400 by 690 ----------
PLACES = [("The camp, 23,000 years ago", "15 people", "15 seconds", "camp"), ("The village by the lake", "200 people", "3 minutes", "village"), ("Çatalhöyük", "up to 8,000 people", "up to 2 hours", "roofs"), ("Uruk", "40,000 people", "11 hours", "canals"),
          ("Rome", "1 million people", "11 days", "rome"), ("London, 1900", "6.5 million people", "75 days", "london"), ("Tokyo, tonight", "33 million people", "more than a year", "tokyo"), ("Mars, some day", "15 people", "15 seconds", "mars")]


def lights(kind):
    """What the girl sees from above, 132 by 78."""
    r, W, H = Random(kind), 132, 78
    ring = lambda c: dots([(66 + 13 * cos(a), 39 + 9 * sin(a)) for a in [2 * pi * k / 15 for k in range(15)]], c, 2.8)
    ground = rect(0, 0, W, H, "#2c1420" if kind == "mars" else "#131b33")
    if kind == "camp":
        return ground + path("M0 58Q50 44 132 56V78H0Z", "#1f3357") + circ(66, 39, 22, "#ffb347", o=.16) + circ(66, 39, 3.4, "#ff9a3a") + ring("#ffd873")
    if kind == "mars":
        return ground + oval(66, 40, 30, 21, "#4a2434") + circ(66, 39, 3.4, "#fff0b8") + ring("#ffd873")
    if kind == "village":
        pts = [(x + r.gauss(0, 3.4), y + r.gauss(0, 2.6)) for x, y in ((34, 24), (52, 18), (70, 24), (88, 20), (42, 36), (60, 34), (80, 36), (98, 32)) for _ in range(25)]
        return ground + path("M0 62Q50 48 132 58V78H0Z", "#1f3357") + dots(pts, "#ffd873", 1.7)
    if kind == "roofs":
        pts = [(24 + i * 3.6 + r.uniform(-.7, .7), 13 + j * 3.5 + r.uniform(-.7, .7)) for i in range(24) for j in range(15) if ((i - 11.5) / 12) ** 2 + ((j - 7) / 7.6) ** 2 < 1]
        return ground + dots(pts, "#ffd873", 2.6)
    if kind == "canals":
        pts = [(x + r.uniform(-1.2, 1.2), 7 + j * 8 + 3 * sin(x / 17) + side + r.uniform(-.8, .8)) for j in range(9) for side in (-1.8, 1.8) for x in range(10, 124, 3) if ((x - 66) / 58) ** 2 + ((j - 4) / 4.6) ** 2 < 1]
        return ground + "".join(path(f"M4 {n(7 + j * 8)}" + "".join(f"L{x} {n(7 + j * 8 + 3 * sin(x / 17))}" for x in range(4, 130, 6)), s="#1f4a66", w=1.6) for j in range(9)) + dots(pts, "#ffd873", 1.5)
    if kind == "rome":
        pts = [(66 + 36 * d * cos(a), 39 + 25 * d * sin(a)) for d, a in ((r.random() ** .5, r.uniform(0, 2 * pi)) for _ in range(620))] + [(66 + k * 3.4 * cos(a), 39 + k * 2.4 * sin(a)) for a in (.3, 1.4, 2.5, 3.6, 4.6, 5.6) for k in range(10, 20)]
        return ground + dots(pts, "#ffc06b", 1.4) + path("M52 4Q60 22 50 38T62 76", s="#1f3357", w=3)
    pts = [(r.uniform(0, W), r.uniform(0, H)) for _ in range(1500 if kind == "tokyo" else 1000)]
    if kind == "london":
        pts = [(66 + r.gauss(0, 25), 39 + r.gauss(0, 15)) for _ in range(900)]
        return ground + dots([(x, y) for x, y in pts if 1 < x < 131 and 1 < y < 77], "#ffcf8a", 1.4) + path("M0 46Q20 34 36 42T62 44Q74 30 84 42T132 38", s="#1f3357", w=3.2)
    pts = [(x, y) for x, y in pts if not (x > 74 + (y - 60) * -.9 and y > 46)]
    return ground + dots(pts, "#ffe6a8", 1.7) + circ(52, 34, 22, "#fff3c4", o=.25) + path("M132 44Q96 44 78 58T64 78H132Z", "#1f3357")


def count():
    text = lambda x, y, t, f, size, w: f'<text x="{x}" y="{y}" fill="{f}" style="font:{w} {size}px Rubik,Segoe UI,sans-serif">{t}</text>'
    o = '<defs><clipPath id="nightbox"><rect width="132" height="78" rx="6"/></clipPath></defs>' + rect(0, 0, 400, 690, "#241d33")
    for i, (place, people, long, kind) in enumerate(PLACES):
        y = 6 + i * 85.5
        o += f'<g transform="translate(8 {n(y)})"><g clip-path="url(#nightbox)">{lights(kind)}</g><rect width="132" height="78" rx="6" fill="none" stroke="#6a5f80" stroke-width="1.4"/></g>'
        o += text(154, n(y + 21), place, "#e9dff5", 17, 500) + text(154, n(y + 45), people, "#fff7e8", 20, 800) + text(154, n(y + 68), long, "#ffd873", 18, 800)
    return o
