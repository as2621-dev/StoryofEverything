"""The City, cut v1: the review page. One clip per shot, chapter by chapter, a big box for notes beside each; the page is The Freezer's (episodes/ep-007-freezer/review/index.v1.html).
Shots = the scenes of build_r1/plan12.py, short neighbours together; each shot's narration is found by the times of the words, not typed.
Run from episodes/ep-012-city after the final mix:
  uv run --no-project --with numpy python -X utf8 review/build_v1_page.py <video> <drive link or ""> [--page-only | --list]"""
import json, pathlib, re, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE = sys.argv[1:3]; TAG = "v1"; BASE = "../ep-007-freezer/review/index.v1.html"
R = pathlib.Path("review"); OUT = R / TAG; sys.path.insert(0, "build_r1")
from lib12 import CH, EPW, PLAN, START, TL, tok
from plan12 import P
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
TOTAL = sum(c["frames"] for c in PLAN) / 30
if "--list" not in sys.argv: assert abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout) - TOTAL) < .1, "the video is not the whole film"
TITLES = {"c0": "Intro: from a fire to a city", "c1": "Chapter 1: The Baby", "c2": "Chapter 2: The Seed", "c3": "Chapter 3: The List", "c4": "Chapter 4: The Brick", "c5": "Chapter 5: The Bread", "c6": "The end: today, and what comes next"}
# first scene of the shot (the scenes after it belong to it until the next one is named): what is on screen
K = {
 "c0": [("lake", "An evening by a lake, 23,000 years ago. The girl sits by the fire with her family"), ("hut", "Her mother is in the hut. Fourteen people"), ("nocity", "The dark Earth: not one city"), ("today", "The same girl turns round: the lake becomes Tokyo"), ("lift", "The elevator: almost 1,500 feet up"), ("tokyo", "Houses as far as she can see: 33 million people"),
        ("question", "From her fire to this city"), ("intro", "The channel intro; today the pelican brings a clay ox"), ("roadmap", "Five things, five chapters"), ("ages", "The highest place of every age, and the clothes of the time")],
 "c1": [("card1", "Card 1 opens to the full picture"), ("night", "Night: two women go into the hut, the girl puts one more branch on the fire"), ("cry", "A small cry from the hut; birds fly up. Now they are fifteen"), ("map1", "The camp is real: six huts by the Sea of Galilee"), ("mud", "The lake covers them with mud, and later people dig them out"), ("help", "Four parts of the world: somebody helps when a baby is born"),
        ("foal", "A baby horse runs with the herd after a few hours"), ("year", "A child needs about a year just to walk"), ("cook", "Dinner with a baby on the arm, day after day"), ("turns", "They stay close together and take turns"), ("bayaka", "The BaYaka: up to fifteen people a day look after one small child"), ("hadza", "The Hadza: grandmothers dig up roots for the whole family"),
        ("alone", "Nobody can raise a child alone"), ("circle", "The camp from above: the food around it is soon gone"), ("walkon", "Everybody walks on"), ("gather", "More than a hundred people come together"), ("tribe", "Many small camps become one tribe"), ("hand1", "The hand: one grain for every million people. Three grains"), ("palm", "All of us in her hand"), ("long", "300,000 years of walking. What could make them stop?")],
 "c2": [("card2", "Card 2 opens to the full picture"), ("later", "The same lake, eleven thousand years later: round stone houses"), ("food", "Gazelles, fish and wild grain"), ("grind", "The grinding stone that weighs two hundred pounds; nobody carries it around"), ("wild", "Her hand on the wild wheat: the grains fall off"), ("stayon", "On a few plants the grains stay on"), ("years", "They plant some of them, year after year"),
        ("needs", "The wheat can't spread its seeds any more. It needs us"), ("work", "Stones, weeds, water: more work"), ("tame", "Did we tame the wheat, or did the wheat tame us? (an idea from the book Sapiens)"), ("carry", "A mother who walks carries her child for four years"), ("spacing", "A child every three or four years, or every two"), ("loop", "More children, more bread, bigger fields; no way back"),
        ("hill", "From the hill above the village she can still see everybody"), ("hand2", "The hand: four grains"), ("grow", "The village grows, and nobody knows everybody any more")],
 "c3": [("card3", "Card 3 opens to the full picture"), ("urukmap", "Uruk, five thousand years ago"), ("canal", "The canals: about forty thousand people, and almost all are strangers"), ("potter", "Her father makes bowls all day"), ("queue", "The long line in front of the storehouse"), ("who", "Who has already had some? How much is for her?"), ("shoplist", "A shopping list of today"), ("tablet", "Clay from the river: one sign for barley, others for how much"),
        ("dries", "It dries and won't forget, and the girl gets her barley"), ("kushim", "One list is signed: Kushim"), ("hero", "Not a king, not a hero"), ("tubs", "Barley for eight hundred bathtubs"), ("jobs", "More than a hundred jobs"), ("need", "One bakes, one builds, one makes the bowls"), ("orders", "A few give the orders, many carry the baskets"), ("climb3", "The girl climbs the temple stairs, as far as they let her"),
        ("view3", "People so small that she can't tell who is who"), ("hand3", "The hand: a pinch of grain"), ("dirty", "Dirty water in the streets. Where can it go?")],
 "c4": [("card4", "Card 4 opens to the full picture"), ("bath", "A bathroom, forty-five hundred years old"), ("drain", "Her clay ox slips into the drain"), ("houses", "A bathroom in almost every house"), ("mstreet", "Mohenjo-daro, by the river Indus"), ("wells", "A house cut open: clean water comes up, dirty water runs away"), ("twobricks", "Harappa, more than 300 miles away: bricks of the same shape"), ("blocks", "Building blocks: if all the pieces fit, many people can build together"),
        ("thousand", "More than a thousand towns and villages"), ("seal", "No palace, no grave of a king, and a writing that nobody can read"), ("toys", "Toys made of clay in the drains"), ("kidbath", "Children took their toys into the bathroom"), ("view4", "The view from the high part of the city"), ("hand4", "The hand: still only a pinch"), ("dry", "It rains less and less, and the people move away"), ("feed", "Bricks can't feed a city")],
 "c5": [("card5", "Card 5 opens to the full picture"), ("jam", "India, five hundred years ago: a traffic jam of oxen"), ("vmap", "Vijayanagara, probably the biggest city in India"), ("market", "The market: oranges, limes, pearls, rubies, roses"), ("roses", "Roses as much as food"), ("hillclimb", "A visitor from Portugal climbs a hill, and the girl goes with him"), ("vview", "The city goes on behind the next hills"), ("hand5", "The hand: a spoonful"),
        ("oxeats", "If you carry grain a long way, you and your ox eat some of it"), ("canals", "Fields and canals right inside the city walls"), ("sickle", "All the grain is cut by hand"), ("football", "A football field full of grain: not even half of it in one day"), ("nineten", "Around 1800: nine out of ten people live in the country"), ("reaper", "Virginia, 1831: a machine rattles through a field"), ("twelve", "As much as twelve people with sickles"),
        ("jo", "Cyrus McCormick and Jo Anderson"), ("credit", "One name in the newspaper; the second one is written in by hand"), ("tocity", "Many go to the city to look for work"), ("nystreet", "New York, 1908: the girl carries a loaf of bread home"), ("neighbors", "The neighbors: Italy, Russia, Ireland, China"), ("flour", "The flour comes by train, from a thousand miles away"), ("skyline", "New York fills up in a hundred years"),
        ("singer", "The elevator up the tallest building in the world"), ("view6", "From here people look like bread crumbs"), ("hand6", "The hand: a handful")],
 "c6": [("combine", "Today: wheat for seventy loaves of bread in nine seconds"), ("half", "45 of 100 people live in a city, 36 in a town"), ("cities", "New York, London, Mumbai, Tokyo at night"), ("five", "A baby, a seed, a list, a brick and a loaf of bread"), ("hand7", "The hand: more than eight thousand grains; they don't fit any more"), ("bake", "You can bake a small loaf of bread from them"), ("cook2", "Mumbai: a mother cooks lunch for her son"), ("bike", "A man on a bicycle picks up the box"),
        ("train2", "On the train, from hand to hand"), ("desk", "By lunchtime it stands on the right desk"), ("stranger", "Her food came from people she knew; here, strangers bring it"), ("babies", "One light for every baby born since this film began"), ("marsgo", "Maybe, some day, on Mars"), ("mars", "An evening on Mars: she can see everybody. Fourteen"), ("mars2", "A small cry behind the door. Fifteen"), ("end", "The closing card. Twice a week, follow, subscribe")],
}
TOLD = [("Decided for you. Say so if you want it another way", [
    "The title is &ldquo;From 14 People Around a Fire to 33 Million in One City&rdquo;.",
    "The old Indian city is Vijayanagara, today Hampi. Five hundred years ago it was probably the biggest city in India.",
    "The stills from the outline are in the film. The people in them were cut out, so that they move. All other pictures are new and were drawn on this PC, because this week's Google quota is almost used up.",
    "Nobody counted people long ago. The numbers for the whole Earth are estimates: 3 million? by the fire, 4 million in the first village, a pinch of grain (14 to 45 million) in Uruk, still a pinch (20 to 57 million) in Mohenjo-daro.",
    "The birth is only heard: a small cry from the hut. Mars is made up, and the film says &ldquo;maybe, some day&rdquo;.",
]), ("Words that are a little different from the outline", [
    "The opening now names the five chapters: &ldquo;The baby. The seed. The list. The brick. And the bread.&rdquo; Each chapter is called out when it starts, and a last line asks people to subscribe.",
    "Chapter 2: &ldquo;far too many people to live on wild plants&rdquo;.",
    "Chapter 3: Kushim &ldquo;may be the oldest name of a person that we can still read&rdquo;, and the barley is &ldquo;enough to fill eight hundred bathtubs&rdquo;.",
    "Chapter 4: &ldquo;And nobody can read their writing. So there is a lot we don't know.&rdquo; It ends with &ldquo;How do you get enough bread for a city that grows and grows?&rdquo;",
    "Chapter 5: a football field of grain shows how much one person can cut in a day; &ldquo;about nine out of ten people&rdquo;; Jo Anderson &ldquo;was held as a slave by McCormick's family&rdquo;.",
    "The end: &ldquo;almost half of all people on Earth live in a city, and most of the others in a town&rdquo;; the lunch box is for her son.",
])]
cuts = []
for ch, L in K.items():
    at = {s["id"]: s["start"] for s in P[ch]}; assert L[0][0] == P[ch][0]["id"]; assert not {k for k, _ in L} - set(at), {k for k, _ in L} - set(at); cuts += [(ch, START[ch] + at[k], note, k) for k, note in L]
assert cuts == sorted(cuts, key=lambda c: c[1])
words = []  # every word of the script as it is written, with its start and end in film seconds
for p in TL:
    i = 0; o = START[CH[p["section"]]]
    for x in p["text"].split():
        k = len(tok(x))
        if k: words.append((o + EPW[p["index"]][i][1], o + EPW[p["index"]][i + k - 1][2], x)); i += k
        else: words[-1] = (*words[-1][:2], words[-1][2] + " " + x)
# a clip never starts inside a word: it starts at the quietest moment between the last word of the shot before it and its own first word
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "final_v1/film/audio/narration.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
lv = 10 * np.log10(np.convolve((pcm[:len(pcm) // 160 * 160].reshape(-1, 160) ** 2).mean(1), np.ones(8) / 8, "same") + 1e-9)  # 10 ms steps, 80 ms wide


def snap(t):
    """(index of the first word the shot says, where the clip starts)"""
    i = next(i for i, q in enumerate(words) if t < .05 or q[0] >= t + .05); a, b = (words[i - 1][1] - .08 if i else 0), words[i][0] + .02
    k = np.arange(int(a * 100), max(int(b * 100), int(a * 100) + 1)); return i, float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > .05 else 0.0


clips, n = [], {}
for ch, t, kind, sid in cuts:
    n[ch] = n.get(ch, 0) + 1; i, s = snap(t); clips.append(dict(id=f"v1-{ch[1]}-{n[ch]}", ch=ch, start=round(t if abs(t - START[ch]) < .01 or sid == "intro" else s, 3), kind=kind, i=i))
for a, b in zip(clips, clips[1:] + [None]): a["end"] = b["start"] if b else TOTAL; a["line"] = " ".join(x for *_, x in words[a["i"]:b["i"] if b else None]) or "(no words: the channel's own six notes)"
for c in clips: del c["i"]
assert " ".join(c["line"] for c in clips if not c["line"].startswith("(no words")).split() == " ".join(p["text"] for p in TL).split(); assert all(c["end"] - c["start"] > 1.5 for c in clips), [c for c in clips if c["end"] - c["start"] <= 1.5]
(R / "clips.v1.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")


def cut(c):
    s, d = c["start"], c["end"] - c["start"]; a, b = OUT / "clips" / f"{c['id']}.mp4", OUT / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)


if __name__ == "__main__":
    if "--list" in sys.argv:
        for c in clips: print(f"{c['id']:8s} {c['start']:7.2f} {c['end'] - c['start']:5.1f}  {c['line'][:70]} … {c['line'][-34:]}")
        print(len(clips), "clips"); sys.exit()
    if "--page-only" not in sys.argv:
        with ThreadPoolExecutor(6) as ex: list(ex.map(cut, clips))
    data = {"title": "The City, cut v1", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v1", "prev": ""}
    h = pathlib.Path(BASE).read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>Story of Everything, Episode 7: The Freezer, cut v1 review</title>", "<title>Story of Everything, Episode 12: The City, cut v1 review</title>")
    rep(next(l for l in h.splitlines() if l.startswith('<meta name="claude:search"')), f'<meta name="claude:search" content="Story of Everything, Episode 12. Clip-by-clip video review page for The City, cut v1. Each of {len(clips)} shots plays beside its script line, with a large box for change notes, file attachments and a Send to Claude button. Also called a video review page or cutting list.">')
    rep('<p class="proj">Story of Everything · Episode 7</p>', '<p class="proj">Story of Everything · Episode 12</p>')
    rep("Story of Everything, Episode 7: ", "Story of Everything, Episode 12: ")
    told = "".join(f"<h3>{t}</h3><ul>" + "".join(f"<li>{x}</li>" for x in L) + "</ul>" for t, L in TOLD); hint = "every changed shot gets two buttons under its clip: Revised and Original.</p>"
    rep(hint, hint + '<details class="told"><summary>What was decided for you, and which words changed since the outline</summary>' + told + "</details>")
    rep("</style>", ".told{margin-top:14px;max-width:74ch}.told summary{cursor:pointer;font-weight:600;min-height:44px;display:flex;align-items:center}.told summary::before{content:'▸';margin-right:8px}.told[open] summary::before{content:'▾'}.told h3{font-size:1rem;margin:12px 0 4px}.told ul{margin:0;padding-left:20px}.told li{margin:5px 0}</style>")
    left = [l.strip()[:160] for l in h.splitlines() if re.search(r"Freezer|Episode 7", l) and not l.startswith("const DATA")]; print("lines that still name another film:", left)
    (R / "index.html").write_text(h, encoding="utf-8", newline="\n")
    F = [f for f in OUT.rglob("*") if f.is_file()]; print(len(clips), "clips,", len(F), "files,", round(sum(f.stat().st_size for f in F) / 1e6, 1), "MB; largest", round(max(f.stat().st_size for f in F) / 1e6, 1), "MB")
