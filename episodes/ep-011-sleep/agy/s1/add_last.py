"""Adds what the last check of 30 December 2026 missed: dates, places and names that stood in the script but in no row of facts.md.
Run from episodes/ep-011-sleep. Refuses to run twice."""
import json
import pathlib

SMITH = "https://www.smithsonianmag.com/science-nature/the-stubborn-scientist-who-unraveled-a-mystery-of-the-night-91514538/"
# row, group in script_sources.json, what it proves, page name, url, patterns on the page (S79 and S80 are in facts.md already)
NEW = [
    ("S79", "1. The temple", "Aristotle: the head gets heavy and we nod", "Aristotle, On Sleep and Sleeplessness", "https://classics.mit.edu/Aristotle/sleep.html",
     ["it weighs a person down and causes him to nod", "produce a heaviness in the head"]),
    ("S80", "What comes next", "Mars has two small moons", "NASA: Mars facts", "https://science.nasa.gov/mars/facts/", ["Mars has two small moons"]),
    ("S81", "1. The temple", "about 350 BC", "ToposText: the stones of Epidaurus", "https://topostext.org/work/648", ["Event Date: -350"]),
    ("S82", "2. The drum", "near New York, stone walls", "PBS: The Secret of Tuxedo Park", "https://www.pbs.org/wgbh/americanexperience/films/secret-tuxedo-park/",
     ["forty miles outside Manhattan", "Behind those stone walls"]),
    ("S83", "2. The drum", "a stone house with a tower", "Alfred Lee Loomis and his laboratory", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2900993", ["a huge stone mansion with a tower"]),
    ("S84", "2. The drum", "the 1930s", "IEEE Pulse: how sleep is measured", "https://www.embs.org/pulse/articles/polysomnography/", [r"Loomis, Harvey, and Hobart \(1937\)"]),
    ("S85", "2. The drum", "the doctor was German", "Wikipedia: Hans Berger", "https://en.wikipedia.org/wiki/Hans_Berger", ["was a German psychiatrist"]),
    ("S86", "2. The drum", "awake: small, quick waves", "OpenStax, Psychology 2e: stages of sleep", "https://openstax.org/books/psychology-2e/pages/4-3-stages-of-sleep",
     [r"While awake, our brain wave activity is dominated by beta waves", r"the highest frequency \(13.30 Hz\) and lowest amplitude"]),
    ("S87", "3. The cave", "Mammoth Cave is in Kentucky", "Wikipedia: Mammoth Cave National Park", "https://en.wikipedia.org/wiki/Mammoth_Cave_National_Park", ["Kentucky"]),
    ("S88", "4. The tomato fight", "Eugene Aserinsky, Kleitman, Chicago, Armond; the pens follow the eyes", "Smithsonian: The Stubborn Scientist", SMITH,
     ["his dissertation advisor, Nathaniel Kleitman", "at the University of Chicago", "8-year-old son, Armond", "telling Armond to look left, right, up and down. The ink pens jumped in concert with the boy.s eyes"]),
    ("S89", "5. The new ending", "in America; two weeks with the chord", "Smithsonian: can a sound stop bad dreams?",
     "https://www.smithsonianmag.com/science-nature/can-certain-sounds-help-sleepers-overcome-nightmares-180981031/",
     ["4 percent of adults in the United States have chronic nightmares", "every night for two weeks"]),
    ("S90", "5. The new ending", "Geneva is in Switzerland; two weeks", "ScienceAlert: the numbers",
     "https://www.sciencealert.com/nightmares-can-be-silenced-with-a-single-piano-chord-scientists-discover", ["University of Geneva in Switzerland", "two weeks of additional diary entries"]),
    ("S91", "What comes next", "his wife, at home in California", "AP, August 2012: Mars time", "https://www.mprnews.org/story/2012/08/19/news/mars-time",
     ["Oh.s wife, Bryn", "La Canada Flintridge, Calif"]),
]
f = pathlib.Path("facts.md")
t = f.read_text("utf-8")
assert "| S81 |" not in t, "already there"
rows = "".join(f"| {i} | {what} | {'; '.join(p.replace(chr(92), '').replace('13.30', '13-30').replace('boy.s', chr(98) + 'oy' + chr(39) + 's').replace('Oh.s', 'Oh' + chr(39) + 's') for p in pats)} | [{name}]({url}) |\n"
               for i, _, what, name, url, pats in NEW if f"| {i} |" not in t)
t = t.rstrip("\n") + "\n" + rows
t = t.replace("rows S74 to S80 came last, after the first critic and the first fact check.", "rows S74 to S91 came last, after the critics and the fact checks.")
f.write_text(t, "utf-8", newline="\n")

p = pathlib.Path("agy/script_sources.json")
d = json.loads(p.read_text("utf-8"))
group = {g["h"]: g for g in d}
for _, g, what, name, url, pats in NEW:
    group[g]["links"].append(dict(url=url, name=name, what=what, find=pats))
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8", newline="\n")
print("rows added:", rows.count("\n"), " links added:", len(NEW))
