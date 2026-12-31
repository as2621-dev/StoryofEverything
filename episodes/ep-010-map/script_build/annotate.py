"""script_annotated.md and episode.json: the narration of agy/s1/narration.md word for word + the picture lines of agy/s1/visuals_final.md.

python -I -X utf8 episodes/ep-010-map/script_build/annotate.py
"""
import json
import pathlib
import re

E = pathlib.Path(__file__).resolve().parents[1]
S = E / "agy" / "s1"
rd = lambda p: p.read_text(encoding="utf-8")
vis = {m[1]: " ".join(m[2].split()) for m in re.finditer(r"^([0-6][abcd]-\d+):\s*(.+?)(?=^[0-6][abcd]-\d+:|\Z)", rd(S / "visuals_final.md"), re.M | re.S)}
vis["6d-1"] = ('The small tablet of red clay comes down and lands on the channel\'s paper sea. On "Story of Everything Interesting", it opens into the logo and STORY OF EVERYTHING INTERESTING. '
               'On "twice a week", NEW STORIES TWICE A WEEK. On "subscribe for more", the pelican hangs up a SUBSCRIBE button. Both sides stay free for two next films; the waves move to the last second.')
INTRO = ("THE CHANNEL INTRO, 4.4 seconds, no voice, only the channel's tune: the sea rises over the picture. Out of it folds up the paper world of our banner. The pelican flies over and drops "
         "today's object, the small clay tablet, on the compass. STORY OF EVERYTHING INTERESTING opens. The sea rises again.")
head = """# The Map (ep-010): five triangles on a piece of clay, annotated script, version 1

Fact base: `facts.md` (rows M1 to M64). The narration is `agy/s1/narration.md`, word for word. Outline: `outline.html` (outline 1, "lets proceed with it", 30 December 2026).
Whole-film question (asked in 0a, answered from 1b to 6a): how do you draw a map of a place where nobody can go?

**Kit grammar**: DATE top left. Five chapter squares top right, only from 0b-2 on: SHADOW, ORANGE, TOWER, WAVE, EYE. Full channel name in the corner.
THE CLAY: a small clay tablet with a ring of sea and five triangles outside the ring. It comes back at the end of every chapter: one triangle fills, the next one lights up. 1 yellow with a sun, 2 orange, 3 green with a church tower, 4 blue with mountains under water, 5 stars. The star map in 0a and the map of the galaxies in 6b have the same size and stand in the same spot as its ring.
THE SAME TRIANGLE three times: a line and a church tower (3b), two eyes and a finger (5a-3), two sides of the Sun and a star (5a-4).
Everything that can move moves: people walk, ships sail, waves roll, the sun crosses the sky. Real people are plain paper figures with their name under them, not portraits.
For children: the army camp cooks and feeds its horses, nobody fights; Cassini's death is an empty chair with his hat; nobody looks into the sun, only at shadows. No map shows the borders of today.
The real clay map had seven or eight triangles; the texts of five survive. Ours has five.
"""
out, sec, n, text = [head.rstrip()], None, 0, {}
for b in (b.strip() for b in re.split(r"\n\s*\n", "## " + rd(S / "narration.md").split("\n## ", 1)[1].strip())):
    if b.startswith("## "):
        sec, n = b[3:].split()[0], 0
        out.append(b)
    elif b.startswith("[PAUSE"):
        out += [f"[VISUAL: {INTRO}]", b] if b == "[PAUSE 4.9s]" else [b]
    else:
        n += 1
        i = f"{sec}-{n}"
        text[i] = b
        out += [f"[VISUAL: {vis[i]}]", b]
(E / "script_annotated.md").write_text("\n\n".join(out) + "\n", encoding="utf-8", newline="\n")
names = ["The clay", "The shadow", "The orange", "The triangle", "The echo", "The blink", "What comes next"]
secs = list(dict.fromkeys(i.split("-")[0] for i in text))
(E / "episode.json").write_text(json.dumps({"chapters": [{"id": f"c{k}", "title": t, "sections": [s for s in secs if s[0] == str(k)]} for k, t in enumerate(names)],
    "tabs": {s: (int(s[0]) - 1 if s[0] in "12345" else -1) for s in secs}}, indent=1) + "\n", encoding="utf-8", newline="\n")
tok = lambda s: re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower().replace("’", "'"))
assert set(vis) == set(text), set(vis) ^ set(text)
q, bad = 0, []
for i, b in text.items():
    T, pos = " " + " ".join(tok(b)) + " ", 0
    for c in re.findall(r'"([^"]+)"', vis[i]):
        k = T.find(" " + " ".join(tok(c)) + " ", pos)
        q += 1
        if k < 0:
            bad.append((i, c))
        else:
            pos = k
print(f"{len(text)} paragraphs, {sum(len(b.split()) for b in text.values())} words, {q} cues; bad cues: {bad or 'none'}")
