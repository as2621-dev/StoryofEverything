"""The drawings on the outline page of The Map, plain SVG. Colours are in pictures.css."""
from math import cos, pi, radians, sin
from random import Random

n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
place = lambda x, y, s, what: f'<g transform="translate({n(x)} {n(y)}) scale({s})">{what}</g>'
dots = lambda ps, cls, style="": '<path d="' + "".join(f"M{n(x)} {n(y)}h0" for x, y in ps) + f'" class="{cls}"{style}/>'

# ---------- the clay map, 400 by 340 ----------
CX, CY = 200, 186
ANG = [-90, -18, 54, 126, 198]
at = lambda a, r: (CX + r * cos(radians(a)), CY + r * sin(radians(a)))
ASK = [(228, 92, "How big is it?"), (286, 208, "How do you|flatten it?"), (286, 272, "How far|exactly?"), (50, 272, "Under|the sea?"), (18, 208, "How far are|the stars?")]
SMALL = .76  # with the questions around it the map is drawn smaller
wedge = lambda x, y: f'<path d="M{x} {y}l7 3l-7 3zM{x + 6} {y + 3}h9" class="cutthin"/>'
ICON = [  # what fills each triangle once a chapter is done
    '<circle r="12" class="sun"/><path d="M0 12V30" class="stick"/>',
    '<circle r="14" class="flesh"/><path d="M0-13V13M-12-6L12 6M-12 6L12-6" class="seg"/>',
    '<path d="M-7 14V-2H7V14Z" class="stone"/><path d="M-9-2L0-18L9-2Z" class="roof"/>',
    '<path d="M-20 10L-10-8L-4-3L0 8L4-3L10-8L20 10Z" class="ridge"/>',
    '<path d="M0-15L4-4L15 0L4 4L0 15L-4 4L-15 0L-4-4Z" class="star"/>']
FILL = ["#ffd873", "#fff1d6", "#8cbf5f", "#2f86ad", "#0e1430"]


def clay(done=0, ask=True):
    tri, nums, k0 = "", "", SMALL if ask else 1
    for i, a in enumerate(ANG):
        (x1, y1), (x2, y2), (tx, ty), (mx, my) = at(a - 21, 97), at(a + 21, 97), at(a, 152), at(a, 112)
        full = i < done
        tri += f'<path d="M{n(x1)} {n(y1)}L{n(tx)} {n(ty)}L{n(x2)} {n(y2)}Z" class="tri{" on" if full else ""}"' + (f' style="fill:{FILL[i]}"' if full else "") + "/>"
        if full:
            tri += place(mx, my, .72, ICON[i])
        elif ask:
            mx, my = CX + (mx - CX) * k0, CY + (my - CY) * k0
            nums += f'<circle cx="{n(mx)}" cy="{n(my)}" r="11.5" class="numdot"/><text x="{n(mx)}" y="{n(my + 6.3)}" text-anchor="middle" class="num">{i + 1}</text>'
    text = "".join(f'<text x="{x}" y="{y + 19 * k}" class="lab">{t}</text>' for x, y, s in ASK for k, t in enumerate(s.split("|"))) if ask else ""
    towns = "".join(f'<circle cx="{x}" cy="{y}" r="6" class="cut"/>' for x, y in [(152, 160), (246, 158), (250, 196), (150, 204), (238, 226), (166, 236)])
    marks = "".join(wedge(x, y) for x, y in [(40, 24), (66, 24), (92, 24), (118, 24), (40, 44), (66, 44), (92, 44), (118, 44), (40, 64), (66, 64), (92, 64)])
    return ('<path d="M10 0H390C396 60 392 130 396 200C398 262 392 306 372 330C300 344 110 342 30 332C8 300 4 240 6 180C8 110 4 60 10 0Z" class="clay"/><path d="M372 330C392 306 398 262 396 200C392 130 396 60 390 0H380C384 80 382 150 384 210C384 262 380 300 360 322C300 334 110 332 24 322L30 332C110 342 300 344 372 330Z" class="clay2"/>'
            + marks + f'<g transform="translate({n(CX * (1 - k0))} {n(CY * (1 - k0))}) scale({k0})"><circle cx="{CX}" cy="{CY}" r="82" class="sea1"/><circle cx="{CX}" cy="{CY}" r="74" class="cut"/><circle cx="{CX}" cy="{CY}" r="90" class="cut"/>'
            + '<path d="M192 116C186 150 194 200 190 250M208 116C204 150 212 200 206 250" class="cut"/><path d="M168 138H232V158H168Z" class="tri"/><path d="M176 144l7 4l-7 4M190 148h26" class="cutthin"/>' + towns + tri + "</g>" + nums + text)


# ---------- the map of the stars, any size ----------
def stars(w, h, count, seed=4, tilt=-.32, band=True):
    r = Random(seed)
    far, near, warm, blue = [], [], [], []
    for i in range(count):
        x = r.uniform(4, w - 4)
        y = h / 2 + (x - w / 2) * tilt + r.gauss(0, h * .13) if band and r.random() < .72 else r.uniform(4, h - 4)
        if 3 < y < h - 3:
            (far if i % 6 else r.choice([near, warm, blue])).append((x, y))
    glow = f'<g transform="rotate({n(tilt * 52)} {w / 2} {h / 2})"><ellipse cx="{w / 2}" cy="{h / 2}" rx="{n(w * .6)}" ry="{n(h * .2)}" class="glow"/><ellipse cx="{w / 2}" cy="{h / 2}" rx="{n(w * .3)}" ry="{n(h * .13)}" class="glow"/></g>' if band else ""
    return f'<path d="M0 0H{w}V{h}H0Z" class="night"/>' + glow + dots(far, "stars s1") + dots(near, "stars s2") + dots(warm, "stars s2 warm") + dots(blue, "stars s2 blue2")


# ---------- the largest map: two fans of galaxies, and we are where they meet ----------
def universe(w=240, h=170):
    r, cx, cy, big = Random(9), w / 2, h / 2, h * .46
    col = {"#a9cdfb": [], "#ffd9a0": [], "#f49ac1": []}
    for i in range(760):
        d, a = big * r.random() ** .55, radians(r.choice([-90, 90]) + r.uniform(-58, 58))
        if r.random() < .5:
            d = round(d / 5.5) * 5.5 + r.gauss(0, 1)
        if 7 < d < big:
            col[list(col)[min(2, int(d / big * 3))]].append((cx + d * cos(a), cy + d * sin(a)))
    return (f'<path d="M0 0H{w}V{h}H0Z" class="black"/>' + "".join(dots(p, "fan", f' style="stroke:{c}"') for c, p in col.items())
            + f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(big + 2)}" class="ringline"/><circle cx="{n(cx)}" cy="{n(cy)}" r="4.5" class="you"/><text x="{n(cx + 10)}" y="{n(cy + 5)}" class="youtext">us</text>')


HAND = '<path d="M96 170C92 140 104 116 120 106L74 66C68 58 76 50 84 56L134 92C150 90 170 98 178 114C186 134 186 152 184 170Z" class="skin"/><path d="M118 108L138 124M128 100L150 116" class="cutthin"/>'
OPENING = [
    '<path d="M0 0H240V170H0Z" class="room"/><path d="M0 120H240V170H0Z" class="desk"/><path d="M34 44C60 34 118 34 138 44C146 80 144 118 134 136C104 146 62 146 38 136C28 110 28 74 34 44Z" class="clay"/><circle cx="86" cy="98" r="28" class="cut"/>' + wedge(50, 50) + wedge(74, 50) + wedge(98, 50)
    + '<path d="M106 78L196 10" class="stick"/><g transform="translate(76 -4) scale(.95)">' + HAND + "</g>",
    place(-6, -20, .63, clay(ask=False)),
    '<path d="M0 0H240V170H0Z" class="clay"/><path d="M-10 170C40 110 200 110 250 170" class="sea1"/><path d="M-10 158C40 98 200 98 250 158M0 178C50 124 190 124 240 178" class="cut"/><path d="M62 112L120 14L178 112C140 104 100 104 62 112Z" class="night"/><path d="M62 112L120 14L178 112" class="cut"/>',
    stars(240, 170, 620) + '<circle cx="120" cy="97" r="52" class="ringline"/>',
]


def man(x, y, coat, s=1, flip=1, arm="M6-30L26-40"):
    return (f'<g transform="translate({x} {y}) scale({s * flip} {s})"><path d="M-4 0V-16M5 0V-16" class="leg"/><path d="M-10-12L-8-36C-4-41 5-41 9-36L11-12Z" class="{coat}"/><path d="{arm}" class="limb"/><circle cx="1" cy="-48" r="8" class="skin"/><path d="M-8-48C-9-61 10-61 9-50C4-54-3-54-8-48Z" class="hair"/></g>')


tower = lambda x, y, s=1: place(x, y, s, '<path d="M-9 0V-34H9V0Z" class="stone"/><path d="M-12-34L0-62L12-34Z" class="roof"/><path d="M-3-20V-27H3V-20Z" class="ridge"/>')
strip = '<path d="M0 0C-13-22-13-70 0-92C13-70 13-22 0 0Z" class="peel"/>'
STEPS = {
    "shadow": '<path d="M0 0H240V170H0Z" class="sky1"/><circle cx="196" cy="24" r="17" class="sun"/><path d="M196 48V108" class="ray"/><path d="M0 104C60 92 170 98 240 90V170H0Z" class="sand"/><path d="M0 140C80 124 150 138 240 126V170H0Z" class="sand2"/>'
              '<path d="M176 112V136C176 146 216 146 216 136V112Z" class="wall"/><ellipse cx="196" cy="112" rx="20" ry="7" class="wall"/><ellipse cx="196" cy="113" rx="14" ry="4.5" class="water"/><path d="M62 128L24 138L26 143L64 131Z" class="shade"/><path d="M63 130V74" class="stick"/>' + man(108, 146, "robe", 1.1, -1, "M6-30L24-22"),
    "orange": '<path d="M0 0H240V170H0Z" class="cream"/>' + "".join(f'<g transform="translate({24 + 27 * i} 122) scale(1 1.12)">{strip}</g>' for i in range(6))
              + '<path d="M20 86C16 66 20 46 25 42C30 56 30 74 27 88ZM48 56C54 46 56 54 54 66C49 70 46 64 48 56ZM75 98C73 78 77 62 80 64C83 78 81 92 77 104ZM102 68C106 54 110 60 108 78C104 86 100 80 102 68ZM130 56C135 46 138 58 136 74C131 76 128 64 130 56ZM156 92C161 82 164 92 161 100C158 104 155 100 156 92Z" class="land"/>'
              '<circle cx="204" cy="122" r="27" class="flesh"/><path d="M204 96V148M181 109L227 135M181 135L227 109" class="seg"/>',
    "triangle": '<path d="M0 0H240V170H0Z" class="sky2"/><path d="M0 96C50 66 110 84 150 70C190 56 220 70 240 64V170H0Z" class="hill3"/><path d="M0 128C60 104 120 124 240 100V170H0Z" class="hill"/><path d="M0 152C70 136 150 150 240 138V170H0Z" class="hill2"/>'
                + tower(150, 76, .62) + tower(40, 150) + tower(206, 146, .92) + '<path d="M40 90L150 40L206 91Z" class="sight"/>' + man(84, 164, "coat", .82, 1, "M6-30L22-44"),
    "echo": '<path d="M0 0H240V26H0Z" class="sky2"/><path d="M0 26H240V170H0Z" class="sea"/><path d="M0 92H240V170H0Z" class="deep"/><path d="M0 158L34 140L58 126L82 104L100 88L112 92L124 134L136 92L148 86L168 106L190 124L214 142L240 156V170H0Z" class="ridge"/>'
            '<path d="M88 24H160L150 38H98Z" class="hull"/><path d="M108 24V12H138V24ZM118 12V3H126V12" class="hull"/><path d="M112 52q12 9 24 0M106 66q18 13 36 0M100 80q24 17 48 0" class="ping"/><path d="M124 102V120M124 120l-5-6M124 120l5-6" class="ping"/>',
    "blink": stars(240, 170, 90, 12, band=False) + '<ellipse cx="120" cy="140" rx="84" ry="18" class="orbit"/><path d="M36 140L120 24L204 140" class="look"/><circle cx="120" cy="140" r="12" class="sun2"/><circle cx="36" cy="140" r="9" class="earth"/><circle cx="204" cy="140" r="9" class="earth"/><path d="M120 6L124 20L138 24L124 28L120 42L116 28L102 24L116 20Z" class="star"/>',
}
SPARE = {
    "sticks": '<path d="M0 0H240V170H0Z" class="pac"/><path d="M34 30L206 140M34 140L206 30M34 85H206M120 18V152M44 30C90 70 150 70 196 30M44 140C90 100 150 100 196 140" class="frond"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" class="shell"/>' for x, y in [(120, 85), (70, 53), (170, 53), (76, 113), (164, 113), (120, 40), (196, 85)]),
    "tube": '<path d="M0 0H240V170H0Z" class="white"/><path d="M16 60H90L130 100H224" class="line" style="stroke:#d8371f"/><path d="M60 16V84L100 124V154" class="line" style="stroke:#1d5fa8"/><path d="M16 124H150L190 84V16" class="line" style="stroke:#2c8a4b"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" class="stop"/>' for x, y in [(60, 60), (100, 124), (174, 100), (190, 50), (30, 60), (208, 100), (40, 124)]),
    "island": '<path d="M0 0H240V60H0Z" class="sky2"/><path d="M0 60H240V170H0Z" class="sea"/><path d="M26 98C50 72 90 80 120 74C160 68 206 80 216 100C196 128 60 130 26 98Z" class="ghost"/><path d="M84 92H164L150 112H96Z" class="hull"/><path d="M106 92V76H140V92ZM118 76V62H126V76" class="hull"/><path d="M40 142q12-8 24 0t24 0M140 150q12-8 24 0t24 0" class="pen"/>',
    "plaque": stars(240, 170, 110, 21, band=False) + '<g transform="rotate(-7 120 85)"><path d="M46 34H194V136H46Z" class="gold"/>' + "".join(f'<path d="M104 85L{n(104 + l * cos(a))} {n(85 + l * .62 * sin(a))}" class="etch"/>' for a, l in zip([i * 2 * pi / 14 + .2 for i in range(14)], [40, 52, 34, 50, 44, 38, 54, 48, 30, 52, 42, 50, 36, 80])) + '<circle cx="104" cy="85" r="4" class="you"/></g>',
}
