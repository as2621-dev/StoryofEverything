"""The Helicopter, cut v1: the review page of the film. One clip per shot, chapter by chapter; the page is The Freezer's (episodes/ep-007-freezer/review/index.v1.html), which is The Dot's.
Shots = the scenes of build_r1/plan8.py, short neighbours together; each shot's narration is found by the times of the words, not typed. (review/v1 is the page of the script; the film's page is review/cut.)
Run from episodes/ep-008-helicopter after the final mix:
  uv run --no-project --with numpy python -X utf8 review/build_cut_v1_page.py <video> <drive link or ""> [--page-only | --list]"""
import json, pathlib, re, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE = sys.argv[1:3]; TAG = "v1"; BASE = pathlib.Path("../ep-007-freezer/review/index.v1.html")
R = pathlib.Path("review/cut"); OUT = R / TAG; sys.path.insert(0, "build_r1")
from lib8 import CH, EPW, PLAN, START, TL, tok
from plan8 import P
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
TOTAL = sum(c["frames"] for c in PLAN) / 30
if "--list" not in sys.argv: assert abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout) - TOTAL) < .1, "the video is not the whole film"
TITLES = {"c0": "Intro: the sheet of paper", "c1": "Chapter 1: The Toy", "c2": "Chapter 2: The Builder", "c3": "Chapter 3: The Rope", "c4": "Chapter 4: The Drone", "c5": "Chapter 5: Mars", "c6": "The end: what comes next"}
# first scene of the shot (the scenes after it belong to it until the next one is named): what is on screen
K = {
 "c0": [("ruler", "Milan, around 1489: Leonardo swings a thin ruler through the air. Held at a slant, the air pushes it up"), ("screw", "The slanted strip goes round and round and leaves a screw behind it; beside it, a screw goes into wood"), ("pen", "His page: the pen draws the big screw of cloth and the people who push it. \"It will rise high\""),
        ("small", "How to test it: a small one out of paper, with a steel wire in the middle. A hand twists the wire and lets go"), ("mars1", "Mars, 2021: in the same place, the turning paper becomes turning blades, and the small helicopter lifts off"), ("years", "Five hundred years lie between the sheet of paper and the helicopter on Mars"),
        ("walkup", "We fly on Mars, but you still walk up Mount Everest"), ("intro", "The channel intro: the world of our banner jumps up in layers, and everything in it moves"), ("questions", "Five questions between Leonardo's paper and Mars: five red circles on his page"), ("roadmap", "The five chapters: each card opens on its word")],
 "c1": [("card1", "Card 1 opens to the full picture. The first question: Leonardo never built his big screw"), ("shelf", "His notebook goes on a library shelf, and four hundred years go by. The answer comes from a toy"), ("iowa", "Iowa, 1878: the father throws the thing into the air, the boys wait for it to fall, and it bumps against the ceiling"),
        ("parts", "The toy, big: cork, bamboo and paper. The rubber band turns one paper screw this way and one that way"), ("china", "The oldest toys like it come from China. The boys called theirs the bat; later they built a famous airplane"), ("fan", "It works like a ceiling fan: the blades push the air down, and the air pushes the blades up"),
        ("heavy", "A fan is far too heavy to lift itself; the bat weighs almost nothing"), ("bigger", "Their own bats, each one bigger than the last: the bigger the bat, the less it flew"), ("kites", "They go back to their kites. The first question has its answer; the second one: big enough for a person?")],
 "c2": [("card2", "Card 2 opens to the full picture. The second question: can it carry us?"), ("kyiv", "Kyiv: a mother tells her son Igor Sikorsky about Leonardo's flying machines, and they come alive in the dark room"), ("igor12", "1901: he is twelve, and his small helicopter with a rubber band flies. Now he wants one he can sit in"),
        ("france", "France, 1907: an engine lifts a man two feet off the ground; four men have to hold the machine steady"), ("igor1909", "1909: Igor is twenty. The engine starts, the blades turn, and it stays on the ground"), ("dog", "A hundred pounds too heavy, as much as a very big dog. The next one lifts itself, but not Igor"),
        ("blocks", "Why big is hard: twice as long, wide and high makes eight blocks, but from above you see only four"), ("eightfour", "The same with a flying machine: eight times the weight, only four times the blade"), ("noengine", "There is no engine that is strong and light enough: he builds airplanes, gets famous, moves to America, and thirty years go by"),
        ("vs300", "Connecticut, 1939: Igor sits in a helicopter again. The engine is strong enough, but now the body wants to turn"), ("chair", "On a swivel chair: swing your arms to the left, and the chair turns to the right"), ("tail", "The helicopter from above: the blades turn one way, the body the other way; the small blades on the tail push sideways and hold it"),
        ("tied", "Tied to the ground with cables, it lifts off"), ("spring", "The next spring it flies without the cables. Most helicopters are still built like this"), ("thin", "A jet engine turns the blades: strong and light. The higher you go, the thinner the air gets"),
        ("record", "1972: an almost empty helicopter climbs to nearly 41,000 feet, as high as airplanes fly. Igor is eighty-three and lives to see it"), ("page2", "The second question has its answer. A helicopter can stand still in the air: what is that good for?")],
 "c3": [("card3", "Card 3 opens to the full picture. The third question: can it help us?"), ("barge", "November 1945: a storm breaks a big flat boat apart on the rocks, with two men on it"), ("mile", "The beach is only a mile away, but no boat can get to them"), ("factory", "The telephone rings in Igor's factory; his test pilot runs to the helicopter and flies out. But there is no place to land"),
        ("line1", "The pilot comes back with a line. The helicopter stands still in the storm, and the first man comes up"), ("beach1", "He is set down on the beach, and the helicopter goes back for the other one"), ("stuck", "The second man comes up too, but thirty feet below the helicopter the line gets stuck"), ("safe", "The pilot flies him to the beach like that. Both men are safe"),
        ("whyplane", "Why can't an airplane do that? A kite on a day without wind flies as long as you run. Stop, and it comes down"), ("plane", "An airplane has to rush forward, too. In a helicopter, only the blades rush, and the rest can stand still"), ("today", "Today the line helps animals: rhinos have to move to a safer place, because people hunt them for their horns"),
        ("weighs", "A rhino weighs as much as a small car, and where it lives, there is often no road"), ("comes", "So it flies. Animal doctors make it sleep and cover its eyes"), ("hang", "It hangs on the line by its feet, upside down"), ("test", "The doctors tested it: like this, it breathes a little better than lying on its side"), ("truck", "Ten minutes later it is at a truck, on its way to a new home"),
        ("storm4", "But somebody has to sit in that helicopter, even in a storm. The third question has its answer; the fourth one is lit")],
 "c4": [("card4", "Card 4 opens to the full picture. The fourth question: can it fly without us?"), ("icefall", "Mount Everest, spring 2026: the river of ice right above the base camp. It moves, and it breaks"), ("guides", "For years, guides have carried oxygen and supplies through it on their backs: six to seven hours for one trip"), ("lakpa", "Lakpa Ringi Sherpa, twenty-two, one of these guides: \"we prayed\""),
        ("wish", "Can't a helicopter just take everybody to the top? In 2005, one really did land there, for three minutes and fifty seconds"), ("alone", "But that was a test: the pilot was alone and had taken out everything, even the other seats"), ("third", "On the top there is only a third of the air we have down here"), ("threeair", "Three things need air: the blades, the engine and you"),
        ("toolittle", "Too little for a helicopter full of people, so you still have to walk"), ("nobody", "Take away two of the three: an electric motor needs no air, and nobody sits inside. That is a drone"), ("hums", "The drone hums over the heads of the guides; above the ice there is enough air for its blades"), ("across", "In about ten minutes it is across, with oxygen. On the way back it takes the trash down"),
        ("pounds", "In one spring that was more than six thousand pounds, as much as two small cars"), ("notail", "It needs no tail: half of its rotors turn one way and half the other way"), ("tips", "It wants to tip over all the time, like a broom on your hand, so a small computer keeps it level"), ("ctrl", "If something goes wrong, there is a person on the ground who can help"),
        ("space", "But what if there is nobody for millions of miles, and almost no air? The fifth question is lit")],
 "c5": [("card5", "Card 5 opens to the full picture. The fifth question: can it fly on another planet?"), ("air100", "The air on Mars is about a hundred times thinner: here you would have to go more than twice as high as any helicopter has been"), ("motor", "An electric motor does not mind, but the blades still need something to push against"), ("chamber", "California, 2014: a small helicopter in a big chamber, and the air is pumped out"),
        ("joy", "One of the engineers holds a joystick. If it could fly in here, it could fly on Mars"), ("lift1", "It lifts off, wobbles, bounces and crashes on its side; pieces of its blades fly through the chamber"), ("steer", "So it could fly, but nobody could steer it"), ("mimi", "MiMi Aung leads the team: from Burma and Malaysia, good at math, and at sixteen alone to America"),
        ("notpossible", "\"A lot of people thought it was not possible to fly at Mars\""), ("hand", "In the chamber, a hand on a joystick is not good enough, and on Mars there is not even a hand"), ("fifteen", "A radio signal takes about fifteen minutes: move the joystick here, and it is far too late"), ("balance", "So the helicopter balances itself, five hundred times a second: fifty times in one blink, with a computer like the one in a phone"),
        ("ground21", "Mars, April 19th, 2021: the robot car has set the helicopter down and drives away"), ("speech", "On Earth, MiMi Aung has written a speech, in case it fails"), ("fast", "The blades spin about five times as fast as on most helicopters here"), ("up39", "It lifts off, stays up for thirty-nine seconds, and lands"), ("waiting", "On Earth nobody knows yet: they have to wait for more than three hours"),
        ("firstpic", "The first picture comes in: the ground of Mars, and on it a small shadow"), ("tore", "MiMi Aung tears up the speech. It was built for five flights and made seventy-two"), ("closely", "Two rotors that turn opposite ways, like the bat that bumped against the ceiling in Iowa"), ("cloth", "Under its solar panel is a small piece of cloth from the airplane of 1903. All five questions have their answer")],
 "c6": [("open6", "One thing on Leonardo's page is still open: people who lift themselves"), ("atlas6", "Canada, 2013: a man sits between four giant rotors, half a football field across. He pedals, and he goes up eleven feet"), ("slowbig", "Big blades that turn slowly need very little power"), ("roof6", "What if a quiet one with a battery could pick you up from your roof? On screen: \"hoped for\""),
        ("taxis6", "The first electric flying taxis are being tested now, but none of them comes to your roof yet"), ("top6", "Maybe one day, one will even take you up Everest. Bring a mask"), ("planets6", "The easiest place to fly in the whole solar system: Titan, a moon of Saturn"), ("thick6", "The air there is four times thicker, and seventy pounds here are only ten there"),
        ("dfly6", "2034: a helicopter as big as a small car is supposed to land on Titan. On screen: \"planned\""), ("didhe6", "Leonardo's table: nobody knows if he ever tried his little paper screw"), ("child6", "Maybe one day, a child on Titan makes one, twists the wire, and lets go"), ("up6", "And it goes up, and up, and up: through the haze of Titan, out to Saturn"),
        ("end6", "The closing card: the whole world of our banner, alive. Twice a week, follow and subscribe")],
}
cuts = []
for ch, L in K.items():
    at = {s["id"]: s["start"] for s in P[ch]}; assert L[0][0] == P[ch][0]["id"]; cuts += [(START[ch] + at[k], ch, note, k) for k, note in L]
assert cuts == sorted(cuts, key=lambda c: c[0]), [b for a, b in zip(cuts, cuts[1:]) if b[0] < a[0]]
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
    i = next(i for i, q in enumerate(words) if t < .05 or q[0] >= t - .05); a, b = (words[i - 1][1] - .08 if i else 0), words[i][0] + .02
    k = np.arange(int(a * 100), max(int(b * 100), int(a * 100) + 1)); return i, float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > .05 else 0.0


clips, n = [], {}
for t, ch, kind, sid in cuts:
    n[ch] = n.get(ch, 0) + 1; i, s = snap(t); s = t if abs(t - START[ch]) < .01 or sid == "intro" else s; clips.append(dict(id=f"v1-{ch[1]}-{n[ch]}", ch=ch, start=round(s, 3), kind=kind, i=i, scene=sid))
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
    data = {"title": "The Helicopter, cut v1", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v1", "prev": ""}
    h = BASE.read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>Story of Everything, Episode 7: The Freezer, cut v1 review</title>", "<title>Story of Everything, Episode 8: The Helicopter, cut v1 review</title>")
    rep(next(l for l in h.splitlines() if l.startswith('<meta name="claude:search"')), f'<meta name="claude:search" content="Story of Everything, Episode 8. Clip-by-clip video review page for The Helicopter, cut v1. Each of {len(clips)} shots plays beside its script line, with a large box for change notes, file attachments and a Send to Claude button. Also called a video review page or cutting list.">')
    rep('<p class="proj">Story of Everything · Episode 7</p>', '<p class="proj">Story of Everything · Episode 8</p>')
    rep('document.title = "Story of Everything, Episode 7: "', 'document.title = "Story of Everything, Episode 8: "')
    left = [l.strip()[:160] for l in h.splitlines() if re.search(r"Dot|GPS|Freezer|Episode [67]|cut v2", l) and not l.startswith("const DATA")]; print("lines that still name another film:", left)
    (R / "index.html").write_text(h, encoding="utf-8", newline="\n")
    F = [f for f in OUT.rglob("*") if f.is_file()]; old = [f.name for f in F if f.stem not in {c["id"] for c in clips}]; assert not old, ("clips of an older list are still there", old); print(len(clips), "clips,", len(F), "files,", round(sum(f.stat().st_size for f in F) / 1e6, 1), "MB; largest", round(max([f.stat().st_size for f in F] or [0]) / 1e6, 1), "MB")
