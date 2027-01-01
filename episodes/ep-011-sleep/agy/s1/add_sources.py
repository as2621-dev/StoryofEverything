"""Adds the links that the script checks of 30 December 2026 asked for. Run from episodes/ep-011-sleep. Safe to run twice."""
import json
import pathlib

p = pathlib.Path("agy/script_sources.json")
d = json.loads(p.read_text("utf-8"))
group = {g["h"]: g for g in d}
NEW = {
    "The opening": [
        dict(url="https://pmc.ncbi.nlm.nih.gov/articles/PMC8162929/", name="Konkoly and others, 2021: who he was", what="a man of 19 and his favorite video game; the page never says that he was a student",
             find=[r"19-year-old American participant", r"the participant reported dreaming about his favorite video game", r"recruited by word of mouth, online forum"]),
    ],
    "3. The cave": [
        dict(url="https://www.scientificamerican.com/article/casting-light-on-astronaut-insomnia-iss-to-get-sleep-promoting-lightbulbs/", name="Scientific American: lamps for astronauts", what="lamps on the space station for morning and bedtime",
             find=[r"blue-shifted light promotes alertness \(useful in the morning", r"red-shifted light triggers sleepiness \(helpful at bedtime\)"]),
    ],
    "What comes next": [
        dict(url="https://www.mprnews.org/story/2012/08/19/news/mars-time", name="AP, August 2012: the three children", what="the oldest loves it, his sister wakes up too early",
             find=[r"13-year-old Braden, 10-year-old Ashlyn and 8-year-old Devyn", r"Ashlyn has the most difficulty sticking to the Mars rhythm", r"She tends to wake up too early", r"Braden thrives on the weird hours", r"David Oh, a flight director"]),
        dict(url="https://www.space.com/24701-how-long-does-it-take-to-get-to-mars.html", name="Space.com: how long to Mars", what="nine months; the 180 days in row S37 are a fast trip",
             find=[r"A one-way trip to the Red Planet would take nine months"]),
    ],
}
added = 0
for h, links in NEW.items():
    have = {(l["url"], l["what"]) for l in group[h]["links"]}
    for l in links:
        if (l["url"], l["what"]) not in have:
            group[h]["links"].append(l)
            added += 1
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8", newline="\n")
print("added", added)
