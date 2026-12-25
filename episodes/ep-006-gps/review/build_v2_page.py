"""The Dot (GPS), cut v2: the review page. One clip per shot, chapter by chapter; the page is cut v1's (review/index.html, its own copy in Drive review-v1/).
Shots = the scenes of build_r2/plan6.py (the long ones in two or three); each shot's narration is found by the times of the words, not typed.
Run from episodes/ep-006-gps after the final mix:  uv run --no-project --with numpy python -X utf8 review/build_v2_page.py <video> <drive link> [--page-only]"""
import json, pathlib, re, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE = sys.argv[1:3]; TAG = "v2"
R = pathlib.Path("review"); OUT = R / TAG; sys.path.insert(0, "build_r2")
from lib6 import CH, EPW, PLAN, START, TL, tok, w, we
from plan6 import P
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
TOTAL = sum(c["frames"] for c in PLAN) / 30
if "--list" not in sys.argv: assert abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout) - TOTAL) < .1, "the video is not the whole film"
TITLES = {"c0": "Intro: the blue dot", "c1": "Chapter 1: The Star", "c2": "Chapter 2: The Clock", "c3": "Chapter 3: The Radio", "c4": "Chapter 4: The Satellite", "c5": "Chapter 5: The Dot", "c6": "The end: what a smaller dot can do"}
# scene: what is on screen; a list = the scene in parts, each with the time where it starts
K = {
 "c0": {"arrive": "A train, a platform, a phone: the blue dot, then 16 feet, one car long",
        "far": ["The satellites, 12,500 miles up. It is easy to think they look down at you", (w(2, "they are not") - .2, "Their eyes shut: they only send, and the phone only listens")],
        "years": "The year runs back three hundred years; four ways to tell the time land one by one", "roadmap": "Five covers; each one opens on its word"},
 "c1": {"card1": "Card 1 opens to the full picture", "pole": "A ship at night: the whole sky turns round one star", "northpole": "What a sailor sees at the North Pole, at the equator, and in between",
        "samesky": ["New: one star, the Earth turns, and four hours later the second ship has the same star above it", (w(7, "they have both") - .75, "New: the two skies laid on top of each other. They are the same, so they cannot tell you where you are")],
        "marks": ["New: one day at sea is one sum, one line and one mark on the map", (w(8, "now draw") - .15, "New: from the mark, a line to the port shows which way to steer; the next day starts from the mark")], "drift": "New: the sea pushes the ship (blue) off the crew's line (red), a little more every day",
        "fleet": ["1707: the fleet comes home and the sky closes", (w(10, "the officers") - .2, "Where the officers thought they were, and where they were: 100 miles")], "wreck": "Because of that mistake, four ships hit the rocks", "prize": "New: the prize of 1714, and the bench of the carpenter who did it. This leads into chapter 2"},
 "c2": {"card2": "Card 2 opens to the full picture", "harrison": "John Harrison (his real portrait) in his workshop, and his first sea clock",
        "noon": ["Noon comes to the east first", (w(15, "take a clock") - .3, "A clock that keeps home time goes along to sea")], "three": "Three hours behind home is an eighth of the way round the world", "minute": "One minute wrong: 17 miles off", "roll": "A pendulum loses the beat on a rolling ship; Harrison's springs keep it",
        "watch": "1759: the fourth sea clock, a big pocket watch", "barbados": "The proof: 47 days to Barbados, 39 seconds off. The circle shrinks from 100 miles to 10", "cloudy": "A cloudy sky: the watch alone is not enough"},
 "c3": {"card3": "Card 3 opens to the full picture", "eiffel": ["1910: the Eiffel Tower sends out the time by radio", (w(21, "now a ship") - .3, "A ship far out at sea sets its clock again. But where is it?")], "howfar": "A radio signal can also say how far it has come", "thunder": "Lightning, five seconds, thunder: a mile away", "radiofast": "Radio: 1,000 feet in a millionth of a second",
        "loran": ["LORAN: two stations send at the same moment, and one signal arrives later", (w(24, "one curved") - 1.2, "The gap gives one curved line on the map; a second pair crosses it")], "weather": "Any weather, by day and by night, within a few miles", "cover": "About 70 stations, a third of the Earth", "tilt": "Where do you put a station so that the whole world can hear it?"},
 "c4": {"card4": "Card 4 opens to the full picture", "sputnik": "October 1957: Sputnik goes up, and it beeps", "lunch": "The next Monday, over lunch in Maryland", "wire": "Guier and Weiffenbach, a good radio and two feet of wire", "pass": "Sputnik flies over: you hear the beep fall as it passes. No music here", "engine": "The same thing with a fire engine", "closer": "The closer it passes, the more suddenly the sound drops",
        "path": "From that drop, the whole path round the Earth", "door": "March 1958: the boss asks them to close the door", "flip": "The drawing turns round: from the satellite to you", "sub": "A missile submarine has to know where it is without giving itself away", "transit": "1964: the Navy's own satellites, Transit: within 600 feet", "wait": "A ship can wait for a satellite; a plane cannot", "many": "At any moment, anywhere"},
 "c5": {"card5": "Card 5 opens to the full picture", "thirty": "1973: the question marks turn into dots. Today, about 30 satellites", "clocks": "Time runs slightly faster up there, so the clocks are set slightly slow before launch", "slips": "Each satellite sends two things: where it is, and what time it is", "late": "A fifteenth of a second on the way: how late it is tells you how far away it is",
        "circles": ["One satellite, a circle. Two, two places. Three, one place", (w(39, "but that only") - .4, "But the phone's clock is a cheap one, and every circle is wrong"), (w(40, "so the phone") - .35, "The phone moves its own clock until the circles meet in one point")],
        "four": "The map is flat, the world is not: four things to find, four satellites", "nobody": "Four satellites now, not five: nobody up there has seen you. No music here", "blur": ["The public signal, made worse on purpose until 2 May 2000", (w(43, "the dot shrank") - .1, "300 feet, 60 feet, and today 16")], "why": "The city: so why does it matter to know exactly where you are?"},
 "c6": {"call": "A 911 call: the phone passes the dot on", "landing": "A plane follows the dot down through the clouds, to 200 feet", "time": "Phone networks, banks and power grids run on the satellites' time", "house": "The dot gets smaller. 16 feet: which house you are at", "blind": "3 feet: right to the door",
        "newsats": "Moved up: it may shrink to inches. October 2026: Xona, of California, sends up six low satellites", "strong": "What the company says, then: no phone uses them yet, today it is still 16 feet", "lane": "With a dot that small, a car knows where it is in its lane", "tractor": "Some machines already have one: the tractor, and the station that corrects it",
        "plow": "Alaska: the snowplow driver sees the lane on a screen", "fault": ["The ground itself moves: California, two inches a year", (w(51, "gps stations") - .3, "GPS stations see it move and help to warn people")], "gate": "What the new satellites could bring to your phone: the way to your gate", "doors": "Or an ambulance crew, to the right door",
        "leave": "The dot leaves the Earth", "lander": ["March 2025: a lander on the Moon listens for the same satellites and hears four", (w(54, "for the first") - .3, "The first dot on the Moon")], "end": ["The sailor and his one star, and the dot on the Moon", (we(55, "the moon") + 1.2, "New: the dot comes to us and opens into our logo. Twice a week, follow, subscribe")]},
}
cuts = []
for ch, scenes in P.items():
    assert {s["id"] for s in scenes} == set(K[ch]), set(K[ch]) ^ {s["id"] for s in scenes}
    for s in scenes:
        k = K[ch][s["id"]]; k = [k] if isinstance(k, str) else k; cuts.append((ch, START[ch] + s["start"], k[0])); cuts += [(ch, START[ch] + t, note) for t, note in k[1:]]
assert cuts == sorted(cuts, key=lambda c: c[1])
words = []  # every word of the script as it is written, with its start and end in film seconds
for p in TL:
    i = 0; o = START[CH[p["section"]]]
    for x in p["text"].split(): k = len(tok(x)); words.append((o + EPW[p["index"]][i][1], o + EPW[p["index"]][i + k - 1][2], x)); i += k
# a clip never starts inside a word: it starts at the quietest moment between the last word of the shot before it and its own first word
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "final_v2/ep/audio/narration.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
lv = 10 * np.log10(np.convolve((pcm[:len(pcm) // 160 * 160].reshape(-1, 160) ** 2).mean(1), np.ones(8) / 8, "same") + 1e-9)  # 10 ms steps, 80 ms wide


def snap(t):
    """(index of the first word the shot says, where the clip starts)"""
    i = next(i for i, q in enumerate(words) if t < .05 or q[0] >= t + .05); a, b = (words[i - 1][1] - .08 if i else 0), words[i][0] + .02
    k = np.arange(int(a * 100), max(int(b * 100), int(a * 100) + 1)); return i, float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > .05 else 0.0


clips, n = [], {}
for ch, t, kind in cuts:
    n[ch] = n.get(ch, 0) + 1; i, s = snap(t); clips.append(dict(id=f"v2-{ch[1]}-{n[ch]}", ch=ch, start=round(t if abs(t - START[ch]) < .01 else s, 3), kind=kind, i=i))
for a, b in zip(clips, clips[1:] + [None]): a["end"] = b["start"] if b else TOTAL; a["line"] = " ".join(x for *_, x in words[a["i"]:b["i"] if b else None])
for c in clips: del c["i"]
assert " ".join(c["line"] for c in clips).split() == [x for *_, x in words]; assert all(c["end"] - c["start"] > 1.5 and c["line"] for c in clips), [c for c in clips if c["end"] - c["start"] <= 1.5 or not c["line"]]
(R / "clips.v2.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")


def cut(c):
    s, d = c["start"], c["end"] - c["start"]
    a, b = OUT / "clips" / f"{c['id']}.mp4", OUT / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)


if __name__ == "__main__":
    if "--list" in sys.argv:
        for c in clips: print(f"{c['id']:8s} {c['start']:7.2f} {c['end'] - c['start']:5.1f}  {c['line'][:70]} … {c['line'][-34:]}")
        sys.exit()
    if "--page-only" not in sys.argv:
        with ThreadPoolExecutor(6) as ex: list(ex.map(cut, clips))
    data = {"title": "The Dot (GPS), cut v2", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v2", "prev": "notes-v1"}
    h = (R / "index.html").read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    h = re.sub(r"<title>The Dot \(GPS\), cut v\d review</title>", "<title>The Dot (GPS), cut v2 review</title>", h, count=1); h = re.sub(r"The Dot \(GPS\), cut v\d\. Each of the \d+ shots", f"The Dot (GPS), cut v2. Each of the {len(clips)} shots", h, count=1)
    (R / "index.html").write_text(h, encoding="utf-8")
    print(len(clips), "clips,", round(sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6, 1), "MB")
