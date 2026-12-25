"""The Dot (GPS), cut v1: the review page. One clip per shot, chapter by chapter; the page is the one the Cable uses (its review/index.html).
Shots = the scenes of build_r1/plan6.py (the long ones in two or three); each shot's narration is found by the times of the words, not typed.
Run from episodes/ep-006-gps after the final mix:  uv run --no-project --with numpy python -X utf8 review/build_v1_page.py <video> <drive link> [--page-only]"""
import json, pathlib, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE = sys.argv[1:3]; TAG = "v1"
R = pathlib.Path("review"); OUT = R / TAG; sys.path.insert(0, "build_r1")
from lib6 import CH, EPW, PLAN, START, TL, tok, w
from plan6 import P
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
TOTAL = sum(c["frames"] for c in PLAN) / 30
if "--list" not in sys.argv: assert abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout) - TOTAL) < .1, "the video is not the whole film"
TITLES = {"c0": "Intro: the blue dot", "c1": "Chapter 1: The Star", "c2": "Chapter 2: The Clock", "c3": "Chapter 3: The Radio", "c4": "Chapter 4: The Satellite", "c5": "Chapter 5: The Dot", "c6": "The end: what an exact dot is good for"}
# scene: what is on screen; a list = the scene in parts, each with the time where it starts
K = {
 "c0": {"arrive": "A train, a platform, a phone: the blue dot, then 16 feet, one car long",
        "far": ["The satellites, 12,500 miles up. It is easy to think they look down at you", (w(2, "they are not") - .2, "Their eyes shut: they only send, and the phone only listens")],
        "years": "The year runs back three hundred years; four ways to tell the time land one by one", "roadmap": "Five covers; each one opens on its word"},
 "c1": {"card1": "Card 1 opens to the full picture", "pole": "A ship at night: the whole sky turns round one star", "northpole": "What a sailor sees at the North Pole, at the equator, and in between",
        "stars2": "The Earth turns: a star over Europe is over America a few hours later", "guess": "Speed, direction, hours: a mark on the chart, and a mistake that grows",
        "fleet": ["1707: the fleet comes home and the sky closes", (w(9, "the officers") - .2, "Where the officers thought they were, and where they were")], "wreck": "The ships on the rocks at night", "line": "The Pole Star gives one line on the map: how far north, but not how far east or west"},
 "c2": {"card2": "Card 2 opens to the full picture", "orford": "1736: the Orford sails home from Lisbon", "harrison": "John Harrison (his real portrait) and his first sea clock", "landfall": "Land in the haze", "lizard": "Start Point or the Lizard: 60 miles apart",
        "noon": ["Noon comes to the east first", (w(14, "take a clock") - .3, "A clock that keeps home time goes along to sea")], "three": "Three hours behind home is an eighth of the way round the world", "minute": "One minute wrong: 17 miles off", "roll": "A pendulum loses the beat on a rolling ship; Harrison's springs keep it",
        "watch": "1759: the fourth sea clock, a big pocket watch", "barbados": "47 days to Barbados and 39 seconds out: the circle shrinks from 60 miles to 10", "cloudy": "A cloudy sky: the watch alone is not enough"},
 "c3": {"card3": "Card 3 opens to the full picture", "eiffel": ["1910: the Eiffel Tower sends out the time by radio", (w(20, "now a ship") - .3, "A ship far out at sea sets its clock again. But where is it?")], "howfar": "A radio signal can also say how far it has come", "thunder": "Lightning, five seconds, thunder: a mile away", "radiofast": "Radio: 1,000 feet in a millionth of a second",
        "loran": ["LORAN: two stations send at the same moment, and one signal arrives later", (w(23, "one curved") - 1.2, "The gap gives one curved line on the map; a second pair crosses it")], "weather": "Any weather, by day and by night, within a few miles", "cover": "About 70 stations, a third of the Earth", "tilt": "Where do you put a station so that the whole world can hear it?"},
 "c4": {"card4": "Card 4 opens to the full picture", "sputnik": "October 1957: Sputnik goes up, and it beeps", "lunch": "The next Monday, over lunch in Maryland", "wire": "Guier and Weiffenbach, a good radio and two feet of wire", "pass": "Sputnik flies over: you hear the beep fall as it passes. No music here", "engine": "The same thing with a fire engine", "closer": "The closer it passes, the more suddenly the sound drops",
        "path": "From that drop, the whole path round the Earth", "door": "March 1958: the boss asks them to close the door", "flip": "The drawing turns round: from the satellite to you", "sub": "A missile submarine has to know where it is without giving itself away", "transit": "1964: the Navy's own satellites, Transit: within 600 feet", "wait": "A ship can wait for a satellite; a plane cannot", "many": "At any moment, anywhere"},
 "c5": {"card5": "Card 5 opens to the full picture", "thirty": "1973: the question marks turn into dots. Today, about 30 satellites", "clocks": "Time runs slightly faster up there, so the clocks are set slightly slow before launch", "slips": "Each satellite sends two things: where it is, and what time it is", "late": "A fifteenth of a second on the way: how late it is tells you how far away it is",
        "circles": ["One satellite, a circle. Two, two places. Three, one place", (w(38, "but that only") - .4, "But the phone's clock is a cheap one, and every circle is wrong"), (w(39, "so the phone") - .35, "The phone moves its own clock until the circles meet in one point")],
        "four": "The map is flat, the world is not: four things to find, four satellites", "nobody": "Nobody up there has seen you: the phone found the dot by listening. No music here", "blur": ["The public signal, made worse on purpose until 2 May 2000", (w(42, "the dot shrank") - .1, "300 feet, 60 feet, and today 16")], "why": "The city: so why does it matter to know exactly where you are?"},
 "c6": {"call": "A 911 call: the phone passes the dot on", "landing": "A plane follows the dot down through the clouds, to 200 feet", "time": "Phone networks, banks and power grids run on the satellites' time; a day without it", "house": "The dot gets smaller. 16 feet: which house you are at", "blind": "3 feet: right to the door", "lane": "4 inches: a car stays in its lane", "tractor": "An inch or two: the tractor, and the station that corrects it",
        "plow": "Alaska: the snowplow driver sees the lane on a screen", "fault": ["The ground itself moves: California, two inches a year", (w(48, "gps stations") - .3, "GPS stations see it move and help to warn people")], "newsats": "October 2026: the first six satellites of a new kind, much lower than GPS", "strong": "The company says: a hundred times stronger, works indoors, a dot of an inch or two", "gate": "Inside an airport, to the gate", "doors": "An ambulance crew, to the right door",
        "leave": "The dot leaves the Earth", "lander": ["March 2025: a lander on the Moon listens for the same satellites and hears four", (w(51, "for the first") - .3, "The first dot on the Moon")], "moonsats": "Europe's plan: four satellites round the Moon itself by 2030", "end": "The sailor and his one star, and the dot on the Moon"},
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
assert " ".join(c["line"] for c in clips).split() == [x for *_, x in words]; assert all(c["end"] - c["start"] > 1.5 and c["line"] for c in clips), [c for c in clips if c["end"] - c["start"] <= 1.5 or not c["line"]]
(R / "clips.v1.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")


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
    data = {"title": "The Dot (GPS), cut v1", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v1", "prev": ""}
    h = pathlib.Path("../ep-004-cable/review/index.html").read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>The Cable, final version (v5) review</title>", "<title>The Dot (GPS), cut v1 review</title>")
    old = next(l for l in h.splitlines() if "The Cable, final version (v5). Each of the" in l); print("TEXT TO REPLACE:", old.strip()[:400])
    rep("The Cable, final version (v5). Each of the 81 shots" if "Each of the 81 shots" in old else old[old.index("The Cable, final"):old.index(" shots") + 6], f"The Dot (GPS), cut v1. Each of the {len(clips)} shots")
    left = [l.strip()[:160] for l in h.splitlines() if "Cable" in l and not l.startswith("const DATA")]; print("lines that still name the Cable:", left)
    (R / "index.html").write_text(h, encoding="utf-8")
    print(len(clips), "clips,", round(sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6, 1), "MB")
