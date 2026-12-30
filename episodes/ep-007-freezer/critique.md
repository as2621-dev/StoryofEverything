# ep-007 The Freezer, new story (colder and colder): critique of the script

## Script v5 (the owner's 47 notes on cut v1), 2026-12-29

The owner watched cut v1 and left 47 notes on its review page (`review/notes-v1.2026-12-29.json`). About a third are about pictures only; the rest change the words. The answers, one line each, are in `review/notes-v1.answers.json`.

Drafts, fact research and two critic runs by agy on `gemini-4-neon-medium`, against `facts.md` and `reference/storytelling-guide.md` Part 10. Full texts: `agy/s5_drafts.out.md`, `agy/s5_facts_history.out.md`, `agy/s5_facts_physics.out.md`, `agy/s5_critic_1.out.md`, `agy/s5_critic_2.out.md`; the questions are in the files of the same names without `.out`.

| Run | What it read | Storytelling (pass line 34) | What changed after it |
|---|---|---|---|
| 1 | whole narration, `agy/s5_draft_2.md` | 35 / 40, no zero | plainer lines in 1b, 2b and 6b; "how do you cool something without touching it?" at the end of chapter three |
| 2 | whole narration, `agy/s5_draft_3.md` | not scored | five points called "must change", all taken: the years 1960 and 2000 (2b); "That double pipe" is the heat exchanger (3a); trick two does the last part for hydrogen and helium (3c); "Helium is the last gas" instead of "no colder liquid" (3c); "on a hot island" (6b). Three lines read aloud: "below" with every temperature (3b), "the warmer atoms around them" (4c), "a nine and a seven" (5b) |

Kept against the critics:
- "But he did not give up." (1b), "It was the coldest thing ever measured." (0a) and "But each time light hits an atom, the atom also jumps a little." (4b): the owner asked for these words.
- the numbers in kelvin (5b): the owner asked for them.
- "The fridge changed medicine, too." (2b): it says what the next lines are about.

No critic has read the last changes after run 2 (`agy/s5_draft_4.md`, the current text) or the picture lines; code checked that words, pictures and files fit together. One mistake was found that way: the picture in 5b had one zero too many.

**Counted by code:** 3,050 words, 287 sentences, 10.6 words on average, 9 sentences over 20 words, no dashes. All 299 words and phrases named in the picture lines stand in the paragraph below them, in the same order. 28 of the 84 paragraphs are word for word as in v4.
**Length:** about 20 minutes, three minutes more than cut v1 (17:01). The same sum gave 17:01 for v4, and the film came out at 17:01.
**Who worded it:** of the 287 sentences, 136 are from v4, 33 are agy's as drafted, 118 are worded by Claude or edited from agy's drafts. The 59 new picture lines are agy's, from Claude's plan (`agy/s5_visuals_plan.md`).
**Facts:** 43 more quotes found on the live pages for this version (`agy/quotes_6.json`: 25 found, 5 not found and 7 pages that could not be read, none of these 12 used; `agy/quotes_7.json`: 18 of 18). With the 223 from before: 266 in all.

## Script v4 (what the fridge changed, the air written new, space as the last chapter), 2026-12-28

The owner on v3: the ship story is weak; 2b should tell what the fridge changed (food, medicine); say clearly who Linde was, why he wanted liquid air and why the usual way would not do; let the gases leave the warming air one by one; helium inside the air chapter; something else after the light.

Research, first drafts and two critic runs by agy on `gemini-4-neon-medium`, against `facts.md` and `reference/storytelling-guide.md` Part 10. Full texts: `agy/s4_research_1.out.md`, `agy/s4_drafts.out.md`, `agy/s4_critic_1.out.md`, `agy/s4_critic_2.out.md`; the questions are in the files of the same names without `.out`, the one for the drafts is `agy/s4_brief.md`.

| Run | What it read | Storytelling (pass line 34) | What changed after it |
|---|---|---|---|
| 1 | whole script, words and pictures, `agy/s4_read_by_critic_1.md` | 37 / 40, no zero | "his first one" partly from junk (2b); a plainer plan and "in the pipes of his own machines" (3a); "A little warmer … a little warmer still" (3b); "did the same with helium", "So what can you do with that much cold?", "everything else has long been frozen solid" (3c); why five seconds are not enough, and NASA's station and China's kept apart (5a); why nobody used a thermometer (5b) |
| 2 | whole script after run 1, `agy/s4_read_by_critic_2.md` | **38 / 40**, no zero | one point called "must change", taken: near Chicago the shaft is old, what is being built is the experiment in it (6a, picture). Five missing links, taken: why hydrogen had to be cooled first (3c); which atoms moved three feet in an hour, and that the cloud falls once you let go of it (4c); five seconds "to cool a cloud and watch it" (5a); "let it go, and watched … how fast it spread" (5b) |

Kept against the critics:
- "heat exchanger" and "Bose-Einstein condensate": the owner asked for both.
- "six laser beams … from all sides" (4a): Wieman's hail storm, two sentences later, explains it.
- the fountain clocks (4b) are named, not explained; they are the second cut offered to the owner.
- the chapter list in 0b (owner's rule), and "thirty-two steps down" in 2b (the last lines of the film need it).

No critic has read the last changes after run 2 (`agy/s2_draft_15.md`, the current text); code checked that the words, the pictures and the files still fit together.

**Why space comes after the light:** every chapter has to go colder than the one before. The falling labs do: a tower gives almost five seconds, a rocket six minutes, a space station all the time, and the last one is the box from the opening. Quantum computers, the strongest other idea, sit in fridges warmer than the atoms of chapter four.

**Counted by code:** 2,599 words, 231 sentences, 11.3 words on average, 8 sentences over 20 words, no dashes. All 260 words and phrases named in the picture lines stand in the paragraph below them, in the same order. 40 of the 70 paragraphs are word for word as in v3; 0a, 1a, 1b, 2a, 6b and 6c completely.
**Who worded it:** the eight changed sections (2b, 3a, 3b, 3c, 4c, 5a, 5b, 6a) have 127 sentences: 36 from v3, 28 from agy's drafts (19 of them edited), 63 worded by Claude.
**Facts:** 66 quotes looked up for this version (`agy/quotes_5.json`, 66 of 66 on the live pages). With the 157 from before: 223 in all, none missing.

## Script v3 (chapter one told as the story of the first ice trip), 2026-12-28

Three critic runs by agy on `gemini-4-neon-high` (the owner named Neon High for this review; the drafts of chapter one were still written on `gemini-4-neon-medium`), against `facts.md` and `reference/storytelling-guide.md` Part 10. Full texts: `agy/s3_critic_1.out.md`, `agy/s3_critic_2.out.md`, `agy/s3_critic_3.out.md`; the questions are in the files of the same names without `.out`.

| Run | What it read | Storytelling (pass line 34) | What changed after it |
|---|---|---|---|
| 1 | whole script, words and pictures, `agy/s2_draft_11.md` | 35 / 40, no zero | Tudor is named in the first sentence; nobody stands beside open water; "nothing to see in the glass" (4a) as in the source; "and there was the liquid" (4a); the line about hydrogen and helium got its date (3b); ice and salt around the ice cream pot; sawdust around the pile, not between the blocks; INDIA big on the map |
| 2 | chapter one and the four sentences changed outside it, `agy/s2_draft_12.md` | not scored | **Linde did not write his sentence on the third day but about 20 years later. This mistake was already in v2.** Now: "Years later, Linde wrote about the third day". The buyer who put ice in salt is gone (confusing next to the ice cream pot, and a child could copy it); why the wool; "That first night, the café sold three hundred dollars' worth of it"; "nobody had yet turned hydrogen into a liquid" (3b); pictures start early enough to be seen |
| 3 | whole script, words and pictures, `agy/s2_draft_13.md` | **36 / 40**, no zero | five points called "must change", four taken: ice and salt in the bucket again, red waves instead of red dots for warmth in 2a (two pictures), layers of wet ground instead of lakes in 6a. Four missing links in chapter one, all taken: why the Caribbean, "plenty left to sell", square blocks "instead of rough ones", "Packed like that, his ice could go much farther" |

Kept against the critics:
- "And if we could go as cold as we like?" (6c): 5c says that nobody can reach the bottom.
- "a garden café": the book calls it "a Tivoli pleasure garden" (C18); "garden" alone would tell a child less.
- neon leaves the warming liquid air first (3b, picture): that is how it was found in 1898 (C35c).
- "three hundred dollars" is not turned into today's money: such sums are rough guesses, and the next lines show what it was worth against the loss.

No critic has read the last small changes after run 3 (`agy/s2_draft_14.md`, the current text); code checked that the words, the pictures and the files still fit together.

**Counted by code:** 2,360 words, 209 sentences, 11.3 words on average, 10 sentences over 20 words, no dashes. All 225 words and phrases named in the picture lines stand in the paragraph below them, in the same order. Chapter one has 454 words (about 3 minutes; in v2 about 1 minute 15). Outside chapter one, only four spoken sentences changed: one in 3a, one in 3b, and a few words in two sentences of 4a.
**Facts:** 44 quotes looked up for the first ice trip and the changed lines (`agy/quotes_4.json`, 44 of 44 on the live pages; `agy/check_quotes.py` does it again). With the 113 from v2: 157 in all, none missing.
**The YouTube film:** Veritasium, "Why Cold Drinks Were Deadly Before 1914", gave the idea which moments to tell. No sentence and no picture comes from it, and every fact was looked up elsewhere. Its "around half" of the first cargo was left has no source we could find, so the script does not say it.

## Script v2, 2026-12-27 and 2026-12-28

Three critic runs on 2026-12-27 and 2026-12-28 by agy (gemini-4-neon-medium) against `facts.md` and `reference/storytelling-guide.md` Part 10. Full texts: `agy/s2_critic_1.out.md`, `agy/s2_critic_2.out.md`, `agy/s2_critic_3.out.md`. The critique of the first story is in `critique.v1.md`.

| Run | Draft | Facts (gate A) | Storytelling (gate B, pass line 34) | What changed after it |
|---|---|---|---|---|
| 1 | `agy/s2_draft_4.md` | FAIL, 6 points | 35 / 40, no zero | the date of liquid hydrogen sourced; the line about helium; nitrogen freezes 25 steps further down, not 26; "melting ice"; a rising line at the end (shaft, water from orbit, dark matter); slowed light moved into 5b |
| 2 | `agy/s2_draft_6.md` | FAIL, 3 points | **38 / 40**, no zero | "onto the last step"; "cold atoms" instead of "atoms that slow"; the shaft "to look for dark matter" (nobody looks yet); the duck; why the ring is a magnet; clocks first and the tunnel last, so that chapter five leads into the end |
| 3 | `script_annotated.v2.md` with `agy/s2_draft_9.md` (words and pictures) | 2 points on the words, 4 on the pictures | **38 / 40**, no zero | "scientists wanted something far colder: liquid air" (dry ice goes lower than a freezer too); clearer "it" and "they" in 3a, 4b, 5b, 5c, 6b; "in less time than a blink"; pictures: 18 °F COLDER instead of −18 °F, no frost on the metal letters, the cloud of atoms in a closed glass chamber, fewer things at once in 2b, 3a, 3b, 4a, 4b, 6a |

Kept against the critics:
- "tiny bits, called atoms" that fly in the air: they fly there in pairs, at the speed we say (C6).
- the sign PLUTO on the stairs in 4a: the film has already named Pluto in 0a. The Moon crater is gone.
- "a hundred and eighty tons" has no spoken comparison: the picture weighs the ice against 27 elephants (C10b). (In v3 this ship to India no longer names its tons; the first ship has 130 tons and 20 elephants, spoken.)

After run 3 two more lines were made plainer ("That is called a heat exchanger", "So what can you do with that much cold?"), and two were cut because the late chapters should be short: how the laser beams are set (two critics called it the sentence a child understands least; the picture shows it, and Wieman's hail storm says it), and that the wire is too hard for the biggest computers.
No critic has read the script after the changes from run 3; code checked that the words, the pictures and the files still fit together.

**Counted by code:** 2,083 words, 187 sentences, 11.1 words on average, 11 sentences over 20 words, no dashes. All 201 words and phrases named in the picture lines stand in the paragraph below them, in the same order.
**Facts:** 113 quotes looked up on their source pages for this story, none missing: 97 for the outline (`facts.md`, section 10) and 16 more for the script (`agy/quotes_3.json`, 16 of 16 on the live pages).
