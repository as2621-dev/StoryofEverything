"""Builds episodes/ep-011-sleep/outline.html, outline 1 (one plain file). The film's words are in words.py, the drawings in
pictures.py, the page around them in outline_template.html, the links in sources.json."""
import html
import json
import pathlib

import pictures as pic
from words import CH, FRAMES, RUN, STEPS

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "outline.html"
TITLE = "The title. I’d take <b>“You Can Talk to Someone Inside Their Dream”</b>, the one you liked for the film about dreams. I had an AI compare seven titles blind, and it came first. Close behind it was “Scientists Can Now Reach You Inside a Nightmare”, but that could scare children. Is the first one all right?"
BEDS = [("10 o’clock", "Closed eyes, and nothing else. After the temple."), ("11 o’clock", "Waves of light. After the drum."), ("1 o’clock", "A clock inside her. After the cave."),
        ("3 o’clock", "Her dream, and the shadow. She wakes up. After the tomato fight."), ("3 o’clock, two weeks later", "The shadow is her whale. After the new ending.")]
BED_ALT = ["Nora is asleep in her bed. A small toy whale lies on the blanket.", "The same bed. A wave of light runs over the blanket.", "The same bed with the wave, and now a small clock over her head.",
           "Above the bed we see her dream: something big and dark over the roofs of a town.", "The same dream. The shadow has turned into a blue whale, and Nora sits on its back."]
SPARES = [("mask", "The mask", "Sydney, 1980. A man stops breathing again and again in his sleep. A doctor takes the motor of a vacuum cleaner and lets it blow air through a mask. The man sleeps for about seven hours and feels awake for the first time in years. It is the best one to swap in, for the cave for example. I left it out because it has nothing to do with dreams.", "A red vacuum cleaner with a hose that leads to a mask."),
          ("animals", "The penguins", "Some penguins take more than 10,000 naps a day, about four seconds each. Funny and good to look at. But nobody in it solves a problem.", "Four penguins on the ice, three have their eyes closed."),
          ("twice", "Two nights in one", "Before there was electric light, many people slept twice, says one historian. In between they were up for about an hour, prayed or visited the neighbors. Other researchers doubt that it was common.", "A person in a nightcap sits by the fire with a cup. The bed behind is empty."),
          ("bears", "The long sleep", "Bears sleep through the winter. Could people sleep all the way to Mars? In the film this is only two sentences at the end, because nobody can do it yet.", "A bear and a cub are asleep in a cave under the snow.")]
DECIDED = [("Egypt opens the film, not the Greek temple", "The Egyptian book is almost 900 years older than the boy in the temple, and it already has a cure for bad dreams. That is exactly where the film ends up. The scribe owned the book. If he ever used the cure, nobody knows, so the text only says what is in the book."),
           ("Nora is invented", "Everybody else is real. She holds the film together and shows what the help feels like from the inside. Her drawing follows the method that doctors recommend. That it works after two weeks fits the study in Geneva, but she has no headband. For many people it takes longer, so the film says that it takes practice."),
           ("What makes it right for children", "The bad dream is only a shadow over the roofs, and we never see a monster. No needles, no open brains. The sailboat is fine, and the film says so at once. The boy in the temple is just “sick”, without details. The snakes in the temple, which were harmless, are left out."),
           ("Not medical advice", "No medicine, no doses, no promises. The film says that a new ending takes practice and doesn’t work for everybody, and that you should tell your parents or a doctor when bad dreams keep coming back."),
           ("Your point about nightmares gets the longest chapter", "It has two and a half minutes. People who have lived through something terrible often have nightmares, too, and the same method is recommended for them. The film doesn’t go into that, because children are watching. Would you like one sentence about it? Then write it in the box of chapter 5."),
           ("“Nobody knows why we sleep”", "That would be too strong. A lot is known about what sleep is good for. So the film says that scientists don’t agree on the real reason."),
           ("What is not certain", "The study with the piano chord had only 36 people, and I found nobody who has repeated it yet. The person who signaled for help from a nightmare is one single case from November 2026, and other scientists have not checked the report yet. And of the questions asked in dreams in 2021, fewer than one in five got a right answer."),
           ("Not everybody agrees about the cave", "Only one of the two men kept his old clock. The student got used to 28 hours. The film says both. That there is a clock in the brain, and where it is, was found much later.")]

svg = lambda what, label, box="240 170": f'<svg viewBox="0 0 {box}" role="img" aria-label="{html.escape(label)}">{what}</svg>'
clock = lambda s: f"{s // 60}:{s % 60:02d}"
paras = lambda c: "".join(f"<p>{t}</p>" for t in c["text"])
when = lambda c: f'<p class="time">{clock(c["a"])} to {clock(c["b"])}</p><div class="track" style="--a:{c["a"]};--b:{c["b"]}"><i></i></div>'
note = lambda i, about: f'<label class="own" for="n-{i}">Your note on {about}<textarea id="n-{i}" data-id="{i}" rows="2"></textarea><span class="said" role="status"></span></label>'
assert CH[0]["a"] == 0 and CH[-1]["b"] == RUN and all(p["b"] == q["a"] for p, q in zip(CH, CH[1:]))
by_id = {s["id"]: (i, s) for i, s in enumerate(STEPS, 1)}

rows = []
for c in CH[1:]:
    side = "".join(f'<div{k}><b>{t}</b><p>{c[f]}</p></div>' for f, t, k in (("good", "What it gave us", ' class="good"'), ("back", "Back at Nora’s bed", ""), ("shot", "On screen", "")) if f in c)
    if c["id"] in by_id:
        i, s = by_id[c["id"]]
        fig, head, about = svg(pic.STEPS[c["id"]], s["alt"]) + f'<span>{s["when"]}</span>', f'{i}. {s["h"]}: {s["q"]}', f'chapter {i}'
    else:
        fig, head, about = svg(pic.mars, "Night on Mars. A child sleeps in a bed under a glass roof. A blue whale swims through the sky over red hills.") + "<span>The last picture</span>", "What comes next", "the ending"
    rows.append(f'<section class="floor f{c["floor"]}" id="{c["id"]}"><div class="in ch"><div class="fig">{fig}</div><div class="txt"><h3>{head}</h3>{when(c)}{paras(c)}</div><div class="side">{side}</div>{note(c["id"], about)}</div></section>')

SRC = json.loads((HERE / "sources.json").read_text("utf-8"))
assert all(l["url"].startswith("https://") for g in SRC for l in g["links"])
found = sum(len(l["find"]) for g in SRC for l in g["links"])
page = (HERE / "outline_template.html").read_text("utf-8")
for k, v in {
    "CURE": svg(pic.cure, "A man in ancient Egypt sits by an oil lamp at night and rubs bread and herbs on his face."),
    "VOICE": svg(pic.voice, "A student is asleep and dreams of a video game. A speech bubble asks: 8 minus 6?"),
    "STRIP": "".join(f"<figure>{svg(p, alt)}<figcaption>{cap}</figcaption></figure>" for p, (cap, alt) in zip(pic.OPENING, FRAMES, strict=True)),
    "OPENING": when(CH[0]) + paras(CH[0]), "NOTE_OPENING": note("opening", "the opening"), "NOTE_STRUCTURE": note("structure", "the five chapters and the structure"), "NOTE_SPARES": note("spares", "the other chapters"),
    "STEPS": "".join(f'<li>{svg(pic.STEPS[s["id"]], s["alt"])}<div><p class="q">{s["q"]}</p><p><b>{i}. {s["h"]}</b></p><p class="when">{s["when"]}</p><p>{s["text"]}</p></div></li>' for i, s in enumerate(STEPS, 1)),
    "BEDS": "".join(f"<li>{svg(pic.nora(k), BED_ALT[k])}<b>{t}</b><span>{x}</span></li>" for k, (t, x) in enumerate(BEDS)),
    "TITLE": TITLE, "CHAPTERS": "\n  ".join(rows),
    "SPARES": "".join(f"<div>{svg(pic.SPARES[k], alt)}<h3>{h}</h3><p>{t}</p></div>" for k, h, t, alt in SPARES),
    "DECIDED": "".join(f"<div><h3>{h}</h3><p>{t}</p></div>" for h, t in DECIDED),
    "SOURCES": "".join(f'<div><h3>{g["h"]}</h3><ul>' + "".join(f'<li><a href="{html.escape(l["url"])}">{html.escape(l["name"])}</a></li>' for l in g["links"]) + "</ul></div>" for g in SRC),
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 29 December 2026. The soup pot, the old watch, the sofa and the ten-story house are my own comparisons.",
    "RUN": str(RUN),
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, "something is not filled in"
OUT.write_text(page, encoding="utf-8", newline="\n")
words = [sum(len(html.unescape(t).split()) for t in c["text"]) for c in CH]
print(OUT, len(page), "characters; words:", words, sum(words), "; a minute:", [round(w / (c["b"] - c["a"]) * 60) for w, c in zip(words, CH)], "; facts:", found)
