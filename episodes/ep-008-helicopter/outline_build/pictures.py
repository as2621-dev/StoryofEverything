"""The drawings on the outline page: Leonardo's page at the start and at the end of the film, Mars, the opening in four
pictures, one picture for every chapter and every spare chapter, and the last picture on Titan. Plain SVG, the colours are in pictures.css."""
from math import cos, pi, sin

n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
pts = lambda ps: " ".join(f"{n(x)},{n(y)}" for x, y in ps)
place = lambda x, y, s, what: f'<g transform="translate({n(x)} {n(y)}) scale({s})">{what}</g>'


# ---------- Leonardo's screw: a sail that winds up around a pole, seen from a little above ----------
def screw(cx, base, big, small, rise, turns=1.75, start=.62, steps=18, k=.3):
    """The sail in strips. Each strip goes from the pole to the edge. Strips behind the pole are drawn first, the pole grows with them."""
    out, edge, last = [], [], base
    count = round(turns * steps)
    angle = lambda i: 2 * pi * (start + i / steps)
    r = lambda i: big + (small - big) * (i / count) ** 1.25
    h = lambda i: rise * i / count
    tip = lambda i: (cx + r(i) * cos(angle(i)), base - h(i) + k * r(i) * sin(angle(i)))
    for i in range(count):
        a, b, mid = tip(i), tip(i + 1), (angle(i) + angle(i + 1)) / 2
        back, tone = sin(mid) < 0, .5 + .5 * cos(mid - .6)  # the light comes from the right and the front
        strip = pts([(cx, base - h(i)), a, b, (cx, base - h(i + 1))])
        sail = f'<polygon points="{strip}" class="sail"/><polygon points="{strip}" class="dim" style="opacity:{n(.42 * (1 - tone) + (.12 if back else 0))}"/>'
        line = f'<path d="M{n(cx)} {n(base - h(i))}L{n(a[0])} {n(a[1])}" class="rib"/><path d="M{n(a[0])} {n(a[1])}L{n(b[0])} {n(b[1])}" class="rim"/>'
        pole = f'<path d="M{n(cx)} {n(last + 1)}V{n(base - h(i + 1))}" class="pole" style="stroke-width:5"/>'
        out += [sail, line, pole] if back else [pole, sail, line]
        last = base - h(i + 1)
        edge.append(a)
    return "".join(out), edge, last


PAPER_SCREW = f'<g class="small-one"><path d="M0 4V54" class="spring"/>{screw(0, 0, 100, 34, 96)[0]}</g>'  # 200 wide, its foot at 0,0


def man(x, y, flip=1, coat="#8a5a33"):
    """Somebody who leans into a bar and pushes."""
    return (f'<g transform="translate({n(x)} {n(y)}) scale({flip} 1)"><path d="M-9 0L-4-15L1-17L4-15L7 0" class="leg"/><path d="M-8-34C-4-38 3-38 6-34L5-14H-5Z" fill="{coat}" class="ink"/>'
            f'<path d="M4-31L19-30M3-27L19-26" class="arm"/><circle cx="1" cy="-43" r="6" class="face"/><path d="M-6-44C-6-52 7-53 8-45L-6-43Z" fill="#a3402a" class="ink"/></g>')


# ---------- Leonardo's page, 400 by 340 ----------
CX, DECK = 188, 258


def sheet():
    """The paper with his drawing on it."""
    sail, edge, top = screw(CX, 192, 108, 38, 116)
    writing = "".join(f'<path d="M{x} {yy}' + "".join(f"q{2.2 + (i * 7 + yy) % 3} -{3 + (i * 5 + yy) % 4} {4.4 + (i * 3) % 3} 0" for i in range(m)) + '" class="pen"/>'
                      for x, yy, m in [(30, 32, 15), (30, 43, 14), (30, 54, 9)])
    ropes = "".join(f'<path d="M{n(edge[i][0])} {n(edge[i][1])}L{n(CX + 88 * cos(a))} {n(DECK + 25 * sin(a))}" class="rope"/>' for i, a in ((1, 2.4), (4, 1.6), (7, .8), (29, 3.4)))
    legs = f'<path d="M{CX} 202L{CX - 70} {DECK + 8}M{CX} 202L{CX + 70} {DECK + 8}M{CX} 202L{CX - 28} {DECK + 21}M{CX} 202L{CX + 32} {DECK + 21}" class="beam"/>'
    half = lambda x: 30 * (1 - (x / 98) ** 2) ** .5
    deck = (f'<ellipse cx="{CX}" cy="{DECK + 9}" rx="98" ry="30" class="deck2"/><ellipse cx="{CX}" cy="{DECK}" rx="98" ry="30" class="deck"/>'
            + "".join(f'<path d="M{CX + x} {n(DECK - half(x))}V{n(DECK + half(x))}" class="plank"/>' for x in range(-85, 86, 17)))
    return (f'<path d="M8 12L118 7L247 11L392 6L395 118L391 236L394 336L260 332L131 337L6 333L9 214L5 104Z" class="paper"/><path d="M6 333L9 214L5 104L8 12L18 11L15 110L19 220L15 333Z" class="fold"/>{writing}'
            f'{deck}{legs}{ropes}<path d="M{CX} {DECK + 4}V192" class="pole" style="stroke-width:7"/><path d="M{CX - 80} {DECK - 20}L{CX + 80} {DECK - 8}" class="bar"/>'
            f'{man(CX - 66, DECK + 14)}{man(CX + 68, DECK + 18, -1, "#5e7a55")}{sail}<path d="M{CX} {n(top + 2)}V{n(top - 12)}" class="pole" style="stroke-width:4"/>')


ring = lambda x, y, rx, ry, turn=0: (f'<path d="M{x - rx} {y + 3}C{x - rx - 3} {y - ry * 1.25:.0f} {x + rx} {y - ry * 1.35:.0f} {x + rx} {y - 1}C{x + rx + 1} {y + ry * 1.3:.0f} {x - rx + 4} {y + ry * 1.35:.0f} {x - rx - 3} {y - 5}" class="mark" transform="rotate({turn} {x} {y})"/>')
PLANET = '<circle cx="322" cy="90" r="17" class="mark"/><path d="M309 84q9 5 18 0M312 99q8-5 19 1" class="mark" style="stroke-width:2"/>'
# 1 the sail, 2 a man who pushes, 3 a rope, 4 the other man, 5 a small planet in the free corner
RINGS = [ring(140, 146, 62, 42, -8), ring(CX - 55, DECK - 14, 26, 27), ring(283, 196, 15, 19), ring(CX + 68, DECK - 9, 24, 32), PLANET]
LEAD = '<path d="M236 285L214 305" class="mark" style="stroke-width:2.4"/>'
dot = lambda x, y, num: f'<circle cx="{x}" cy="{y}" r="11" class="dot"/><text x="{x}" y="{y + 6}" text-anchor="middle" class="num">{num}</text>'


def page():
    """The page as the film begins: five red circles, each with its question."""
    tag = lambda x, y, num, text: dot(x, y, num) + "".join(f'<text x="{x + 16}" y="{y + 5 + 17 * i}" class="why">{t}</text>' for i, t in enumerate(text.split("|")))
    return (sheet() + "".join(RINGS) + LEAD + tag(32, 80, 1, "Can it|fly at all?") + tag(24, 194, 2, "Can it|carry us?") + tag(309, 184, 3, "Can it|help us?")
            + tag(196, 315, 4, "Can it fly without us?") + tag(240, 30, 5, "Can it fly on|another planet?"))


# ---------- the machines, each with its feet near 0,0 ----------
def kid(coat, flip=1):
    """A child from behind who looks up with both arms in the air."""
    return (f'<g transform="scale({flip} 1)"><path d="M-6 0V-20M6 0V-20" class="limb"/><path d="M-11-18L-9-42C-6-47 6-47 9-42L11-18Z" fill="{coat}"/><path d="M-8-40L-19-60M8-40L17-62" class="sleeve" style="stroke:{coat}"/>'
            f'<circle cx="-20" cy="-63" r="3.6" class="skin"/><circle cx="18" cy="-65" r="3.6" class="skin"/><circle cx="0" cy="-54" r="9" class="skin"/><path d="M-9-53C-11-68 11-68 9-53C4-49-4-49-9-53Z" class="hair"/></g>')


leaf = lambda yy, d: f'<path d="M0 {yy}C-9 {yy - 9 * d}-27 {yy - 8 * d}-34 {yy + 1}C-24 {yy + 6 * d}-9 {yy + 5 * d} 0 {yy}C9 {yy + 9 * d} 27 {yy + 8 * d} 34 {yy - 1}C24 {yy - 6 * d} 9 {yy - 5 * d} 0 {yy}Z" class="leaf"/><path d="M-32 {yy + .6}L32 {yy - .6}" class="spine"/>'
BAT = f'<path d="M0-4V48" class="stick"/><path d="M3 4C7 14-1 20 3 28S6 38 3 43" class="rubber"/>{leaf(0, 1)}{leaf(47, -1)}'
TURN = '<path d="M-40-10q40-13 80 0M40 58q-40 12-80 0" class="turn"/>'
vane = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="38" ry="5" class="vane"/>'
FRAME = ('<path d="M-66-14H66M-66-28H66M-66-28L-44-14L-22-28L0-14L22-28L44-14L66-28M-54-28V-70M54-28V-70M-66-14V-2M66-14V-2" class="lath"/>' + vane(-54, -56) + vane(-54, -70) + vane(54, -56) + vane(54, -70)
         + '<rect x="6" y="-34" width="20" height="16" rx="2" class="motor"/><path d="M10-34v-6M16-34v-6M22-34v-6" class="lath"/><path d="M-13-18L-12-38C-9-42-3-42 0-38L1-18Z" class="suit"/><circle cx="-6" cy="-48" r="7" class="skin"/><path d="M-14-49C-14-58 2-58 2-49Z" class="hair"/><path d="M-16-49H4" class="limb" style="stroke-width:2.5"/>')
SMOKE = '<circle cx="34" cy="-46" r="4" class="puff"/><circle cx="43" cy="-54" r="5.5" class="puff"/>'
IGOR = ('<path d="M26 0H-18L-92-22M-18 0L-10-26H8L26 0M-10-26L-90-26M-34-5L-46-26M-54-11L-68-26M-74-17L-86-26M8-26L-6 0" class="pipe"/><path d="M0-26V-50" class="mast"/><ellipse cy="-51" rx="82" ry="6" class="whirl"/><path d="M-80-53L-6-52H6L80-50" class="wing2"/>'
        '<ellipse cx="-91" cy="-26" rx="5" ry="18" class="whirl"/><path d="M-91-43V-9" class="wing2"/><rect x="-22" y="-20" width="18" height="16" rx="2" class="motor"/><path d="M6-2L7-20C10-24 16-24 19-20L20-2Z" class="suit"/><path d="M18-16L29-13" class="sleeve" style="stroke:#33455c"/><circle cx="13" cy="-30" r="6.5" class="skin"/><path d="M4-32H23L20-34C19-41 8-41 7-34Z" class="hair"/>'
        '<circle cx="20" cy="6" r="6" class="tire"/><circle cx="-14" cy="6" r="6" class="tire"/>')
JET = ('<path d="M-8-9L-66-15M-8 1L-66-11M-8-9L-20 0L-32-11.5L-44-3.5L-56-14L-66-11" class="pipe2"/><path d="M-10-14C-6-24 14-24 24-11C30-3 26 8 14 8H-4C-14 8-15-4-10-14Z" class="glass2"/><path d="M-10-14C-6-24 0-24 2-23L0 8H-4C-14 8-15-4-10-14Z" class="shell"/><path d="M2-23L0 8" class="edge"/>'
       '<rect x="-30" y="-24" width="24" height="11" rx="4" class="motor2"/><path d="M-30-23L-41-26V-12L-30-14Z" class="fire"/><path d="M2-23V-34" class="mast2"/><ellipse cx="2" cy="-35" rx="66" ry="5" class="whirl2"/><path d="M-62-37L-3-35.5H7L66-33.5" class="wing3"/><ellipse cx="-67" cy="-13" rx="4" ry="13" class="whirl2"/><path d="M-67-25V-1" class="wing3"/><path d="M-4 8L-7 16M14 8L18 16M-22 16H32" class="pipe2"/>'
       '<circle cx="12" cy="-6" r="5" class="skin"/><path d="M6-8a6 6 0 0 1 12 0Z" class="fire"/><path d="M5 7L7-1H17L19 6Z" class="suit"/>')
blades = lambda y, a: f'<ellipse cy="{y}" rx="98" ry="7" class="whirl"/><path d="M-96 {y + a}L-8 {y - 1}H8L96 {y - a}L97 {y - a + 4}L8 {y + 3}H-8L-95 {y + a + 4}Z" class="wing"/>'
MARS_HELI = ('<path d="M-10 12L-46 46M10 12L46 46M-7 14L-22 42M7 14L22 42" class="strut"/><path d="M-50 46h8M42 46h8M-25 42h6M19 42h6" class="foot"/><path d="M0-6V-62" class="mast"/>' + blades(-22, 3) + blades(-41, -3)
             + '<path d="M-22-66L-14-72H24L17-66Z" class="sun"/><path d="M-22-66H17V-63.5H-22Z" class="sun2"/><path d="M0-72V-84" class="wire"/><rect x="-15" y="-8" width="30" height="26" rx="3" class="box"/><path d="M4-8H15V18H4Z" class="box2"/><circle cx="-6" cy="10" r="3.4" class="eye"/>')
shadow = lambda y: f'<ellipse cx="14" cy="{y}" rx="86" ry="9" class="cast"/><ellipse cx="14" cy="{y}" rx="22" ry="8" class="cast"/>'


HANG = '<path d="M-3-14L0-24L3-14L2 0H-2Z" class="suit"/><path d="M-2-20L-1-30M2-20L1-30" class="sleeve" style="stroke:#e8732c;stroke-width:3.4"/><circle cy="-27" r="4.6" class="skin"/><path d="M-1.500 0L-4 13M1.500 0L3 13" class="limb" style="stroke-width:3.4"/>'
RESCUE = ('<path d="M-12-10L-84-17L-86-11L-12 6Z" class="hull2"/><path d="M-18-12C-10-24 26-24 38-8C42 2 34 9 20 9H-8C-20 9-26-2-18-12Z" class="hull"/><path d="M12-20C26-20 36-12 38-6C41 2 34 8 24 8L12 7Z" class="glass2"/><path d="M12-20V8M25-17V8" class="edge"/><rect x="-10" y="-11" width="15" height="17" rx="2" class="door"/>'
          '<path d="M4-20V-31" class="mast"/><ellipse cx="4" cy="-32" rx="84" ry="6" class="whirl"/><path d="M-79-34L-2-33H10L87-31" class="wing2"/><ellipse cx="-86" cy="-15" rx="4" ry="16" class="whirl"/><path d="M-86-30V0" class="wing2"/><path d="M-12 9V15M22 9V15" class="mast"/><circle cx="-12" cy="17" r="4.500" class="tire"/><circle cx="22" cy="17" r="4.500" class="tire"/>')
LINE = lambda y: f'<path d="M-2-6V{y}" class="cable2"/>'
rotor = lambda x, y, r: f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .17:.1f}" class="whirl"/><path d="M{x - r} {y + 1}L{x + r} {y - 1}" class="wing2"/><path d="M{x} {y}v7" class="mast"/>'
QUAD = ('<path d="M-46-10L-14 0H14L46-10M-34 8L-10 3H10L34 8" class="arm2"/>' + rotor(-46, -18, 30) + rotor(46, -18, 30) + '<path d="M-17-8H17L20 4L14 10H-14L-20 4Z" class="shell2"/><circle cx="11" cy="4" r="2.600" class="lamp"/>' + rotor(-34, 0, 30) + rotor(34, 0, 30) + '<path d="M-12 10L-16 24M12 10L16 24" class="mast" style="stroke-width:2.4"/>')
BAG = '<path d="M-7 10L-4 34M7 10L4 34" class="cable2"/><path d="M-15 36C-15 32 15 32 15 36L17 58C10 62-10 62-17 58Z" class="bag"/><path d="M-6 34V24M0 34V22M6 34V24" class="tank"/>'


def page_end():
    """The same page at the end of the film: every circle crossed off, and beside it the machine that did it, in brown ink."""
    cross = lambda x, y, r: f'<path d="M{x - r} {y - r}L{x + r} {y + r}M{x + r} {y - r}L{x - r} {y + r}" class="mark"/>'
    ink = lambda x, y, s, what: f'<g class="inked">{place(x, y, s, what)}</g>'
    return (sheet() + "".join(RINGS) + cross(140, 146, 30) + cross(CX - 55, DECK - 14, 15) + cross(283, 196, 10) + cross(CX + 68, DECK - 9, 16) + cross(322, 90, 12)
            + ink(66, 80, .62, BAT) + dot(30, 94, 1) + ink(60, 236, .5, IGOR) + dot(26, 194, 2) + ink(344, 192, .46, RESCUE + LINE(56) + f'<g transform="translate(-2 84)">{HANG}</g>') + dot(312, 160, 3)
            + ink(214, 312, .5, QUAD) + dot(164, 314, 4) + ink(330, 42, .46, MARS_HELI) + dot(256, 30, 5))


# ---------- the opening in four pictures, each 240 by 170 ----------
ROOM = ('<path d="M0 0H240V170H0Z" class="room"/><path d="M22 112V52C22 26 74 26 74 52V112Z" class="dawn"/><path d="M22 112V92L34 84L46 92V80L60 72L74 82V112Z" class="town"/><path d="M48 33V112M22 74H74" class="lead"/><path d="M22 112V52C22 26 74 26 74 52V112Z" class="stone-frame"/>')
OPENING = [
    # he swings a ruler, tilted, and it takes his arm up
    ROOM + '<path d="M0 146H240V170H0Z" class="plank2"/><path d="M147 170L149 98C150 84 184 82 190 98L200 170Z" class="robe"/><path d="M150 170L153 122L160 170Z" class="robe2"/>'
    '<path d="M157 60C158 44 186 42 188 60C190 74 189 84 183 90L170 86Z" class="long-hair"/><circle cx="166" cy="64" r="13" class="skin"/><path d="M153 62L148 68L153 70Z" class="skin"/><path d="M153 71C151 86 158 97 166 97C174 95 179 84 178 72C170 77 160 76 153 71Z" class="long-hair"/><circle cx="159" cy="63" r="1.7" class="tire"/>'
    '<path d="M152 56C150 42 184 38 189 54C176 50 164 51 152 56Z" class="cap"/><path d="M168 103L130 92L100 72" class="sleeve2"/><circle cx="97" cy="69" r="6.5" class="skin"/>'
    '<path d="M103 74L40 46L45 37L107 65Z" class="ruler"/><path d="M52 51l3.500-7M62 55.500l3.500-7M72 60l3.500-7M82 64.500l3.500-7" class="tick"/><path d="M34 96C36 82 40 72 48 64M56 104C57 92 62 82 70 74M78 112C79 102 84 92 91 86" class="gust"/><path d="M118 52V26M118 26l-7 9M118 26l7 9" class="mark"/>',
    # he draws the big one
    '<path d="M0 0H240V170H0Z" class="desk"/><path d="M0 40H240M0 98H240M0 150H240" class="gap2"/>' + place(30, 8, .46, '<g transform="rotate(-3 200 170)">' + sheet() + "</g>")
    + '<g transform="translate(182 42) scale(-.78 .78)"><path d="M98 120C116 96 150 66 180 46C188 52 182 66 170 80C152 98 124 112 98 120Z" class="feather"/><path d="M92 126L178 52" class="quill"/><path d="M100 170C102 146 112 128 122 118C130 112 138 120 132 128L146 134C160 142 164 156 166 170Z" class="skin"/><path d="M124 130L116 142M134 134L126 148" class="knuckle"/><path d="M90 170L98 156H172L182 170Z" class="robe"/></g>',
    # the small one: twist the wire, let go
    '<path d="M0 0H240V170H0Z" class="room"/>' + place(120, 74, .5, PAPER_SCREW)
    + '<path d="M84 170L92 146H142L150 170Z" class="robe"/><path d="M96 150C92 132 100 116 114 112L118 104C122 98 130 102 128 110L126 118C138 118 142 134 138 150Z" class="skin"/><path d="M118 118C112 122 112 130 118 132M126 120C130 124 130 130 126 134" class="knuckle"/><path d="M62 100C74 116 90 118 100 112M100 112l-12-2M100 112l-5 11M178 100C168 116 152 118 144 112M178 100l1 12M178 100l-11 4" class="turn2"/><path d="M58 34q62-26 124 0" class="turn"/>',
    # the same place, the same size: the blades on Mars
    '<path d="M0 0H240V170H0Z" class="mars-sky"/><path d="M0 118L34 104L70 112L112 96L150 110L190 100L240 114V170H0Z" class="hill1"/><path d="M0 136C70 124 160 136 240 128V170H0Z" class="ground"/><path d="M30 156q4-9 11-8q8 1 9 8ZM196 160q3-7 9-6q7 1 8 6Z" class="stone"/>'
    + place(120, 78, .62, shadow(112) + MARS_HELI) + '<path d="M58 34q62-26 124 0" class="turn"/>',
]

# ---------- the five steps, each 240 by 170 ----------
helper = lambda x, flip, coat: (f'<g transform="translate({x} 158) scale({flip} 1)"><path d="M-4 0V-14M4 0V-14" class="limb"/><path d="M-8-13L-7-31C-4-35 4-35 7-31L8-13Z" fill="{coat}"/><path d="M6-28L20-26" class="sleeve" style="stroke:{coat}"/>'
                                '<circle cx="0" cy="-41" r="6.5" class="skin"/><path d="M-9-42H9L6-49H-6Z" class="hair"/></g>')
STEPS = {
    "toy": '<path d="M0 0H240V170H0Z" class="wall"/><path d="M0 0H240V14H0Z" class="ceiling"/><path d="M0 146H240V170H0Z" class="boards"/><path d="M0 154H240M40 146V154M120 146V154M200 146V154M80 154V170M160 154V170" class="gap"/>'
           '<path d="M178 46H224V98H178Z" class="night"/><path d="M201 46V98M178 72H224" class="cross"/><path d="M178 46H224V98H178Z" class="cross"/><circle cx="213" cy="58" r="4" class="moon"/>'
           + place(112, 23, .86, BAT + TURN) + place(66, 158, .92, kid("#2f6ea3")) + place(152, 158, .92, kid("#a3402a", -1)),
    "builder": '<path d="M0 0H240V170H0Z" class="blue"/><path d="M24 40a10 10 0 0 1 16-8a15 15 0 0 1 28 2a9 9 0 0 1 8 6ZM176 26a8 8 0 0 1 13-6a12 12 0 0 1 22 2a7 7 0 0 1 7 4Z" class="puffy"/><path d="M0 132C60 124 120 136 180 128S230 128 240 130V170H0Z" class="field2"/><path d="M0 146C70 140 160 148 240 142V170H0Z" class="field"/>'
            '<ellipse cx="116" cy="155" rx="62" ry="4" class="cast"/><path d="M92 126L62 156M150 126L182 156M118 128V156" class="cable"/><path d="M58 157h8M178 157h8M114 157h8" class="peg"/>' + place(128, 120, 1, IGOR),
    "rope": '<path d="M0 0H240V170H0Z" class="storm"/><path d="M0 22C40 8 70 30 110 18S190 6 240 24V0H0Z" class="cloud"/><path d="M0 40C50 28 90 48 140 36S210 30 240 42V20H0Z" class="cloud2"/>'
            '<path d="M20 50l-8 26M62 58l-8 26M36 96l-7 22M196 62l-8 26M226 48l-8 26M214 100l-7 22M172 104l-6 20M80 100l-7 22" class="rain"/><path d="M0 132q15-13 30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0V170H0Z" class="sea"/>'
            '<path d="M44 134L52 122L118 126L112 146H54Z" class="barge"/><path d="M124 128L186 118L194 130L180 148H126Z" class="barge"/><path d="M118 126L124 134L117 140L126 148" class="gust"/><g transform="translate(74 124) scale(.8)"><path d="M-3-12V0M3-12V0" class="limb"/><path d="M-6-12L-5-28H5L6-12Z" fill="#e0b13a"/><path d="M-5-26L-13-40M5-26L12-40" class="sleeve" style="stroke:#e0b13a"/><circle cy="-34" r="5.600" class="skin"/></g>'
            '<path d="M0 148q14-12 28 0t28 0t28 0t28 0t28 0t28 0t28 0t28 0t28 0V170H0Z" class="sea2"/>' + place(126, 52, .92, LINE(44)) + place(124, 108, 1, HANG) + place(126, 52, .92, RESCUE),
    "drone": '<path d="M0 0H240V170H0Z" class="high"/><path d="M0 96L48 40L78 74L128 18L176 72L206 50L240 84V170H0Z" class="rock2"/><path d="M128 18L98 52L110 48L120 62L134 44L146 58L156 50ZM48 40L30 62L42 58L52 68L64 58Z" class="snow3"/>'
             '<path d="M0 118L22 98L40 112L58 92L84 116L104 100L128 120L152 98L176 114L198 94L222 112L240 100V170H0Z" class="ice1"/><path d="M0 142L24 122L44 138L70 118L96 142L122 126L150 144L172 124L204 142L240 124V170H0Z" class="ice2"/><path d="M58 92L62 118M152 98L148 126M198 94L204 124M70 118L74 150M172 124L168 152M24 122L30 150" class="crack"/>'
             + place(134, 58, 1, BAG + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="5" class="whirl"/><path d="M{x - 30} {y - 1}L{x + 30} {y + 1}" class="wing2"/>' for x, y in ((-46, -5), (46, -5), (-34, 13), (34, 13))) + QUAD) + '<path d="M48 44h26M40 56h22M50 68h18" class="gust"/>' '<g transform="translate(44 156)"><path d="M-4 0V-13M4 0V-13" class="limb"/><path d="M-8-12L-7-30C-4-34 4-34 7-30L8-12Z" fill="#d8472b"/><path d="M-9-31H-18V-9H-8Z" class="bag"/><path d="M6-27L17-40" class="sleeve" style="stroke:#d8472b"/><circle cx="1" cy="-39" r="6.500" class="skin"/><path d="M-6-41C-6-50 8-50 8-42Z" fill="#e0b13a"/></g>',
    "mars": '<path d="M0 0H240V170H0Z" class="mars-sky"/><path d="M0 116L34 102L70 110L112 94L150 108L190 98L240 112V170H0Z" class="hill1"/><path d="M0 134C70 122 160 134 240 126V170H0Z" class="ground"/><path d="M30 154q4-9 11-8q8 1 9 8ZM196 160q3-7 9-6q7 1 8 6Z" class="stone"/>'
             + place(118, 90, .96, shadow(74) + MARS_HELI),
}


# ---------- chapters the owner could swap in, each 240 by 170 ----------
def swarm():
    """A whale made of points of light. The points run along its outline."""
    line = [(48, 74), (62, 56), (88, 46), (118, 44), (146, 52), (168, 66), (184, 62), (198, 46), (190, 68), (202, 84), (184, 78), (160, 88), (130, 98), (98, 100), (68, 94), (48, 74)]
    out = []
    for (x1, y1), (x2, y2) in zip(line, line[1:]):
        m = max(2, round(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5 / 5))
        out += [(x1 + (x2 - x1) * i / m, y1 + (y2 - y1) * i / m) for i in range(m)]
    out += [(70, 70), (110, 92), (116, 104), (124, 112), (128, 103), (124, 95)] + [(56 + 8 * i, 80 + 1.5 * i) for i in range(7)] + [(92 + (i - 2) * 5, 36 - abs(4 - i * 2) * -2 - 8) for i in range(5)] + [(92, 40), (92, 34)]
    return "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="1.900" class="{"star2" if i % 4 else "star3"}"/>' for i, (x, y) in enumerate(out))


crowd = "".join(f'<g transform="translate({x} 172) scale({k})"><path d="M-10 0C-10-18 10-18 10 0Z" class="dark"/><circle cy="-20" r="7" class="dark"/></g>' for x, k in ((18, 1), (42, .8), (64, 1.1), (92, .8), (112, .6), (140, 1), (166, .85), (190, 1.1), (220, .9)))
TAXI = ('<path d="M-52-12H52" class="arm3"/>' + rotor(-50, -22, 22) + rotor(0, -28, 22) + rotor(50, -22, 22) + '<path d="M-22-12C-10-22 18-22 32-6C36 2 28 10 14 10H-12C-26 10-30-4-22-12Z" class="snow3"/><path d="M8-17C20-16 28-10 31-4L9-3Z" class="glass3"/><path d="M-10-16H4V-3H-14Z" class="glass3"/><path d="M-12 10L-16 18M14 10L18 18M-22 18H24" class="mast" style="stroke-width:2.4"/>')
petal = lambda x, y, a, l: f'<ellipse cx="{l}" cy="0" rx="{l}" ry="7" class="veil" transform="translate({x} {y}) rotate({a})"/>'
SPARES = {
    "taxi": '<path d="M0 0H240V170H0Z" class="dusk2"/><path d="M0 170V84H26V60H54V96H74V44H98V108H120V170ZM160 170V92H182V56H206V80H240V170Z" class="town2"/><path d="M34 70h6M44 70h4M34 82h6M80 56h5M88 56h5M80 70h5M88 84h5M190 68h6M190 82h6M214 92h6M224 104h6M10 98h6M10 112h6M168 104h6" class="window"/><path d="M84 132H200V170H84Z" class="roof"/><ellipse cx="142" cy="133" rx="46" ry="5" class="pad"/>' + place(142, 104, 1, TAXI),
    "dragonfly": '<path d="M0 0H240V170H0Z" class="pondsky"/><path d="M0 128H240V170H0Z" class="pond"/><path d="M30 142h44M150 150h52M92 160h40" class="gust"/><path d="M26 134C24 100 28 76 34 50M42 136C44 108 42 92 50 72M210 134C212 104 206 80 200 58M196 136C196 116 190 104 186 92" class="reed"/><path d="M34 50v-20M200 58v-20" class="cattail"/>'
                 + petal(134, 66, -152, 38) + petal(140, 66, -28, 38) + petal(130, 72, 158, 34) + petal(144, 72, 22, 34) + '<path d="M126 84L62 116" class="tailfly"/><path d="M122 86L148 62" class="chest"/><circle cx="155" cy="57" r="8" class="flyeye"/><circle cx="158" cy="54" r="2" class="snow3"/>',
    "sky": '<path d="M0 0H240V170H0Z" class="nightsky"/>' + swarm() + crowd,
    "pilot": '<path d="M0 0H240V170H0Z" class="pondsky"/><path d="M40 170V30C90 6 190 14 216 90V170Z" class="glass3"/><path d="M40 30C90 6 190 14 216 90V150" class="arm3"/><path d="M36 146H220V170H36Z" class="roof"/><path d="M66 146V64H80L84 122H128V146Z" class="seat"/><path d="M94 114H134L160 142" class="limb" style="stroke-width:13"/><path d="M96 118L90 74C94 66 112 66 116 74L118 118Z" class="suit"/>'
             '<path d="M112 80L134 100L152 96" class="sleeve" style="stroke:#33455c;stroke-width:9"/><path d="M100 82L104 110L122 126" class="sleeve" style="stroke:#48607d;stroke-width:9"/><circle cx="154" cy="95" r="5" class="skin"/><circle cx="124" cy="127" r="5" class="skin"/><path d="M154 146V88" class="stick2"/><path d="M96 142L136 122" class="stick2"/><path d="M164 146L174 128M180 146L190 128" class="stick2"/>'
             '<circle cx="106" cy="50" r="14" class="skin"/><path d="M90 50C88 28 122 26 122 46L108 46V56H92Z" class="fire"/><path d="M118 52L124 60" class="mast"/>' + '<circle cx="154" cy="78" r="10" class="mark"/><circle cx="138" cy="118" r="10" class="mark"/><circle cx="182" cy="124" r="15" class="mark"/>',
}


# ---------- the two pictures that need a whole landscape ----------
def mars():
    """The helicopter over the ground of Mars, 400 by 340."""
    stones = "".join(f'<path d="M{x} {y}q{w * .2:.0f}-{w * .5:.0f} {w * .55:.0f}-{w * .42:.0f}q{w * .35:.0f} {w * .05:.0f} {w * .45:.0f} {w * .42:.0f}Z" class="stone"/>' for x, y, w in [(38, 292, 26), (84, 318, 16), (322, 300, 22), (352, 326, 30), (268, 262, 10), (120, 262, 9), (214, 322, 12)])
    return ('<defs><linearGradient id="dusk" x2="0" y2="1"><stop offset="0" class="d1"/><stop offset="1" class="d2"/></linearGradient></defs><path d="M0 0H400V340H0Z" fill="url(#dusk)"/>'
            '<circle cx="322" cy="62" r="9" class="far-sun"/><path d="M0 222L40 204L78 210L120 186L170 206L214 200L262 176L318 204L356 196L400 212V340H0Z" class="hill1"/>'
            '<path d="M0 240C60 222 120 238 190 230S330 220 400 236V340H0Z" class="hill2"/><path d="M0 268C90 252 170 262 250 256S360 262 400 258V340H0Z" class="ground"/>' + stones
            + place(30, 239, .5, '<path d="M0 0H44V-10H0ZM30-10V-30H42V-36H22V-30H26V-10" class="rover"/><circle cx="6" cy="4" r="6" class="rover"/><circle cx="22" cy="4" r="6" class="rover"/><circle cx="38" cy="4" r="6" class="rover"/>')
            + place(202, 178, 1.32, shadow(74) + MARS_HELI) + '<path d="M120 288q-14-9-26 0M300 284q14-9 26 0M108 298q-12-7-22 0M312 296q12-7 22 0" class="dust"/>')


def titan():
    """The last picture: a child in a space suit has let go of the paper screw, 240 by 170."""
    return ('<path d="M0 0H240V170H0Z" class="haze"/><path d="M0 60C60 48 150 70 240 54V96C160 108 70 88 0 100Z" class="haze2"/><path d="M0 128L52 112L96 122L150 106L204 120L240 112V170H0Z" class="dune"/><path d="M0 146C70 136 170 148 240 138V170H0Z" class="dune2"/>'
            '<path d="M150 146C176 141 214 142 240 145V156C206 158 172 154 150 146Z" class="lake"/>'
            + place(146, 46, .34, PAPER_SCREW) + '<path d="M128 74q18 7 36 0M132 86q14 6 28 0M137 97q9 4 18 0" class="gust"/>'
            '<path d="M91 158V136M105 158V136" class="suit-leg"/><path d="M84 138L86 108C90 100 106 100 110 108L112 138Z" class="suit2"/><path d="M89 112L74 128M107 110L128 88" class="suit-arm"/><circle cx="131" cy="85" r="4.5" class="suit2"/><rect x="77" y="108" width="9" height="24" rx="3" class="pack"/>'
            '<circle cx="99" cy="88" r="15" class="helmet"/><circle cx="101" cy="89" r="9" class="skin"/><path d="M92 88C90 77 110 75 110 86C104 82 98 83 92 88Z" class="hair"/><circle cx="104" cy="88" r="1.4" class="tire"/><path d="M103 93q3 1.500 5-.5" class="smile"/><path d="M108 78q4 4 4 9" class="shine"/>')
