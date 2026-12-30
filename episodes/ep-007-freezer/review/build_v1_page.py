"""The Freezer, cut v1: the review page. One clip per shot, chapter by chapter; the page is The Dot's (branch claude/clever-colden-24350a, episodes/ep-006-gps/review/index.html).
Shots = the scenes of build_r1/plan7.py, short neighbours together, long ones in two or three; each shot's narration is found by the times of the words, not typed.
Run from episodes/ep-007-freezer after the final mix:
  uv run --no-project --with numpy python -X utf8 review/build_v1_page.py <video> <drive link or ""> <The Dot's page> [--page-only | --list]"""
import json, pathlib, re, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE, BASE = sys.argv[1:4]; TAG = "v1"
R = pathlib.Path("review"); OUT = R / TAG; sys.path.insert(0, "build_r1")
from lib7 import CH, EPW, PLAN, START, TL, tok, w, we
from plan7 import P
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
TOTAL = sum(c["frames"] for c in PLAN) / 30
if "--list" not in sys.argv: assert abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout) - TOTAL) < .1, "the video is not the whole film"
TITLES = {"c0": "Intro: the coldest box", "c1": "Chapter 1: The Ice", "c2": "Chapter 2: The Fridge", "c3": "Chapter 3: The Air", "c4": "Chapter 4: The Light", "c5": "Chapter 5: Space", "c6": "The end: what comes next"}
# first scene of the shot (the scenes after it belong to it until the next one is named): what is on screen; a number = a time inside a scene
K = {
 "c0": [("orbit", "China's space station above the night side of the Earth; a cabinet as big as a big fridge; through its window, the tiny cloud"), ("colder", "The scale from warm to cold: Pluto, empty space, and the cloud below both"), ("onlycloud", "Only the cloud is cold. Nothing colder has ever been measured, and people made it"),
        ("pond0", "Two hundred years ago: a block of ice from a frozen pond. From that to this"), ("atoms", "Everything is made of atoms that never stop moving; in the air they are faster than a passenger jet"), ("slow", "The slower they move, the colder it is, down to absolute zero"),
        ("dig", "The ground opens: 492 degrees, one step for each, and a child with a lamp at the top"), ("roadmap", "Five covers; each one opens on its word")],
 "c1": [("card1", "Card 1 opens to the full picture"), ("boston", "Winter 1806: Frederic Tudor's men on the pond near Boston, and how thick the ice has to be"), ("cut", "Rough blocks; 130 tons weigh as much as twenty elephants"), ("plan", "Tudor is 22 and wants to sell the ice where it is hot all year"), ("boy", "The family's ice house, and ice cream in summer"),
        ("captains", "Nobody wants ice on their ship, so he buys his own. The newspaper: \"No joke.\""), ("sail", "Three weeks to Martinique. The hatch opens: part has melted, plenty is left"), ("cafe", "The café owner says that ice cream is impossible here"), ("churn", "Tudor makes it the next morning; that first night the café sells 300 dollars' worth"),
        ("takehome", "People take ice home; wrapped in wool, the warmth stays out"), ("plate", "On a plate in the midday sun"), ("tub", "In a tub of water: ice melts faster in water than in air"), ("noicehouse", "No ice house: the rest melts, and he goes home thousands of dollars poorer"),
        ("icehouse", "He learns: double walls and sawdust"), ("cutter", "A cutter behind the horses makes square blocks that fit without gaps"), ("oneblock", "Together they are one big block, like one big ice cube in lemonade"), ("india", "1833: four months to India, and more than half is left"), ("colddrinks", "Cold drinks in hot places, and an icebox"),
        ("waitwinter", "But ice melts, and he cannot make it: still on the top step")],
 "c2": [("card2", "Card 2 opens to the full picture"), ("australia", "Australia gets its ice from Boston, more than four months away"), ("printer", "James Harrison cleans his metal letters with a liquid that dries fast. Trick one: let it dry"), ("pool", "You know it from the swimming pool"), ("drop", "The fastest bits fly off, the slow ones stay, and slow means cold"),
        ("gone", "Once it has dried, it is gone. So he puts it into a loop: inside the box it takes the warmth with it"), (w(24, "outside") - .3, "Outside, a pump squeezes it back into a liquid, and the warmth comes out"), ("firstice", "By 1854 his machine makes ice, without any winter"), ("kitchen", "The fridge in your kitchen carries the warmth out"),
        ("meat", "1882: frozen meat sails from New Zealand to London"), ("day98", "After 98 days the meat is as hard as a stone"), ("lettuce", "Trains full of lettuce stop again and again for new ice"), ("jones", "1937: Frederick Jones's cooling machine for trucks"), ("parts", "Self-taught, and built partly from junk"),
        ("salad", "Fresh food all year round, and whole cold ships with kiwi fruit"), ("rush", "Before the fridge, somebody had to rush to the hospital to give blood"), ("bloodbank", "1937: the first blood bank in Chicago. Now blood can wait"), ("vaccine", "Vaccines stop working when they get too warm"), (w(30, "so they travel") - .08, "So they travel in cold boxes: planes, trucks, boats, a camel"),
        ("lives", "154 million lives in fifty years"), ("step32", "The freezer at home is step 32. Why go any colder?")],
 "c3": [("card3", "Card 3 opens to the full picture"), ("breath", "What is in the air: about one part in five is oxygen"), ("steel", "What pure oxygen is good for: a flame that cuts steel. In the 1890s it had to be baked out of a powder"), ("linde", "Carl Linde of Munich, and the factories that used his machines"), ("plan", "His plan: turn the air into a liquid, then take it apart"),
        ("need300", "Air has to be 300 degrees below zero; the liquid in his own machines would freeze long before"), ("chain", "A chain of cold liquids: complicated and expensive"), ("itself", "Something simpler: the air cools itself"), ("tire", "Trick two: squeeze and let go. The bicycle pump and the tire"), ("colder18", "One time through his machine: 18 degrees colder. He needs twenty times that"),
        ("exchanger", "One pipe inside another: the cold air on its way out cools the new air on its way in"), (w(37, "so the next") - .1, "Every round starts colder than the one before: a heat exchanger"), ("day1", "May 1895: one day is not enough, and at night some of the cold is lost"), ("day3", "The third day: the bluish liquid pours into a tin bucket. It is air"),
        ("apart", "He wants the oxygen in it, so he lets the liquid warm up very slowly"), (w(39, "at three hundred and twenty") - .15, "Nitrogen flies off first, then argon, then oxygen: one by one"), ("cheaper", "Oxygen gets much cheaper"), ("hospital", "What each gas is good for: oxygen in hospitals and in rockets"), ("chips", "Nitrogen in bags of chips, and as a liquid for ice cream dots"),
        ("window", "Argon between the panes of a window"), ("n139", "From liquid nitrogen there are still 139 steps to go"), ("relay", "From gas to gas, like a relay race: liquid air cools hydrogen"), (w(42, "and with") - .3, "Liquid hydrogen cools helium"), ("leiden", "1908: the first liquid helium, enough for a teacup"), ("eight", "Eight steps are left"),
        ("wire", "What that much cold is good for: electricity that nothing slows down"), ("magnet", "Strong magnets help doctors look inside you"), ("maglev", "Japan's train above its track"), ("frozen", "Helium is the last gas; everything else is frozen solid"), ("finger", "From here on, nothing may touch the atoms")],
 "c4": [("card4", "Card 4 opens to the full picture"), ("sun", "Light makes things warm"), ("jersey", "But at Bell Labs in New Jersey, light makes something cold"), ("push", "A tiny push. Trick three: push back with light, from all sides"), ("hail", "Carl Wieman's picture for it: running in a hail storm"), ("fountain", "What slow atoms are good for: clocks that toss up a ball of them"), ("tunnel", "And finding a tunnel under the ground in England"),
        ("stuck", "With light alone, you get stuck"), ("cocoa", "Back to trick one, the way steam leaves hot chocolate"), ("colorado", "June 1995, Colorado: two thousand atoms march in step, as one big atom"), ("bose", "Named after the two men who had predicted it"), ("loose", "Everything is slow down here; a snail is faster"),
        ("pebble", "Atoms this slow feel even smaller pulls"), ("falls", "But on Earth the cloud falls: gone in less than a blink"), ("hand", "How do you stop a cloud from falling?")],
 "c5": [("card5", "Card 5 opens to the full picture"), ("youfall", "You don't, you fall with it: the ride at the amusement park"), ("float", "Trick four: you and your seat fall equally fast, so you float"), ("bremen", "Bremen's tower, just for experiments; a whole lab in a capsule"), ("drop", "They let it drop: almost five seconds of floating"), ("short", "Five seconds is not much time"),
        ("rocket", "2017: a rocket takes a lab like that up into space and back: six minutes"), ("best", "The best place for falling: a space station falls all the time"), ("ring", "It flies forward so fast that it never hits the ground"), ("inside", "Everything inside floats. 2018: NASA's cold lab. 2022: China's, the box from the beginning"), ("tricks", "All four tricks together in that box"), ("thermo", "How cold? A thermometer would have warmed it up, so they watch how fast it spreads"),
        ("fall800", "On Earth it would have fallen 800 feet; the slower it spreads, the colder it is"), ("notone", "How many steps does that leave? Not even one"), ("gap", "Less than the width of one atom above the bottom"), ("never", "Nobody can reach the bottom, but nobody has found a limit to how close you can get")],
 "c6": [("longer", "What even colder atoms would be good for"), ("water", "NASA's sensor, being built: it will feel water under the ground from orbit"), ("shaft", "An old shaft near Chicago, being made ready"), ("dark", "To look for dark matter"), ("floors", "Nobody knows what is down there; but nobody knew on the floors above, either"), ("summer", "Step 32 again, and 460 more below you"),
        ("end", "The small blue light opens into our logo. Twice a week, follow, subscribe")],
}
cuts = []
for ch, L in K.items():
    at = {s["id"]: s["start"] for s in P[ch]}; assert L[0][0] == P[ch][0]["id"]; cuts += [(ch, START[ch] + (at[k] if isinstance(k, str) else k), note) for k, note in L]
assert cuts == sorted(cuts, key=lambda c: c[1])
words = []  # every word of the script as it is written, with its start and end in film seconds
for p in TL:
    i = 0; o = START[CH[p["section"]]]
    for x in p["text"].split():
        k = len(tok(x))
        if k: words.append((o + EPW[p["index"]][i][1], o + EPW[p["index"]][i + k - 1][2], x)); i += k
        else: words[-1] = (*words[-1][:2], words[-1][2] + " " + x)
# a clip never starts inside a word: it starts at the quietest moment between the last word of the shot before it and its own first word
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "final_v1/ep/audio/narration.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
lv = 10 * np.log10(np.convolve((pcm[:len(pcm) // 160 * 160].reshape(-1, 160) ** 2).mean(1), np.ones(8) / 8, "same") + 1e-9)  # 10 ms steps, 80 ms wide


def snap(t):
    """(index of the first word the shot says, where the clip starts)"""
    i = next(i for i, q in enumerate(words) if t < .05 or q[0] >= t + .05); a, b = (words[i - 1][1] - .08 if i else 0), words[i][0] + .02
    k = np.arange(int(a * 100), max(int(b * 100), int(a * 100) + 1)); return i, float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > .05 else 0.0


clips, n = [], {}
for ch, t, kind in cuts:
    n[ch] = n.get(ch, 0) + 1; i, s = snap(t); clips.append(dict(id=f"v1-{ch[1]}-{n[ch]}", ch=ch, start=round(t if abs(t - START[ch]) < .01 else s, 3), kind=kind, i=i))
for a, b in zip(clips, clips[1:] + [None]): a["end"] = b["start"] if b else TOTAL; a["line"] = " ".join(x for *_, x in words[a["i"]:b["i"] if b else None])
for c in clips: del c["i"]
assert " ".join(c["line"] for c in clips).split() == " ".join(p["text"] for p in TL).split(); assert all(c["end"] - c["start"] > 1.5 and c["line"] for c in clips), [c for c in clips if c["end"] - c["start"] <= 1.5 or not c["line"]]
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
    data = {"title": "The Freezer, cut v1", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v1", "prev": ""}
    h = pathlib.Path(BASE).read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>Story of Everything, Episode 6: The Dot (GPS), cut v2 review</title>", "<title>Story of Everything, Episode 7: The Freezer, cut v1 review</title>")
    rep(next(l for l in h.splitlines() if l.startswith('<meta name="claude:search"')), f'<meta name="claude:search" content="Story of Everything, Episode 7. Clip-by-clip video review page for The Freezer, cut v1. Each of {len(clips)} shots plays beside its script line, with a large box for change notes, file attachments and a Send to Claude button. Also called a video review page or cutting list.">')
    rep('<p class="proj">Story of Everything · Episode 6</p>', '<p class="proj">Story of Everything · Episode 7</p>')
    rep(next(l for l in h.splitlines() if '<p class="hint">' in l), '    <p class="hint">Type what you want changed beside any clip: the words, a picture, a movement, a sound. In the next cut, every changed shot gets two buttons under its clip: Revised and Original.</p>')
    rep("Story of Everything, Episode 6: ", "Story of Everything, Episode 7: ")
    rep('      <button id="f-changed" aria-pressed="false">Changed shots</button>', '      <button id="f-changed" aria-pressed="false" hidden>Changed shots</button>')
    rep("Full video, revised (v2)", "Full video, cut v1")
    left = [l.strip()[:160] for l in h.splitlines() if re.search(r"Dot|GPS|Episode 6|cut v2", l) and not l.startswith("const DATA")]; print("lines that still name another film:", left)
    (R / "index.html").write_text(h, encoding="utf-8", newline="\n")
    print(len(clips), "clips,", round(sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6, 1), "MB")
