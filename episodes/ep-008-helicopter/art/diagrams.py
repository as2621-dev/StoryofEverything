"""The pictures that have to be exact, made in code in the film's look -> raw/<name>.png (1344x756, the size of the other pictures).
Counts are counts: 100 / 33 / 1 dots of air, 8 and 4 blocks, 8 weights and 4 pieces of paper, 50 marks for one blink.
python diagrams.py [name ...]"""
import math, os, pathlib, random, subprocess, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "outline_build"))
import pictures as pic
CSS = (H.parent / "outline_build/pictures.css").read_text("utf-8")
FONT = (H.parents[1] / "ep-007-freezer/build_r2/shared/assets/fonts").as_uri()
W, HH = 1344, 756
RED, INK, BLUE, DEEP, TAN, CREAM = "#C03F27", "#242018", "#3F7CA6", "#1D3246", "#C99A63", "#EFE7D2"
lab = lambda x, y, t, s=34, c=INK: f'<div class="lab" style="left:{x}px;top:{y}px;font-size:{s}px;color:{c}">{t}</div>'
big = lambda x, y, t, s=44, c=INK: f'<div class="big" style="left:{x}px;top:{y}px;font-size:{s}px;color:{c}">{t}</div>'
hills = '<path d="M0 640C220 600 420 660 700 622S1160 612 1344 640V756H0Z" fill="#d9cfae"/><path d="M0 690C300 660 560 706 860 676S1240 680 1344 690V756H0Z" fill="#c9bd94"/>'
def arrow(d, c, tip, a, w=11):
    x, y = tip; h = 26
    p = [(x + h * math.cos(a), y + h * math.sin(a)), (x + h * .8 * math.cos(a + 2.2), y + h * .8 * math.sin(a + 2.2)), (x + h * .8 * math.cos(a - 2.2), y + h * .8 * math.sin(a - 2.2))]
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><path d="M' + "L".join(f"{px:.1f} {py:.1f}" for px, py in p) + f'Z" fill="{c}"/>'
def cube(x, y, s, top="#E3B27A", left="#C98B54", right="#A96C3C"):
    a, b = s * .866, s * .5
    return (f'<path d="M{x} {y-s}L{x+a:.1f} {y-s+b:.1f}L{x} {y-s+2*b:.1f}L{x-a:.1f} {y-s+b:.1f}Z" fill="{top}"/><path d="M{x-a:.1f} {y-s+b:.1f}L{x} {y-s+2*b:.1f}V{y+s:.1f}L{x-a:.1f} {y+b:.1f}Z" fill="{left}"/>'
            f'<path d="M{x+a:.1f} {y-s+b:.1f}L{x} {y-s+2*b:.1f}V{y+s:.1f}L{x+a:.1f} {y+b:.1f}Z" fill="{right}"/>')
def pile(x, y, s, g=5):
    """2 x 2 x 2 blocks, the ones behind first; returns the drawing and the number of blocks."""
    d = s + g; out = []
    for z in (0, 1):
        for r, q in ((0, 0), (1, 0), (0, 1), (1, 1)):
            out.append(cube(x + (q - r) * d * .866, y + (q + r) * d * .5 - z * d, s))
    return "".join(out), len(out)
def dots(x, y, w, h, count, seed, r=8.5, c=BLUE):
    """count dots spread evenly, none touching another."""
    rnd, ps = random.Random(seed), []; gap = min(2.55 * r, .72 * math.sqrt(w * h / count)) if count > 1 else 0
    while len(ps) < count:
        p = (rnd.uniform(x + 18, x + w - 18), rnd.uniform(y + 18, y + h - 18))
        if all(math.dist(p, q) > gap for q in ps): ps.append(p)
    assert len(ps) == count
    return "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r}" fill="{c}"/>' for a, b in ps)
box = lambda x, y, w, h: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#DCE9EC"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="#FBF6E8" stroke-width="9"/>'
disc = lambda x, y, r=74: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FBF6E8"/><circle cx="{x}" cy="{y}" r="{r-9}" fill="#DCE9EC"/>'
I_BLADES = lambda x, y: disc(x, y) + f'<path d="M{x-54} {y-20}L{x} {y-12}L{x+54} {y-20}V{y-10}L{x} {y-3}L{x-54} {y-10}Z" fill="#50585D"/><path d="M{x-4} {y-10}H{x+4}V{y+18}H{x-4}Z" fill="#6D767B"/><path d="M{x-26} {y+18}Q{x} {y+4} {x+26} {y+18}V{y+34}Q{x} {y+44} {x-26} {y+34}Z" fill="#8A9398"/>'
I_ENGINE = lambda x, y: disc(x, y) + f'<path d="M{x-34} {y-14}H{x+30}V{y+30}H{x-34}Z" fill="#6D767B"/><path d="M{x-28} {y-34}H{x-10}V{y-14}H{x-28}ZM{x-2} {y-34}H{x+16}V{y-14}H{x-2}Z" fill="#8A9398"/><path d="M{x+30} {y-2}H{x+46}V{y+16}H{x+30}Z" fill="#50585D"/><path d="M{x-8} {y+26}Q{x-20} {y+8} {x-2} {y-8}Q{x+0} {y+4} {x+8} {y+2}Q{x+16} {y+16} {x+4} {y+26}Z" fill="#D9772F"/>'
I_YOU = lambda x, y: disc(x, y) + f'<path d="M{x-44} {y+48}Q{x-40} {y+18} {x} {y+18}Q{x+40} {y+18} {x+44} {y+48}Q{x} {y+74} {x-44} {y+48}Z" fill="#B4502F"/><circle cx="{x}" cy="{y-10}" r="28" fill="#E2B493"/><path d="M{x-30} {y-10}Q{x-34} {y-44} {x} {y-44}Q{x+34} {y-44} {x+30} {y-10}Q{x+16} {y-24} {x-6} {y-26}Q{x-22} {y-22} {x-30} {y-10}Z" fill="#3A2A20"/><path d="M{x-17} {y-3}H{x+17}V{y+8}Q{x} {y+24} {x-17} {y+8}Z" fill="#F4F0E2"/><circle cx="{x-10}" cy="{y-11}" r="3" fill="#2A211B"/><circle cx="{x+10}" cy="{y-11}" r="3" fill="#2A211B"/>'
cross = lambda x, y, r=56: f'<path d="M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}" stroke="{RED}" stroke-width="15" stroke-linecap="round"/>'
def toy(x, y, s):
    leaf = lambda yy, k, c: f'<path d="M0 {yy}Q-34 {yy-22*k} -86 {yy-15*k}Q-98 {yy} -84 {yy+7*k}Q-34 {yy+12*k} 0 {yy}ZM0 {yy}Q34 {yy+22*k} 86 {yy+15*k}Q98 {yy} 84 {yy-7*k}Q34 {yy-12*k} 0 {yy}Z" fill="{c}"/>'
    band = "M0 -58" + "".join(f"q{5 if i % 2 else -5} 7 0 14" for i in range(8))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-7 -64V62M7 -64V62" stroke="#B98F4E" stroke-width="4"/><path d="{band}" stroke="#8B4A32" stroke-width="4" fill="none"/><path d="M-13 -74H13V-58H-13ZM-13 56H13V72H-13Z" fill="#C49A6C"/>'
            f'<path d="M-2 -92H2V-72H-2ZM-2 70H2V90H-2Z" fill="#7D868C"/>{leaf(-92, 1, "#E9C98B")}{leaf(90, 1, "#DDB876")}</g>')
weight = lambda x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 -24H17L24 22H-24Z" fill="#50585D"/><path d="M-9 -24V-32Q0 -42 9 -32V-24" fill="none" stroke="#50585D" stroke-width="6"/></g>'
bit = lambda x, y, s=46: f'<rect x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" fill="#E9C98B"/><rect x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" fill="none" stroke="#C9A25F" stroke-width="3"/>'
stars = lambda seed, k=90: "".join(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, HH):.0f}" r="{r.choice([1.2, 1.6, 2.4])}" fill="#F3E9CF" opacity="{r.uniform(.35, .9):.2f}"/>' for r in [random.Random(seed)] for _ in range(k))

def five_questions():
    return ('<path d="M0 0H1344V756H0Z" fill="#9A6B40"/><path d="M0 148H1344M0 352H1344M0 560H1344" stroke="#855A34" stroke-width="5"/>'
            f'<g transform="translate(262 18) scale(2.06 2.1)">{pic.page()}</g>', "")
def five_chapters():
    """The five chapters as cards, each with a piece of a picture from its own chapter."""
    out = []
    for i, (t, n, x) in enumerate([("The toy", "iowa-bat", 592), ("The builder", "liftoff-1939", 474), ("The rope", "stuck", 398), ("The drone", "drone-ice", 468), ("Mars", "mars-flight", 468)]):
        l = 47 + i * 254; k = 470 / 756      # card 234 x 640, picture 470 high
        out.append(f'<div style="position:absolute;left:{l}px;top:58px;width:234px;height:640px;background:#FBF6E8;box-shadow:0 4px 12px rgba(50,35,15,.38)">'
                   f'<div style="position:absolute;left:10px;top:10px;width:214px;height:470px;background:url({(H / "raw" / (n + ".png")).as_uri()}) -{x * k:.0f}px 0/auto 470px"></div>'
                   f'<div style="position:absolute;left:10px;right:10px;top:506px;text-align:center;font-weight:800;font-size:54px;line-height:1;color:{RED}">{i + 1}</div>'
                   f'<div style="position:absolute;left:0;right:0;top:572px;text-align:center;font-weight:700;font-size:38px;line-height:1;color:{INK}">{t}</div></div>')
    return hills, "".join(out)
def blocks():
    p, k = pile(640, 420, 78); assert k == 8
    top = "".join(f'<rect x="{1010 + (i % 2) * 118}" y="{322 + (i // 2) * 118}" width="110" height="110" rx="3" fill="#E3B27A"/>' for i in range(4)); assert top.count("<rect") == 4
    return (hills + cube(236, 474, 78) + p + top, big(672, 84, "Twice as long, twice as wide, twice as high") + lab(236, 640, "1 block") + lab(640, 640, "8 blocks", c=RED) + lab(1124, 640, "from above: 4", c=BLUE))
def eight_four():
    w = "".join(weight(840 + i % 4 * 62, 420 + i // 4 * 74, 1.1) for i in range(8)); b = "".join(bit(858 + i % 4 * 58, 238) for i in range(4))
    return (hills + toy(210, 400, 1.02) + weight(380, 468, 1.1) + bit(380, 312) + toy(620, 358, 2.04) + w + b,
            big(672, 66, "A toy, and the same toy twice as big") + lab(210, 640, "small") + lab(620, 640, "twice as big") + lab(1204, 238, "4 times the blade", 30, BLUE) + lab(1186, 470, "8 times<br>as heavy", 32, RED))
def tail_rotor():
    cx, cy, R = 560, 392, 236; bl = "".join(f'<path d="M0 -9H{R}V9H0Z" fill="#50585D" transform="translate({cx} {cy}) rotate({a})"/>' for a in (20, 140, 260))
    arc = lambda r, a, b, sweep: f"M{cx + r*math.cos(a):.1f} {cy + r*math.sin(a):.1f}A{r} {r} 0 0 {sweep} {cx + r*math.cos(b):.1f} {cy + r*math.sin(b):.1f}"
    e1, e2 = math.radians(-118), math.radians(152)
    return (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#CFE0E6"/>'
            f'<path d="M{cx-190} {cy}Q{cx-160} {cy-66} {cx-20} {cy-62}Q{cx+90} {cy-52} {cx+150} {cy-16}L{cx+520} {cy-10}V{cy+10}L{cx+150} {cy+16}Q{cx+90} {cy+52} {cx-20} {cy+62}Q{cx-160} {cy+66} {cx-190} {cy}Z" fill="#8A9398"/><path d="M{cx-176} {cy}Q{cx-150} {cy-44} {cx-92} {cy-50}V{cy+50}Q{cx-150} {cy+44} {cx-176} {cy}Z" fill="#DCE9EC"/>'
            f'{bl}<circle cx="{cx}" cy="{cy}" r="19" fill="#33393D"/><path d="M{cx+514} {cy-58}H{cx+528}V{cy+58}H{cx+514}Z" fill="#50585D"/>'
            + arrow(arc(R + 34, math.radians(-40), e1, 0), RED, (cx + (R+34)*math.cos(e1), cy + (R+34)*math.sin(e1)), e1 - math.pi/2)
            + arrow(arc(R + 34, math.radians(118), e2, 1), BLUE, (cx + (R+34)*math.cos(e2), cy + (R+34)*math.sin(e2)), e2 + math.pi/2)
            + arrow(f"M{cx+470} {cy+118}V{cy+48}", "#2E7D5B", (cx + 470, cy + 44), -math.pi/2, 14),
            big(672, 52, "Seen from above") + lab(1010, 176, "The blades turn this way", 32, RED) + lab(318, 700, "so the body wants to turn that way", 32, BLUE) + lab(1010, 560, "The tail rotor pushes back", 32, "#2E7D5B"))
def air(title, items):
    s, t = "", big(672, 70, title); k = len(items); w = 330; g = 96; x0 = (W - k * w - (k - 1) * g) / 2
    for i, (name, count, c) in enumerate(items):
        x = x0 + i * (w + g); s += box(x, 150, w, 400) + dots(x, 150, w, 400, count, 7 + i); t += lab(x + w / 2, 612, name, 36, c)
    return hills + s, t
def three_things():
    s, t = "", big(672, 62, "Three things need air")
    for x, name, count in ((56, "here", 100), (336, "top of Everest", 33)):
        s += box(x, 140, 240, 420) + dots(x, 140, 240, 420, count, 11 + count, 7.6); t += lab(x + 120, 616, name, 32)
    for i, (f, name) in enumerate(((I_BLADES, "the blades"), (I_ENGINE, "the engine"), (I_YOU, "you"))): s += f(760, 210 + i * 162); t += f'<div class="big left" style="left:866px;top:{210 + i * 162}px;font-size:50px">{name}</div>'
    return hills + s, t
def nobody_inside():
    ro = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="66" ry="7" fill="#9FB4BC"/><path d="M{x-64} {y-3}H{x+64}V{y+3}H{x-64}Z" fill="#50585D"/>'
    drone = ('<path d="M470 606L640 622H704L874 606V616L704 640H640L470 616Z" fill="#6D767B"/>' + "".join(f'<path d="M{x-4} 580H{x+4}V640H{x-4}Z" fill="#50585D"/>' + ro(x, 582) + ro(x, 640) for x in (478, 866))
             + '<path d="M622 604H722L734 628L716 652H628L610 628Z" fill="#8A9398"/><path d="M634 650H642L630 700H598V692H624ZM710 650H702L714 700H746V692H720Z" fill="#50585D"/><circle cx="672" cy="630" r="9" fill="#DCE9EC"/>')
    s = drone + I_BLADES(300, 250) + I_ENGINE(672, 250) + cross(672, 250) + I_YOU(1044, 250) + cross(1044, 250)
    return (hills + s, big(672, 84, "Take away two of the three") + lab(300, 380, "the blades", 32) + lab(672, 380, "the engine", 32) + lab(1044, 380, "you", 32)
            + lab(672, 470, "an electric motor needs no air", 28, RED) + lab(1044, 470, "nobody sits inside", 28, RED) + lab(300, 470, "still need air", 28, BLUE) + lab(1010, 640, "a drone", 34))
def signal():
    land = '<path d="M150 300Q210 250 262 286Q300 320 262 352Q214 372 196 420Q150 402 140 356ZM300 396Q350 380 366 420Q352 470 312 474Q284 440 300 396Z" fill="#7F9A6B"/>'
    path = "M400 372Q700 250 1000 368"; ds = "".join(f'<circle cx="{(1-u)**2*400 + 2*u*(1-u)*700 + u*u*1000:.1f}" cy="{(1-u)**2*372 + 2*u*(1-u)*250 + u*u*368:.1f}" r="5" fill="#F3D9A0"/>' for u in [i / 26 for i in range(27)])
    return (f'<path d="M0 0H{W}V{HH}H0Z" fill="{DEEP}"/>{stars(3)}<circle cx="250" cy="378" r="140" fill="#4F86A8"/>{land}<circle cx="1110" cy="378" r="100" fill="#B9583A"/><path d="M1040 340Q1100 318 1170 350Q1130 366 1060 362ZM1060 430Q1120 412 1184 430Q1140 456 1080 452Z" fill="#9C452B"/>{ds}'
            f'<circle cx="640" cy="311" r="15" fill="#FFE3A3"/><circle cx="640" cy="311" r="30" fill="#FFE3A3" opacity=".28"/>', lab(250, 580, "Earth") + lab(1110, 580, "Mars", c=RED) + lab(700, 196, "about 15 minutes", 46, RED))
def blink():
    x0, step = 197, 19.4; marks = "".join(f'<path d="M{x0 + i*step:.1f} 560V{620 if i % 10 else 640}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>' for i in range(50)); assert marks.count("<path") == 50
    eye = ('<path d="M412 330Q672 110 932 330Q672 550 412 330Z" fill="#FBF6E8"/><circle cx="672" cy="330" r="96" fill="#3F7CA6"/><circle cx="672" cy="330" r="46" fill="#1C2630"/><circle cx="702" cy="298" r="16" fill="#FBF6E8"/>'
           '<path d="M404 332Q672 84 940 332Q672 176 404 332Z" fill="#C98B6A"/><path d="M404 332Q672 170 940 332" fill="none" stroke="#3A2A20" stroke-width="12" stroke-linecap="round"/>')
    return hills + eye + marks, big(672, 74, "One blink of your eye") + lab(672, 696, "The helicopter balances itself 50 times or more", 34, RED)
def toy_parts():
    line = lambda x1, y1, x2, y2: f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width="3"/><circle cx="{x2}" cy="{y2}" r="6" fill="{INK}"/>'
    turn = lambda y, s, c: arrow(f"M{672 - s*250} {y}Q672 {y - 46} {672 + s*236} {y - 6}", c, (672 + s * 240, y - 5), 0.28 if s > 0 else math.pi - .28, 9)
    return (hills + toy(672, 372, 2.5) + turn(84, 1, RED) + turn(672, -1, BLUE) + line(300, 212, 480, 146) + line(303, 372, 650, 372) + line(1027, 212, 706, 208) + line(930, 400, 692, 400),
            lab(238, 212, "paper") + lab(224, 372, "bamboo") + lab(1080, 212, "cork") + lab(1110, 400, "a twisted rubber band") + lab(1090, 84, "this way", 30, RED) + lab(250, 660, "and that way", 30, BLUE))
D = {"toy-parts": toy_parts, "five-questions": five_questions, "five-chapters": five_chapters, "blocks": blocks, "eight-four": eight_four, "tail-rotor": tail_rotor, "three-things": three_things, "nobody-inside": nobody_inside,
     "mars-air": lambda: air("How much air is there?", [("here", 100, INK), ("top of Everest", 33, INK), ("Mars", 1, RED)]), "signal": signal, "blink": blink}
PAGE = """<meta charset="utf-8"><style>@font-face{font-family:Newsreader;src:url(%s/Newsreader.woff2);font-weight:400 800}*{box-sizing:border-box}body{margin:0;font-family:Newsreader,serif}
.st{position:relative;width:1344px;height:756px;overflow:hidden;background:#EFE7D2}.st>svg{position:absolute;inset:0}.lab,.big{position:absolute;transform:translate(-50%%,-50%%);font-weight:700;line-height:1.05;text-align:center;white-space:nowrap;letter-spacing:-.01em}
.left{transform:translate(0,-50%%)}.lab{background:#FBF6E8;padding:.24em .55em .2em;box-shadow:0 2px 5px rgba(50,35,15,.28)}%s svg text{font-family:Newsreader,serif}</style>
<div class="st"><svg viewBox="0 0 1344 756" width="1344" height="756">%s</svg>%s<svg width="1344" height="756" style="mix-blend-mode:multiply;opacity:.32"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .93  0 0 0 0 .9  0 0 0 0 .84  .9 0 0 0 -.28"/></filter><rect width="1344" height="756" filter="url(#g)"/></svg></div>"""
if __name__ == "__main__":
    names = sys.argv[1:] or list(D); tmp = H / "guides"; out = H / "raw"
    for n in names:
        s, t = D[n](); (tmp / f"d-{n}.html").write_text(PAGE % (FONT, CSS, s, t), encoding="utf-8")
    js = tmp / "_shot2.js"; js.write_text("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1344,height:756}});for(const n of process.argv.slice(4)){await p.goto('file:///'+process.argv[2]+'/d-'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:process.argv[3]+'/'+n+'.png'})}await b.close()})()", encoding="utf-8")
    root = subprocess.run("npm root -g", shell=True, capture_output=True, text=True, check=True).stdout.strip()
    subprocess.run(["node", str(js), tmp.as_posix(), out.as_posix(), *names], check=True, env={**os.environ, "NODE_PATH": root}); print("made", *names)
