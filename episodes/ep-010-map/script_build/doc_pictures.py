"""Sketches for the script document: the drawings of outline 1 as small modules for a Claude document.

python episodes/ep-010-map/script_build/doc_pictures.py   -> script_build/doc/*.jsx, one line each
node episodes/ep-010-map/script_build/doc_preview.js <esbuild folder> <out.html>   -> look at them before they go online
"""
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "outline_build"))
sys.dont_write_bytecode = True
import pictures as P  # noqa: E402

CSS = {s.lstrip("."): dict(kv.split(":", 1) for kv in b.split(";") if kv) for s, b in re.findall(r"(\.[\w.]+)\{([^}]*)\}", (HERE.parent / "outline_build/pictures.css").read_text("utf-8"))}
ids = iter(())


def look(el):
    names = (el.get("class") or "").split()
    st = {}
    for name in names:
        st.update(CSS.get(name, {}))  # "on" only counts together with "tri"
    if set(names) == {"tri", "on"}:
        st.update(CSS["tri.on"])
    st.update(kv.split(":", 1) for kv in (el.get("style") or "").split(";") if kv)
    alpha = lambda colour, v: colour + f"{round(float(v) * 255):02x}" if v and colour else colour
    full = lambda colour: "#" + "".join(2 * ch for ch in colour[1:]) if colour and re.fullmatch(r"#\w{3}", colour) else colour
    fill, stroke = (full(None if st.get(k) in (None, "none") else st[k]) for k in ("fill", "stroke"))
    return alpha(fill, st.get("fill-opacity") or st.get("opacity")), alpha(stroke, st.get("opacity")), st.get("stroke-width"), st.get("stroke-dasharray"), st


def call(name, args, fill, stroke, width, dash):
    q = lambda v: f"'{v}'" if v else "0"
    rest = [q(fill), q(stroke), width or "0", q(dash)]
    while rest and rest[-1] == "0":
        rest.pop()
    return "{" + f"{name}({','.join([*args, *rest])})" + "}"


def jsx(svg):
    out = []  # finished text, or [path data, look] while more lines with the same look can join
    for el in ET.fromstring(f"<x>{svg}</x>"):
        *style, st = look(el)
        if el.tag == "g":
            inner = "".join(ET.tostring(ch, encoding="unicode") for ch in el)
            out.append(f"<g transform='{el.get('transform')}'>{jsx(inner)}</g>")
        elif el.tag == "path":
            if out and isinstance(out[-1], list) and out[-1][1] == style and not style[0]:
                out[-1][0] += el.get("d")
            else:
                out.append([el.get("d"), style])
        elif el.tag == "circle":
            out.append(call("c", [el.get("cx", "0"), el.get("cy", "0"), el.get("r")], *style))
        elif el.tag == "ellipse":
            out.append(call("e", [el.get("cx"), el.get("cy"), el.get("rx"), el.get("ry")], *style))
        elif el.tag == "text":
            anchor = f" textAnchor='{el.get('text-anchor')}'" if el.get("text-anchor") else ""
            out.append(f"<text data-claude-text-id='{next(ids)}' x='{el.get('x')}' y='{el.get('y')}'{anchor} fontSize='{st['font-size'][:-2]}' fontWeight='{st['font-weight']}' fill='{style[0]}'>{el.text}</text>")
        else:
            raise SystemExit(f"unknown element {el.tag}")
    return "".join(x if isinstance(x, str) else call("p", [f"'{x[0]}'"], *x[1]) for x in out)


HELP = {
    "p": "p = (d, f, s, w, k) => <path d={d} fill={f || 'none'} stroke={s || 'none'} strokeWidth={w || 0} strokeDasharray={k || 'none'} strokeLinecap='round' strokeLinejoin='round'/>",
    "c": "c = (x, y, r, f, s, w) => <circle cx={x} cy={y} r={r} fill={f || 'none'} stroke={s || 'none'} strokeWidth={w || 0}/>",
    "e": "e = (x, y, a, b, f, s, w, k) => <ellipse cx={x} cy={y} rx={a} ry={b} fill={f || 'none'} stroke={s || 'none'} strokeWidth={w || 0} strokeDasharray={k || 'none'}/>",
}


def module(w, h, label, body, extra=()):
    twice = [t for t in dict.fromkeys(re.findall(r"\{[pce]\([^{}]*\)\}", body)) if body.count(t) > 2]  # drawn three times or more: once in a constant
    names = [f"z{i}" for i in range(len(twice))]
    for name, t in zip(names, twice):
        body = body.replace(t, "{" + name + "}")
    consts = [HELP[k] for k in "pce" if "{" + k + "(" in body or any(t[1] == k for t in twice)] + list(extra) + [f"{n} = {t[1:-1]}" for n, t in zip(names, twice)]
    code = f"export default () => {{ const {', '.join(consts)}; return <svg viewBox='0 0 {w} {h}' role='img' aria-label='{label}'>{body}</svg>; }};"
    for i, colour in enumerate(k for k in dict.fromkeys(re.findall(r"'#[0-9a-f]{6,8}'", code)) if len(re.findall(rf"(?<=[,(]){k}(?=[,)])", code)) > 3):
        code = re.sub(rf"(?<=[,(]){colour}(?=[,)])", f"k{i}", code).replace("() => { const ", f"() => {{ const k{i} = {colour}, ", 1)
    assert '"' not in code and "\n" not in code
    return code


card = lambda x, name, w, inner: f"<g transform='translate({x} 0)'><clipPath id='{name}'><rect width='{w}' height='170' rx='10'/></clipPath><g clipPath='url(#{name})'>{inner}</g></g>"
small = lambda x, done: f"<g transform='translate({x} 0) scale(.5)'>{jsx(P.clay(done, ask=False))}</g>"
SKY = "u = s => () => (s = s * 16807 % 2147483647) / 2147483647, sky = (n, s, w, h) => { const r = u(s); return Array.from({length: n}, () => `M${(r() * w).toFixed(1)} ${(r() * h).toFixed(1)}h0`).join(''); }"
BAND = "u = s => () => (s = s * 16807 % 2147483647) / 2147483647, band = (n, s) => { const r = u(s); return Array.from({length: n}, () => { const x = r() * 300 - 150, g = r() + r() + r() - 1.5, y = r() < .7 ? g * 62 - x * .32 : r() * 300 - 150; return x * x + y * y < 20700 ? `M${x.toFixed(1)} ${y.toFixed(1)}h0` : ''; }).join(''); }"
FANS = ("u = s => () => (s = s * 16807 % 2147483647) / 2147483647, fan = (n, s, a0, a1) => { const r = u(s); return Array.from({length: n}, () => { const a = (r() < .5 ? -1.571 : 1.571) + (r() - .5) * 2, m = a0 + (a1 - a0) * Math.sqrt(r()), d = r() < .5 ? Math.round(m / 6) * 6 : m; "
        "return `M${(85 + d * Math.cos(a)).toFixed(1)} ${(85 + d * Math.sin(a)).toFixed(1)}h0`; }).join(''); }")

OUT = {}
ids = iter(["n1", "n2", "n3", "n4", "n5", "q1", "q2a", "q2b", "q3a", "q3b", "q4a", "q4b", "q5a", "q5b"])
OUT["0-opening"] = module(760, 324, "Left, the clay map with five questions around it. Right, the round map of the stars.",
                          f"<g transform='translate(4 2) scale(.94)'>{jsx(P.clay(0, ask=True))}</g>"
                          "<g transform='translate(584 162)'>{c(0,0,152,'#0e1430','#f3d9b0',3)}<g transform='rotate(-17)'>{e(0,0,136,34,'#4a4d8659')}{e(0,0,74,24,'#4a4d8659')}</g>"
                          "{p(band(420,11),0,'#fff6dcbf',1.4)}{p(band(70,23),0,'#fff6dc',2.5)}{p(band(26,5),0,'#ffc98a',2.5)}{p(band(26,71),0,'#a9cdfb',2.5)}</g>", [BAND])
for i, (key, label) in enumerate({
        "shadow": "Left, a man looks at the shadow of a stick, and beside him the sun shines straight down into a well. Right, the clay map with its first triangle full.",
        "orange": "Left, the peel of an orange lies flat in torn strips beside the orange. Right, the clay map with two triangles full.",
        "triangle": "Left, three church towers on green hills, joined by red lines. Right, the clay map with three triangles full.",
        "echo": "Left, a ship sends sound down to mountains at the bottom of the sea, with a deep valley in the middle. Right, the clay map with four triangles full.",
        "blink": "Left, the Earth on two sides of the Sun, and two lines that meet at one star. Right, the clay map with all five triangles full."}.items(), 1):
    scene = P.STEPS[key]
    if key == "blink":  # the small stars are drawn by the module itself
        scene = '<path d="M0 0H240V170H0Z" class="night"/>' + scene[scene.index('<ellipse cx="120" cy="140"'):]
    body = jsx(scene)
    if key == "blink":
        body = body.replace("{e(120,140", "{p(sky(46,12,240,170),0,'#fff6dcbf',1.5)}{e(120,140", 1)
    OUT[f"{i}-{key}"] = module(452, 170, label, card(0, f"map-{key}", 240, body) + small(252, i), [SKY] if key == "blink" else [])
MARS = ("{p('M10 0H390C396 60 392 130 396 200C398 262 392 306 372 330C300 344 110 342 30 332C8 300 4 240 6 180C8 110 4 60 10 0Z','#c2553a')}{p('M372 330C392 306 398 262 396 200C392 130 396 60 390 0H380C384 80 382 150 384 210C384 262 380 300 360 322C300 334 110 332 24 322L30 332C110 342 300 344 372 330Z','#9c3f2a')}"
        "{c(200,186,74,0,'#5e1f12',3.2)}{c(200,186,90,0,'#5e1f12',3.2)}{p('M160 196a17 17 0 0 1 34 0ZM198 196a24 24 0 0 1 48 0ZM176 224a14 14 0 0 1 28 0Z','#e9a487','#5e1f12',3)}{p('M194 192H200M208 196V186H216V196',0,'#5e1f12',2.4)}"
        + "{" + "p('M{} {}L{} {}L{} {}Z','#d98a6b','#fff3d9',4.5)".format(*(P.n(v) for a, r in ((-18 - 21, 97), (-18, 160), (-18 + 21, 97)) for v in P.at(a, r))) + "}")
OUT["6-end"] = module(594, 170, "Left, the clay map with all five triangles full. In the middle, the map of galaxies in two wide fans, and we are the red point. Right, a new map in red clay with one empty triangle.",
                      small(0, 5) + card(212, "map-end", 170, "{p('M0 0H170V170H0Z','#0a0b1c')}{p(fan(150,9,8,34),0,'#a9cdfb',1.9)}{p(fan(210,31,34,58),0,'#ffd9a0',1.9)}{p(fan(210,77,58,78),0,'#f49ac1',1.9)}{c(85,85,80,0,'#fff6dc8c',1.6)}{c(85,85,4.5,'#ff5a3c')}"
                                         "<text data-claude-text-id='our-galaxy' x='94' y='89.5' fontSize='12.5' fontWeight='700' fill='#fff6dc'>our galaxy</text>") + f"<g transform='translate(394 0) scale(.5)'>{MARS}</g>", [FANS])

if __name__ == "__main__":
    folder = HERE / "doc"
    folder.mkdir(exist_ok=True)
    for name, code in OUT.items():
        (folder / f"{name}.jsx").write_text(code, "utf-8", newline="\n")
        print(name, len(code))
