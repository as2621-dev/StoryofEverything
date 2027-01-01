"""script_annotated.md, version 1: the narration of agy/s1/draft_5.md word for word + the picture lines of agy/s1/visuals.out.md.  python -I -X utf8 agy/annotate1.py"""
import json, pathlib, re
E = pathlib.Path(__file__).resolve().parents[1]; A = E / "agy" / "s1"; rd = lambda p: p.read_text(encoding="utf-8")
vis = {m[1]: " ".join(m[2].split()) for m in re.finditer(r"^([0-6][abc]-\d+):\s*(.+?)(?=^[0-6][abc]-\d+:|\Z)", rd(A / "visuals.out.md"), re.M | re.S)}
vis["6c-1"] = ('The small paper screw comes down again and lands on the channel\'s paper sea. On "Story of Everything Interesting", it opens into the logo and STORY OF EVERYTHING INTERESTING. '
               'On "twice a week", NEW STORIES TWICE A WEEK. On "subscribe for more", the pelican hangs up a SUBSCRIBE button. Both sides stay free for two next films; the waves move to the last second.')
CLOSE = "## 6c The channel\n\nThis is Story of Everything Interesting. We tell stories like this twice a week, so please follow us and subscribe for more.\n"
PAUSE = {"1a-1": 1.8, "2a-1": 1.8, "3a-1": 1.8, "4a-1": 1.8, "5a-1": 1.8,  # chapter cards
         "2c-3": 2.0, "3a-5": 2.0, "5a-4": 2.0, "5c-2": 2.0, "6b-3": 2.5,  # nobody speaks
         "1b-2": 3.0, "2c-6": 3.0, "3b-4": 3.0, "4c-4": 3.0, "5c-4": 3.0}  # end of a chapter
INTRO = ("THE CHANNEL INTRO, 4.4 seconds, no voice, only the channel's tune: the sea rises over the picture. Out of it folds up the paper world of our banner. The pelican flies over and drops "
         "today's object, a small paper screw, on the compass. STORY OF EVERYTHING INTERESTING opens. The sea rises again.")
head = """# The Helicopter (ep-008): five questions on Leonardo's page, annotated script, version 1

Fact base: `facts.md` (rows H1 to H63). The narration is `agy/s1/draft_5.md`, word for word. Outline: `outline.html` (outline 3, approved 30 December 2026).
Whole-film question (asked in 0a, answered in 5c): how do we get from this sheet of paper to a helicopter on Mars? Second question: why do you still have to walk to the top of Everest (answered in 4b)?

**Kit grammar**: DATE top left. Five chapter squares top right, only from 0b-2 on: BAT, BUILDER'S CAP, ROPE, DRONE, RED PLANET. Full channel name in the corner.
THE PAGE: Leonardo's sheet of paper with five red pencil circles, one for each question. It comes back at the end of every chapter: the circle is crossed off, the machine is drawn beside it, the next one lights up.
THE AIR: a tall column of dots on the right. Down here it is full, on Everest a third, on Mars a hundredth, on Titan four times as full. It shows how much there is to push against.
THE HAND: a hand twists the wire of the small paper screw and lets go, in 0a and in 6b, the same movement in the same spot.
Everything that can move moves: people walk, blades turn, waves roll, the sun crosses the sky. Real people are plain paper figures with their name under them, not portraits.
For children: everybody gets home, no hunters are shown, the rhino is asleep and walks away at the end, nobody is in the chamber when the helicopter crashes. What does not exist yet says so: HOPED FOR, BEING TESTED, PLANNED, MAYBE ONE DAY.
The two men who push the screw on the page are our addition; Leonardo drew only the bars.
"""
out, sec, n, text = [head.rstrip()], None, 0, {}
for b in (b.strip() for b in re.split(r"\n\s*\n", (rd(A / "draft_5.md").strip() + "\n\n" + CLOSE).strip())):
    if b.startswith("## "): sec, n = b[3:].split()[0], 0; out.append(b); continue
    n += 1; i = f"{sec}-{n}"; text[i] = b
    out += [f"[VISUAL: {vis[i]}]", b]
    if i == "0a-4": out += [f"[VISUAL: {INTRO}]", "[PAUSE 4.9s]"]
    if i in PAUSE: out.append(f"[PAUSE {PAUSE[i]}s]")
(E / "script_annotated.md").write_text("\n\n".join(out) + "\n", encoding="utf-8", newline="\n")
names = ["The sheet of paper", "The toy", "The builder", "The rope", "The drone", "Mars", "What comes next"]
secs = list(dict.fromkeys(i.split("-")[0] for i in text))
(E / "episode.json").write_text(json.dumps({"chapters": [{"id": f"c{k}", "title": t, "sections": [s for s in secs if s[0] == str(k)]} for k, t in enumerate(names)],
    "tabs": {s: (int(s[0]) - 1 if s[0] in "12345" else -1) for s in secs}}, indent=1) + "\n", encoding="utf-8", newline="\n")
tok = lambda s: re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower().replace("’", "'"))
assert set(vis) == set(text), set(vis) ^ set(text)
q = 0; bad = []
for i, b in text.items():
    T, pos = " " + " ".join(tok(b)) + " ", 0
    for c in re.findall(r'"([^"]+)"', vis[i]):
        k = T.find(" " + " ".join(tok(c)) + " ", pos); q += 1
        if k < 0: bad.append((i, c))
        else: pos = k
W = sum(len(b.split()) for b in text.values()); P = sum(PAUSE.values()) + 4.9
print(f"{len(text)} paragraphs, {W} words, {q} cues, pauses {P:.1f} s, at 2.6 words a second about {(W/2.6+P)/60:.1f} min"); print("BAD CUES", bad)
