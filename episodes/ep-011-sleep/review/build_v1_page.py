"""The Sleep, cut v1: the review page. One clip per shot, chapter by chapter; the page is The Freezer's (ep-007 review/index.v1.html).
Shots = the scenes of build_r1/plan.py, short neighbours together; each shot's narration is found by the times of the words, not typed.
Run from episodes/ep-011-sleep after the final mix:
  uv run --no-project --with numpy python -X utf8 review/build_v1_page.py <video> <drive link or ""> [--page-only | --list]"""
import json, pathlib, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE = sys.argv[1:3]; TAG = "cut-v1"; BASE = pathlib.Path("../ep-007-freezer/review/index.v1.html")
R = pathlib.Path("review"); OUT = R / TAG; sys.path.insert(0, "build_r1")
from lib import CH, EPW, PLAN, START, TL, tok
from plan import P
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
TOTAL = sum(c["frames"] for c in PLAN) / 30
if "--list" not in sys.argv: assert abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout) - TOTAL) < .1, "the video is not the whole film"
TITLES = {"c0": "Opening: bread on your face, a voice in a dream", "c1": "Chapter 1: The Temple", "c2": "Chapter 2: The Drum", "c3": "Chapter 3: The Cave", "c4": "Chapter 4: The Tomato Fight", "c5": "Chapter 5: The New Ending", "c6": "The end: morning, and Mars"}
# first scene of the shot (the scenes after it belong to it until the next one is named) | what is on screen
K = {
 "c0": [("scribe", "Egypt, about 3,200 years ago: a village on the Nile at night. We fly through the one lit window to a scribe with his book of dreams, and the good dream rises out of it"), ("red", "Other dreams were bad, and that word was written in red"), ("cure", "The cure: bread and herbs, wet with beer, rubbed on the face"),
        ("nap", "America, a few years ago: a scientist watches the waves. We fly through her window to a young man asleep, inside his favorite video game, and a voice comes from outside"), ("answer", "He answers with his eyes: left and right, one; left and right, two. Then he is still asleep, and we hear him breathe"), ("fromto", "From the bread to today: how did we get there? One window in the night is still lit"),
        ("intro", "The channel intro: the pelican drops a toy whale on the compass"), ("nora", "Nora, nine, does not want to turn off the light; something dark comes over the roofs"), ("stars", "Five questions, five stars over the roofs"), ("roadmap", "The five chapters, each one on its word")],
 "c1": [("card1", "Card 1 opens to the full picture"), ("temple", "Greece, about 350 BC: sick people walk up to a temple at dusk"), ("hall", "They lie down in a long hall, the lamps go out, a dog finds its place"), ("euphanes", "The boy Euphanes and the god in his dream: ten little bones"), ("morning", "In the morning the boy is well"),
        ("stone", "A stone tells the story, and you can still read it (the real Greek words; in red: ten knucklebones)"), ("temples", "People believed it: more than 300 temples"), ("aristotle", "Aristotle and the dog that barks in its sleep: why would a god send a dream to a dog?"), ("thunder", "A tiny sound grows into thunder"), ("dinner", "Where does sleep come from? From dinner, he thought"),
        ("wrong", "Wrong about dinner, but he looked in the right place: inside us"), ("lamps", "Oil lamp, candle, gas lamp, light bulb: more than two thousand years, and nobody knew"), ("bed10", "Ten o'clock: Nora has fallen asleep")],
 "c2": [("card2", "Card 2 opens to the full picture"), ("lampheads", "A lamp in every head; one after the other clicks out"), ("stonehouse", "A stone house like a castle near New York, at night"), ("wires", "Cut open like a doll's house: Henry in bed, the wires, and his father behind the wall"), ("germany", "Germany: a pad on the skin, a tiny spark, a pen that draws. Most doctors did not believe it"),
        ("couch", "A better machine: a drum as long as a couch, with paper around it"), ("pens", "Small, quick waves; then he falls asleep, and the pens do not stop"), ("waves", "Big, slow waves, like far out at sea"), ("sailboat", "The trick: his father whispers that the sailboat is on fire"), ("climb", "Henry flies out of bed and tries to climb up the wall"), ("fine", "The boat was fine. Even in deep sleep, a part of us is listening"),
        ("twocards", "The brain does not switch off. But what tells it when to sleep?"), ("bed11", "Eleven o'clock: slow waves of light over Nora's bed")],
 "c3": [("card3", "Card 3 opens to the full picture"), ("sunhouse", "Maybe the sun? Down through the earth, to where it never shines"), ("kentucky", "Kentucky, June 1938: Nathaniel Kleitman and his student go into the cave"), ("deep", "As deep as a ten-story building is tall, and so cold that they wear coats in June"), ("day28", "No sun: an alarm clock and a day of 28 hours. The two days get out of step"),
        ("twomen", "The student gets used to it, Kleitman does not"), ("out32", "After 32 days they walk out into the sun: there is a clock inside us"), ("spot", "The clock: a tiny spot behind the eyes, set right by the morning light"), ("station", "The space station: 16 sunrises a day, and lamps that change their color"), ("screen", "A bright screen in bed tells the clock that it is still day"), ("bed1", "One o'clock: a small clock glows behind Nora's eyes")],
 "c4": [("card4", "Card 4 opens to the full picture"), ("chicago", "Chicago, December 1951: a light in a basement window"), ("machine", "The very old machine in the basement, and Armond, who is eight"), ("dad", "Hand in hand down the corridor"), ("jump", "Wires beside his eyes: left, right, up, down, and the pens jump along"), ("pretzels", "Light out; Eugene stays awake with coffee and pretzels"),
        ("swing", "Hours later, the pens begin to swing"), ("look", "He goes in to look: the boy is fast asleep. Is the machine broken again?"), ("really", "It is not: the eyes really are moving"), ("longago", "For thousands of years, anybody could have seen it"), ("many", "Several times a night, with many people: most of them tell him a dream"),
        ("tomato", "Kleitman and another student watch the pens: what are the eyes looking at? Left and right, left and right: two people throw tomatoes"), ("basket", "Up and down: ball after ball flies into a hoop"), ("still", "Your arm lies still under the blanket; only the eyes keep moving"), ("outside", "From the outside we can see when somebody is most likely dreaming"), ("bed3", "Three o'clock: Nora's dream, something big and dark"), ("again", "She wakes up; the light helps. But the next night, the shadow is back")],
 "c5": [("card5", "Card 5 opens to the full picture"), ("windows25", "Can we change a dream? One grown-up in twenty-five has bad dreams again and again"), ("habit", "A bad dream can be like a habit, a path in the meadow; so practice a better one"), ("newmexico", "New Mexico, 1987: change your bad dream any way you wish. A monster as small as an ant"), ("picture", "Close your eyes and picture it, a few minutes every day; nine months later it still helped"),
        ("table", "Nora draws the shadow. What if it is her whale?"), ("hang", "She hangs it over her bed"), ("dark", "But at night she cannot see her drawing: two things we already know"), ("icecream", "The ice cream truck"), ("geneva", "Geneva: one chord on a piano"), ("thirtysix", "Thirty-six people practice; half of them hear the chord"), ("headband", "A headband reads the waves and plays the chord, very softly"), ("twoweeks", "Two weeks later: almost no nightmares"),
        ("help", "In the middle of a bad dream: can you call for help?"), ("rest", "Arms and legs rest, the eyes do not"), ("nov26", "November 2026: a woman suddenly knows that it is a dream"), ("signal", "Her signal: left, right, left, right"), ("callhelp", "So now she uses it to call for help"), ("sec34", "Thirty-four seconds later she is awake: \"Oh my!\""), ("window", "Nobody before; others still have to check it. And the window from the old book"),
        ("parents", "It takes practice; tell your parents or a doctor"), ("bed3b", "One night at three o'clock, the shadow comes again"), ("whale", "It is her whale")],
 "c6": [("bed7", "Seven o'clock: the sun sets Nora's clock"), ("grow", "One question is still open: why do we have to sleep at all?"), ("noagree", "Scientists do not agree on the real reason"), ("mars", "Even to Mars: a day there is about forty minutes longer"), ("desk", "California, 2012: a man who lives on Mars time"), ("breakfast", "His family does it with him: breakfast at three in the afternoon, bowling at four in the morning"), ("sister", "The oldest loves it; his sister's clock does not want to follow"),
        ("maybe", "Maybe one day, you will choose your dream"), ("marsnight", "Mars, some night in the future: a whale swims by"), ("end", "The closing card: twice a week, follow, subscribe")],
}
cuts = []
for ch, L in K.items():
    at = {s["id"]: s["start"] for s in P[ch]}; assert L[0][0] == P[ch][0]["id"], ch; cuts += [(START[ch] + at[k], ch, note, k) for k, note in L]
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
    i = next(i for i, q in enumerate(words) if t < .05 or q[0] >= t + .05); a, b = (words[i - 1][1] - .08 if i else 0), words[i][0] + .02
    k = np.arange(int(a * 100), max(int(b * 100), int(a * 100) + 1)); return i, float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > .05 else 0.0


clips, n = [], {}
for t, ch, kind, sid in cuts:
    n[ch] = n.get(ch, 0) + 1; i, s = snap(t); s = t if abs(t - START[ch]) < .01 or sid == "intro" else s; clips.append(dict(id=f"c1-{ch[1]}-{n[ch]}", ch=ch, start=round(s, 3), kind=kind, sid=sid, i=i))
for a, b in zip(clips, clips[1:] + [None]): a["end"] = b["start"] if b else TOTAL; a["line"] = " ".join(x for *_, x in words[a["i"]:b["i"] if b else None]) or "(no words: the channel's own six notes)"
for c in clips: del c["i"]
assert " ".join(c["line"] for c in clips if not c["line"].startswith("(no words")).split() == " ".join(p["text"] for p in TL).split(); assert all(c["end"] - c["start"] > 1.5 for c in clips), [c for c in clips if c["end"] - c["start"] <= 1.5]
(R / "clips.cut-v1.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")


def cut(c):
    s, d = c["start"], c["end"] - c["start"]; a, b = OUT / "clips" / f"{c['id']}.mp4", OUT / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)


if __name__ == "__main__":
    if "--list" in sys.argv:
        for c in clips: print(f"{c['id']:8s} {c['start']:7.2f} {c['end'] - c['start']:5.1f}  {c['line'][:70]} … {c['line'][-34:]}")
        print(len(clips), "clips"); sys.exit()
    if "--page-only" not in sys.argv:
        for f in OUT.rglob("*.*"): f.unlink()
        with ThreadPoolExecutor(6) as ex: list(ex.map(cut, clips))
    shots = [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)]
    data = {"title": "The Sleep, cut v1", "drive": DRIVE, "total": round(TOTAL, 1), "shots": shots, "collection": "notes-cut-v1"}; h = BASE.read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>Story of Everything, Episode 7: The Freezer, cut v1 review</title>", "<title>Story of Everything, Episode 11: The Sleep, cut v1 review</title>")
    rep(next(l for l in h.splitlines() if l.startswith('<meta name="claude:search"')), f'<meta name="claude:search" content="Story of Everything, Episode 11. Clip-by-clip video review page for The Sleep, cut v1. Each of {len(clips)} shots plays beside its script line, with a large box for change notes, file attachments and a Send to Claude button. Also called a video review page or cutting list.">')
    rep('<p class="proj">Story of Everything · Episode 7</p>', '<p class="proj">Story of Everything Interesting · Episode 11</p>'); rep('"Story of Everything, Episode 7: "', '"Story of Everything, Episode 11: "')
    rep(next(l for l in h.splitlines() if '<p class="hint">' in l), '    <p class="hint">The first full cut, from script 1 as you approved it: one new voice take, our own music, and every picture moves. Type a change beside the shot it belongs to; your notes are saved.</p>')
    left = [x for x in ("Freezer", "Episode 7", "ep-007") if x in h]; assert not left, "still names the old film: " + str(left)
    (R / "index.cut-v1.html").write_text(h, encoding="utf-8", newline="\n")
    F = [f for f in OUT.rglob("*") if f.is_file()]; print(len(clips), "clips,", len(F), "files,", round(sum(f.stat().st_size for f in F) / 1e6, 1), "MB; largest", round(max([f.stat().st_size for f in F] or [0]) / 1e6, 1), "MB")
