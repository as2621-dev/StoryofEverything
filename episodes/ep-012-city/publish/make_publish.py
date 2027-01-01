"""publish.md, the text for the YouTube upload: the chapter times come from the scenes of the film (build_r1/plan12.py), the sound credits from the effects that are really in the mix.
Run from episodes/ep-012-city after the voice and the parts are final:  python -X utf8 publish/make_publish.py"""
import json, pathlib, sys
sys.path.insert(0, "build_r1")
from lib12 import PLAN, START
from plan12 import P
TITLE = "From 14 People Around a Fire to 33 Million in One City"
ALT = ["We Lived in the Wild for 300,000 Years. Then We Built Cities. Why?", "How 14 People Around a Fire Became a City of 33 Million"]
LEN = sum(c["frames"] for c in PLAN) / 30; ms = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"; at = {(c, s["id"]): START[c] + s["start"] for c in P for s in P[c]}
CH = [("c0", "lake", "A girl by a fire, 23,000 years ago"), ("c0", "today", "The same girl, in Tokyo"), ("c0", "roadmap", "Five simple things"),
      ("c1", "card1", "Chapter 1: The Baby"), ("c1", "help", "Why nobody raises a child alone"), ("c1", "circle", "Why a group can't get too big"), ("c1", "hand1", "How many people are there on Earth?"),
      ("c2", "card2", "Chapter 2: The Seed"), ("c2", "wild", "The wheat that can't let go"), ("c2", "carry", "Why nobody went back"),
      ("c3", "card3", "Chapter 3: The List"), ("c3", "shoplist", "The clay that won't forget"), ("c3", "jobs", "More than a hundred jobs"),
      ("c4", "card4", "Chapter 4: The Brick"), ("c4", "twobricks", "The same brick, 300 miles away"), ("c4", "view4", "Less and less rain"),
      ("c5", "card5", "Chapter 5: The Bread"), ("c5", "oxeats", "How do you feed so many?"), ("c5", "reaper", "The machine of 1831"), ("c5", "tocity", "New York, 1908"),
      ("c6", "combine", "Seventy loaves in nine seconds"), ("c6", "cook2", "A lunch box crosses Mumbai"), ("c6", "babies", "Since this film began")]
T = [0 if i == 0 else round(at[c, s] + .3) for i, (c, s, _) in enumerate(CH)]; assert all(b - a >= 10 for a, b in zip(T, T[1:] + [LEN])), [(ms(a), ms(b)) for a, b in zip(T, T[1:]) if b - a < 10]
chapters = "\n".join(f"{ms(t)} {n}" for t, (_, _, n) in zip(T, CH))
man = json.loads(pathlib.Path("../../assets/sfx/manifest.json").read_text(encoding="utf-8")); turn, credit = {}, []
for c in PLAN:
    for x in json.loads(pathlib.Path(f"build_r1/{c['id']}/proj/sfx.json").read_text(encoding="utf-8")):
        n = x["sfx"]; k = turn.get(n, 0); turn[n] = k + 1; v = man[n][k % len(man[n])]  # the mixer takes the files of a name in turn
        if v["license"] == "by" and v["credit"] not in credit: credit.append(v["credit"])
        assert v["license"] in ("cc0", "own", "by", "pd", "pixabay"), v
SRC = """The camp by the Sea of Galilee (Ohalo II): https://en.wikipedia.org/wiki/Ohalo_II
Help at birth in 296 peoples: https://pmc.ncbi.nlm.nih.gov/articles/PMC4305166/
The BaYaka, up to 15 helpers a day: https://www.eurekalert.org/news-releases/1007530
Hadza grandmothers: https://pmc.ncbi.nlm.nih.gov/articles/PMC5875731/
The village by the same lake (Smithsonian): https://www.smithsonianmag.com/history/when-did-humans-start-settling-down-180982328/
Wheat that holds on (PNAS): https://pmc.ncbi.nlm.nih.gov/articles/PMC4035951/
Did we tame the wheat? Yuval Noah Harari, "Sapiens": https://www.ynharari.com/topic/ecology/
People on Earth (Our World in Data): https://ourworldindata.org/population-growth
Uruk (OER Project): https://www.oerproject.com/-/media/BHP/PDF/Unit7/U7_Uruk_2014_1080L.pdf
The first writing (The Met): https://www.metmuseum.org/essays/the-origins-of-writing
Kushim's barley (Schøyen Collection): https://www.schoyencollection.com/24-smaller-collections/wine-beer/ms-1717-beer-inanna-uruk
Bathrooms and toys of Mohenjo-daro: https://www.harappa.com/blog/harappan-bathroom
Less rain (Woods Hole): https://www.whoi.edu/press-room/news-release/climate-change-likely-caused-migration--demise-of-ancient-indus-valley-civilization/
Two visitors in Vijayanagara: https://www.gutenberg.org/cache/epub/3310/pg3310-images.html
The machine of 1831 and Jo Anderson: https://ipoef.org/jo-anderson/
New York's people: https://en.wikipedia.org/wiki/Demographic_history_of_New_York_City
Cities today (United Nations, 2025): https://www.un.org/en/desa/WUP-2025
The lunch boxes of Mumbai: https://en.wikipedia.org/wiki/Dabbawala"""
snd = "\n".join(c.replace(", CC BY 4.0, ", ": ").replace(", CC BY 3.0, ", " (CC BY 3.0): ") for c in credit)
DESC = f"""A girl sits by a fire, 23,000 years ago. To see everybody she lives with, she doesn't even have to stand up: fourteen people. Today 33 million people live in Tokyo. How did we get from her fire to that city?

It took five simple things: a baby, a seed, a list, a brick and a loaf of bread. We follow the same girl through all of them, from a camp by the Sea of Galilee to one of the first villages, to Uruk, Mohenjo-daro, Vijayanagara, New York in 1908 and today's giant cities.

How many people do you live with, and how many live in your town or city? Tell us both numbers in the comments.

New stories twice a week. Subscribe so you don't miss the next one.

CHAPTERS
{chapters}

ABOUT THE NUMBERS
Nobody counted people long ago, so the numbers for the whole Earth are estimates: 2 to 8 million people 23,000 years ago, 14 to 45 million 5,000 years ago. One grain of wheat stands for one million people. The girl is made up; the places are real. Drawings and maps are schematic. Not everybody agrees that Kushim was a person's name. Less rain is probably why the cities by the Indus were left; nobody can prove it. For city sizes we use the United Nations' numbers of 2025: Tokyo 33 million; the biggest is now Jakarta with almost 42 million.

SELECTED SOURCES
{SRC}

MUSIC, SOUND AND PICTURES
Music: original score by Story of Everything Interesting.
Sounds from freesound.org, trimmed and mixed, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) unless noted:
{snd}

#history #cities #science"""
TAGS = "how cities began, history of cities, first cities, hunter gatherers, first villages, history of farming, how wheat was domesticated, sapiens, uruk, first writing, kushim, mohenjo daro, harappa, indus valley civilization, vijayanagara, hampi, mccormick reaper, new york 1908, tokyo population, megacities, world population, dabbawala, history for kids, history documentary, story of everything interesting"
PIN = "How many people do you live with, and how many live in your town or city? Tell us both numbers. 🌾 (One grain is one million people.)"
assert len(DESC) <= 5000, len(DESC); assert len(TAGS) <= 500, len(TAGS); assert all(len(x) <= 100 for x in [TITLE, *ALT]); assert "<" not in DESC and ">" not in DESC
last = START["c6"] + next(s["start"] for s in P["c6"] if s["id"] == "end")
pathlib.Path("publish.md").write_text(f"""# Upload kit: ep-012 The City, cut v1

## Title
{TITLE}

Alternates for Test & Compare:
- {ALT[0]}
- {ALT[1]}

## Description
```
{DESC}
```

## Tags
```
{TAGS}
```

## Pinned comment
```
{PIN}
```

## Settings
- Video file on the PC: `E:\\Youtube\\Story of Everything\\episodes\\ep-012-city\\final_v1\\film_c\\ep-012-city-v1.mp4` (1080p, {ms(LEN)}).
- Category: Education. Language: English. Audience: not made for kids. Licence: Standard.
- Subtitles: English, upload `captions-en.srt`, "With timing". The plain script is `script-en.txt`.
- Thumbnail: `publish/thumbnail-split.jpg` (From 14 to 33 million); `thumbnail-palm.jpg` (33 million in one city) and `thumbnail-fire.jpg` (How did we get here?) for Test & Compare.
- AI use (under "Attributes"): "Yes", because the narrator is a realistic AI voice, which YouTube asks creators to disclose. YouTube says the label does not limit the audience or earnings.
- End screen: from {ms(last + 1.5)} to the end ({ms(LEN)}). Put the round Subscribe button on the compass logo, one video on the left and one on the right; the picture leaves both sides free for them.
""", encoding="utf-8", newline="\n")
print(len(DESC), "characters in the description,", len(TAGS), "in the tags;", len(CH), "chapters; film", ms(LEN), "; credits:", len(credit)); print(chapters)
