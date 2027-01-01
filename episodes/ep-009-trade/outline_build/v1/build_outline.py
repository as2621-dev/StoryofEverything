"""Builds episodes/ep-009-trade/outline.html, outline 1 (one plain file). The words are in story.py, the drawings in pictures.py,
the page around them in outline_template.html, the links in sources.json. Pattern: ep-008-helicopter/outline_build/v2."""
import html
import json
import pathlib

import pictures as pic
from story import CH, FRAMES, RUN, SPARES, STEPS, TITLE

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent.parent / "outline-v1.html"

svg = lambda what, label, box="240 170": f'<svg viewBox="0 0 {box}" role="img" aria-label="{html.escape(label)}">{what}</svg>'
clock = lambda s: f"{s // 60}:{s % 60:02d}"
paras = lambda c: "".join(f"<p>{t}</p>" for t in c["text"])
when = lambda c: f'<p class="time">{clock(c["a"])} to {clock(c["b"])}</p><div class="track" style="--a:{c["a"]};--b:{c["b"]}"><i></i></div>'
note = lambda i, about: f'<label class="own" for="n-{i}">Your note on {about}<textarea id="n-{i}" data-id="{i}" rows="2"></textarea><span class="said" role="status"></span></label>'
by_id = {s["id"]: (i, s) for i, s in enumerate(STEPS, 1)}
assert CH[0]["a"] == 0 and CH[-1]["b"] == RUN and all(p["b"] == q["a"] for p, q in zip(CH, CH[1:]))

rows = []
for c in CH[1:]:
    side = "".join(f'<div{k}><b>{t}</b><p>{c[f]}</p></div>' for f, t, k in (("good", "What it gave us", ' class="good"'), ("back", "Back to the cloth", ""), ("shot", "On screen", "")) if f in c)
    if c["id"] in by_id:
        i, s = by_id[c["id"]]
        fig, head = f'<div class="fig"><i class="n">{i}</i><b>{s["ask"]}</b><span>{s["when"]}</span></div>', s["h"]
    else:
        fig = f'<div class="fig last">{svg(pic.voyager(), "A spacecraft with a golden record among the stars. A red thread leads to it from the small Earth.")}<span>The last picture, out between the stars</span></div>'
        head = "What comes next"
    rows.append(f'''<section class="floor f{c["floor"]}" id="{c["id"]}"><div class="in ch">
    {fig}
    <div class="txt"><h3>{head}</h3>{when(c)}{paras(c)}</div>
    <div class="side">{side}</div>
    {note(c["id"], "the " + c["id"])}
  </div></section>''')

SRC = json.loads((HERE / "sources.json").read_text("utf-8"))
assert all(l["url"].startswith("https://") for g in SRC for l in g["links"])
src = "".join(f'<div><h3>{g["part"]}</h3><ul>{"".join(f"<li><a href={chr(34)}{html.escape(l["url"])}{chr(34)}>{html.escape(l["name"])}</a></li>" for l in g["links"])}</ul></div>' for g in SRC)
found = sum(len(l["find"]) for g in SRC for l in g["links"])
page = (HERE / "outline_template.html").read_text("utf-8")
for k, v in {
    "BEACH": svg(pic.hero_beach(), "An empty beach. Pots, jars, rolls of cloth and a pile of gold lie on the sand. A ship waits on the water.", "400 340"),
    "GARDEN": svg(pic.hero_garden(), "A house with a garden. A drone high up lowers a box on a wire onto the grass.", "400 340"),
    "CLOTH": svg(pic.cloth(), "A big cloth with a map of the world. Red threads run across it: 1 in Africa, 2 from China to Rome, 3 from Africa to India and Malacca, 4 across the Atlantic, 5 across all oceans. One thread leaves the cloth at the top right.", "560 330"),
    "STRIP": "".join(f'<figure>{svg(p, alt)}<figcaption>{cap}</figcaption></figure>' for p, (cap, alt) in zip(pic.OPENING, FRAMES, strict=True)),
    "OPENING": when(CH[0]) + paras(CH[0]) + "<p><b>On screen</b> With the last line the big cloth is rolled out, still without a stitch.</p>",
    "NOTE_OPENING": note("opening", "the opening"), "NOTE_STRUCTURE": note("structure", "the five chapters and the cloth"), "NOTE_SPARES": note("spares", "the other chapters"),
    "STEPS": "".join(f'<li style="--i:{i}">{svg(pic.STEPS[s["id"]], s["alt"])}<div><p class="circle"><i class="n">{i + 1}</i>{s["ask"]}</p><h3>{s["h"]}</h3><p class="when">{s["when"]}</p><p>{s["text"]}</p><p class="far">{s["far"]}</p></div></li>' for i, s in enumerate(STEPS)),
    "SPARES": "".join(f'<div>{svg(pic.SPARE[i], alt)}<h3>{h}</h3><p>{text}</p><p>{where}</p></div>' for i, h, text, where, alt in SPARES),
    "TITLE": TITLE, "CHAPTERS": "\n  ".join(rows), "SOURCES": src, "RUN": str(RUN),
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 29 December 2026. The comparisons with 500 camels and 12,000 trucks are my own sums, and the thing from home in each chapter is common knowledge.",
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
words = [sum(len(html.unescape(t).split()) for t in c["text"]) for c in CH]
print(OUT, len(page), "characters; words:", words, sum(words), "; a minute:", [round(w / (c["b"] - c["a"]) * 60) for w, c in zip(words, CH)], "; facts:", found)
