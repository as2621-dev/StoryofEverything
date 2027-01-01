"""draft_7.md + visuals.out.md -> draft_8.md + visuals_1.md (read by the last checker) -> draft_9.md + visuals_2.md -> ../../script_annotated.md.
Run from agy/s1.

draft_8 is draft_7 with two paragraphs split, so that two seconds of quiet can stand between the halves.
FIX holds the picture lines I changed by hand after reading all of them; EDITS and FIX2 are what the last check led to.
The other picture lines are agy's draft, word for word.
"""
import pathlib
import re

from check_visuals import lines, paragraphs, quotes

here = pathlib.Path(".")
text = (here / "draft_7.md").read_text("utf-8")


def split(before, after):
    global text
    assert text.count(f"{before} {after}") == 1, before
    text = text.replace(f"{before} {after}", f"{before}\n\n{after}")


split("And the pens did not stop.", "The waves got big and slow")
split("the shadow comes over the roofs again.", "This time, Nora looks up.")
(here / "draft_8.md").write_text(text, "utf-8", newline="\n")

# old paragraph id -> new one
MOVED = {"2b-2": "2b-3", "2b-3": "2b-4", "2b-4": "2b-5"}
FIX = {
    "0b-1": 'THE BED appears for the first time: a small room with a window over roofs, a lamp, a toy whale on the pillow. On "turn off the light", Nora sits in bed and pulls her hand back from the lamp switch. We do not see her dream yet: on "over the roofs", a cloud slides over the moon, and its shadow glides over the roofs outside. On "wakes up", she looks at the window with wide open eyes, and the lamp stays on.',
    "1b-1": 'On "Aristotle", a plain paper figure with ARISTOTLE under him stops beside a sleeping dog. On "bark in their sleep", the dog barks softly, its paws run in place, and a dream bubble shows it chasing a rolling bone. On "send a dream", Aristotle looks up at the sky, looks down at the dog, and shakes his head. On "from inside us", the bubble drifts out of the dog\'s head, not from the sky.',
    "2b-1": 'Henry lies with open eyes, and the pens draw small quick waves on "small, quick waves". On "fell asleep", his eyes close. On "did not stop", the pens go on. Two seconds of quiet: only the pens move across the turning paper.',
    "2b-2": 'On "big and slow", the line swells into tall rolling waves. On "far out at sea", it turns into the sea at night, with Henry\'s little sailboat on it. On "busy all night", the moon crosses the sky, and the waves roll on and on.',
    "4a-3": 'On "time with his dad", father and son walk down the hall side by side. On "wires taped", his dad gently tapes small flat pads and wires beside his eyes. On "left, right, up and down", Armond looks that way, and the pens hop with each glance. On "light went out", the room goes dark. On "coffee and pretzels", Eugene sits in the next room under a small lamp, and the hands of a wall clock go round.',
    "4b-3": 'Seen from outside, a sleeper\'s eyes start to move under closed lids; on "most likely dreaming", a small sign lights up: MOST LIKELY DREAMING. On "a bad dream", a plain gray cloud fills the dream bubble. On "wake them up", a hand gently touches the shoulder, the sleeper sits up, and the gray cloud is gone.',
    "5a-3": 'Seen from above, a small paper figure walks the same way over a meadow again and again on "like a habit", and the path gets deeper. On "something better", the figure walks a new path beside it; the new one gets deeper, and grass and small flowers grow over the old one. On "New Mexico", NEW MEXICO, 1987 sits top left, and two doctors sit at a table in the sun and talk with a person.',
    "5d-2": 'THE BED returns, THE CLOCK at 3 on "three o\'clock". Nora\'s eyes move, and her dream bubble opens until it fills the whole picture. On "over the roofs", THE SHADOW comes, big, soft and slow. Two seconds of quiet: it glides on, and nothing else happens.',
    "5d-3": 'On "Nora looks up", light falls on THE SHADOW. On "her whale", it turns blue, opens an eye and smiles: it is her toy whale, very big, and the golden ring goes softly over the roofs. On "onto its back", Nora climbs up, and they glide over the town.',
    "6b-2": 'On "did it with him", a sign hangs on the front door of a house: ON MARS TIME. On "breakfast at three", all five eat breakfast in pajamas; the clock says 3, the sun is high, and a neighbor walks by with shopping bags. On "bowling at four", the moon is in the window and the clock says 4; a bowling ball rolls down the lane, the pins fall, and all five jump.',
    "6c-2": 'MARS, SOME NIGHT IN THE FUTURE sits top left over a glass roof between red hills, under two small moons. On "child is asleep", a child sleeps under the glass, a drawing over the bed. On "begin to move", the eyes roll under closed lids. On "a whale swims by", a glowing paper whale swims slowly over the red hills, its soft light goes over the glass, and the golden ring sounds once more. The picture stays.',
}
CLOSING = ('The whale swims on, over our own sea now, and becomes small. On "Story of Everything Interesting", the paper sea opens into the logo and STORY OF EVERYTHING '
           'INTERESTING. On "twice a week", NEW STORIES TWICE A WEEK. On "subscribe for more", the pelican hangs up a SUBSCRIBE button. Both sides stay free for two next films; '
           'the waves move to the last second.')

vis = {}
for old, line in lines("visuals.out.md").items():
    vis[MOVED.get(old, old)] = line.replace("8 - 6", "8 − 6")
vis.update(FIX)
par = paragraphs("draft_8.md")
vis["6d-1"] = CLOSING
assert set(vis) == set(par), (set(vis) ^ set(par))
(here / "visuals_1.md").write_text("\n".join(f"{p}: {vis[p]}" for p in par) + "\n", "utf-8", newline="\n")

# ---- after the last check (final_check.out.md) ----
EDITS = [
    ("Only, how do you look inside somebody who is asleep? For more than two thousand years, nobody knew how.",
     "So how do you look inside somebody who is asleep? For more than two thousand years, nobody knew."),
    ("They lived as deep under the ground as a ten-story building is tall.", "They lived under the ground, as deep as a ten-story building is tall."),
    ("so astronauts try it with lamps.", "so astronauts try special lamps."),
    ("In a basement, he found a very old machine that could draw every movement.",
     "In a basement, he found a very old machine for brain waves. Its pens could draw eye movements, too."),
    ("anybody could have seen it, on a sleeping child, or on a dog that runs in its sleep.", "anybody could have seen it on a sleeping child, or on a dog that runs in its sleep."),
    ("She leaves the light on, and that helps her fall asleep again.", "She turns the light on, and that helps her fall asleep again."),
    ("a man in California who worked with that car had to do the same.", "a man in California who worked with that car had to live on Mars time, too."),
]
for old, new in EDITS:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
(here / "draft_9.md").write_text(text, "utf-8", newline="\n")
par = paragraphs("draft_9.md")
FIX2 = {
    "0a-1": 'EGYPT, ABOUT 3,200 YEARS AGO appears top left. In lamp light, a scribe on the floor unrolls a long papyrus on "book about dreams". A small dream picture rises from its lines: on "looked out a window", a person leans out of a small window and calls; on "hear you call", somebody down in the street stops and looks up. On "written in red", the next signs turn red. On "bread and herbs", hands break bread and add green herbs; on "wet them with beer", beer pours over it; on "on your face", a sleepy man rubs the bread on his cheeks, and crumbs fall.',
    "1b-5": 'THE BED returns, THE CLOCK at 10 on "Ten o\'clock". The lamp is off now. The moon hangs low in the window and moves on slowly. On "two closed eyes", Nora\'s eyes are shut. On "up and down", her blanket rises and falls with each breath.',
    "2b-2": 'On "big and slow", the line swells into tall rolling waves. On "far out at sea", it turns into the sea at night, wide and empty. On "busy all night", the moon crosses the sky, and the waves roll on and on.',
    "4b-1": 'Two big closed eyes sit at the top of the picture; on "left and right", they roll left and right. On "throwing tomatoes", two paper figures below them throw tomatoes from side to side with soft splashes, and the eyes follow every tomato. On "up and down", the tomatoes are gone, and the eyes roll up and down. On "basketballs at a hoop", a hoop comes in below them, and ball after ball flies up.',
    "4b-4": 'THE BED returns in the dark, THE CLOCK at 3 on "Three o\'clock". Nora\'s eyes move, and on "see her dream", her dream bubble opens: roofs at night, and THE SHADOW comes, big, soft and slow. On "wakes up", the bubble is gone, and she hugs the toy whale. On "turns the light on", the lamp goes on; on "fall asleep again", her eyes close. The window gets light and dark again. On "shadow is back", the lamp is on, and in her dream bubble THE SHADOW glides over the roofs again.',
    "5a-4": 'On "bright daylight", a child sits at an empty sheet of paper in a bright room. On "the monster", the child draws a big fluffy monster, rubs it out and draws it again on "small as an ant"; on "blows it away", it tumbles off the paper. On "close your eyes", the child shuts both eyes, and the new dream plays in a small bubble. On "nine months later", the pages of a calendar turn, 9 MONTHS, and the child sleeps quietly.',
    "5a-5": 'Sun floods the kitchen table in the brightest scene of the film: on "draws the shadow", Nora draws THE SHADOW with a dark pencil. On "toy whale", she looks at the whale, then back at the paper. On "She draws that", she gives it an eye and a smile, and it is a whale. On "over her bed", she pins it over her bed. On "every evening", she lies there and looks at it, then she turns off the lamp herself.',
    "5b-1": 'Night, the lamp is off, and Nora\'s eyes are closed; on "look at her drawing", the drawing hangs over her in the dark. Two small pictures from before slide in: on "is listening", Henry\'s father bends down and whispers; on "a tiny sound", the tiny ring at the ear sends out circles that grow into a cloud.',
    "5c-1": 'A paper sleeper lies still at night; on "a bad dream", there is only a plain gray cloud in the dream bubble. On "call for help", a small warm light blinks inside the cloud, on and off, on and off.',
    "6b-1": 'MARS appears top left as a small robot car rolls over red ground on "to Mars". On "forty minutes longer", two clocks labeled EARTH and MARS appear with 40 MINUTES LONGER; day by day, their hands drift further apart. On "in 2012", CALIFORNIA, 2012 sits top left: a man works at a desk with the robot car on his screen. On "live on Mars time", the window behind him goes dark, light and dark, and he works on.',
}
vis.update(FIX2)
(here / "visuals_2.md").write_text("\n".join(f"{p}: {vis[p]}" for p in par) + "\n", "utf-8", newline="\n")

HEAD = '''# The Sleep (ep-011): one girl and the hours of one night, annotated script, version 1

Fact base: `facts.md` (rows S1 to S91). The narration is `agy/s1/draft_9.md`, word for word. Outline: `outline.html` (outline 1, approved 30 December 2026).
Whole-film question (asked in 0a, answered in 5b to 5d): how did we get from bread on your face to talking with somebody inside a dream? And can that help people whose dreams are terrible, night after night?

**Kit grammar**: DATE top left. Five chapter squares top right, only from 0b-3 on: TEMPLE, DRUM, LANTERN, TOMATO, PENCIL. Full channel name in the corner.
THE BED: Nora's room, always the same picture: bed, lamp, toy whale, a window over roofs, THE CLOCK. It ends every chapter, at 10, 11, 1 and 3 o'clock, again at 3 in chapter five, and at 7 in the morning. Each time we see one thing more: closed eyes, waves of light, the small clock, her dream, the whale. The moon moves on in the window.
THE SHADOW: big, soft and slow, like a cloud. It has the shape of a whale from the start, very faint, and nobody says so. In 5d it turns into the whale, same shape, same spot.
THE GOLDEN RING: the chord on the piano. The film's own music plays it only when it is learned and at night (5b), when the whale turns up (5d) and over Mars (6c).
THE DRUM OF WHITE PAPER: chapter two, and again behind the headbands in 5b. THE DOG: asleep in the temple, barks with Aristotle, runs in its sleep in 4a.
Everything that can move moves: people walk, pens draw, waves roll, the moon crosses the sky. Real people are plain paper figures with their name under them, not portraits.
For children: nothing jumps at the viewer and nothing hunts anybody; no needles, only small flat pads that are taped on; the dream of the woman in 5c is never shown or told; what does not exist yet says so: MAYBE ONE DAY.
Nora is invented, and the narration says so ("Let's call this girl Nora").
'''
INTRO = ('[VISUAL: THE CHANNEL INTRO, 4.4 seconds, no voice, only the channel\'s tune: the sea rises over the picture. Out of it folds up the paper world of our banner. '
         'The pelican flies over and drops today\'s object, a small toy whale, on the compass. STORY OF EVERYTHING INTERESTING opens. The sea rises again.]\n\n[PAUSE 4.9s]')
# after this paragraph a pause of its own (chapter cards get 1.8 s by themselves)
PAUSE = {"0a-2": 2.0, "2b-1": 2.0, "4a-4": 2.0, "5c-5": 2.5, "5d-2": 2.0, "6c-2": 2.5}
titles = dict(re.findall(r"^## (\w+) (.+)$", text, flags=re.M))

out, last = [HEAD], None
for pid, words in par.items():
    sec = pid.split("-")[0]
    if sec != last:
        if last == "0a":
            out.append(INTRO + "\n")
        out.append(f"## {sec} {titles[sec]}\n")
        last = sec
    out.append(f"[VISUAL: {vis[pid]}]\n\n{words}\n")
    if words.startswith("Chapter ") and len(words.split()) < 7:
        out.append("[PAUSE 1.8s]\n")
    if pid in PAUSE:
        out.append(f"[PAUSE {PAUSE[pid]}s]\n")
(here / "../../script_annotated.md").write_text("\n".join(out), "utf-8", newline="\n")
print("written:", len(par), "paragraphs,", sum(len(quotes(v)) for v in vis.values()), "quoted cues")
