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
    side = "".join(f'<div{k}><b>{name}</b><p>{c[f]}</p></div>' for f, name, k in (("good", "What it gave us", ' class="good"'), ("back", "Back in the elevator", ""), ("shot", "On screen", "")) if f in c)
    if c["id"] in by_id:
        i, s = by_id[c["id"]]
        fig = svg(pic.STEPS[c["id"]], s["alt"])
        if c["id"] == "dirt":
            fig = svg(pic.stink(), "London in green light. A man with a top hat holds a cloth to his nose. Beside him hangs a wet red curtain, behind him the river and Parliament.") + "<span>London, summer 1858</span>" + fig + "<span>Chicago, 1860</span>"
        else:
            fig = (svg(pic.desert(), "A white-hot desert with a boy who holds up a shining stone. Below him, inside the rock, is a cool home with a bed, a lamp and a table.") + "<span>Coober Pedy, Australia</span>" if c["id"] == "room" else "") + fig + (f'<span>{s["when"]}</span>' if c["id"] != "room" else "<span>Helsinki, today</span>")
        head, ask = f'<i class="n">{i}</i>{s["h"]}', f'<p class="ask">{s["q"]}</p>'
    else:
        fig = svg(pic.end(), "Someone in a small space suit holds a lamp up to the hole. Behind it are light, trees, a house and two people who wave.") + "<span>The last picture</span>"
        head, ask = "The end: Mars", ""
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
grow, wide = pic.growth()
page = (HERE / "outline_template.html").read_text("utf-8")
for k, v in {
    "PICTURES": (HERE / "pictures.css").read_text("utf-8").strip(),
    "TURKEY": svg(pic.under(), "A house cut open from the side. A man in the basement has broken through the wall. Behind it many rooms go down into the rock: goats, jars, a well, people round a fire, a round stone door, a church.", "400 340"),
    "MARS": svg(pic.under(True), "The same picture on Mars. Someone in a space suit stands at the same hole. Behind it are the same rooms, now with trees, a pool of water, a red train, beds, people and a machine for air.", "400 340"),
    "STRIP": "".join(f'<figure>{svg(p, alt)}<figcaption>{cap}</figcaption></figure>' for p, (cap, alt) in zip(pic.OPENING, FRAMES, strict=True)),
    "OPENING": when(CH[0]) + paras(CH[0]) + "<p><b>On screen</b> With each name, one button of the elevator lights up.</p>",
    "NOTE_OPENING": note("opening", "the opening"), "NOTE_STRUCTURE": note("structure", "the structure"), "NOTE_SPARES": note("spares", "these chapters"),
    "STEPS": "".join(f'<li>{svg(pic.STEPS[s["id"]], s["alt"])}<div><h3><i class="n">{i}</i>{s["h"]}</h3><p class="when">{s["when"]}</p><p class="q">{s["q"]}</p><p>{s["text"]}</p><p class="far">{s["far"]}</p></div></li>' for i, s in enumerate(STEPS, 1)),
    "SPARES": "".join(f'<div>{svg(pic.SPARE[s["id"]], s["alt"])}<h3>{s["h"]}</h3><p class="when">{s["when"]}</p><p>{s["text"]}</p><p><b>{s["swap"].split(".")[0]}.</b>{s["swap"].split(".", 1)[1]}</p></div>' for s in SPARES),
    "SHAFT": svg(pic.shaft(), "An elevator shaft under a city. Five floors: Water, Rome, 1 million. Dirt, London 1900, 6.5 million. Trains, New York 1950, 12.5 million. Floods, Tokyo 2000, 30 million. Room, Jakarta 2025, 42 million. At the very bottom: Mars.", "400 690"),
    "GROWTH": svg(grow, "Six circles that get bigger: 3000 BC 40,000 people, Rome 1 million, 1900 6.5 million, 1950 12.5 million, 2000 30 million, 2025 42 million.", f"{wide} 200"),
    "DECIDED": "\n    ".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in DECIDED), "TITLE": TITLE,
    "CHAPTERS": "\n  ".join(rows), "SOURCES": src, "RUN": str(RUN), "LENGTH": {13: "13", 14: "14"}.get(round(RUN / 60), "?") if abs(RUN / 60 % 1 - .5) > .2 else f"{RUN // 60} and a half",
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 29 December 2026. The numbers of the flood hall and of Tokyo in 2000 are in two PDF files, and I looked those up by hand. How a sponge, a piano stool and cool sand work is common knowledge. The hair under the ruler, the circle on the map (15 miles an hour by train) and the ten-year-old are my own sums.",
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
print(OUT, len(page), "characters; words:", [c["words"] for c in CH], sum(c["words"] for c in CH), "; length", clock(RUN), "; facts:", found)
