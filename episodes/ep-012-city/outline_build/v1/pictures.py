"""The drawings on the outline page, plain SVG. Small ones are 240 by 170, the two big ones 400 by 340."""
from math import cos, pi, sin, sqrt

n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
rect = lambda x, y, w, h, f, r=0, c="": f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{f}"' + (f' rx="{n(r)}"' if r else "") + (f' class="{c}"' if c else "") + "/>"
circ = lambda x, y, r, f, c="", o=1: f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"' + (f' class="{c}"' if c else "") + (f' opacity="{o}"' if o != 1 else "") + "/>"
path = lambda d, f="none", s="", w=2, c="ln", o=1: f'<path d="{d}" fill="{f}"' + (f' stroke="{s}" stroke-width="{n(w)}" class="{c}"' if s else "") + (f' opacity="{o}"' if o != 1 else "") + "/>"
at = lambda x, y, what, s=1, flip=1: f'<g transform="translate({n(x)} {n(y)}) scale({n(s * flip) if s >= .1 else s * flip} {s})">{what}</g>'
at = lambda x, y, what, s=1, flip=1: f'<g transform="translate({n(x)} {n(y)}) scale({s * flip:.3g} {s:.3g})">{what}</g>'
INK = "#2a2320"
CAP = '<path d="M-5-44Q-5-50 2-50Q8-49 7-45L11-44Z" fill="#6b4a2c"/>'
TOPHAT = '<path d="M-6-46H9M-3-46V-57H6V-46Z" fill="#2a2320" stroke="#2a2320" stroke-width="2"/>'
LAMP = circ(0, 0, 24, "#ffd873", o=.22) + circ(0, 0, 13, "#ffd873", o=.4) + rect(-4, -5, 8, 10, "#ffe9a8", 2, "k") + path("M-3-5Q0-11 3-5", s=INK, w=1.6)


def person(coat="#b5482f", skin="#e0ab82", hair="#3a2a20", arm=(13, -24), legs=(-5, 6), hat="", trousers="#3b3f4c"):
    """About 46 high, feet at 0,0, looks to the right. arm: where the hand is."""
    return (path(f"M-1-17L{legs[0]} 0M1-17L{legs[1]} 0", s=trousers, w=4.6) + f'<path d="M-6-35Q0-39 6-35L7-15H-7Z" fill="{coat}" class="k"/>'
            + path(f"M2-32L{arm[0]} {arm[1]}", s=coat, w=4.2) + circ(arm[0], arm[1], 2.3, skin) + circ(1, -42, 5.6, skin, "k")
            + (hat or f'<path d="M-5-42Q-6-50 2-49Q8-48 7-44Q1-46-2-43L-4-39Z" fill="{hair}"/>'))


def astronaut(arm=(14, -26)):
    return (path("M-2-17L-5 0M3-17L6 0", s="#e6e1d8", w=7) + rect(-12, -35, 7, 19, "#b9b2a6", 2, "k") + '<path d="M-7-35Q0-39 8-35L9-14H-8Z" fill="#f4efe6" class="k"/>'
            + path(f"M3-31L{arm[0]} {arm[1]}", s="#e6e1d8", w=6) + circ(arm[0], arm[1], 3, "#c9543a") + circ(1, -43, 9, "#f4efe6", "k") + '<path d="M0-48Q9-49 9-43Q9-37 1-38Z" fill="#33506b"/>')


def tree(x, y, s=1, c="#5d9a4a"):
    return at(x, y, rect(-1.6, -10, 3.2, 10, "#7a4e2b") + circ(0, -16, 9, c) + circ(-6, -12, 6, c) + circ(6, -12, 6, c), s)


def wave(y, c, w=2, x0=0, x1=240, a=4):
    step = (x1 - x0) / 16
    return path(f"M{x0} {n(y)}q{n(step / 2)} -{a} {n(step)} 0" + f"t{n(step)} 0" * 15, s=c, w=w)


# ---------- the two big pictures: the same rooms, once in Turkey and once on Mars ----------
ROOMS = [(146, 134, 92, 34), (268, 150, 96, 40), (40, 186, 104, 42), (184, 214, 120, 40), (58, 258, 108, 44), (228, 280, 128, 42)]
WAYS = "M190 160L300 172M160 162L100 200M286 186L244 226M130 218L200 236M190 248L120 276M150 290L240 304"


def under(mars=False):
    sky, ground, rock, dark, space = ("#e9b184", "#b5532c", "#9a4222", "#7c3118", "#ffe3a6") if mars else ("#bfe0ea", "#d9b679", "#c39a5f", "#a87f48", "#5b4023")
    o = rect(0, 0, 400, 340, rock) + rect(0, 0, 400, 78, sky)
    if mars:
        o += circ(330, 22, 9, "#fff6e2") + '<path d="M0 78V60L60 44L110 62L190 50L260 64L330 46L400 62V78Z" fill="#cc7748"/>'
    else:
        o += circ(360, 24, 12, "#fff0b8") + "".join(f'<path d="M{x} 78L{x + 9} {78 - h}Q{x + 14} {70 - h} {x + 19} {78 - h}L{x + 28} 78Z" fill="#e6cb98" class="k"/>' for x, h in [(238, 34), (274, 24), (302, 40), (346, 26)])
    o += rect(0, 74, 400, 10, ground) + "".join(path(f"M0 {y}Q100 {y - 6} 200 {y + 3}T400 {y - 2}", s=dark, w=2, o=.35) for y in (120, 176, 206, 252, 276, 326))
    o += "".join(path(f"M{x} 76V{y}", s=space, w=6) for x, y in ((344, 160), (214, 140))) + path(WAYS, s=space, w=11)
    o += "".join(rect(x, y, w, h, space, 14) for x, y, w, h in ROOMS)
    o += rect(38, 84, 84, 52, "#e8e0d2" if mars else "#8b6b4a", 0, "k") + f'<path d="M118 98L126 94L134 100L152 134V150L132 136L118 130Z" fill="{space}"/>' + path("M122 94L117 100L123 108L116 116L122 124L117 132", s="#cfc4b2" if mars else "#c98a5e", w=4)
    if mars:
        o += '<path d="M34 76Q80 22 126 76Z" fill="#f4efe6" class="k"/>' + path("M58 58Q80 38 102 58", s="#9cc3d6", w=6) + rect(72, 58, 16, 18, "#c9543a", 3, "k")
        o += at(84, 134, astronaut((18, -26)), .84) + at(101, 111, LAMP, .7)
        o += "".join(rect(x, 156, 26, 5, "#f7f3ea", 2, "k") + rect(x, 151, 8, 6, c, 2, "k") for x, c in ((160, "#4aa3c7"), (196, "#e2a33a")))
        o += tree(292, 188, 1) + tree(316, 188, 1.15, "#77b159") + tree(342, 188, .9)
        o += rect(52, 206, 80, 16, "#4aa3c7", 6) + wave(209, "#d9f1f8", 1.6, 56, 128, 2)
        o += rect(196, 228, 60, 18, "#d9563b", 6, "k") + "".join(rect(202 + i * 13, 232, 8, 7, "#dff1f7", 1.5) for i in range(4)) + path("M190 249H298", s="#7c3118", w=2) + at(280, 249, person("#3f7f8c"), .6)
        o += "".join(rect(70 + i * 30, y, 24, 8, c, 2, "k") for i in range(3) for y, c in ((274, "#5d9a4a"), (289, "#e2a33a"))) + at(244, 318, person("#e2a33a"), .6) + at(262, 318, person("#7a5ba8", legs=(-4, 4)), .46)
        o += rect(288, 294, 54, 22, "#f7f3ea", 3, "k") + circ(302, 305, 6, "#c9543a") + circ(326, 305, 6, "#4aa3c7")
        o += "".join(circ(x, y, 3, "#fff") for x, y in ((170, 142), (228, 142), (282, 158), (328, 158), (92, 194), (250, 221), (112, 265), (300, 287)))
    else:
        o += rect(40, 34, 80, 42, "#f1e2c4", 0, "k") + '<path d="M32 36L80 10L128 36Z" fill="#b5482f" class="k"/>' + rect(52, 48, 14, 14, "#6f9db0", 1, "k") + rect(88, 48, 16, 28, "#7a4e2b", 1, "k")
        o += at(84, 134, person("#3f6f8c", arm=(18, -26), hat=CAP), .84) + at(101, 111, LAMP, .8)
        goat = path("M-8-6V0M-4-6V0M5-6V0M9-6V0", s="#efe5d3", w=2) + '<path d="M-10-13H8L14-19L18-15L11-6H-10Z" fill="#efe5d3"/>'
        o += at(176, 165, goat, .9) + at(212, 165, goat, .8, -1) + "".join(f'<path d="M{x} 186q-6-8 0-14h8q6 6 0 14Z" fill="#c98a5e"/>' for x in (284, 302, 320))
        o += rect(80, 210, 24, 15, "#9b8a74", 2) + path("M92 192V208", s="#d9c7a3", w=1.6) + rect(83, 212, 18, 4, "#4aa3c7") + path("M78 210V194H106V210", s="#7a4e2b", w=3)
        o += "".join(at(x, 251, person(c), .56) for x, c in ((212, "#b5482f"), (232, "#6f8b4e"), (276, "#c99a3e"))) + circ(254, 245, 12, "#ffb347", o=.35) + '<path d="M249 251L254 238L259 251Z" fill="#ffb347"/>'
        o += circ(84, 281, 17, "#a08d73", "k") + circ(84, 281, 3.5, "#5b4023") + "".join(at(x, 299, person(c), .56) for x, c in ((122, "#7a5ba8"), (142, "#3f7f8c")))
        o += "".join(path(f"M{x} 318V298Q{x + 13} 282 {x + 26} 298V318", s="#a08d73", w=4) for x in (252, 280, 308)) + path("M293 296V312M287 301H299", s="#efe5d3", w=2)
    return o


# ---------- the opening ----------
HOLE = "M118 34L140 26L160 38L186 34L200 58L192 78L204 100L188 126L160 130L142 142L120 128L112 104L120 84L108 60Z"


def hole(mars=False, light=False):
    wall, line, back = ("#a94a27", "#8a3819", "#3a140a") if mars else ("#b9785a", "#9a5e43", "#2c1d12")
    o = rect(0, 0, 240, 170, wall)
    if mars:
        o += "".join(path(f"M0 {y}Q60 {y - 9} 120 {y + 3}T240 {y - 4}", s=line, w=3, o=.7) for y in range(18, 170, 24))
    else:
        o += "".join(path(f"M0 {y}H240", s=line, w=1.6) for y in range(14, 170, 14)) + "".join(path(f"M{x + (j % 2) * 14} {j * 14}v14", s=line, w=1.6) for j in range(12) for x in range(0, 250, 28))
    o += path(HOLE, back)
    if light:
        o += path(HOLE, "#ffe9b0") + '<path d="M116 116H198L188 126L160 130L142 142L120 128Z" fill="#d9a35f"/>' + tree(132, 118, .9) + tree(186, 117, .7) + rect(148, 66, 24, 50, "#d9563b", 2) + "".join(rect(152 + (i % 2) * 10, 71 + i // 2 * 11, 6, 6, "#fff6dc") for i in range(8))
        o += at(146, 130, person("#3f7f8c", arm=(10, -48)), .5) + at(174, 127, person("#7a5ba8", arm=(-12, -48)), .5)
    else:
        o += path("M138 130L146 74Q158 58 170 74L178 127L160 130Z", "#6e2a14" if mars else "#5e4227") + path("M150 128L154 88Q159 80 164 88L168 128Z", back)
    o += '<path d="M104 142L118 134L128 146L146 144L152 158H96Z" fill="' + ("#8a3819" if mars else "#c98a5e") + '" class="k"/>'
    if light:
        return o + at(72, 166, astronaut((22, -34)), 1.25) + at(101, 121, LAMP, .9)
    return o + at(56, 168, astronaut((22, -32)) if mars else person("#3f6f8c", arm=(22, -32), hat=CAP), 1.9) + at(98, 104, LAMP, 1.2)


def carve():
    o = rect(0, 0, 240, 170, "#4a321c") + '<path d="M14 170V70Q20 22 80 20H170Q226 22 228 74V170Z" fill="#b98d54"/>'
    o += "".join(path(f"M{x} {y}l9 7", s="#8f6a3a", w=2.4) for x, y in [(40, 60), (62, 40), (96, 34), (130, 38), (168, 40), (196, 62), (206, 92), (34, 92), (110, 56), (150, 60), (82, 66), (204, 122)])
    o += circ(120, 100, 58, "#ffd873", o=.22) + rect(112, 96, 16, 8, "#7a4e2b", 3, "k") + '<path d="M116 96Q120 82 124 96Z" fill="#ffb347"/>' + rect(108, 104, 24, 62, "#a37a45")
    pick = path("M-10 14L16-16M4-22Q18-22 27-7", s="#4a321c", w=3)
    worker = lambda c: person(c, arm=(16, -40)) + at(16, -40, pick, .8)
    o += at(168, 164, worker("#a8552f"), 1.35) + at(72, 164, worker("#6f8b4e"), 1.35, -1)
    return o + '<path d="M8 170L30 154L52 170ZM188 170L212 150L236 170Z" fill="#d9b679" class="k"/>'


FLOORS = [("Water", "#f2c14e"), ("Dirt", "#8fa04a"), ("Trains", "#5a4a44"), ("Floods", "#2f6f9f"), ("Room", "#9aa3ad")]


def lift():
    o = rect(0, 0, 240, 170, "#6d4c33") + rect(8, 0, 126, 170, "#e7cf9f", 0, "k") + rect(20, 14, 102, 156, "#f4e3bf") + path("M71 0V170", s=INK, w=2)
    o += rect(144, 6, 92, 158, "#d8b06a", 6, "k")
    for i, (name, c) in enumerate(FLOORS):
        o += circ(159, 24 + i * 30, 10, c, "k") + f'<text x="173" y="{29 + i * 30}" class="lbl" fill="{INK}" style="font-size:15px">{name}</text>'
    return o + at(74, 166, person("#3f6f8c", arm=(20, -26), hat=CAP), 1.9)


OPENING = [hole(), carve(), hole(True), lift()]


def end():
    return hole(True, True)


# ---------- the five floors ----------
def water():
    o = rect(0, 0, 240, 170, "#a9dcf0") + circ(204, 26, 15, "#fff0a8") + '<path d="M0 74Q30 26 70 44Q104 60 128 96L240 104V170H0Z" fill="#8cbf5a"/><path d="M0 104Q44 76 92 104T240 116V170H0Z" fill="#6ca447"/>'
    o += "".join(rect(x, y, w, h, "#f1dfbd", 0, "k") + f'<path d="M{x - 3} {y}L{x + w / 2} {y - 9}L{x + w + 3} {y}Z" fill="#c9543a" class="k"/>' for x, y, w, h in ((196, 118, 20, 24), (214, 126, 22, 26), (178, 130, 22, 24), (200, 142, 26, 24)))
    top = lambda x: 62 + (x - 44) * .07
    for x in range(48, 176, 22):
        y, y2 = top(x) + 9, top(x) + 48
        o += "".join(f'<path d="M{x} {n(a)}H{x + 22}V{n(b)}H{x + 18}V{n(a + 14)}A7 8 0 0 0 {x + 4} {n(a + 14)}V{n(b)}H{x}Z" fill="{c}" class="k"/>' for a, b, c in ((y, y2, "#e9cf9d"), (y2, 171, "#dcbd86")))
    o += f'<path d="M20 {n(top(20) - 2)}L176 {n(top(176))}V{n(top(176) + 10)}L20 {n(top(20) + 8)}Z" fill="#f1dfbd" class="k"/>' + path(f"M14 48Q18 58 24 {n(top(24) + 1)}L174 {n(top(174) + 1)}Q186 76 187 104", s="#2f9fd0", w=5) + path(f"M30 {n(top(30))}L168 {n(top(168))}", s="#d3f0fa", w=1.4)
    return o + at(24, 166, person("#fbf4e4", arm=(12, -34), trousers="#e0ab82"), .8) + at(40, 167, person("#a8552f", arm=(9, -20), trousers="#e0ab82"), .56)


def dirt():
    o = rect(0, 0, 240, 170, "#f3e3ae") + rect(0, 92, 240, 78, "#8a6a42") + rect(0, 104, 240, 66, "#5b4328")
    for x, c, f in ((16, "#b5482f", 4), (68, "#d59a4a", 3), (120, "#8c4a3a", 4), (172, "#c7703f", 3)):
        h = 14 + f * 15
        o += rect(x, 92 - h, 52, h, c, 0, "k") + rect(x - 2, 88 - h, 56, 6, "#f1dfbd", 0, "k") + "".join(rect(x + 7 + k * 15, 97 - h + r * 15, 9, 9, "#dcebea", 1, "k") for r in range(f - 2) for k in range(3))
        o += rect(x + 4, 66, 26, 20, "#dcebea", 1, "k") + rect(x + 34, 66, 13, 26, "#4a321c", 1, "k") + "".join(path(f"M{x + 2 + k * 8} 66v-6h8v6Z", ("#fff8e6", "#2f7f6f")[k % 2]) for k in range(6))
    o += at(32, 119, TOPHAT, .8) + rect(10, 92, 220, 9, "#c9a56a", 0, "k") + at(110, 92, person("#7a5ba8", arm=(10, -18), hat=TOPHAT), .62) + at(212, 92, person("#2f7f6f", arm=(-10, -18)), .62)
    for x in range(22, 230, 28):
        o += rect(x - 3, 101, 6, 44, "#c3c8cc", 0, "k") + "".join(path(f"M{x - 5} {y}L{x + 5} {y - 4}", s="#6c757c", w=1.8) for y in range(110, 145, 6)) + f'<path d="M{x - 9} 166L{x - 5} 144H{x + 5}L{x + 9} 166Z" fill="#7b858c" class="k"/>' + path(f"M{x - 11} 137H{x + 11}", s="#e7cf9f", w=3)
    o += "".join(at(x, 167, person(c, arm=(8, -38), hat=CAP), .76) for x, c in ((36, "#b5482f"), (92, "#3f8faf"), (148, "#d59a4a"), (204, "#8fae62")))
    return o + path("M234 92V56M229 63L234 54L239 63", s="#c9543a", w=3.4)


def stink():
    o = rect(0, 0, 240, 170, "#c9c56a") + '<path d="M0 112H240V170H0Z" fill="#6e7a2c"/>' + "".join(wave(y, "#98a243", 3) for y in (124, 138, 152))
    o += rect(146, 40, 86, 74, "#e6cd98", 0, "k") + "".join(rect(152 + i * 13, 52, 6, 50, "#8b7446", 3) for i in range(6)) + rect(124, 24, 22, 90, "#e6cd98", 0, "k") + '<path d="M122 24L135 4L148 24Z" fill="#7a6a4a" class="k"/>' + rect(130, 36, 10, 14, "#8b7446", 5)
    o += "".join(path(f"M{x} 122q-9-12 0-24t0-24t0-22", s="#eef0b0", w=4, o=.85) for x in (112, 170, 200, 226)) + '<path d="M0 0H62Q70 60 48 100Q60 140 54 170H0Z" fill="#a83b2e" class="k"/>'
    o += "".join(path(f"M{x} 0Q{x + 6} 80 {x - 4} 170", s="#7d271d", w=2.4) for x in (16, 32, 46)) + "".join(path(f"M{x} {y}q-3 6 0 7q3-1 0-7", "#d7ead0") for x, y in ((50, 112), (60, 60), (57, 146), (40, 156), (24, 120)))
    return o + at(82, 168, person("#2f3340", arm=(7, -39), hat=TOPHAT), 1.6) + '<path d="M88 100l14-3l-1 17l-11-2Z" fill="#fff" class="k"/>'


def trains():
    horse = '<path d="M-13-18H8L14-29L21-25L19-20L14-19L11-10V0H8V-9H-8V0H-11V-10Z" fill="#7a4e2b" class="k"/>'
    o = rect(0, 0, 240, 170, "#241d1c") + rect(0, 0, 240, 46, "#cfc7b6") + "".join(rect(x, 46 - h, 26, h, c, 0, "k") for x, h, c in ((4, 34, "#a8937a"), (32, 40, "#8f7d68"), (180, 38, "#a8937a"), (208, 32, "#8f7d68")))
    o += rect(0, 44, 240, 9, "#6a615a") + at(74, 45, horse, .8) + at(106, 45, horse, .8) + rect(126, 20, 38, 20, "#b5482f", 2, "k") + circ(135, 41, 5, "#3b2a1c", "k") + circ(155, 41, 5, "#3b2a1c", "k") + at(144, 20, person("#2f3340", hat=TOPHAT), .34)
    o += '<path d="M14 170V120Q18 60 120 58Q222 60 226 120V170Z" fill="#5b3a2c" class="k"/><path d="M28 170V124Q32 74 120 72Q208 74 212 124V170Z" fill="#171211"/>'
    o += "".join(path(f"M{n(120 + 105 * cos(a))} {n(124 + 65 * sin(a))}L{n(120 + 94 * cos(a))} {n(124 + 53 * sin(a))}", s="#8a5a44", w=2) for a in [pi + pi * k / 14 for k in range(1, 14)])
    o += "".join(circ(x, y, r, c, o=.85) for x, y, r, c in ((62, 98, 18, "#7d756f"), (88, 92, 14, "#8f8781"), (150, 92, 15, "#7d756f"), (180, 102, 18, "#6d6560"), (120, 88, 12, "#a59d96"), (48, 122, 13, "#5f5853"), (194, 126, 12, "#5f5853")))
    o += circ(120, 134, 44, "#ff9a3d", o=.18) + path("M84 170L100 158M156 170L140 158", s="#8f8781", w=3) + rect(94, 146, 52, 10, "#b5352a", 1, "k") + rect(113, 90, 14, 14, "#2f5b46", 1, "k") + circ(120, 126, 26, "#2f5b46", "k") + circ(120, 126, 19, "#23432f", "k") + circ(120, 126, 5, "#d8b06a", "k")
    return o + circ(102, 151, 4, "#ffe08a") + circ(138, 151, 4, "#ffe08a") + '<path d="M106 158H134L138 170H102Z" fill="#ff7a2a"/><path d="M112 158L116 164L120 157L124 164L128 158L132 170H108Z" fill="#ffd45c"/>'


def floods():
    o = rect(0, 0, 240, 170, "#16384f") + '<path d="M0 0H240L150 60H90Z" fill="#0f2a3d"/><path d="M0 170H240L150 104H90Z" fill="#2f7fa6"/>' + rect(90, 60, 60, 44, "#7fc4d8") + circ(120, 80, 30, "#d5f3f5", o=.35)
    for k, s in enumerate((.34, .5, .76, 1.2)):
        for side in (-1, 1):
            for lane in (1, 2.15) if k < 3 else (1,):
                x, w, y0, y1 = 120 + side * lane * 78 * s, 25 * s, 82 - 66 * s, 82 + 66 * s
                shade = ("#6fa9bd", "#5c93a8", "#4a7c92", "#38657a")[k]
                o += f'<path d="M{n(x - w * .8)} {n(y0)}H{n(x + w * .8)}L{n(x + w / 2)} {n(y0 + 12 * s)}V{n(y1)}H{n(x - w / 2)}V{n(y0 + 12 * s)}Z" fill="{shade}"/>' + rect(x + (w * .2 if side < 0 else -w / 2), y0 + 12 * s, w * .3, y1 - y0 - 12 * s, "#b9e3ea") + rect(x - w / 2, y1, w, 12 * s, "#5fa9c4")
    helmet = '<path d="M-6-43Q-5-51 2-51Q9-50 9-43Z" fill="#f4d03f" class="k"/>'
    return o + "".join(path(f"M{x} {y}h{w}", s="#c9eef2", w=1.6, o=.7) for x, y, w in ((96, 114, 18), (128, 122, 26), (70, 134, 26), (140, 140, 34), (60, 154, 44), (150, 160, 40))) + at(122, 136, person("#e2a33a", hat=helmet), .5)


def room():
    o = rect(0, 0, 240, 170, "#7e8791") + rect(0, 0, 240, 44, "#53667e") + "".join(rect(x, 44 - h, w, h, c, 0, "k") + "".join(rect(x + 5 + (i % 3) * 10, 50 - h + i // 3 * 10, 5, 6, "#ffe08a") for i in range(m)) for x, w, h, c, m in ((6, 36, 30, "#a8552f", 6), (44, 36, 24, "#d5b27a", 3), (196, 38, 30, "#5f7f8c", 6)))
    o += '<path d="M0 44Q60 36 120 43T240 42V52H0Z" fill="#f4f7fa"/>' + "".join(circ((i * 53) % 240, (i * 29) % 42, 1.6, "#fff") for i in range(26))
    hood = '<path d="M-6-42Q-6-51 1-51Q8-51 8-43Z" fill="#f4d03f" class="k"/>'
    o += at(118, 46, person("#c9543a", arm=(9, -20), hat=hood), .6) + rect(140, 20, 24, 26, "#3f6f8c", 2, "k") + rect(145, 26, 14, 20, "#ffe9b0", 1)
    o += "".join(f'<path d="M{x} {y}l12-6l10 8l-9 9Z" fill="#6d7680"/>' for x, y in ((8, 74), (12, 120), (214, 70), (212, 128), (60, 62), (10, 156))) + path("M152 46V74", s="#ffe9b0", w=11)
    o += '<path d="M36 158V104Q44 72 122 70Q200 72 206 104V158Z" fill="#fff3d3" class="k"/>' + "".join(circ(x, y, 4, "#fff", "k") for x, y in ((74, 86), (106, 80), (138, 80), (170, 86)))
    o += at(66, 146, person("#e2a33a", arm=(10, -46)), .62) + at(132, 116, '<g transform="rotate(100)">' + person("#c9543a", arm=(3, -58), legs=(-3, 3), trousers="#e0ab82") + "</g>", .56, -1)
    o += rect(36, 130, 170, 28, "#2fa9c9") + wave(133, "#c9f1f7", 2, 40, 202, 2.4) + "".join(path(f"M44 {y}H198", s="#f4d03f", w=1.6, o=.8) for y in (142, 150))
    return o + circ(168, 130, 5, "#e0ab82", "k") + circ(150, 132, 5, "#8a5a3c", "k") + rect(186, 112, 14, 18, "#d7dbe0", 1, "k")


STEPS = dict(water=water(), dirt=dirt(), trains=trains(), floods=floods(), room=room())


# ---------- the spare chapters ----------
def cat():
    letter = lambda x, y, a: f'<g transform="translate({x} {y}) rotate({a})">{rect(-13, -8, 26, 16, "#fff8e6", 1, "k")}{path("M-13-8L0 3L13-8", s=INK, w=1.4)}</g>'
    o = rect(0, 0, 240, 170, "#e8a07c") + '<path d="M0 78H128V146H0Z" fill="#8a9aa3" class="k"/>' + rect(120, 70, 16, 84, "#6c7c86", 3, "k") + '<ellipse cx="136" cy="112" rx="13" ry="38" fill="#2f3a42" class="k"/>' + path("M0 92H118", s="#c5d0d6", w=4)
    o += '<path d="M130 126Q134 98 158 96Q182 98 180 126Q170 140 150 138Z" fill="#2f2b2b"/><path d="M136 84L138 62L152 74H166L180 62L182 86Q180 106 159 106Q138 104 136 84Z" fill="#2f2b2b"/>' + circ(150, 86, 5.5, "#f4d03f") + circ(169, 86, 5.5, "#f4d03f") + circ(151, 86, 2.2, "#111") + circ(168, 87, 2.2, "#111") + '<path d="M157 93H163L160 97Z" fill="#e59a9a"/>'
    o += "".join(path(d, s="#fff", w=1.1) for d in ("M150 95L132 92", "M150 98L133 101", "M170 95L188 92", "M170 98L187 101"))
    return o + letter(206, 54, 18) + letter(212, 118, -16) + letter(186, 28, -8) + letter(200, 150, 9)


def up():
    o = rect(0, 0, 240, 170, "#cfe3e6") + "".join(path(f"M{x} 170Q120 -60 {240 - x} 170", s="#9fbfc4", w=3) for x in (0, 30, 60)) + rect(74, 0, 9, 170, "#7a4e2b", 0, "k") + rect(157, 0, 9, 170, "#7a4e2b", 0, "k") + "".join(path(f"M83 {y}h6l-6 7M157 {y}h-6l6 7", "#5b3a2c") for y in range(6, 170, 10))
    o += rect(80, 100, 80, 9, "#c99a5a", 0, "k") + path("M86 100V52H154V100", s="#c99a5a", w=5) + path("M120 52V42Q126 38 122 32", s="#a07a3c", w=4) + path("M119 0V12Q113 17 120 22", s="#a07a3c", w=4) + rect(92, 84, 18, 16, "#b5482f", 0, "k") + at(126, 100, person("#2f3340", arm=(14, -20), hat=TOPHAT), .8)
    return o + "".join(at(x, 172, person(c, arm=(9, -44), hat=h), .8) for x, c, h in ((26, "#7a5ba8", TOPHAT), (52, "#a8552f", ""), (186, "#2f7f6f", ""), (212, "#3f6f8c", TOPHAT)))


def wires():
    o = rect(0, 0, 240, 170, "#8fa3b8") + "".join(rect(x, 150 - h, w, h, c, 0, "k") + "".join(rect(x + 7 + (i % 2) * 15, 160 - h + i // 2 * 18, 8, 11, "#ffe08a", 1) for i in range(6)) for x, w, h, c in ((0, 40, 96, "#7d4a3a"), (200, 40, 104, "#8c6a4a")))
    pole = lambda x, a: f'<g transform="translate({x} 152) rotate({a})">{rect(-3, -136, 6, 136, "#4a321c", 0, "k")}{"".join(rect(-24, -130 + i * 13, 48, 4, "#4a321c") for i in range(5))}</g>'
    o += pole(74, -5) + pole(164, 12) + "".join(path(f"M{40 + j * 12} {24 + i * 13}Q{118 + j * 4} {52 + i * 14} {170 + j * 11} {26 + i * 13 + j * 2}", s="#1f1c20", w=1.3) for i in range(5) for j in range(3)) + "".join(path(f"M{40 + j * 9} {24 + i * 13}Q20 {34 + i * 13} 0 {22 + i * 13}", s="#1f1c20", w=1.3) for i in range(5) for j in range(2)) + path("M188 34Q176 90 196 146M184 48Q150 100 158 150", s="#1f1c20", w=1.8)
    return o + '<path d="M0 140Q40 118 90 144T170 140T240 134V170H0Z" fill="#f7fafc" class="k"/>' + at(116, 158, person("#c9543a", arm=(12, -34), legs=(-8, 7)), .85) + "".join(circ((i * 67) % 240, (i * 41) % 166, 2, "#fff") for i in range(44))


def cold():
    o = rect(0, 0, 240, 170, "#f3dfbd") + rect(0, 74, 240, 96, "#8c7a66") + rect(0, 68, 240, 8, "#cfc4b2") + '<path d="M0 62H62V112Q30 120 0 112Z" fill="#3f8fb5" class="k"/>' + wave(66, "#d3f0fa", 2, 2, 60, 2)
    o += '<path d="M146 68L188 14L230 68Z" fill="#c5e8f0" class="k"/>' + path("M160 50H216M174 32H202M188 14L166 68M188 14L210 68M188 14V68", s="#6f9db0", w=1.6)
    o += path("M40 98V136H206V72", s="#1f6f95", w=17) + path("M40 98V136H206V72", s="#7fd0ea", w=10) + "".join(path(f"M{x} 132l7 4l-7 4", s="#fff", w=2.2) for x in (74, 104, 134, 164)) + path("M202 112l4-7l4 7", s="#fff", w=2.2) + at(112, 68, person("#c9543a"), .7) + at(130, 68, person("#3f6f8c"), .56)
    snow = path("M0-9V9M-8-5L8 5M-8 5L8-5", s="#fff", w=2.4)
    return o + at(100, 112, snow, .9) + at(150, 112, snow, .7) + at(228, 118, snow, .7)


SPARE = dict(cat=cat(), up=up(), wires=wires(), cold=cold())


# ---------- the structure: the elevator shaft, 400 by 690, and the growing city ----------
CITIES = [("3000 BC", "40,000", .04), ("Rome", "1 million", 1), ("1900", "6.5 million", 6.5), ("1950", "12.5 million", 12.5), ("2000", "30 million", 30), ("2025", "42 million", 42)]
PLACES = ("Rome", "London, 1900", "New York, 1950", "Tokyo, 2000", "Jakarta, 2025")


def shaft():
    big = lambda x, y, t: f'<text x="{x}" y="{y}" fill="#fff7e8" style="font:800 20px Rubik,Segoe UI,sans-serif">{t}</text>'
    soft = lambda x, y, t, f="#fff7e8", w=500: f'<text x="{x}" y="{y}" fill="{f}" style="font:{w} 17px Rubik,Segoe UI,sans-serif">{t}</text>'
    o = '<defs><clipPath id="floorbox"><rect width="240" height="170"/></clipPath></defs>' + rect(0, 0, 400, 690, "#6d4c33") + rect(0, 0, 400, 86, "#bfe0ea")
    x = 4
    for i in range(60):
        h, w = 14 + (i * 37) % 40, 8 + (i * 5) % 6
        if x + w > 398:
            break
        o += rect(x, 78 - h, w, h, ("#b5482f", "#d59a4a", "#5f7f8c", "#8f7d68", "#7a5ba8")[i % 5]) + rect(x + 2, 82 - h, 2, 3, "#fff3c4") + rect(x + w - 4, 88 - h, 2, 3, "#fff3c4")
        x += w + 1
    o += rect(0, 78, 400, 10, "#7a6a58") + rect(8, 88, 44, 602, "#2f2622", 0, "k") + path("M30 88V690", s="#c9b48a", w=2)
    for i, key in enumerate(STEPS):
        y = 94 + i * 100
        o += f'<g transform="translate(58 {y}) scale(.565)"><g clip-path="url(#floorbox)">{STEPS[key]}</g></g>' + rect(58, y, 135.6, 96, "none", 0, "k") + circ(214, y + 20, 10, FLOORS[i][1], "k") + big(231, y + 27, FLOORS[i][0]) + soft(204, y + 57, PLACES[i]) + soft(204, y + 80, CITIES[i + 1][1], "#ffd873", 800)
    o += f'<g transform="translate(58 594) scale(.565 .54)"><g clip-path="url(#floorbox)">{hole(True)}</g></g>' + rect(58, 594, 135.6, 92, "none", 0, "k") + circ(214, 614, 10, "#e8452c", "k") + big(231, 621, "Mars") + soft(204, 651, "This button lights") + soft(204, 672, "up at the end")
    return o + rect(12, 300, 36, 60, "#e7cf9f", 3, "k") + rect(16, 306, 28, 50, "#fff3d3", 1) + at(28, 355, person("#3f6f8c", hat=CAP), .82)


def growth():
    """The biggest city on Earth as circles: the area is the number of people."""
    o, x = "", 4
    for when, name, m in CITIES:
        r = 11 * sqrt(m)
        c = max(r, 46)
        o += circ(x + c, 150 - r, r, "#c9543a") + f'<text x="{n(x + c)}" y="172" text-anchor="middle" fill="currentColor" style="font:800 17px Rubik,Segoe UI,sans-serif">{when}</text><text x="{n(x + c)}" y="193" text-anchor="middle" fill="currentColor" style="font:500 16px Rubik,Segoe UI,sans-serif">{name}</text>'
        x += 2 * c + 8
    return o, round(x)


def desert():
    """The boy with the opal in the heat, and the cool home under him."""
    o = rect(0, 0, 240, 170, "#c9743f") + rect(0, 0, 240, 72, "#fbe3a2") + circ(196, 24, 18, "#fff8dc") + circ(196, 24, 28, "#fff8dc", o=.4) + '<path d="M0 72L22 50L46 72ZM150 72L178 44L212 72Z" fill="#f4e6cb" class="k"/>' + rect(0, 70, 240, 6, "#e2a35c")
    o += "".join(path(f"M0 {y}Q60 {y - 6} 120 {y + 3}T240 {y - 3}", s="#a85a2c", w=2, o=.5) for y in (92, 118, 146, 162))
    o += path("M60 72V104", s="#8fb6c4", w=12) + '<path d="M34 158V118Q38 96 70 96H180Q206 98 208 120V158Z" fill="#8fb6c4" class="k"/><path d="M34 146H208V158H34Z" fill="#e9cf9d"/>'
    o += rect(136, 134, 56, 10, "#f7f3ea", 2, "k") + rect(136, 128, 14, 8, "#c9543a", 2, "k") + rect(136, 143, 4, 8, "#7a4e2b") + rect(188, 143, 4, 8, "#7a4e2b") + rect(92, 132, 30, 4, "#7a4e2b", 0, "k") + rect(96, 135, 3, 14, "#7a4e2b") + rect(115, 135, 3, 14, "#7a4e2b") + at(107, 114, LAMP, .7) + at(72, 150, person("#c9543a"), .8)
    stone = circ(0, 0, 13, "#fff", o=.6) + '<path d="M-6 0L-2-6L5-5L7 1L1 6Z" fill="#4aa3c7" class="k"/><path d="M-2-6L1 6L5-5Z" fill="#e88fb0"/><path d="M-6 0L1 6L-2-6Z" fill="#7fd08a"/>'
    return o + at(98, 72, person("#5f7f8c", arm=(13, -48), hat=CAP), .95) + at(112, 24, stone, .9)
