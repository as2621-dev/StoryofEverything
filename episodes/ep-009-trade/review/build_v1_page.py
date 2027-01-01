"""The Trade, cut v1: the review page. One clip per shot, chapter by chapter; the page is The Freezer's (episodes/ep-007-freezer/review/index.v1.html).
Shots = the scenes of build_r1/plan9.py, short neighbours together, long ones in two; each shot's narration is found by the times of the words, not typed.
Run from episodes/ep-009-trade after the final mix:
  uv run --no-project --with numpy python -X utf8 review/build_v1_page.py <video> <drive link or ""> [--page-only | --list]"""
import json, pathlib, re, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE = sys.argv[1:3]; TAG = "v1"; BASE = pathlib.Path("../ep-007-freezer/review/index.v1.html")
R = pathlib.Path("review"); OUT = R / TAG; sys.path.insert(0, "build_r1")
from lib9 import CH, EPW, PLAN, START, TL, tok, w, we
from plan9 import P
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
TOTAL = sum(c["frames"] for c in PLAN) / 30
if "--list" not in sys.argv: assert abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout) - TOTAL) < .1, "the video is not the whole film"
TITLES = {"c0": "Intro: a black stone and the Moon", "c1": "Chapter 1: The Stone", "c2": "Chapter 2: The Bead", "c3": "Chapter 3: The Peppercorn", "c4": "Chapter 4: The Chili", "c5": "Chapter 5: The Grain of Rice", "c6": "The end: the Moon, Mars and the stars"}
# first scene of the shot (the scenes after it belong to it until the next one is named): what is on screen; a number = a time inside a scene
K = {
 "c0": [("find", "Kenya, long ago: somebody walks through the dry grass and picks up a black stone"), ("shine", "The stone in an open hand, shiny and sharp. The ground here has no stone like it"), ("far55", "A thread to the hills fifty-five miles away. How did this get here?"),
        ("dollar", "NASA's order: one little heap of Moon dust for one dollar. The jar is still empty"), ("between", "From the stone, a red thread sets out for the Moon"), ("planets", "Two people on another planet swap a tomato for a wrench"),
        ("intro", "The channel intro: the world of our banner jumps up in layers, and the pelican drops the black stone on the compass"), ("five", "The cloth with the map of the world. Five small things land on it, and each comes from far away"), ("roadmap", "The five chapters, each one on its word")],
 "c1": [("card1", "Card 1 opens to the full picture"), ("walkfar", "Did somebody walk for days to fetch it? Or get it from people who lived there?"), ("nobody", "Both pictures side by side: nobody knows"), ("family", "A family today: nobody asks for two apples before dinner"),
        ("fire", "A small group around a fire hands the food round; strangers stand at the edge of the light"), ("river", "Two groups meet at a river, lay their things on the ground and point"), ("fish", "A fish, a warm fur and a black stone: what everybody has, and what everybody wants"),
        ("row", "You look for somebody who has a black stone and likes fish, and the fish starts to smell"), ("present", "Another way: you give a present"), ("shelter", "A rock shelter in the mountains; archaeologists find tiny white beads"),
        ("beads", "About 33,000 years old, and some from more than 200 miles away"), ("friends", "Two friends: a necklace today, something else later"), ("hungry", "When there is nothing to eat, the friend may come and stay. The bead is a promise"), ("reach", "From friend to friend, until the line ends at the water. And the people behind it?")],
 "c2": [("card2", "Card 2 opens to the full picture"), ("ur", "The desert of Ur, a hundred years ago; steps lead down to the old graves"), ("chest", "Red beads with white patterns in the light of a lamp. How did this get here?"), ("indus", "The thread to the Indus River, fourteen hundred miles"),
        ("street", "A city of brick houses and straight streets, and a whole yard of bead makers"), ("drill", "An archaeologist drills the old way. After an hour, the hole is as deep as a nickel is thick"), ("days", "A long bead takes days. But far away, there are people who want them"),
        ("villager", "In a village, everybody makes a little of everything"), ("customers", "Here, some people make beads, day after day"), ("twoways", "Two ways: over the mountains and along the coast. Blue stones from Afghanistan"), ("poem", "An old poem: a king wants stones like these, from a city behind seven mountains"),
        ("donkeys", "He loads his donkeys with grain and sends them off"), ("reed", "The other way: boats along the coast, and a king who boasts of the ships at his dock"), ("talk", "Two traders who can't understand each other, and a translator"), ("weigh", "The scales, and the same stone weights even on an island halfway"),
        ("complain", "The oldest complaint from a customer that we know of: bad copper"), ("coast", "Along the coast it takes thirty months. Straight across would be shorter, but who knows the way?")],
 "c3": [("card3", "Card 3 opens to the full picture"), ("temple", "Archaeologists dig up a temple in the desert by the Red Sea"), ("jar", "A big jar of black pepper, enough to fill a small backpack"), ("south", "The thread across the sea to the south of India. How did this get here?"),
        ("castaway", "An old Greek book: guards find a ship with one man on it"), ("greek", "They teach him Greek, and he shows them the way to India"), ("sand", "A hot day at the beach: hot sand, cool water"), ("wind", "Asia is like that sand: in summer the wind blows in from the ocean"),
        (w(25, "in winter") - .15, "In winter it turns around, and the ships sail with both winds"), ("port", "A port in Egypt: a hundred and twenty ships a year"), ("bill", "An old bill: ivory, perfume and pepper, worth as much as seven thousand soldiers earn in a year"), ("korran", "A man from India scratches his name into the wall of a pharaoh's tomb"),
        ("eight", "Eight times, once sixteen feet up"), ("market", "The pepper travels on to Rome, and to a cold fort in Britain"), ("clove", "Cloves from a few small islands in Southeast Asia"), ("outrigger", "Sailors from Southeast Asia cross the ocean; on Madagascar, people still speak a language from there"),
        ("camels", "The Silk Road: camels carry silk across Asia"), ("net", "There was never just one road: a net, over land and over the sea"), ("middle", "In Roman times, India is in the middle of it"), (w(30, "and then there") - .15, "Almost seven thousand Roman coins in India, hardly any in China"), ("edge", "The net ends at the great oceans")],
 "c4": [("card4", "Card 4 opens to the full picture"), ("goa", "A kitchen in Goa: the cook drops a red chili into the pot"), ("granny", "Her grandmother never saw one: chilies come from America, ten thousand miles away"), ("how4", "How did this get here? On a ship. A Roman price list shows that ships are cheap"),
        ("wagon", "For the same money: thirty miles by wagon, or more than a thousand by ship"), ("blocks", "The toy block: twice as long, twice as wide and twice as high takes eight blocks"), ("eightfold", "A ship like that holds eight times as much, but doesn't need eight times as many sailors"),
        ("trucks", "One of today's ships: ten thousand trucks, twenty-five people"), ("java", "1513: the giant ship from Java, and the captain who fights it"), ("load", "Room for as much as two thousand camels: rice, onions and chickens, too"), ("atlantic", "Ships from Europe cross the Atlantic: chilies, potatoes, silver and cloth"),
        ("dusk", "The last of these ships, in the dusk"), ("boy", "West Africa: the boy with his father's sheep"), ("army", "An army takes him to the sea; a man on a ship buys him for rum and cloth"), ("venture", "He calls him Venture, like goods that should make money"),
        ("lights", "Lights on the water: more than twelve million people"), ("winter", "New England: he works for almost thirty years, for nothing"), ("fishing", "At night he goes fishing, he grows potatoes, he saves every coin"), ("free", "He buys himself free, and then his whole family"), ("book", "His book, and his real name: Broteer")],
 "c5": [("card5", "Card 5 opens to the full picture"), ("osaka", "Osaka, about 1750: a street full of men who shout and sell rice"), ("empty", "But nobody has any with him; some of it is still on the river"), ("promise", "The farmer and the buyer agree on a price today; the rice comes in the fall"),
        ("same", "One sack of good rice is like the next: rice, wheat, oil"), ("bread", "Nobody can tell you where the wheat in your bread grew"), ("silent", "Today a computer makes the deal, faster than you can blink"), ("again", "It buys a promise and sells it on, again and again"),
        ("heaps", "Promises for more than five times the wheat of the whole Earth"), ("plate", "You can't eat a promise: the real things travel by ship"), ("giant", "South India: one of the biggest ships in the world comes into the new port"), ("ninety", "Its boxes in one line: ninety miles. Which one has your shoes in it?"),
        ("cranes", "The computer tells the cranes what to do; people watch, and sometimes grab a joystick"), ("order", "You order shoes, and they come to your door. But what if the computers stop?"), ("black", "June 27, 2017: one screen after the other goes black"), ("stuck", "Nobody knows what is in the boxes. The cranes stop, the trucks turn back"),
        ("copies", "The address book of all computers: about 150 copies, wiped out, all but one"), ("lastone", "The last one: a computer in West Africa that was off, because the power was out"), ("slow", "The Internet is too slow, so somebody takes the disk and gets on a plane"), ("waits", "A giant company waits for one thing that fits in your hand. And the boxes move again"),
        ("steer", "A ship in Japan steers itself, past Osaka and the shouting men of 1750"), ("wrench", "The Space Station: an astronaut needs a wrench"), ("print", "Only the plan goes up, and a 3D printer makes the wrench. By e-mail")],
 "c6": [("moonfar", "The Moon is almost ten times around the Earth away"), ("buysell", "One dollar for the dust: you can buy and sell things up there"), ("lander", "March 2025: the lander falls on its side. NASA is still waiting"), ("precious", "Only small and precious things are worth a trip like that, like the red beads"),
        ("mars", "Mars: more than half a year away, and only every twenty-six months"), ("wait", "People will wait in port again, but a plan gets there in less than half an hour"), ("neighbors", "What they can't print, maybe they'll swap with their neighbors"), ("stars", "The stars: too far for our ships, but not for songs and ideas"),
        ("record", "1977: the golden record, with hello in fifty-five languages"), ("found", "Somebody finds it and asks: How did this get here?"), ("end", "The closing card with our logo: twice a week, follow, subscribe")],
}
cuts = []
for ch, L in K.items():
    at = {s["id"]: s["start"] for s in P[ch]}; assert L[0][0] == P[ch][0]["id"]; cuts += [(ch, START[ch] + (at[k] if isinstance(k, str) else k), note, k) for k, note in L]
assert cuts == sorted(cuts, key=lambda c: c[1])
words = []  # every word of the script as it is written, with its start and end in film seconds
for p in TL:
    i = 0; o = START[CH[p["section"]]]
    for x in p["text"].split():
        k = len(tok(x))
        if k: words.append((o + EPW[p["index"]][i][1], o + EPW[p["index"]][i + k - 1][2], x)); i += k
        else: words[-1] = (*words[-1][:2], words[-1][2] + " " + x)
# a clip never starts inside a word: it starts at the quietest moment between the last word of the shot before it and its own first word
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "final_v1/film/audio/narration.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check="--list" not in sys.argv).stdout, np.float32)
lv = 10 * np.log10(np.convolve((pcm[:len(pcm) // 160 * 160].reshape(-1, 160) ** 2).mean(1), np.ones(8) / 8, "same") + 1e-9) if len(pcm) > 1600 else np.zeros(int(TOTAL * 100) + 200)  # 10 ms steps, 80 ms wide


def snap(t):
    """(index of the first word the shot says, where the clip starts)"""
    i = next(i for i, q in enumerate(words) if t < .05 or q[0] >= t + .05); a, b = (words[i - 1][1] - .08 if i else 0), words[i][0] + .02
    k = np.arange(int(a * 100), max(int(b * 100), int(a * 100) + 1)); k = k[k < len(lv)]; return i, float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > .05 else 0.0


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
    data = {"title": "The Trade, cut v1", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v1", "prev": ""}
    h = BASE.read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>Story of Everything, Episode 7: The Freezer, cut v1 review</title>", "<title>Story of Everything, Episode 9: The Trade, cut v1 review</title>")
    rep(next(l for l in h.splitlines() if l.startswith('<meta name="claude:search"')), f'<meta name="claude:search" content="Story of Everything, Episode 9. Clip-by-clip video review page for The Trade, cut v1. Each of {len(clips)} shots plays beside its script line, with a large box for change notes, file attachments and a Send to Claude button. Also called a video review page or cutting list.">')
    rep('<p class="proj">Story of Everything · Episode 7</p>', '<p class="proj">Story of Everything · Episode 9</p>')
    rep("Story of Everything, Episode 7: ", "Story of Everything, Episode 9: ")
    left = [l.strip()[:160] for l in h.splitlines() if re.search(r"Freezer|Episode 7|The Dot|GPS", l) and not l.startswith("const DATA")]; assert not left, left
    (R / "index.html").write_text(h, encoding="utf-8", newline="\n")
    print(len(clips), "clips,", round(sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6, 1), "MB")
