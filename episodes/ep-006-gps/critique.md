# ep-006 The Dot (GPS): critique of the script

Three critic runs on 2026-12-24 by agy (gemini-4-neon-medium) against `facts.md` and `reference/storytelling-guide.md` Part 10. Full texts: `agy/critic_1.out.md`, `agy/critic_2.out.md` (cut v1), `agy/critic_3.out.md` (cut v2).

| Run | Draft | Facts (gate A) | Storytelling (gate B, pass line 34) | What changed after it |
|---|---|---|---|---|
| 1 | `agy/draft_3.md` | FAIL, 3 points | 33 / 40, no zero | "a good radio" stays (it is in the source, F84); the plane now has "some help from the ground" (F56); the lander listens for "the same satellites" as your phone, two GPS and two European (F66); how they knew how close Sputnik passed (F83); why a 911 call has the dot; what stops on a day without GPS; time-as-distance is taught before it is needed |
| 2 | `agy/draft_5.md` | one point: the new satellites promise "an inch or two", not "about an inch" (fixed) | **39 / 40**, no zero on 1, 2, 5, 7, 11, 18 | that point, and its four line edits (LORAN's curved line, the phone moving its clock, "So why does it matter", the two pieces of ground in California) |
| 3 | the script of cut v2, after the owner's 10 notes | none | **38 / 40**, no zero on 1, 2, 5, 7, 11, 18 | the three new paragraphs of 1a said more plainly ("kept track on a map", "draw a line from there to the port you want to reach", "nobody on board notices"), "off" for "out" in the Barbados line, a shorter prize line |

Run 2's one lost point: a few numbers stay raw ("a millionth of a second", "six hundred feet"). Left as they are: the picture shows each of them.

Kept against the critics on the owner's word: the five chapters and their order, the plain voice, and the ending (what an exact dot is good for, what a smaller dot gives you, what comes next, the Moon).

**The finished cut v1, checked by code:** every word of the mix heard by local Whisper as in the clean narration (`final_v1/check_voice.py`); no picture that flickers (`final_v1/check_blink.py`);
all music changes in a pause of the voice (`final_v1/mix/cues.json`).

Run 3's two lost points: the same raw numbers, and the closing line (follow and subscribe) after the Moon. The closing line is the owner's own wish, so it stays; it comes after the story has ended, on its own card.
