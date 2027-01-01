"""The drawings on the outline page of The Trade, outline 3: the black stone, the Moon dust, the five small things, one picture for
every step and every proof, the cloth with the red thread, the spare chapters and the last picture. Plain SVG in flat paper colors;
every color is written where it is used."""
g = lambda x, y, s, what, f=1: f'<g transform="translate({x} {y}) scale({s * f:.3g} {s})">{what}</g>'
turn = lambda a, what: f'<g transform="rotate({a})">{what}</g>'
R = lambda x, y, w, h, c, r=0, more="": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {more}/>'
C = lambda x, y, r, c, more="": f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {more}/>'
E = lambda x, y, rx, ry, c, more="": f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {more}/>'
D = lambda d, c="none", s="none", w=0, more="": f'<path d="{d}" fill="{c}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {more}/>'
T = lambda x, y, t, size, c, more="": f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" font-size="{size}" font-weight="800" {more}>{t}</text>'
INK = "#2b2522"


# ---------- people ----------
def person(coat, skin="#8a5a3c", hair="#241a15", legs=INK, arms="M-9-37L-15-20M9-37L15-20", hat="", skirt=False):
    """Somebody who stands with the feet at 0,0, about 62 high."""
    body = "M-10-40C-8-46 8-46 10-40L14-6H-14Z" if skirt else "M-10-40C-8-46 8-46 10-40L11-16H-11Z"
    return (D("M-5 0V-18M5 0V-18", s=legs, w=5) + D(arms, s=coat, w=5.5) + D(body, coat) + C(0, -53, 8.5, skin)
            + D("M-9-54C-10-66 10-66 9-54C5-59-5-59-9-54Z", hair) + hat)


def early(skin, hide, arms, long=False):
    """Somebody from the first chapter: barefoot, in a piece of hide. About 62 high."""
    hair = "M-10-44C-13-68 13-68 10-44L7-50C6-60-6-60-7-50Z" if long else "M-9.5-52C-11-67 11-67 9.5-52C6-59-6-59-9.5-52Z"
    return (D("M-5 0V-18M5 0V-18", s=skin, w=5) + D(arms, s=skin, w=5) + D("M-10-40C-6-46 6-46 10-40L12-16L7-19L3-14L-2-18L-7-13L-12-17Z", hide)
            + C(0, -53, 8.5, skin) + D(hair, "#1d1512"))


# ---------- the five small things, each about 24 wide ----------
STONE = D("M-11 5L-8-7L1-12L10-5L11 4L2 11L-7 10Z", "#1c1a24") + D("M-8-7L1-12L3-3L-5 0Z", "#5b5a72") + D("M3-3L10-5L11 4L4 5Z", "#3a3847") + D("M-5-6L0-9", s="#fff", w=1.8)
BEAD = E(0, 0, 15, 6.5, "#c23a22") + D("M-9-5Q-6 0-9 5M9-5Q6 0 9 5M-3-5.6L1 0L-3 5.6M4-5.6L0 0L4 5.6", s="#fff3e0", w=1.5) + E(14.4, 0, 1.6, 3, "#5e160c")
PEPPER = C(0, 0, 7.5, "#2a211e") + D("M-5-3Q-1-6 3-4M-6 2Q-1-1 4 1M-3 5.6Q1 3 5 4", s="#76604f", w=1.3)
CHILI = D("M-7-7C5-13 15-5 15 6C15 11 12 15 7 18C9 8 4 1-6 1Z", "#d8321f") + D("M-3-6C5-9 11-4 12 4", s="#f08a72", w=1.6) + D("M-7-10C-3-11-1-6-3 2C-8 3-10-6-7-10Z", "#4f9a57") + D("M-8-4C-12-5-14-9-13-13", s="#4f9a57", w=3)
RICE = turn(-35, E(0, 0, 10, 4, "#fffdf4", 'stroke="#bfae82" stroke-width="1.3"') + D("M-5-1H4", s="#e4d8b6", w=1.2))

# ---------- goods and ships ----------
POT = D("M-7-22H7L5-18C16-14 14 0 6 0H-6C-14 0-16-14-5-18Z", "#b4532f") + D("M-11-10H11", s="#f2c88a", w=2)
JAR = D("M-5-34H5V-28C13-24 11-6 3 0H-3C-11-6-13-24-5-28Z", "#d08a45") + D("M-9-22H9M-8-15H8", s="#7a3b1f", w=1.6)
roll = lambda c, d: R(-16, -11, 32, 11, c, 5.5) + C(12, -5.5, 5.5, d) + C(12, -5.5, 2.4, c) + D("M-10-11V0M-3-11V0", s=d, w=1.6)
CLOTHS = g(0, 0, 1, roll("#c0392b", "#7f2017")) + g(5, -11, 1, roll("#2f6f8f", "#1b4459")) + g(-3, -22, 1, roll("#e9b949", "#a87414"))
GOLD = "".join(C(x, y, 3.6, "#f4c430", 'stroke="#a8780c" stroke-width="1"') for x, y in ((-9, -3), (-2, -3), (5, -3), (11, -3), (-5, -8), (2, -8), (8, -8), (-1, -13), (4, -13)))
SHIP = (D("M-46-14C-30-6 24-6 44-18C40 2 26 8 0 8C-26 8-40 4-46-14Z", "#7a4526") + D("M-40-4C-20 2 24 2 38-6", s="#e9b949", w=2) + D("M0-10V-62", s="#5a3218", w=3)
        + D("M-24-58H24C30-42 28-28 22-18H-22C-16-30-16-44-24-58Z", "#f6ead0") + D("M-20-46H27M-18-32H27", s="#c0392b", w=5))
BIGJAR = D("M-12-62H12V-54C32-46 34-16 12 0H-12C-34-16-32-46-12-54Z", "#c9743c") + D("M-14-62H14", s="#8a4a22", w=6) + D("M-25-38H25M-27-28H27", s="#f0c795", w=2.2) + E(-10, -30, 4, 12, "#de9560")
PEPPERS = lambda dots, r=3.2: "".join(C(x, y, r, "#2a211e" if (x + y) % 2 else "#46372f") for x, y in dots)


def tree(s=1):
    """The flat tree of the African savanna."""
    return D("M0 0C-2-20 3-34-7-54M-1-24C6-34 10-40 15-52", s="#6b4a2c", w=5) + E(-9, -58, 34, 9, "#5d8a48") + E(17, -54, 26, 8, "#73a05a")


VOLCANO = D("M-86 0L-14-92C-8-86 0-92 8-88L14-92L98 0Z", "#8a7b9c") + D("M-14-92C-8-86 0-92 8-88L14-92L26-78L14-70L4-80L-8-70L-24-79Z", "#c65b3a") + "".join(C(x, y, r, "#b8b0bd", 'opacity=".8"') for x, y, r in ((2, -102, 8), (-6, -116, 11), (6, -132, 14)))


def savanna(w, h, shore, trees=True):
    """Morning on the plain in Kenya. The lake of older times was gone 300,000 years ago."""
    far = "".join(g(round(w * x), round(shore - h * y), round(h / 170 * k, 2), tree()) for x, y, k in ((.05, .03, .26), (.35, .09, .18), (.42, .05, .24)))
    return (R(0, 0, w, h, "#fbe0a8") + R(0, shore - h * .16, w, h * .3, "#c3bd72") + D(f"M0 {shore - h * .08:.0f}C{w * .3:.0f} {shore - h * .12:.0f} {w * .7:.0f} {shore - h * .04:.0f} {w} {shore - h * .1:.0f}V{shore + h * .1:.0f}H0Z", "#cfb766") + (far if trees else "")
            + D(f"M0 {shore + h * .03:.0f}C{w * .25:.0f} {shore - h * .02:.0f} {w * .6:.0f} {shore + h * .07:.0f} {w} {shore:.0f}V{h}H0Z", "#d8ab58"))


def hero_stone():
    return (savanna(400, 340, 206) + C(334, 60, 24, "#fff6d8") + g(92, 152, 1.05, VOLCANO) + g(352, 226, 1.35, tree()) + D("M0 286C120 264 280 302 400 276V340H0Z", "#c08f42")
            + D("M24 300l5-12M31 302l-1-13M352 312l5-12M359 314l-1-13M96 324l5-11M103 326l-1-12", s="#8f6a2c", w=2.6)
            + g(196, 326, 3, early("#6b4027", "#b5803f", "M-9-37L-18-22M9-37L23-58")) + g(270, 138, 2.7, STONE) + D("M270 92V78M306 106l10-9M234 106l-10-9", s="#fff", w=4))


# ---------- the Moon ----------
STARS = lambda pts, k=1: "".join(C(x * k, y * k, r, "#fff") for x, y, r in pts)
SKY = ((18, 26, 1.2), (48, 62, 1), (30, 96, 1.4), (76, 18, 1), (104, 44, 1.3), (212, 88, 1.4), (150, 30, 1), (128, 14, 1.3), (92, 78, .9), (232, 20, 1.1))
EARTH = C(0, 0, 20, "#3f9fb0") + D("M-14-8C-6-16 4-12 2-5C-2 0-10 2-14-8ZM4 4C12 0 16 6 12 12C8 16 2 12 4 4Z", "#8cc36b") + D("M-12 9q6-4 11 0M2-14q6-1 9 3", s="#fff", w=2.6)
JAR_DUST = (R(-30, -76, 60, 76, "#dfe9ef", 11, 'opacity=".34"') + D("M-26-34C-12-44 8-36 26-42V-9Q26-4 21-4H-21Q-26-4-26-9Z", "#a5a7ae") + C(-10, -24, 2.4, "#7f828a") + C(9, -16, 3, "#7f828a") + C(14, -30, 2, "#d3d5da")
            + R(-30, -76, 60, 76, "none", 11, 'stroke="#eef4f7" stroke-width="3"') + D("M-19-64V-40", s="#fff", w=4) + R(-26, -90, 52, 15, "#c9862f", 4))
tag = lambda t="$1": D("M22-82C40-86 46-76 50-70", s="#f6ead0", w=2) + g(62, -50, 1, turn(12, D("M-20-14L-10-22H22V20H-20Z", "#fffdf6") + C(-9, -13, 3, "#141a3a") + T(1, 12, t, 25, "#c8281c")))
LANDER = turn(78, D("M-22 0L-34 24M22 0L34 24M-41 24h14M27 24h14", s="#cfd4da", w=4) + D("M-24-34H24L28-20V2H-28V-20Z", "#d9a441") + D("M-24-34H24M-28-14H28", s="#a8751f", w=2.4) + R(-14, -52, 28, 18, "#e9edf0", 2) + D("M0-52V-70M-7-70H7", s="#cfd4da", w=3) + R(-20, -30, 14, 12, "#33424f", 1.5))


def hero_moon():
    return (R(0, 0, 400, 340, "#141a3a") + STARS(SKY, 1.66) + g(322, 72, 1.75, EARTH) + D("M0 206C90 186 220 222 400 196V340H0Z", "#7f828b") + g(110, 214, 1.12, LANDER) + D("M0 254C110 236 250 270 400 244V340H0Z", "#a3a6ad")
            + E(66, 302, 42, 9, "#8a8d95") + E(66, 304, 34, 6, "#7b7e87") + E(358, 288, 26, 6, "#8a8d95") + E(170, 266, 16, 4, "#8a8d95") + E(240, 324, 66, 8, "#8a8d95") + g(236, 322, 1.55, JAR_DUST + tag()))


# ---------- the opening in four pictures ----------
def hand(skin):
    """An open hand that holds the black stone, 240 by 170."""
    dark = "#4a2a1a"
    return (D("M-12 156C30 160 60 152 92 140", s=skin, w=36) + D("M150 136C176 134 192 124 202 110", s=skin, w=13) + D("M92 138C112 146 142 146 160 136", s=skin, w=30) + g(128, 88, 2.7, STONE)
            + D("M146 146C176 148 198 138 212 124", s=skin, w=13) + D("M140 153C168 158 188 152 202 141", s=skin, w=12) + D("M150 141C174 141 192 132 204 121M146 151C168 153 186 147 198 138", s=dark, w=1.8) + D("M84 132C80 116 84 104 93 98", s=skin, w=14) + D("M90 140C98 144 106 146 114 146", s=dark, w=1.8))


def things(y=86, s=1.75):
    return g(44, y - 14, s, STONE) + g(92, y + 18, s, BEAD) + g(124, y - 24, s, PEPPER) + g(164, y + 14, s, CHILI) + g(204, y - 10, s, RICE)


LINEN = lambda: D("M14 26C80 18 160 32 226 22L230 146C160 154 80 140 10 150Z", "#f3e3c0") + D("".join(f"M13 {y}C80 {y - 7} 160 {y + 6} 227 {y - 3}" for y in range(36, 146, 10)), s="#e6d1a4", w=1) + D("".join(f"M{x} 149v9" for x in range(14, 230, 8)), s="#d9bf8e", w=2.4)
OPENING = [
    savanna(240, 170, 100) + g(46, 74, .56, VOLCANO) + g(212, 112, .75, tree()) + hand("#6b4027") + D("M128 42V31M162 52l8-7M94 52l-8-7", s="#fff", w=3.4),
    savanna(240, 170, 104, False) + g(50, 88, .84, VOLCANO) + g(222, 118, .7, tree()) + D("M0 142C70 130 160 150 240 136V170H0Z", "#c08f42") + g(184, 150, .98, early("#6b4027", "#b5803f", "M-9-37L-16-22M9-37L16-22"))
    + D("M58 66C96 72 140 84 170 104", s="#c8281c", w=3.4, more='stroke-dasharray="1 8"') + T(174, 52, "55 miles", 21, "#8f1d12"),
    R(0, 0, 240, 170, "#141a3a") + STARS(SKY) + g(204, 36, 1.05, EARTH) + D("M0 112C60 102 150 122 240 106V170H0Z", "#7f828b") + D("M0 138C70 128 160 146 240 132V170H0Z", "#a3a6ad") + E(34, 156, 24, 5, "#8a8d95") + E(112, 158, 42, 6, "#8a8d95") + g(106, 157, 1.18, JAR_DUST + tag()),
    R(0, 0, 240, 170, "#c98f52") + LINEN() + things(),
]

# ---------- the five steps, each 240 by 170 ----------
FISH = D("M-18 0C-8-11 10-10 18 0C10 10-8 11-18 0Z", "#5b9db5") + D("M16 0L28-8V8Z", "#3d7c94") + C(-10, -2, 1.8, INK) + D("M-3-6q4 6 0 12", s="#3d7c94", w=1.6)
FUR = D("M-13-20C-6-17 6-17 13-20L16-10L12-4L15 8L9 18L4 13H-4L-9 18L-15 8L-12-4L-16-10Z", "#8a5a33") + D("M-7-9C-3-7 3-7 7-9L6 6H-6Z", "#b9854f") + D("M-3-3v3M3-3v3M0 1v3", s="#8a5a33", w=1.6)
bricks = lambda x, y, w, h: D("".join(f"M{x} {y + j * 11}H{x + w}" + "".join(f"M{i} {y + j * 11}v11" for i in range(x + (12 if j % 2 else 24), x + w, 24)) for j in range(h // 11)), s="#b5714a", w=1.3)
REEDS = D("M-40-6C-20 6 20 6 40-10L46-20C44 0 30 10 0 10C-28 10-40 4-46-12Z", "#c79a4c") + D("M-24 1V9M-6 3V11M12 3V11M28-2V7", s="#8a6424", w=2) + R(-12, -20, 22, 20, "#b07f3a", 3) + D("M-20-2V-46", s="#6b4a2c", w=3) + D("M-18-46C4-40 8-24 4-20L-18-16Z", "#fbf3e4")


def jong(sail="#e8863a", bat="#b85a1c"):
    """A giant ship of Java with four sails, 200 wide, the water line at y 0."""
    sail_at = lambda x, w, h: D(f"M{x} -22V{-h - 14}", s="#5a3218", w=3.4) + D(f"M{x - w * .42:.0f} {-h + 6}L{x + w * .5:.0f} {-h - 8}L{x + w * .58:.0f} -34L{x - w * .5:.0f} -30Z", sail) + D("".join(f"M{x - w * .45:.0f} {-h + 6 + k * (h - 36) / 4:.0f}L{x + w * .53:.0f} {-h - 8 + k * (h - 26) / 4:.0f}" for k in (1, 2, 3)), s=bat, w=2)
    return (sail_at(-62, 40, 86) + sail_at(-20, 48, 116) + sail_at(28, 46, 104) + sail_at(68, 32, 72) + D("M-104-40L-84-40V-22C-40-14 40-14 84-24L106-38C104-8 84 12 0 12C-80 12-98-6-104-40Z", "#7a4526") + D("M-98-18C-50-6 50-6 100-22M-92-6C-50 4 50 4 92-8", s="#a8693d", w=2.4)
            + R(-104, -56, 26, 18, "#93562f", 2) + D("M-100-50h5M-91-50h5M-82-50h2", s="#ffe7b8", w=4) + "".join(C(x, -20 + abs(x) * .02, 2.1, "#2b1a12") for x in range(-60, 70, 14)))


CARAVEL = D("M-20-8C-12-3 10-3 20-10C18 3 10 6 0 6C-12 6-18 3-20-8Z", "#6b3d22") + D("M-6-5V-34M8-5V-28", s="#3f2415", w=2) + D("M-14-31C-6-33 2-33 6-30L5-13C-1-11-8-11-14-12Z", "#fff") + D("M-4-28V-15M-11-22H4", s="#c8281c", w=2.6) + D("M4-27C10-28 14-26 17-24L16-12H4Z", "#fff")


def kimono(coat, arms, sash="#f6ead0", hat=""):
    return (D("M-4 0V-10M4 0V-10", s="#e2b48c", w=4) + D(arms, s=coat, w=7) + D("M-10-40C-8-45 8-45 10-40L12-6H-12Z", coat) + D("M-10-24H10", s=sash, w=4) + D("M-4-42L0-34L4-42", s="#fff", w=2)
            + C(0, -53, 8.2, "#e2b48c") + D("M-8.6-54C-9-66 9-66 8.6-54C5-60-5-60-8.6-54Z", "#1d1716") + E(0, -64, 3, 4, "#1d1716") + hat)


roof = lambda x, y, w: D(f"M{x - 10} {y}L{x + 12} {y - 24}H{x + w - 12}L{x + w + 10} {y}Z", "#39405c") + D("".join(f"M{x + 6 + i * 11} {y - 2}L{x + 18 + i * (w - 24) / (w / 11):.0f} {y - 22}" for i in range(int(w / 11))), s="#4d5574", w=2)
house = lambda x, y, w, h: R(x, y, w, h, "#8b5a3c") + "".join(R(x + 8 + i * 22, y + 10, 16, 20, "#ffd98a", 1) + D(f"M{x + 16 + i * 22} {y + 10}v20M{x + 8 + i * 22} {y + 20}h16", s="#8b5a3c", w=1.6) for i in range((w - 6) // 22)) + roof(x, y, w)
UP = "M-9-37L-17-56M9-37L17-56"
SLIP = lambda x, y: R(x - 5, y - 8, 10, 14, "#fffdf6", 1, 'stroke="#c9b48c" stroke-width="1"') + D(f"M{x - 2.5} {y - 4}h5M{x - 2.5} {y - 1}h5M{x - 2.5} {y + 2}h3", s="#4a3a34", w=1)
STEPS = {
    "stone": (R(0, 0, 240, 170, "#fbe3a6") + C(34, 28, 13, "#fff6d8") + D("M0 92C60 82 150 96 240 84V170H0Z", "#dba85a") + D("M112 88H128C134 112 118 136 158 170H86C86 138 116 116 112 88Z", "#4aa6b5") + D("M116 124h10M104 146h20M112 160h18", s="#a5dbe0", w=2.6) + g(22, 104, .6, tree())
              + g(58, 158, 1.16, early("#8a5a3c", "#c9a05e", "M-9-37L-16-22M9-37L25-46", long=True)) + g(98, 100, .9, FISH, -1) + g(196, 158, 1.16, early("#6b4027", "#a8703a", "M-9-37L-24-30M9-37L-10-24")) + g(168, 126, 1.1, FUR)
              + E(170, 34, 34, 25, "#fffdf6") + C(186, 66, 4.6, "#fffdf6") + C(192, 76, 2.8, "#fffdf6") + g(170, 34, 1.55, STONE)),
    "bead": (R(0, 0, 240, 170, "#ffe2ac") + C(214, 26, 13, "#fff6d8") + R(138, 78, 102, 44, "#4aa6b5") + D("M190 116h26M150 104h16M214 100h18", s="#a5dbe0", w=2.6) + g(196, 94, .72, REEDS) + R(0, 14, 146, 108, "#cf8a5c") + bricks(0, 14, 146, 110) + D("M0 14H146V122", s="#a5603b", w=3)
             + R(14, 56, 30, 66, "#5e3320", 1) + R(108, 40, 20, 18, "#5e3320", 1) + D("M0 122H240V170H0Z", "#e8c48c") + D("M0 122H240", s="#d2a866", w=3) + g(22, 160, .74, JAR)
             + D("M62 152C56 112 100 112 94 152Z", "#7a4a30") + D("M42 162C46 142 62 144 78 146C94 144 110 142 114 162Z", "#fbf3e4") + D("M78 148V160", s="#e2d3b4", w=2) + C(80, 111, 10.4, "#7a4a30") + D("M69 111C66 94 94 94 91 111C87 104 73 104 69 111Z", "#1d1512") + C(71, 98, 4.6, "#1d1512")
             + R(118, 148, 34, 12, "#8d8a86", 3) + g(135, 141, 1.35, BEAD) + D("M135 134V94", s="#5a3218", w=4) + E(135, 92, 7, 4.4, "#8d8a86") + D("M104 116C120 104 150 104 166 116", s="#7a4a24", w=3.6) + D("M104 116H166", s="#fff8e6", w=2) + D("M90 134L107 118M88 128C104 118 120 104 132 91", s="#7a4a30", w=6)
             + D("M126 130q-5 2-7 7M145 130q5 2 7 7", s="#fff8e6", w=2)),
    "pepper": (R(0, 0, 240, 170, "#bfe3ea") + C(212, 26, 13, "#fff2c4") + R(0, 74, 240, 34, "#2f9aa6") + D("M150 86h18M206 94h20M128 98h12", s="#9fdde0", w=2.6) + g(182, 84, .6, SHIP) + D("M0 104C70 96 170 112 240 100V170H0Z", "#efcf96")
               + "".join(R(x, 34, 15, 84, "#e3b877") + D(f"M{x + 4} 38V116M{x + 10} 38V116", s="#c99a57", w=1.6) + D(f"M{x - 4} 34C{x - 2} 24 {x + 17} 24 {x + 19} 34Z", "#c65b3a") + R(x - 4, 116, 23, 7, "#c99a57", 1) for x in (6, 44, 82)) + R(0, 12, 108, 14, "#e3b877") + D("M0 26H108", s="#c99a57", w=3) + D("M8 19h8M24 19h8M40 19h8M56 19h8M72 19h8M88 19h8", s="#c65b3a", w=4)
               + E(150, 150, 74, 10, "#dfb878") + g(58, 134, .98, turn(82, BIGJAR)) + PEPPERS([(127, 139), (132, 145), (126, 150), (134, 152), (141, 154), (146, 146), (152, 151), (158, 156), (160, 146), (167, 152), (174, 148), (178, 155), (186, 151), (194, 156), (199, 149), (209, 154), (140, 143), (150, 159), (170, 159), (222, 151)], 3.6)),
    "chili": (R(0, 0, 240, 170, "#9fd0e2") + C(28, 26, 12, "#fff2c4") + D("M170 22h34M188 34h30", s="#fff", w=5) + R(0, 116, 240, 54, "#1c4e7c") + g(98, 122, .88, jong()) + D("M0 128C30 122 60 134 100 128S180 122 240 130V170H0Z", "#1c4e7c") + D("M16 142h26M72 150h32M136 140h20M24 160h20M210 160h20", s="#5f9cc4", w=2.8) + g(212, 146, .92, CARAVEL) + D("M190 152C204 156 222 156 236 151", s="#5f9cc4", w=3)),
    "rice": None,  # the port, see below
}

OSAKA_STREET = (R(0, 0, 240, 170, "#f0a868") + R(0, 0, 240, 34, "#c9708a") + R(0, 34, 240, 18, "#e08a78") + D("M96 84L140 44L176 70L206 40L250 84Z", "#7a5f8c") + D("M140 44V30M206 40V26", s="#3f2f4c", w=2) + D("M140 30h11v7h-11ZM206 26h11v7h-11Z", "#fff") + house(-6, 78, 92, 60) + house(158, 84, 90, 54) + R(0, 136, 240, 34, "#c79a6a")
             + g(38, 58, .62, kimono("#2f6f8f", "M-9-37L4-58M9-37L6-58")) + D("M42 24V5", s="#4a2c1d", w=2.6) + D("M43 5C60-1 70 11 88 5V25C70 31 60 19 43 25Z", "#d8321f")
             + "".join(g(x, y, s, kimono(c, UP, d, SLIP(-19, -63) + SLIP(19, -63))) for x, y, s, c, d in ((92, 150, .82, "#4f8a5b", "#e9b949"), (124, 148, .8, "#7b5a8c", "#f6ead0"), (152, 151, .82, "#2f6f8f", "#e07b39"), (76, 166, .92, "#c0392b", "#f6ead0"), (110, 167, .92, "#33424f", "#e9b949"), (142, 167, .92, "#e07b39", "#fff")))
             + g(206, 163, .98, kimono("#5b6f9c", "M-9-37L-15-20M9-37L18-57", hat=SLIP(20, -64))) + g(180, 150, .8, kimono("#b3563f", UP, "#fff", SLIP(-19, -63) + SLIP(19, -63))))

# ---------- the proofs, each 240 by 140 ----------
steel = lambda c, d: R(0, 0, 46, 21, c) + D("M8 3V18M15 3V18M23 3V18M31 3V18M38 3V18", s=d, w=2.2) + R(0, 0, 46, 21, "none", 0, f'stroke="{d}" stroke-width="2"')
PAINT = [("#c0392b", "#8c2419"), ("#2f6f8f", "#1b4459"), ("#e9b949", "#b07f17"), ("#4f8a5b", "#2f5b39"), ("#7b5a8c", "#523a60"), ("#e07b39", "#a94f16")]
stack = lambda x, y, cols, rows, s: "".join(g(x + i * 47 * s, y + j * 22 * s, s, steel(*PAINT[(i * 5 + j * 2 + i * j) % 6])) for i in range(cols) for j in range(rows))

# ---------- chapter 5: trade today and tomorrow, each 240 by 170 ----------
MIX = "0251403142530514205312430135024150325041"  # colors of the boxes, so that no row looks alike


def port():
    """Evening in a port: a giant ship from the front with a wall of boxes, and a crane with nobody in it."""
    wall = "".join(R(98 + i * 14, 36 + j * 12, 13, 11, PAINT[int(MIX[(i * 3 + j * 7) % 40])][0]) for i in range(10) for j in range(6))
    return (R(0, 0, 240, 170, "#5c5286") + R(0, 50, 240, 32, "#9a6a94") + R(0, 78, 240, 32, "#e0917e") + C(40, 100, 15, "#ffdca0") + R(0, 108, 240, 62, "#27406a") + D("M92 158h20M216 150h18M100 146h10M222 162h14", s="#5f7fb0", w=2.6)
            + D("M140 26V14M190 26V14", s="#f6ead0", w=2.4) + R(110, 22, 116, 14, "#fffaf0", 2) + D("M118 29h100", s="#33424f", w=4, more='stroke-dasharray="7 5"') + wall + R(166, 58, 17, 15, "#fffdf6", 1) + T(174.5, 71, "?", 15, "#c8281c")
            + D("M92 108H242L222 150C206 158 130 158 114 150Z", "#1f7a80") + D("M112 146C130 154 206 154 224 146", s="#c0392b", w=5) + D("M167 112V150", s="#17606a", w=2.4) + C(136, 122, 3, "#123f47") + C(198, 122, 3, "#123f47")
            + D("M0 134H86V170H0Z", "#94848c") + D("M0 134H86V170", s="#6f6069", w=4)
            + D("M20 132V20M60 132V20", s="#f0b04a", w=5.5) + D("M20 96L60 58M60 96L20 58M20 58H60M20 96H60", s="#f0b04a", w=2.6) + D("M40 4L8 18M40 4L150 16", s="#c98320", w=2.2) + D("M4 19H176", s="#f0b04a", w=6.5) + R(60, 24, 14, 11, "#fffdf6", 1.5, 'stroke="#c98320" stroke-width="2"')
            + D("M84 22V44M84 44L73 52M84 44L95 52", s="#33283a", w=1.8) + g(68, 52, .7, steel("#c8281c", "#8c2419")) + "".join(C(x, 19, 1.6, "#fff6c8") for x in range(14, 176, 18))
            + g(24, 148, 1, D("M0 12V-6Q0-10 4-10H13V12Z", "#2f6f8f") + R(3, -7, 7, 7, "#dff1f4", 1) + R(13, 6, 40, 5, "#33283a", 1) + g(15, -9, .74, steel(*PAINT[2])) + "".join(C(x, 13, 4.4, "#221b1e") + C(x, 13, 1.6, "#94848c") for x in (7, 38, 48))))


SACK = (D("M-24 0C-33-18-27-37-11-43H11C27-37 33-18 24 0C12 4-12 4-24 0Z", "#d8ae72") + D("M-11-43C-18-54-6-57 0-52C6-57 18-54 11-43Z", "#c79a5c") + D("M-12-43H12", s="#8a5f2c", w=3.4)
        + D("M0-6V-34M0-12Q-8-14-9-20M0-12Q8-14 9-20M0-19Q-7-21-8-27M0-19Q7-21 8-27M0-26Q-5-28-6-33M0-26Q5-28 6-33", s="#8f5f1e", w=2.6))


def deal():
    """Two computers sell each other the same sack, again and again. The sack never moves."""
    pc = lambda line: (R(-40, -58, 80, 56, "#3d4c5a", 5) + R(-34, -52, 68, 44, "#14222c", 2) + C(-13, -37, 3.6, "#fff") + C(13, -37, 3.6, "#fff") + D(line, s="#7fe0a0", w=3) + D("M0-2V6M-14 7H14", s="#3d4c5a", w=6))
    says = lambda x, tail: E(x, 23, 31, 15.5, "#fffdf6") + D(tail, "#fffdf6") + T(x, 29, "Sold!", 17, "#c8281c")
    return (R(0, 0, 240, 170, "#f4d79c") + R(0, 146, 240, 24, "#d3a566") + D("M8 116H98M142 116H232", s="#8a5a3c", w=7) + D("M16 119V152M90 119V152M150 119V152M224 119V152", s="#8a5a3c", w=5)
            + g(53, 106, 1, pc("M-26-18L-16-24L-8-14L2-22L10-16L18-26L26-20")) + g(187, 106, 1, pc("M-26-24L-18-16L-8-22L0-12L10-20L18-14L26-24")) + says(53, "M44 36L48 47L58 37Z") + says(187, "M182 37L192 47L196 36Z")
            + D("M101 66C110 55 130 55 138 64M131 66L139 65L138 57", s="#c8281c", w=3.6) + D("M139 88C130 99 110 99 102 90M109 88L101 89L102 97", s="#c8281c", w=3.6)
            + D("M97 140L76 152M95 128L70 146M98 150L84 158M92 131Q84 145 90 155M84 136Q77 146 80 154", s="#fffaf0", w=1.6) + g(120, 160, 1.1, SACK) + D("M58 119V136", s="#fffaf0", w=1.5) + C(58, 139, 4, INK) + D("M54 137l-6-4M54 140l-6 4M62 137l6-4M62 140l6 4", s=INK, w=1.5))


def desk():
    """The room above the port: a woman at the joystick watches cranes that drive by themselves."""
    frame = lambda x, w: R(x - 4, 10, w + 8, 92, "#55738f", 4) + R(x, 14, w, 84, "#cbe6ee")
    crane = lambda x, c: D(f"M{x} 92V32M{x + 46} 92V32", s=c, w=4.6) + D(f"M{x - 9} 30H{x + 55}", s=c, w=6) + D(f"M{x} 78H{x + 46}", s=c, w=2.4)
    return (R(0, 0, 240, 170, "#24384d") + frame(14, 134) + R(14, 78, 134, 20, "#c3b69a") + stack(18, 70, 1, 2, .56) + stack(118, 58, 1, 3, .56) + crane(54, "#e8862f") + D("M77 33V48M77 48L66 56M77 48L88 56", s="#33424f", w=1.8) + g(61, 56, .7, steel("#c8281c", "#8c2419"))
            + frame(166, 62) + "".join(R(171 + i * 11, 20 + j * 11, 9, 9, "#ffd23f" if (i, j) == (3, 2) else PAINT[int(MIX[(i * 7 + j * 3) % 40])][0], 1) for i in range(5) for j in range(6)) + D("M208 46.5m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0", s="#fff", w=2.4)
            + R(0, 146, 240, 24, "#8b6548") + D("M0 146H240", s="#6d4c34", w=4)
            + R(160, 136, 34, 12, "#33424f", 3) + D("M177 137V120", s="#c9d3da", w=4.6) + D("M134 144C146 150 160 142 173 122", s="#2f7fd0", w=13) + C(177, 116, 7.5, "#7a4a30") + C(178, 109, 5, "#d8321f")
            + D("M64 170C62 134 80 120 103 120S144 134 142 170Z", "#2f7fd0") + R(96, 106, 14, 18, "#7a4a30", 5) + C(82, 97, 3.6, "#7a4a30") + C(124, 97, 3.6, "#7a4a30") + C(103, 93, 21, "#1d1512") + C(103, 71, 9.5, "#1d1512") + D("M95 78q8 4 16 0", s="#e9b949", w=3.4))


def handover():
    """An airport at night: somebody gives the disk to somebody else."""
    disk = turn(-8, R(-15, -10, 30, 20, "#e6ebef", 3, 'stroke="#8f9aa5" stroke-width="1.6"') + C(-3, 0, 6, "#aab4be") + C(-3, 0, 2, "#5d6873") + C(9, 5, 2.2, "#35c46a"))
    return (R(0, 0, 240, 170, "#e8cfa6") + R(88, 12, 144, 80, "#1d2b50", 3) + STARS(((104, 24, 1.1), (132, 20, 1), (160, 30, 1.3), (214, 22, 1.1), (190, 40, 1))) + D("M88 80H232V92H88Z", "#3a4a72") + D("M96 86h12M120 86h12M144 86h12M168 86h12M192 86h12M216 86h8", s="#ffd98a", w=2.4)
            + g(166, 55, 1, turn(-14, D("M-46 2C-44-6-30-8-18-8H34C46-8 50-2 50 0C46 6 34 8 20 8H-30C-40 8-46 6-46 2Z", "#fffdf6") + D("M34-8L50-28H58L50-4Z", "#c8281c") + D("M-6 2L22 28H34L18 2Z", "#cfd8df") + D("M-28-2H26", s="#5b8fb0", w=3, more='stroke-dasharray="3 5"')))
            + R(10, 14, 66, 40, "#202a36", 3) + T(43, 31, "LONDON", 13, "#ffd23f") + D("M18 40h22M48 40h20M18 47h16M48 47h14", s="#8fa3b5", w=2.6)
            + R(0, 134, 240, 36, "#c79f6c") + D("M0 134H240", s="#a87f4e", w=3)
            + g(70, 164, 1.44, person("#e9a92f", "#4a2c1d", "#17100c", legs="#33424f", arms="M-9-37L-15-19M9-37L28-41")) + g(172, 164, 1.44, person("#3f8f6b", "#5e3a26", "#17100c", legs="#2b2a3a", arms="M-9-37L-13-20M9-37L28-41", skirt=True), -1)
            + D("M121 84V76M104 88L97 80M138 88L145 80", s="#c8281c", w=3.4) + g(121, 103, 1.05, disk) + R(192, 136, 24, 27, "#7b4a8c", 3) + D("M199 136v-9h10v9", s="#4d2c5a", w=2.6))


BIKE = (C(-11, -7, 7, "none", f'stroke="{INK}" stroke-width="3"') + C(12, -7, 7, "none", f'stroke="{INK}" stroke-width="3"') + D("M-11-7L-3-15H7L12-7M-3-15L2-7H-11M7-15L5-22M2-23H9", s="#5d6873", w=2.4) + D("M-4-18C0-22 6-21 7-17L-2-14ZM-15-17H-4L-5-14H-12Z", "#d8321f"))


def selfship():
    """A ship in Japan. The wheel turns by itself, and a sailor looks on with a cup of tea."""
    wheel = C(0, 0, 10.5, "none", 'stroke="#7a4a24" stroke-width="3.4"') + D("M-15 0H15M0-15V15M-10.6-10.6L10.6 10.6M-10.6 10.6L10.6-10.6", s="#7a4a24", w=2.2) + C(0, 0, 3, "#c98a3c")
    return (R(0, 0, 240, 170, "#d3ebf1") + D("M118 88L168 32H184L240 92Z", "#8ea9cb") + D("M150 52L168 32H184L202 51L192 47L184 55L175 47L166 56L158 48Z", "#fff") + D("M0 92C40 82 90 90 120 86S200 84 240 90V104H0Z", "#86ad8d") + R(0, 98, 240, 72, "#2a86a0")
            + D("M178 160h30M20 162h26M100 158h34M216 146h18M4 150h10", s="#8fd0dc", w=2.8) + stack(88, 67, 4, 3, .56) + R(194, 74, 37, 31, "#8c2419", 1) + R(197, 77, 31, 28, "#fffdf6") + g(212, 103, .92, BIKE)
            + R(10, 30, 74, 84, "#fffaf0", 3) + R(4, 24, 86, 9, "#c0392b", 2) + D("M44 24V10M36 13H52", s="#5d6873", w=2.6) + R(17, 42, 60, 44, "#a9dbe6", 3) + g(35, 64, 1, wheel) + D("M19 50A22 22 0 0 1 33 42M14 52l5-2 3 5", s="#c8281c", w=2.8)
            + D("M56 86C55 74 60 71 65 71S76 74 75 86Z", "#1f3a5a") + C(65, 63, 6.6, "#e2b48c") + D("M57.5 60C57 52 73 52 72.5 60Z", "#fffdf6") + D("M56.5 60.5H71", s="#1f3a5a", w=2.4) + R(53, 76, 7, 7, "#fffdf6", 1) + D("M55 73q2-3 0-5M58.6 73q2-3 0-5", s="#fffdf6", w=1.3)
            + D("M6 104H236L220 146H30C18 146 10 128 6 104Z", "#1f4e79") + D("M18 138H223", s="#c0392b", w=6) + D("M150 122h48", s="#fffdf6", w=3) + C(26, 116, 2.8, "#fffdf6") + C(38, 116, 2.8, "#fffdf6") + C(50, 116, 2.8, "#fffdf6"))


WRENCH = D("M-38 13L8-4L12 6L-34 24C-42 27-46 16-38 13Z", "#fffdf6", "#a9a08c", 1.6) + C(18, -2, 14.5, "#fffdf6", 'stroke="#a9a08c" stroke-width="1.6"') + D("M18-10L25-6V2L18 6L11 2V-6Z", "#7f8b96") + D("M-32 18L4 5", s="#d9d0bb", w=2.4)


def wrench():
    """On the Space Station: the plan came by e-mail, the printer made the wrench, and it floats."""
    mail = R(-13, -9, 26, 18, "#fffdf6", 2, 'stroke="#c8281c" stroke-width="2.2"') + D("M-12-8L0 3L12-8", s="#c8281c", w=2.2)
    return (R(0, 0, 240, 170, "#c9d6df") + D("M0 34H240M0 136H240M80 0V34M160 0V34M60 136V170M140 136V170", s="#a9bac6", w=2.4) + R(0, 146, 240, 24, "#b3c3ce") + C(46, 50, 37, "#7e92a1") + C(46, 50, 31, "#141a3a") + STARS(((28, 34, 1), (62, 30, 1.2), (34, 70, 1))) + g(50, 58, 1.05, EARTH)
            + D("M66 40C96 12 150 10 186 60", s="#c8281c", w=3, more='stroke-dasharray="1 7"') + g(126, 22, 1, turn(8, mail))
            + R(160, 68, 72, 78, "#33424f", 6) + R(168, 78, 56, 42, "#ffd98a", 3) + D("M196 78V92", s="#5d6873", w=7) + D("M192 92H200L196 99Z", "#5d6873") + D("M178 116H214M178 111.5H214M181 107H206M184 102.5H203", s="#fffdf6", w=4) + D("M168 120H224", s="#33424f", w=4) + C(176, 133, 4, "#35c46a") + D("M188 133H222", s="#8fa3b5", w=4)
            + g(58, 150, 1.36, turn(16, person("#2f6f8f", "#e2b48c", "#8a6a3c", legs="#b9a27c", arms="M-9-37L-20-26M9-37L24-50"))) + g(122, 86, 1.12, WRENCH) + D("M104 58l-4-10M130 54l2-10M152 64l8-7", s="#fffdf6", w=3.2))


STEPS["rice"] = port()
NOW = {"street": OSAKA_STREET, "deal": deal(), "desk": desk(), "disk": handover(), "ship": selfship(), "wrench": wrench()}

# land from rough corner points (degrees), no borders
LAND = [
    [(-124, 69), (-95, 72), (-80, 64), (-65, 58), (-55, 51), (-66, 44), (-76, 36), (-81, 26), (-90, 30), (-97, 26), (-96, 19), (-88, 21), (-84, 11), (-79, 9), (-92, 15), (-106, 21), (-117, 33), (-124, 42)],
    [(-78, 8), (-62, 10), (-50, 1), (-35, -7), (-40, -21), (-49, -28), (-58, -37), (-66, -46), (-69, -54), (-74, -48), (-71, -30), (-71, -18), (-80, -5)],
    [(-9, 43), (-1, 46), (4, 51), (10, 55), (12, 65), (25, 71), (45, 67), (70, 72), (105, 76), (140, 72), (175, 68), (160, 58), (142, 54), (132, 43), (122, 39), (121, 30), (110, 21), (107, 11), (100, 13), (103, 3), (98, 9), (93, 21), (86, 20), (80, 13), (77, 8), (73, 18), (67, 25), (57, 26), (50, 29), (56, 24), (58, 18), (45, 13), (35, 28), (34, 36), (27, 38), (22, 38), (18, 41), (13, 45), (17, 39), (9, 44), (0, 39), (-5, 36), (-9, 38)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (37, 20), (43, 12), (51, 11), (41, -2), (40, -14), (34, -24), (27, -34), (18, -34), (12, -18), (9, -1), (5, 5), (-8, 5), (-17, 14), (-13, 27)],
    [(114, -22), (130, -12), (142, -11), (153, -27), (146, -38), (131, -32), (116, -34)], [(96, 5), (105, -5), (103, -4), (97, 2)], [(109, 1), (117, 6), (116, -3), (111, -3)], [(106, -6), (114, -7), (113, -9), (106, -8)],
    [(-5, 50), (1, 52), (-3, 58), (-6, 56)], [(44, -24), (50, -15), (47, -25)], [(131, 32), (140, 36), (142, 43), (138, 37)], [(120, 18), (125, 10), (122, 10)], [(119, -4), (124, 1), (121, -5)], [(127, 2), (129, 0), (128, -1)], [(-50, 60), (-22, 70), (-30, 82), (-60, 80), (-55, 68)],
]


class Chart:
    """A map: degrees in, places on the drawing out."""
    def __init__(self, x0, y0, k):
        self.x, self.y = lambda lon: x0 + lon * k, lambda lat: y0 - lat * k

    def at(self, p):
        return f"{self.x(p[0]):.1f} {self.y(p[1]):.1f}"

    def land(self, c, edge, w=1.6):
        """Shapes with round corners, so they look cut out of cloth."""
        mid = lambda ps: [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(ps, ps[1:] + ps[:1])]
        return D("".join(f"M{self.at(mid(ps)[-1])}" + "".join(f"Q{self.at(p)} {self.at(q)}" for p, q in zip(ps, mid(ps))) + "Z" for ps in LAND), c, edge, w)

    def bow(self, a, b, k):
        ax, ay, bx, by = self.x(a[0]), self.y(a[1]), self.x(b[0]), self.y(b[1])
        return f"M{ax:.1f} {ay:.1f}Q{(ax + bx) / 2 - (by - ay) * k:.0f} {(ay + by) / 2 + (bx - ax) * k:.0f} {bx:.1f} {by:.1f}"

    def knot(self, p, r=3.4, c="#c8281c"):
        return C(f"{self.x(p[0]):.1f}", f"{self.y(p[1]):.1f}", r, c)


red = lambda d, w=3, c="#c8281c": D(d, s=c, w=w, more='stroke-dasharray="8 5"')
UR, INDUS, LAPIS, MUZIRIS, BERENIKE, ROME, BRITAIN, TERNATE, BORNEO, MADAGASCAR = (46, 31), (68, 25), (71, 37), (76, 10), (35.5, 23.9), (12.5, 41.9), (-2.4, 55), (128, .8), (113, -2), (47.5, -18.9)
OCEAN = Chart(-74, 58, 2.5)
CART = R(-20, -22, 34, 13, "#a8703a", 2) + D("M14-14L34-18", s="#7a4a24", w=3) + C(-10, -6, 7.5, "none", 'stroke="#5a3218" stroke-width="3"') + C(6, -6, 7.5, "none", 'stroke="#5a3218" stroke-width="3"') + D("M-16-22C-16-32-4-32-3-22M-2-22C-2-31 9-31 10-22", "#e9d3a4")
PROOF = {
    "jar": (R(0, 0, 240, 140, "#f3dcae") + D("M0 44C60 34 150 52 240 40V140H0Z", "#e6c189") + D("M36 60L204 60L222 128L18 128Z", "#cfa264") + D("M36 60L204 60L200 70L41 70Z", "#b98c50") + g(92, 118, 1.06, BIGJAR) + D("M100 84L114 80L124 96L118 116L104 112Z", "#2a211e")
            + D("M108 118C124 100 150 98 184 122C160 128 126 128 108 118Z", "#2a211e") + PEPPERS([(118, 116), (126, 110), (134, 106), (142, 108), (150, 108), (158, 113), (166, 116), (174, 120), (130, 116), (140, 116), (150, 118), (160, 121), (190, 124), (196, 119), (112, 110)], 3.6) + D("M196 88L212 76", s="#7a4a24", w=6) + D("M196 88L182 92L188 102Z", "#9aa3ab")),
    "names": (R(0, 0, 240, 140, "#33261f") + D("M0 0H240V26H0Z", "#2a1f19") + R(96, 58, 48, 82, "#120d0b") + D("M88 140V50H152V140", s="#6b5140", w=8) + C(46, 88, 46, "#ffb84d", 'opacity=".22"') + C(46, 88, 27, "#ffcf7a", 'opacity=".3"')
              + D("M88 18v14M81 25h14M102 18v14l8-6M118 32c0-9 10-9 10 0M118 18h10M136 18v14M136 25c8-8 12 0 4 5M150 32V18l9 14V18", s="#ffd48a", w=2.6) + D("M0 134H240V140H0Z", "#5b4536") + g(28, 136, .86, person("#e9b949", "#7a4a30", arms="M-9-37L-14-20M9-37L18-50", legs="#7a4a30")) + D("M44 102V88", s="#8a5c1e", w=3) + D("M39 88C36 78 44 78 43 70C52 76 53 84 49 88Z", "#ff9d2e")),
    "bill": (R(0, 0, 240, 140, "#c9784a") + turn(-4, D("M22 18L112 14L116 40L112 70L117 100L112 126L24 130L20 100L25 72L19 44Z", "#efd9a2") + D("".join(f"M34 {y}q4-3.4 8 0t8 0 8 0 8 0 8 0 8 0{' 8 0' if y % 3 else ''}" for y in range(32, 118, 12)), s="#5a4327", w=1.9) + D("M28 18V128M52 17V129M82 16V127", s="#dcc184", w=1.2))
             + D("M136 112C150 60 186 34 226 30C196 48 170 74 158 118Z", "#fff8e6") + D("M150 118C164 78 194 58 230 56C204 70 184 90 176 120Z", "#f3e6c4") + D("M136 112C140 118 152 121 158 118M150 118C158 123 170 124 176 120", s="#cdb98c", w=3) + g(194, 126, 1, D("M-4-34H4V-24C15-19 15 0 5 0H-5C-15 0-15-19-4-24Z", "#3f9fb0") + R(-5, -40, 10, 7, "#7a4a24", 1.5) + D("M-8-10C-8-15-5-18-2-19", s="#c6ebee", w=2.6))
             + PEPPERS([(213, 124), (220, 119), (226, 124), (232, 120), (217, 129), (224, 131), (231, 128), (225, 114)], 3.6)),
    "fleet": (R(0, 0, 240, 140, "#168f93") + D("".join(f"M{15 + i * 18.4:.1f} {14 + j * 13.2:.1f}h12l-2.6 3.4h-6.8ZM{20.4 + i * 18.4:.1f} {12.8 + j * 13.2:.1f}v-8.4l5.4 7.4Z" for j in range(10) for i in range(12)), "#fff")),
    "coins": (R(0, 0, 240, 140, "#8f3b2c") + "".join(C(x, 57, 50, "#fffdf6") + C(x, 57, 43, "none", 'stroke="#e2d6bd" stroke-width="2"') for x in (64, 176)) + "".join(C(f"{64 + (i - (n - 1) / 2) * 7.6:.1f}", f"{57 + (j - 4) * 7.6:.1f}", 3.3, "#f4c430", 'stroke="#a8780c" stroke-width=".9"') for j, n in enumerate((6, 8, 8, 9, 8, 9, 8, 8, 6)) for i in range(n)) + C(176, 57, 1.2, "#c79a1e")
              + T(64, 130, "India", 18, "#fff") + T(176, 130, "China", 18, "#fff")),
    "borneo": (R(0, 0, 240, 140, "#2f8fa0") + OCEAN.land("#f0d9a4", "#c9a765") + red(OCEAN.bow(BORNEO, MADAGASCAR, .16), 3.4) + OCEAN.knot(BORNEO, 5) + OCEAN.knot(MADAGASCAR, 5) + T(104, 128, "Madagascar", 17, "#fff") + T(196, 92, "Borneo", 17, "#fff")),
    "price": (R(0, 0, 240, 140, "#f6e7c6") + D("M0 66H240", s="#e0c994", w=2) + g(38, 40, .52, SHIP) + R(14, 48, 212, 12, "#2f8fa0", 2) + T(150, 38, "over 1,000 miles", 17, "#1b4a55") + g(34, 112, 1, CART) + R(14, 118, 5, 12, "#c8281c", 1) + T(150, 112, "about 30 miles", 17, "#8f1d12")),
    "jong": (R(0, 0, 240, 140, "#6b4a35") + turn(-3, R(26, 12, 178, 120, "#fbf1da", 2) + D("M40 28q5-4 9 0t9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0M40 40q5-4 9 0t9 0 9 0 9 0 9 0 9 0 9 0 9 0 9 0", s="#5a4638", w=1.8) + g(98, 116, .52, jong("#d98a4a", "#9a4f1e")) + g(180, 118, .5, CARAVEL) + D("M38 122H194", s="#5a4638", w=1.6)) + D("M236 14C214 30 206 58 200 86L206 88C216 64 232 48 236 14Z", "#fff") + D("M202 88L197 104", s="#2b2522", w=2.6) + C(196, 108, 1.8, INK)),
    "crew": (R(0, 0, 240, 140, "#bfe0ea") + R(0, 118, 240, 22, "#1c5f8a") + "".join(C(x, 13, 4, c) + D(f"M{x - 5} 26C{x - 5} 17 {x + 5} 17 {x + 5} 26Z", k) for i in range(25) for x, c, k in [(12 + i * 9, "#8a5a3c", PAINT[i % 6][0])]) + stack(24, 48, 4, 4, .56) + stack(150, 48, 3, 4, .56) + R(131, 36, 15, 64, "#fff", 1) + D("M126 38H152", s="#fff", w=6) + D("M134 45h9", s="#33424f", w=4)
             + D("M6 98H234L224 126H22Z", "#2f6b4a") + D("M14 116H228", s="#c0392b", w=5) + D("M30 134h26M96 132h30M170 135h26", s="#6fb1d6", w=2.6)),
}


# ---------- the cloth, 560 by 366: the map with India in the middle, and America on the part that was folded away ----------
def cloth():
    m = Chart(241, 246, 1.72)
    fold = m.x(-22)
    num = lambda x, y, n: C(x, y, 15, "#c8281c") + T(x, y + 8, n, 23, "#fff")
    sew = lambda p, s, what: C(f"{m.x(p[0]):.1f}", f"{m.y(p[1]):.1f}", 13, "#fffaf0", 'stroke="#d9bf8e" stroke-width="1.5"') + g(round(m.x(p[0]), 1), round(m.y(p[1]), 1), s, what)
    OSAKA, GOA, MEXICO, KENYA, GHANA, CONN = (135.5, 34.7), (73.8, 15.5), (-98, 19), (37, -1), (-1, 5), (-73, 41.5)
    many = "".join(red(d, 1.7, "#d6655a") for d in (
        m.bow(OSAKA, (172, 40), -.1), m.bow(OSAKA, (104, 1), -.3), m.bow((151, -34), OSAKA, .12), m.bow((104, 1), (80, 5), .1), m.bow((80, 5), (43, 12), .12), m.bow((-93, 29), (-9, 39), -.2), m.bow((-70, 42), (-4, 49), -.2), m.bow((-46, -24), (-10, 38), .14),
        m.bow((-46, -24), (18.5, -36), .16), m.bow((18.5, -36), (104, -2), .16), m.bow((116, -32), (72, 19), .1), m.bow((-117, 33), (-79, 9), .18), m.bow((-79, 9), (-9, 39), -.1)))
    ships = "".join(C(f"{m.x(x):.1f}", f"{m.y(y):.1f}", 4.4, "#ffe08a", 'stroke="#a8780c" stroke-width="1.2"') for x, y in ((153, 41), (128, 14), (147, 4), (93, 0), (63, 4), (-43, 45), (-30, 53), (-26, 4), (-16, -37), (62, -31), (99, -8), (-96, 14)))
    return ("".join(C(x, y, r, "#e9b949") for x, y, r in ((470, 10, 2), (500, 34, 1.6), (424, 26, 1.6), (552, 46, 1.8))) + C(534, 18, 13, "#c9ccd2") + C(530, 14, 3, "#aeb2ba") + C(538, 22, 2.2, "#aeb2ba")
            + D("".join(f"M{x} 350v11" for x in range(20, 541, 9)), s="#d9bf8e", w=3) + D("M12 58C120 52 240 60 330 55S480 59 548 54L546 352C440 346 340 354 240 349S80 353 14 350Z", "#f3e3c0") + D(f"M12 58C80 54 150 56 {fold:.0f} 57.5V348.5C140 351 60 352 14 350Z", "#fdf6e4")
            + D("".join(f"M14 {y}H546" for y in range(66, 346, 9)), s="#e7d2a6", w=1) + m.land("#7fa8a0", "#557f78") + D(f"M{fold:.0f} 57V349", s="#c9ab74", w=2.4) + R(round(fold) + 1, 57, 5, 292, "#d9bf8e", 0, 'opacity=".5"') + many
            + D(m.bow(LAPIS, UR, .2), s="#2b55b0", w=2.2, more='stroke-dasharray="5 4"') + m.knot(LAPIS, 3, "#2b55b0") + red(f"M{m.at(UR)}Q{m.at((52, 26))} {m.at((58, 25))}T{m.at(INDUS)}") + m.knot(INDUS)
            + red(f"M{m.at(MUZIRIS)}Q{m.at((62, 9))} {m.at((46, 12))}Q{m.at((41, 15))} {m.at(BERENIKE)}Q{m.at((30, 34))} {m.at(ROME)}Q{m.at((-9, 44))} {m.at(BRITAIN)}") + "".join(map(m.knot, (MUZIRIS, BERENIKE, ROME))) + red(m.bow(TERNATE, MUZIRIS, .2)) + m.knot(TERNATE) + red(m.bow(BORNEO, MADAGASCAR, .16)) + m.knot(BORNEO) + m.knot(MADAGASCAR)
            + red(f"M{m.at(MEXICO)}C{m.at((-66, 34))} {m.at((-30, 0))} {m.at((-12, -22))}S{m.at((30, -52))} {m.at((46, -34))}S{m.at((62, 4))} {m.at(GOA)}") + m.knot(MEXICO) + red(m.bow(GHANA, CONN, -.2)) + m.knot(GHANA) + m.knot(CONN) + T(265, 221, "Broteer", 23.5, "#fff6de", 'font-style="italic"')
            + red(f"M{m.at(OSAKA)}C{m.at((168, 52))} {m.at((140, 82))} 526 34") + sew(KENYA, .82, STONE) + sew(UR, .74, BEAD) + sew(BRITAIN, 1, PEPPER) + sew(GOA, .68, g(0, -4, 1, CHILI)) + sew(OSAKA, .95, RICE) + ships + g(300, 26, .8, WRENCH) + D("M262 14l-9-5M262 34l-10 4M334 12l9-5", s="#c9862f", w=2.6)
            + num(m.x(37) + 30, m.y(-1) + 4, 1) + num(m.x(46) - 6, m.y(31) - 29, 2) + num(m.x(-2.4) - 5, m.y(55) - 30, 3) + num(m.x(73.8) + 30, m.y(15.5) + 2, 4) + num(m.x(135.5) + 30, m.y(34.7) + 2, 5))


# ---------- the last picture and the spare chapters ----------
def record():
    rings = "".join(C(0, 0, r, "none", 'stroke="#b07f17" stroke-width="1.5"') for r in (15, 21, 27, 33))
    return (R(0, 0, 240, 170, "#101531") + STARS(((74, 24, 1.2), (108, 16, 1), (150, 28, 1.5), (196, 20, 1.1), (226, 56, 1.4), (92, 150, 1.2), (150, 156, 1), (206, 150, 1.3), (60, 108, 1.1), (224, 90, 1), (176, 52, 1))) + C(20, 22, 44, "#d9543f") + C(20, 22, 35, "#f08a55") + C(20, 22, 25, "#ffc27a")
            + D("M-4 152C36 140 40 112 78 104", s="#e0392b", w=3.2, more='stroke-dasharray="8 5"') + g(114, 94, 1, turn(-12, C(0, 0, 40, "#f4c430") + rings + C(0, 0, 8, "#fff4c9") + C(0, 0, 2.2, "#b07f17") + D("M-26-26A37 37 0 0 1 4-37", s="#fff4c9", w=3)))
            + D("M250 142C224 140 206 130 192 116", s="#58a897", w=24) + C(188, 110, 15, "#58a897") + D("M182 100L160 86M176 109L152 106M182 119L160 126", s="#58a897", w=9.5) + D("M250 150C230 150 212 142 200 132", s="#3f8576", w=5))


def beach(w, h, shore, on_it):
    """Sky, sea with a line of foam, sand. Everything else on top."""
    return (R(0, 0, w, h, "#bfe3ea") + C(w * .8, h * .14, w * .055, "#fff2c4") + R(0, shore - h * .24, w, h * .3, "#3f9fb0") + D(f"M0 {shore - h * .13:.0f}Q{w * .2:.0f} {shore - h * .15:.0f} {w * .38:.0f} {shore - h * .13:.0f}M{w * .55:.0f} {shore - h * .17:.0f}H{w * .8:.0f}", s="#8fd0d6", w=2.5)
            + D(f"M0 {shore}C{w * .25:.0f} {shore - 12} {w * .5:.0f} {shore + 10} {w} {shore - 8}V{h}H0Z", "#fffaf0") + D(f"M0 {shore + 6}C{w * .25:.0f} {shore - 6} {w * .5:.0f} {shore + 16} {w} {shore - 2}V{h}H0Z", "#efd29a") + on_it)


PALM = D("M0 0C4-22 2-40 8-58", s="#8a5a33", w=5) + D("M8-58C-6-70-20-64-26-52C-14-58-4-58 8-58C2-74-10-80-20-78C-6-74 2-68 8-58C12-74 24-78 34-72C22-70 14-66 8-58C22-64 34-58 38-46C28-54 18-58 8-58Z", "#3f7d4a")
HEN = lambda c="#fff": D("M-3 0V-5M3 0V-5", s="#e0962f", w=1.8) + D("M-14-18C-12-12-8-12-4-13C2-14 5-20 8-20C12-18 10-4 0-4C-8-4-13-9-14-18Z", c, "#cdbfae", 1) + C(8, -19, 4, c) + D("M6-23q1-4 2.4-1q1.6-3 2.4 1Z", "#d8321f") + D("M12-19l4 1.4-4 1.2Z", "#e0962f") + C(9, -20, .9, INK)
PIG = D("M-9 0V-6M9 0V-6", s="#d98a88", w=4) + E(0, -11, 16, 9, "#f2aeaa") + C(15, -14, 7, "#f2aeaa") + E(21, -13, 2.6, 3.4, "#d98a88") + D("M11-20l2-5 4 4Z", "#d98a88") + C(16, -16, 1, INK) + D("M-16-12c-5-1-5-6-2-5", s="#d98a88", w=2)
NUTS = "".join(C(x, y, 5.4, "#6b4526", 'stroke="#4a2e18" stroke-width="1"') for x, y in ((-12, -5), (-1, -5), (10, -5), (-6, -14), (5, -14), (0, -23)))
SAILOR = lambda c: person(c, "#c98f63", hat=D("M-9-57C-6-68 6-68 9-57Z", "#f6ead0"))
SPARE = {
    "beach": beach(240, 170, 98, g(186, 84, .5, SHIP) + g(28, 146, .95, POT + g(34, 2, 1, JAR) + g(74, 1, 1, CLOTHS)) + g(150, 138, .82, SAILOR("#2f6f8f")) + g(180, 128, .76, SAILOR("#c0392b")) + D("M124 152q4-2 7 1M136 146q4-2 7 1", s="#c9a765", w=3)),
    "singer": beach(240, 170, 96, g(24, 118, 1.15, PALM) + g(212, 112, .95, PALM, -1) + g(196, 138, 1.05, NUTS) + g(120, 142, 1.24, person("#b8324a", "#e8b893", "#5a3218", arms="M-9-37L-26-46M9-37L26-46", skirt=True) + C(0, -65, 4.4, "#5a3218") + E(0, -49.5, 2.2, 2.8, "#7a1f2c"))
                    + D("M152 54v-14l12-3v13M172 42v-11l9-2v10", s="#33261f", w=2.4) + E(149, 54, 3.8, 2.8, "#33261f") + E(161, 50, 3.8, 2.8, "#33261f") + E(169.4, 42, 3.2, 2.4, "#33261f") + E(178.4, 39, 3.2, 2.4, "#33261f") + g(52, 152, 1.05, PIG)
                    + g(86, 160, .95, HEN()) + g(108, 164, .9, HEN("#d9924a"), -1) + g(134, 160, .95, HEN()) + g(158, 165, .92, HEN("#8a5a3c"), -1) + g(182, 160, .95, HEN("#d9924a")) + g(210, 163, .92, HEN(), -1) + g(24, 163, .92, HEN("#d9924a"))),
    "box": (R(0, 0, 240, 170, "#cfe6ea") + C(30, 30, 13, "#fff2c4") + R(104, 128, 136, 42, "#1c5f8a") + stack(140, 89, 4, 2, .56) + D("M122 113H246L240 144H136Z", "#2f6b4a") + D("M130 133H244", s="#c0392b", w=5) + D("M126 152h26M176 157h30M214 150h18", s="#6fb1d6", w=2.6)
            + R(0, 128, 114, 42, "#c2b196") + D("M0 128H114", s="#94846b", w=4) + D("M90 126V30M108 126V30", s="#e07b39", w=5) + D("M90 110L108 90L90 70L108 50L90 30", s="#e07b39", w=2.4) + D("M99 28V11L38 28M99 11L206 28", s="#b85a1c", w=2.2) + D("M34 30H212", s="#e07b39", w=6)
            + D("M152 33V48M152 48L135 58M152 48L169 58", s="#33424f", w=2) + g(129, 58, 1, steel("#c8281c", "#8c2419")) + D("M8 120V100Q8 95 13 95H26V120Z", "#2f6f8f") + R(11, 99, 11, 9, "#e2f4f7", 1) + R(24, 112, 58, 6, "#33424f", 1) + "".join(C(x, 122, 5.6, "#2b2522") + C(x, 122, 2, "#c2b196") for x in (18, 60, 74))),
    "salt": R(0, 0, 240, 170, "#f6d18c") + D("M0 138C70 126 160 142 240 130V170H0Z", "#dfa653") + D("M120 146V44M84 146H156", s="#6b3d1c", w=6) + D("M52 62L188 50", s="#6b3d1c", w=5) + C(120, 46, 6, "#c0392b") + D("M52 62L28 100M52 62L76 100M188 50L164 88M188 50L212 88", s="#6b3d1c", w=1.8) + D("M22 100H82C76 114 28 114 22 100ZM158 88H218C212 102 164 102 158 88Z", "#8a5230")
            + R(32, 84, 40, 9, "#fff", 2, 'stroke="#c9d3da" stroke-width="1.4"') + R(36, 74, 34, 9, "#f4f8fa", 2, 'stroke="#c9d3da" stroke-width="1.4"') + R(33, 92, 40, 8, "#f4f8fa", 2, 'stroke="#c9d3da" stroke-width="1.4"') + g(188, 90, 1.35, GOLD),
    "oil": (R(0, 0, 240, 170, "#f2c79a") + "".join(R(x, 34, 50, 78, "#e9edf0") + E(x + 25, 112, 25, 6, "#c9d3da") + E(x + 25, 34, 25, 7, "#2b2522") + D(f"M{x + 8} 36v{d}M{x + 40} 37v{d + 8}", s="#2b2522", w=5) + D(f"M{x + 25} 62C{x + 17} 74 {x + 18} 84 {x + 25} 84S{x + 33} 74 {x + 25} 62Z", "#2b2522") for x, d in ((8, 14), (66, 8), (124, 16), (182, 10)))
            + R(0, 116, 240, 54, "#b98a5e") + g(44, 162, 1.2, person("#33424f", "#c98f63", arms="M-9-37L-14-56M9-37L18-54")) + g(120, 166, 1.2, person("#7b3f4f", "#6b4027", arms="M-9-37L-18-56M9-37L18-56", skirt=True)) + g(196, 162, 1.2, person("#2f6f8f", "#e2b48c", "#5a3a22", arms="M-9-37L-18-54M9-37L14-56"))
            + D("M70 96C84 72 100 74 110 84", s="#c8281c", w=2.6, more='stroke-dasharray="1 7"') + g(132, 74, 1, turn(14, R(-15, -11, 30, 24, "#fffdf6", 2, 'stroke="#c8281c" stroke-width="2"') + T(0, 6, "OIL", 14, "#2b2522"))) + D("M118 56q4-5 0-10M130 52q4-5 0-10M142 54q4-5 0-10", s="#d8321f", w=2.8)),
    "fish": (R(0, 0, 240, 170, "#ffe3b0") + C(202, 26, 14, "#fff6d8") + D("M0 62C60 52 160 60 240 50V84H0Z", "#e6c189") + g(20, 66, .72, PALM) + g(222, 60, .62, PALM, -1) + "".join(g(x, 72, .56, person(c, "#7a4a30", arms="M-9-37L-17-56M9-37L17-56", legs="#fff6e0")) + D(f"M{x + 12} 72q6 5 12 0l2-7h-16Z", "#a8703a") for x, c in ((124, "#c0392b"), (156, "#2f6f8f"), (188, "#4f8a5b")))
             + R(0, 78, 240, 92, "#2f9aa6") + D("M20 92h22M190 96h26M140 90h16M8 150h20M206 152h24M60 160h30M150 162h26", s="#9fdde0", w=2.8) + D("M36 112C70 126 160 126 210 106C202 140 176 150 126 150C76 150 48 142 36 112Z", "#c8562f") + D("M42 122C80 136 160 136 204 118", s="#ffd23f", w=4)
             + "".join(g(x, y, .62, turn(a, FISH)) for x, y, a in ((120, 116, 8), (142, 118, -10), (164, 115, 6), (184, 110, -14), (131, 108, -6), (153, 108, 12), (173, 104, -4), (143, 100, 4), (162, 97, -8)))
             + g(84, 124, 1.26, person("#fffdf6", "#7a4a30", "#17100c", legs="#4f6fb0", arms="M-9-37L-17-24M9-37L16-44L9-53")) + R(92, 50, 6, 13, "#17242e", 1.5) + D("M104 48q6 5 0 12M111 43q10 9 0 22", s="#c8281c", w=2.8)),
}
