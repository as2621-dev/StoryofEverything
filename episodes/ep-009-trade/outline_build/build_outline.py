"""Builds episodes/ep-009-trade/outline.html, outline 3 (one plain file). The words are in story.py, the drawings in pictures.py,
the page around them in outline_template.html, the links in sources.json. The older ones and their builders: outline-v1.html, v1/, outline-v2.html, v2/."""
import html
import json
import pathlib

import pictures as pic
from story import CH, FRAMES, NOW, PROOFS, READERS, RUN, SPARES, STEPS, TITLE

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "outline.html"

svg = lambda what, label, box="240 170": f'<svg viewBox="0 0 {box}" role="img" aria-label="{html.escape(label)}">{what}</svg>'
clock = lambda s: f"{s // 60}:{s % 60:02d}"
paras = lambda c: "".join((f"<h4>{c['parts'][i]}</h4>" if i in c.get("parts", {}) else "") + f"<p>{t}</p>" for i, t in enumerate(c["text"]))
when = lambda c: f'<p class="time">{clock(c["a"])} to {clock(c["b"])}</p><div class="track" style="--a:{c["a"]};--b:{c["b"]}"><i></i></div>'
note = lambda i, about: f'<label class="own" for="n-{i}">Your note on {about}<textarea id="n-{i}" data-id="{i}" rows="2"></textarea><span class="said" role="status"></span></label>'
by_id = {s["id"]: (i, s) for i, s in enumerate(STEPS, 1)}
assert CH[0]["a"] == 0 and CH[-1]["b"] == RUN and all(p["b"] == q["a"] for p, q in zip(CH, CH[1:]))

rows = []
for c in CH[1:]:
    side = "".join(f'<div{k}><b>{t}</b><p>{c[f]}</p></div>' for f, t, k in (("good", "What it gave us", ' class="good"'), ("back", "Back to the cloth", ""), ("shot", "On screen", "")) if f in c)
    if c["id"] in by_id:
        i, s = by_id[c["id"]]
        fig, head = f'<div class="fig"><i class="n">{i}</i><b>{s["ask"]}</b><span>{s["when"]}</span></div>', f'{s["h"]}: {s["topic"] if s["topic"].startswith("Harappa") else s["topic"][0].lower() + s["topic"][1:]}'
    else:
        fig = f'<div class="fig last">{svg(pic.record(), "A golden record floats in the light of a strange star. A hand with three fingers reaches for it.")}<span>The last picture, out between the stars</span></div>'
        head = "What comes next"
    trio = "" if c["id"] != "rice" else '<div class="trio">' + "".join(f'<div><h4>{h}</h4><div class="pair">' + "".join(f"<figure>{svg(pic.NOW[k], alt)}<figcaption>{cap}</figcaption></figure>" for k, cap, alt in two) + "</div></div>" for h, two in NOW) + "</div>"
    rows.append(f'''<section class="floor f{c["floor"]}" id="{c["id"]}"><div class="in ch">
    {fig}
    <div class="txt"><h3>{head}</h3>{when(c)}{paras(c)}</div>
    <div class="side">{side}</div>
    {trio}
    {note(c["id"], "the end" if c["id"] == "end" else f"chapter {by_id[c['id']][0]}")}
  </div></section>''')

SRC = json.loads((HERE / "sources.json").read_text("utf-8"))
known = {l["url"] for g in SRC for l in g["links"]}
assert all(u.startswith("https://") for u in known) and all(p[3] in known for _, cards in PROOFS for p in cards)
link = lambda url, name: f'<a href="{html.escape(url)}">{html.escape(name)}</a>'
src = "".join(f'<div><h3>{g["part"]}</h3><ul>{"".join(f"<li>{link(l["url"], l["name"])}</li>" for l in g["links"])}</ul></div>' for g in SRC)
found = sum(len(l["find"]) for g in SRC for l in g["links"])
page = (HERE / "outline_template.html").read_text("utf-8")
for k, v in {
    "STONE": svg(pic.hero_stone(), "Somebody stands in the grass and holds up a shiny black stone. Far behind, a volcano is smoking.", "400 340"),
    "MOON": svg(pic.hero_moon(), "On the Moon stands a glass jar with gray dust. Its price tag says one dollar. Behind it a lander lies on its side, and the Earth is in the sky.", "400 340"),
    "CLOTH": svg(pic.cloth(), "A big cloth with a map of the world and a fold in the Atlantic. The five things are sewn on: 1 the stone in Kenya, 2 the bead in Iraq, 3 the peppercorn in Britain, 4 the chili in India, 5 the rice in Japan. Red threads run between them, many of them to India. Small yellow lights on the threads are ships. One thread leaves the cloth at the top right and goes to the Moon. Above the cloth floats a white wrench without a thread.", "560 366"),
    "STRIP": "".join(f'<figure>{svg(p, alt)}<figcaption>{cap}</figcaption></figure>' for p, (cap, alt) in zip(pic.OPENING, FRAMES, strict=True)),
    "OPENING": when(CH[0]) + paras(CH[0]) + "<p><b>On screen</b> With the last line the cloth is rolled out, still without a stitch, and the five things roll onto it.</p>",
    "NOTE_OPENING": note("opening", "the opening"), "NOTE_STRUCTURE": note("structure", "the five things and the cloth"), "NOTE_PROOFS": note("proofs", "the proofs and the Silk Road"), "NOTE_SPARES": note("spares", "the other chapters"),
    "STEPS": "".join(f'<li style="--i:{i}">{svg(pic.STEPS[s["id"]], s["alt"])}<div><p class="circle"><i class="n">{i + 1}</i>{s["ask"]}</p><h3>{s["h"]}</h3><p class="topic">{s["topic"]}</p><p class="when">{s["when"]}</p><p>{s["text"]}</p><p class="far">{s["far"]}</p></div></li>' for i, s in enumerate(STEPS)),
    "PROOFS": "".join(f'<h3>{h}</h3><div class="proofs">' + "".join(f'<div>{svg(pic.PROOF[i], alt, "240 140")}<h4>{t}</h4><p>{text} {link(url, "Source")}</p></div>' for i, t, text, url, alt in cards) + "</div>" for h, cards in PROOFS),
    "SPARES": "".join(f'<div>{svg(pic.SPARE[i], alt)}<h3>{h}</h3><p>{text}</p><p>{where}</p></div>' for i, h, text, where, alt in SPARES),
    "TITLE": TITLE, "READERS": READERS, "CHAPTERS": "\n  ".join(rows), "SOURCES": src, "RUN": str(RUN),
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 30 December 2026. The distances are straight lines on the map. They and the comparisons with a backpack, 30 miles on a wagon, 2,000 camels, 7,000 soldiers, 10,000 trucks, five times the wheat of the Earth, a line of boxes 90 miles long and ten times around the Earth are my own sums.",
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
words = [sum(len(html.unescape(t).split()) for t in c["text"]) for c in CH]
print(OUT, len(page), "characters; words:", words, sum(words), "; a minute:", [round(w / (c["b"] - c["a"]) * 60) for w, c in zip(words, CH)], "; facts:", found)
