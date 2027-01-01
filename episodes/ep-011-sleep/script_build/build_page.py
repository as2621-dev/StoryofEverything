"""script_v1.html: the reading page of tools/build_script_page.py with our own drawings from the outline in it.

    python script_build/build_page.py "<link of the document>"

The PDF comes from it with script_build/pdf.js.
"""
import html
import pathlib
import subprocess
import sys

EP = pathlib.Path(__file__).resolve().parent.parent
ROOT = EP.parent.parent
OUT = EP / "script_v1.html"
sys.path.insert(0, str(EP / "outline_build"))
import pictures as pic  # noqa: E402

DOC = sys.argv[1] if len(sys.argv) > 1 else ""
NOTE = (EP / "script_build" / "note.html").read_text("utf-8").replace("{{DOC}}", html.escape(DOC))
subprocess.run([sys.executable, str(ROOT / "tools/build_script_page.py"), str(EP), "The Sleep", str(OUT), "--lede",
                "One girl, the hours of one night, and five questions about sleep and dreams.", "--note", NOTE, "--collection", "script-v1"], check=True, cwd=ROOT)
page = OUT.read_text("utf-8")

svg = lambda what, label: f'<svg viewBox="0 0 240 170" role="img" aria-label="{html.escape(label)}">{what}</svg>'
# the first words of a paragraph -> the drawings that stand above it
PICS = {
    "Egypt, about 3,200 years ago.": [(pic.cure, "A man in ancient Egypt sits by an oil lamp and rubs bread and herbs on his face.")],
    "America, a few years ago.": [(pic.voice, "A young man is asleep and dreams of a video game. A speech bubble asks: 8 minus 6?"), (pic.eyes_answer, "Two closed eyes move left and right, twice.")],
    "One of them was a boy named Euphanes.": [(pic.temple, "A boy sleeps in the long hall of a Greek temple. A dog lies beside him, and five little bones lie on the floor.")],
    "Ten o'clock.": [(pic.nora(0), "Nora is asleep in her bed. A small toy whale lies on the blanket.")],
    "Henry's father thought": [(pic.drum, "A long drum of white paper in a room with castle windows. Pens draw waves on it.")],
    "Eleven o'clock.": [(pic.nora(1), "The same bed. A slow wave of light runs over the blanket.")],
    "Kentucky, June 1938.": [(pic.cave, "Two men with a lantern beside two beds in a dark cave.")],
    "One o'clock.": [(pic.nora(2), "The same bed with the wave, and now a small clock over her head.")],
    "Later, Kleitman and another student": [(pic.eyes, "Two big eyes follow tomatoes that two people throw at each other.")],
    "Three o'clock.": [(pic.nora(3), "Above the bed we see her dream: something big, dark and soft over the roofs of a town.")],
    "The next day, Nora sits": [(pic.ending, "A hand draws a blue whale over a gray shadow, at a table in the sun.")],
    "This time, Nora looks up.": [(pic.nora(4), "The same dream. The shadow has turned into a blue whale, and Nora sits on its back.")],
    "Mars, some night in the future.": [(pic.mars, "Night on Mars. A child sleeps under a glass roof. A blue whale swims through the sky over red hills.")],
}
for start, drawings in PICS.items():
    at = page.index(f'<p class="narr">{html.escape(start)}')
    para = page.rindex('<div class="para">', 0, at)
    page = page[:para] + f'<div class="pics n{len(drawings)}">' + "".join(svg(d, a) for d, a in drawings) + "</div>" + page[para:]
page = page.replace("</style>", """.pics { display: grid; gap: 12px; margin-left: 3.6rem; max-width: 22rem; }
.pics.n2 { grid-template-columns: 1fr 1fr; max-width: none; }
.pics svg { display: block; width: 100%; height: auto; border-radius: 10px; }
.cues.tail { grid-column: 1; }  /* the shared tool puts it in column 2, which splits the whole section */
.note p { margin: 0 0 .6rem; } .note p:last-child { margin: 0; }
@media (max-width: 480px) { .pics { margin-left: 0; } }
</style>""", 1)
OUT.write_text(page, "utf-8", newline="\n")
print("drawings:", page.count('class="pics'), "size:", len(page.encode("utf-8")) // 1024, "KB")
