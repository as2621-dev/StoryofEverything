"""script_annotated.md, version 5: the narration of s5_draft_4.md word for word + the picture lines: 59 from s5_visuals.out.md (agy, from my plan s5_visuals_plan.md), 25 carried over from version 4.  python -X utf8 agy/annotate5.py"""
import pathlib, re
E = pathlib.Path(__file__).resolve().parents[1]; A = E / "agy"; rd = lambda p: p.read_text(encoding="utf-8")
def paras(t):
    out, sec, n = [], None, 0
    for b in (b.strip() for b in re.split(r"\n\s*\n", t.strip())):
        if b.startswith("## "): sec, n = b[3:].split()[0], 0; out.append((b, None)); continue
        if b.startswith("#") or not b or sec is None: continue
        n += 1; out.append((f"{sec}-{n}", b))
    return out
D = paras(rd(A / "s5_draft_4.md")); text = {i: b for i, b in D if b}
new = {m[1]: " ".join(m[2].split()) for m in re.finditer(r"^([0-6][abc]-\d+):\s*(.+?)(?=^[0-6][abc]-\d+:|\Z)", rd(A / "s5_visuals.out.md"), re.M | re.S)}
old, cur, t = {}, None, rd(E / "script_annotated.v4.md")
for l in t[t.index("## 0a"):].splitlines():
    l = l.strip()
    if l.startswith("[VISUAL:"): cur = l[8:-1].strip()
    elif l and l[0] not in "[#": old[" ".join(l.split())] = cur
vis = {i: new.get(i) or old[" ".join(b.split())] for i, b in text.items()}
def fix(i, a, b): assert vis[i].count(a) == 1, (i, a); vis[i] = vis[i].replace(a, b)
fix("1b-1", "a horse pulls a toothed cutter across a pond behind a walking man, scoring straight lines.", "a horse pulls a toothed cutter across a pond, a man walks behind it, and straight lines stay in the ice.")
fix("5b-2", "0.00000000000097 KELVIN", "0.0000000000097 KELVIN")  # 9.7 trillionths: eleven zeros after the point (facts C90)
for a, b in (("rise into their own balloon", "rise into their own bottle"), ("fill a second balloon", "fill a second bottle"), ("three colored balloons float side by side", "three bottles in three colors stand side by side")): fix("3b-1", a, b)
fix("4b-4", "a beam hits the ball", "a beam of red light hits a blue atom")
vis["1a-1"] = "Chapter card: the ice. The pond comes alive: a man saws up and down, a horse pulls a wagon across the ice, men walk out with their axes."
PAUSE = {"1a-1": 1.8, "1a-6": 1.5, "2a-1": 1.8, "3a-1": 1.8, "3a-13": 1.5, "4a-1": 1.8, "4c-3": 1.5, "5a-1": 1.8, "5b-3": 1.5, "6b-2": 2.5}
INTRO = "THE CHANNEL INTRO, 4.4 seconds, no voice, only the channel's tune: the sea rises over the picture. Out of it folds up the paper world of our banner. The pelican flies over and drops today's object, a block of ice, on the compass. STORY OF EVERYTHING INTERESTING opens. The ice falls into the sea, and the sea rises again."
head = """# Nothing in the Known Universe Is Colder Than This Box (ep-007 The Freezer): five chapters down to the coldest box, annotated script, version 5

Fact base: `facts.md` (rows C1 to C90). The narration is `agy/s5_draft_4.md`, word for word. Version 4 is `script_annotated.v4.md`.
Whole-film question (asked in 0a, answered in 5b and chapter 6): how did we get from a block of pond ice to this box, and what is all that cold good for?
One number falls: the temperature, from 70 °F in a warm room to 460 °F below zero.

**Kit grammar**: DATE top left. Five chapter icons top right, only from 0b on: 0 ICE BLOCK, 1 FRIDGE, 2 TIN BUCKET, 3 STAR OF SIX BEAMS, 4 SPACE STATION.
THE STAIRCASE: a long flight of stairs that goes down to the right through the ground, 530 steps, one for every degree Fahrenheit, each with its temperature on it. A child
with a lantern walks down it. THE SCALE stands on the left: a big thermometer from 70 °F to −460 °F with a pointer. There is no counter of steps any more.
THE DOTS: the atoms; red = fast and warm, blue = slow and cold. They never stand still, not even at the bottom. Red waves = warmth on its way. Yellow dots = electricity.
BADGES: TRICK 1 LET IT DRY (a drop), TRICK 2 SQUEEZE AND LET GO (a tire pump), TRICK 3 PUSH BACK WITH LIGHT (a beam), TRICK 4 FALL WITH IT (a falling box), and the helper
HEAT EXCHANGER (two arrows that pass each other). Temperatures: big in °F, small in °C beside it.
Everything that can move moves: people walk, wheels turn, water flows, the sun crosses the sky.
For children: no wounds, no needles, no organs, no dead animals; frozen meat stays in closed sacks. Blood: closed bottles with a heart in 1937, soft bags with a heart today.
Only grown-ups walk on the pond, on thick ice, and nobody falls in. Whoever cuts steel or handles liquid nitrogen or lasers is a grown-up with a mask, gloves or safety glasses.
On the ride in 5a, everybody is strapped in. Real people are plain paper figures with their name under them, not portraits. What does not exist yet says so: BEING BUILT, HOPED FOR.
"""
out, plain = [head.rstrip()], []
for i, b in D:
    if b is None: out.append(i); plain.append(i); continue
    out += [f"[VISUAL: {vis[i]}]", b]; plain.append(b)
    if i == "0a-2": out += [f"[VISUAL: {INTRO}]", "[PAUSE 4.9s]"]
    elif i in PAUSE: out.append(f"[PAUSE {PAUSE[i]}s]")
(E / "script_annotated.md").write_text("\n\n".join(out) + "\n", encoding="utf-8", newline="\n"); (E / "script.md").write_text("\n\n".join(plain) + "\n", encoding="utf-8", newline="\n")
# checks: word for word, and every quoted cue is in its paragraph, in order
tok = lambda s: re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower().replace("’", "'")); s = rd(E / "script_annotated.md"); got = [b.strip() for b in re.split(r"\n\s*\n", s[s.index("## 0a"):]) if b.strip() and b.strip()[0] not in "[#"]
assert got == [b for _, b in D if b]; q = 0
for i, b in text.items():
    T, pos = " " + " ".join(tok(b)) + " ", 0
    for c in re.findall(r'"([^"]+)"', vis[i]): k = T.find(" " + " ".join(tok(c)) + " ", pos); assert k >= 0, (i, c); pos = k; q += 1
W = sum(len(b.split()) for b in text.values()); P = sum(PAUSE.values()) + 4.9; sec = W / 165 * 60 + .8 * len(text) + P
print(f"{len(text)} paragraphs, {W} words, {q} cues, pauses {P:.1f} s, about {int(sec // 60)}:{int(sec % 60):02d}")
