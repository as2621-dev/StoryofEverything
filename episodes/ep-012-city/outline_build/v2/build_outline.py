"""Builds episodes/ep-012-city/outline.html (one plain file). Words: words.py. Drawings: pictures.py and pictures.css.
The page around them: outline_template.html. Links and what to find on them: sources.json."""
import html
import json
import pathlib

import pictures as pic
from words import CH, DECIDED, FRAMES, SPARES, STEPS, TITLE

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "outline.html"

svg = lambda what, label, box="240 170": f'<svg viewBox="0 0 {box}" role="img" aria-label="{html.escape(label)}">{what}</svg>'

# the times come from the number of words: 140 a minute, in steps of 5 seconds
t = 0
for c in CH:
    c["words"] = sum(len(p.split()) for p in c["text"])
    c["a"] = t
    t += 5 * round(c["words"] / 140 * 60 / 5)
    c["b"] = t
RUN = t
by_id = {s["id"]: (i, s) for i, s in enumerate(STEPS, 1)}

clock = lambda s: f"{s // 60}:{s % 60:02d}"
paras = lambda c: "".join(f"<p>{p}</p>" for p in c["text"])
when = lambda c: f'<p class="time">{clock(c["a"])} to {clock(c["b"])}</p><div class="track" style="--a:{c["a"]};--b:{c["b"]}"><i></i></div>'
note = lambda i, about: f'<label class="own" for="n-{i}">Your note on {about}<textarea id="n-{i}" data-id="{i}" rows="3"></textarea><span class="said" role="status"></span></label>'

rows = []
for c in CH[1:]:
    side = "".join(f'<div{k}><b>{name}</b><p>{c[f]}</p></div>' for f, name, k in (("good", "What it gave us", ' class="good"'), ("back", "The girl counts", ""), ("shot", "On screen", "")) if f in c)
    if c["id"] in by_id:
        i, s = by_id[c["id"]]
        shown = [(pic.STEPS[c["id"]], s["alt"], pic.FIRST[c["id"]])]
        head, ask = f'<i class="n">{i}</i>{s["h"]}', f'<p class="ask">{s["q"]}</p>'
    else:
        shown, head, ask = [], "The end: tonight, and Mars", ""
    fig = "".join(svg(what, alt) + f"<span>{cap}</span>" for what, alt, cap in shown + pic.MORE[c["id"]])
    rows.append(f'''<section class="floor f{c["floor"]}" id="{c["id"]}"><div class="in ch">
    <div class="fig">{fig}</div>
    <div class="txt"><h3>{head}</h3>{ask}{when(c)}{paras(c)}</div>
    <div class="side">{side}</div>
    {note(c["id"], "this chapter" if c["id"] in by_id else "the end")}
  </div></section>''')

SRC = json.loads((HERE / "sources.json").read_text("utf-8"))
assert all(l["url"].startswith("https://") for g in SRC for l in g["links"])
src = "".join(f'<div><h3>{g["part"]}</h3><ul>{"".join(f"<li><a href={chr(34)}{html.escape(l["url"])}{chr(34)}>{html.escape(l["name"])}</a></li>" for l in g["links"])}</ul></div>' for g in SRC)
found = sum(len(l["find"]) for g in SRC for l in g["links"])
page = (HERE / "outline_template.html").read_text("utf-8")
for k, v in {
    "PICTURES": (HERE / "pictures.css").read_text("utf-8").strip(),
    "CAMP": svg(pic.camp(), "Night by a lake. Fifteen people live here: some sit around a fire in front of huts of branches, and warm light comes out of one hut. In front a girl with a red band in her hair counts on her fingers.", "400 340"),
    "TOKYO": svg(pic.tokyo(), "The same picture in Tokyo tonight. Towers with lit windows stand where the huts were, people sit around a noodle stall instead of the fire, and a crowd walks by. In front the girl with the red band looks up.", "400 340"),
    "STRIP": "".join(f'<figure>{svg(p, alt)}<figcaption>{cap}</figcaption></figure>' for p, (cap, alt) in zip(pic.OPENING, FRAMES, strict=True)),
    "OPENING": when(CH[0]) + paras(CH[0]) + "<p><b>On screen</b> With each name, that thing lights up in the glow of the fire.</p>",
    "NOTE_OPENING": note("opening", "the opening"), "NOTE_STRUCTURE": note("structure", "the structure"), "NOTE_SPARES": note("spares", "these chapters"),
    "STEPS": "".join(f'<li>{svg(pic.STEPS[s["id"]], s["alt"])}<div><h3><i class="n">{i}</i>{s["h"]}</h3><p class="when">{s["when"]}</p><p class="q">{s["q"]}</p><p>{s["text"]}</p><p class="far">{s["far"]}</p></div></li>' for i, s in enumerate(STEPS, 1)),
    "SPARES": "".join(f'<div>{svg(pic.SPARE[s["id"]], s["alt"])}<h3>{s["h"]}</h3><p class="when">{s["when"]}</p><p>{s["text"]}</p><p><b>{s["swap"].split(".")[0]}.</b>{s["swap"].split(".", 1)[1]}</p></div>' for s in SPARES),
    "COUNT": svg(pic.count(), "Eight places at night, seen from above. Every person is a light. " + " ".join(f"{place}: {people}, {long}." for place, people, long, _ in pic.PLACES), "400 690"),
    "DECIDED": "\n    ".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in DECIDED), "TITLE": TITLE,
    "CHAPTERS": "\n  ".join(rows), "SOURCES": src, "RUN": str(RUN), "LENGTH": {13: "13", 14: "14"}.get(round(RUN / 60), "?") if abs(RUN / 60 % 1 - .5) > .2 else f"{RUN // 60} and a half",
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 30 December 2026. Two more are PDF files, and I looked those up by hand: the United Nations report with the size of today’s cities, and the text about Uruk. How long the girl counts, the bathtubs, the twelve people with sickles and half a football field are my own sums.",
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
print(OUT, len(page), "characters; words:", [c["words"] for c in CH], sum(c["words"] for c in CH), "; length", clock(RUN), "; facts:", found)
