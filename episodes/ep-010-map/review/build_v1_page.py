"""The Map, cut v1: the review page. One clip per shot, chapter by chapter; the page itself is The Freezer's (episodes/ep-007-freezer/review/index.v1.html).
Shots = the scenes of build_r1/plan10.py, the long ones in two or three; each shot's narration is found by the times of the words, not typed.
Run from episodes/ep-010-map after the final mix:
  uv run --no-project --with numpy python -X utf8 review/build_v1_page.py <video> <drive link or ""> [--page-only | --list]"""
import json, pathlib, re, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE = sys.argv[1:3]; TAG = "v1"
R = pathlib.Path("review"); OUT = R / TAG; sys.path.insert(0, "build_r1")
from lib10 import CH, EPW, PLAN, START, TL, tok, w, we
from plan10 import P
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
TOTAL = sum(c["frames"] for c in PLAN) / 30
if "--list" not in sys.argv: assert abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout) - TOTAL) < .1, "the video is not the whole film"
TITLES = {"c0": "Intro: the clay and the stars", "c1": "Chapter 1: The Shadow", "c2": "Chapter 2: The Orange", "c3": "Chapter 3: The Triangle", "c4": "Chapter 4: The Echo", "c5": "Chapter 5: The Blink", "c6": "The end: what comes next"}
q = .15
# first scene of the shot (scenes that are not named belong to the shot before them; a number = a time inside a scene) | what is on screen
K = {
 "c0": [("yard", "A yard by the river at Babylon, about 2,600 years ago. A piece of wet clay lies in one hand, and a reed presses the first lines"), ("clay", "The clay map is drawn: the river, Babylon near the middle, the ring of salt sea"), (w(1, "and outside") - q, "Outside the ring, the triangles: lands known only from stories. Beyond the edge there is only the table"),
        ("stars", "The ring of sea turns into the round map of the stars: two billion of them"), (w(2, "count one") - q, "A child on a roof counts the stars and grows old. Nobody has ever been to a single one"), ("ask", "Clay and star map side by side, the same size. Then five question marks: the places where nobody can go"), ("intro", "The channel intro, on our own six notes: the world of the banner, with a small clay map on a cord"),
        ("since", "Old maps with holes in them; then five lines go out from the ring of sea to the five triangles, one by one"), ("roadmap", "The five chapters: each one opens in its triangle on its word")],
 "c1": [("card1", "Into the first triangle"), ("library", "The great library of Alexandria. Eratosthenes wants to draw the whole world"), (w(7, "but how big") - q, "The world is a ball. Somebody walks around it, until the water comes"), ("syene", "News from the south: a man with a donkey tells of a town called Syene"), (w(8, "at noon") - .3, "Noon on the longest day: the sun shines right down to the bottom of the well, and a stick has no shadow"), ("two", "The same day at noon: no shadow in Syene, a short one in Alexandria"),
        ("picks", "Two toothpicks in an orange, held in the sun"), (w(10, "it leans away") - q, "The second one leans away from the sun; moved all the way around, it makes one full turn"), ("earth", "The same on the Earth: the longer the shadow, the more the stick leans"), (w(11, "so the road") - q, "One fiftieth of a full turn, so the road is one fiftieth of the way around: a slice of a pie"),
        ("slice", "The slice up close: men who count their steps, five hundred miles, three weeks on foot"), (w(12, "fifty times") - q, "Fifty slices make the whole Earth: 25,000 miles"), ("first", "He stands on the Earth he has measured, and the first triangle fills"), ("missing", "The ball is almost all white: people around him knew only a small part"), (w(14, "to fill the rest") - q, "A ship sails into the white, with a map that lies flat on a table. How do you make a ball flat?")],
 "c2": [("card2", "Into the second triangle"), ("captain", "The 1500s: a captain lays a ruler on his flat map and draws a straight line to a port"), ("voyage", "He keeps to that direction for weeks. Land, but no port"), ("wrong", "He did everything right. On the round Earth, that direction leads somewhere else: the map was wrong"), ("peel", "The peel of the orange, in strips: the gaps close only when it is stretched. It is the same with the Earth"),
        ("mercator", "Gerard Mercator in his workshop. The sizes may be wrong, but not the directions"), ("stretch", "The strips of the Earth's skin: pulled sideways, the gaps close, but the captain's line tips over"), (w(19, "stretch the map up") - q, "Pulled up by just as much, the line points the right way again. Only the land gets too big"), ("map1569", "1569: the map unrolls, and there is the port. The second triangle fills"),
        ("greenland", "Greenland slides down to Africa and shrinks to its true size: fourteen of them fit"), ("phone", "Many maps on your phone are still made this way"), ("pole", "Nobody had been to the North Pole, so he draws it from old stories: four big islands that do not exist"), ("guess", "What else was only a guess? How do you measure a whole country?")],
 "c3": [("card3", "Into the third triangle"), ("horse", "France, around 1660: the way to the next town in days on a horse"), ("camp", "1747: Cassini shows the king a map of the land around them"), ("family", "His father and grandfather measured parts of France before him"), ("kingdom", "Now the king wants a map like that of his whole kingdom"), ("ruler", "You cannot lay a ruler over mountains, forests and rivers. But you can measure one straight line"),
        ("board", "To try at home: the field with the real line, and the paper with a small copy of it. The first line toward the church tower"), (w(28, "walk to the other") - q, "The same from the other end of the line"), (w(28, "where the two") - q, "Where the two lines cross, there is the tower. Nobody had to walk to it"), ("net", "The line and the tower make a triangle, and each side can start the next one"), ("spread", "From tower to tower across the whole country"),
        ("troubles", "He promised the map in about twenty years. Rain, and priests who say no"), (w(30, "then the king") - q, "The king stops paying, other people pay, the son goes on: more than sixty years"), ("space", "The old map on a picture from space (drawn): the roads still fit"), ("three", "A whole country is on paper, and three triangles are full"), ("beach", "At the beach the map ends. How do you measure the bottom of the sea?")],
 "c4": [("card4", "Into the fourth triangle"), ("marie", "1952, near New York: Marie Tharp begins to draw the bottom of the sea"), ("blue", "On maps the sea is only blue, and three men think that the bottom is flat and boring"), ("father", "Her father made maps of the soil. His pen line runs on into hers"), ("dock", "The ship takes the men, Marie has to stay. Its echoes fly back to her like gulls"), ("wall", "Try it: a wall close by answers at once, a wall far away lets you wait"),
        ("ping", "The ship sends a ping down. The longer the echo takes, the lower the needle burns its mark"), ("profile", "Ping after ping, the marks become a line with mountains and valleys"), ("six", "Six lines across the Atlantic: in the middle of the mountains, the same deep valley every time"), ("groan", "Her partner groans: it looks too much like continental drift"), ("crack", "As if the bottom of the sea were coming apart, and the continents were moving"),
        ("nosay", "Almost every scientist around them thought that was impossible"), ("talk", "\"Girl talk.\" She goes on drawing"), ("dots", "At the next table, a man marks earthquakes, dot after dot, by hand"), ("light", "One map on top of the other, and a light below"), (w(39, "the earthquakes ran") - q, "The earthquakes run right down Marie's valley"), ("eight", "It took her partner eight months, and then he believed her too"), ("diver", "A famous diver tows a camera behind his ship, close to the bottom"),
        ("cliffs", "Big black cliffs in blue water, right where Marie had drawn them"), ("nails", "The continents move about as fast as your fingernails grow"), ("oceans", "Marie draws all the oceans"), ("ball", "The mountains in the middle run all the way around the world"), ("four", "Four triangles are full, one is left"), ("noecho", "A shout flies up to a star, and no echo comes back. How far away is it?")],
 "c5": [("card5", "Into the fifth triangle"), ("back", "Back to 1837: a small observatory on a hill"), ("bremen", "Friedrich Bessel leaves school at fourteen and works in a trading house by the ships"), ("stars5", "He teaches himself how sailors find their way by the stars, and stays with the stars"), ("dome", "Now he wants to know how far away one of them is"), ("finger", "Hold up a finger, close one eye, then the other: the finger jumps"), ("arm", "The farther away it is, the less it jumps"),
        ("tri5", "Two eyes and a finger make a triangle, just like Cassini's line and the tower"), ("close", "For a star, your eyes are much too close together"), ("orbit", "Half a year later, the Earth is on the other side of the Sun: one look now, one look then"), ("gap", "Next to his star are two faint ones that hardly move. If his star jumps, the gap changes"), ("year", "For more than a year, usually sixteen times a night"), ("jump", "And the star jumped"),
        ("coin", "As tiny as a small coin almost four miles away"), ("his", "Now he has his triangle: the light of the star needs more than ten years to get here"), ("born", "The light that reaches an eleven-year-old tonight set out around the time they were born"), ("sixty", "By 1900 there are about sixty measured stars"), ("speed", "At that speed, two billion stars would take two billion years"), ("launch", "December 2013: the telescope Gaia flies into space"),
        ("sweep", "It does what Bessel did, again and again, all around the sky"), ("cookie", "It could have measured a cookie on the Moon"), ("newmap", "December 2026: star after star flies into the new map. It is not flat: the stars rise like in a pop-up book"), ("fly", "We fly right through it"), ("begin", "The map from the beginning; the clay comes back around it, and all five triangles are full"), ("missing", "But most of our galaxy is still missing")],
 "c6": [("percent", "Two billion stars are about one percent of our galaxy"), ("outside", "Nobody has ever seen the whole galaxy from the outside, not even with a camera"), ("inside", "So who drew the map? People who have never left it, star after star, from the inside"), ("house", "Like drawing the outside of your house without ever going out of the door"), ("fans", "One map goes much farther: 47 million dots, and every dot is a whole galaxy"),
        ("clay6", "Like the person with the clay: Babylon near the middle, the sea, and the lands from stories"), ("marswalk", "The next map is for people who are not there yet: ice under the ground of Mars"), ("marsclay", "One day somebody on Mars will draw a map too: red clay pressed flat, their own town near the middle, and a triangle with nothing in it yet"), ("end", "The closing card: the world of our banner. Twice a week, follow, subscribe")],
}
cuts = []
for ch, L in K.items():
    at = {s["id"]: s["start"] for s in P[ch]}; assert L[0][0] == P[ch][0]["id"]; cuts += [(ch, START[ch] + (at[k] if isinstance(k, str) else k), note, k) for k, note in L]
    print(ch, "scenes without a shot of their own:", [s["id"] for s in P[ch] if s["id"] not in {k for k, _ in L}])
assert cuts == sorted(cuts, key=lambda c: c[1]), [b for a, b in zip(cuts, cuts[1:]) if b[1] < a[1]]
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
    i = next((i for i, q in enumerate(words) if t < .05 or q[0] >= t + .05), len(words)); a = words[i - 1][1] - .08 if i else 0; b = words[i][0] + .02 if i < len(words) else TOTAL
    k = np.arange(int(a * 100), max(int(b * 100), int(a * 100) + 1)); k = k[k < len(lv)]; return i, float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > .05 else 0.0


clips, n = [], {}
for ch, t, kind, k in cuts:
    n[ch] = n.get(ch, 0) + 1; i, s = snap(t); edge = abs(t - START[ch]) < .01 or k in ("intro", "since")  # a chapter and the channel intro start on their own frame
    clips.append(dict(id=f"v1-{ch[1]}-{n[ch]}", ch=ch, start=round(t if edge else s, 3), kind=kind, i=i, scene=k if isinstance(k, str) else ""))
for a, b in zip(clips, clips[1:] + [None]): a["end"] = b["start"] if b else TOTAL; a["line"] = " ".join(x for *_, x in words[a["i"]:b["i"] if b else None]) or "(no words: the channel intro)"
for c in clips: del c["i"]
assert " ".join(c["line"] for c in clips if not c["line"].startswith("(no words")).split() == " ".join(p["text"] for p in TL).split(); bad = [c for c in clips if c["end"] - c["start"] <= 1.5 or c["line"].startswith("(no words") != (c["scene"] == "intro")]; assert not bad, bad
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
    data = {"title": "The Map, cut v1", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v1", "prev": ""}
    h = pathlib.Path("../ep-007-freezer/review/index.v1.html").read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>Story of Everything, Episode 7: The Freezer, cut v1 review</title>", "<title>Story of Everything, Episode 10: The Map, cut v1 review</title>")
    rep(next(l for l in h.splitlines() if l.startswith('<meta name="claude:search"')), f'<meta name="claude:search" content="Story of Everything, Episode 10. Clip-by-clip video review page for The Map, cut v1. Each of {len(clips)} shots plays beside its script line, with a large box for change notes, file attachments and a Send to Claude button. Also called a video review page or cutting list.">')
    h = h.replace('<p class="proj">Story of Everything · Episode 7</p>', '<p class="proj">Story of Everything · Episode 10</p>').replace("Story of Everything, Episode 7: ", "Story of Everything, Episode 10: ")
    left = [l.strip()[:160] for l in h.splitlines() if re.search(r"Freezer|Episode 7|The Dot|GPS|Episode 6", l) and not l.startswith("const DATA")]; print("lines that still name another film:", left)
    (R / "index.html").write_text(h, encoding="utf-8", newline="\n")
    F = [f for f in OUT.rglob("*") if f.is_file()]; print(len(clips), "clips,", len(F), "files,", round(sum(f.stat().st_size for f in F) / 1e6, 1), "MB")
