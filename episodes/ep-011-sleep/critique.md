# ep-011 The Sleep: critique of the script

## Script v1, 2026-12-30

The owner answered outline 1 with "prcoeed" on 2026-12-30. The first draft, the picture lines, two critic runs, the fact check and the last check are by agy on `gemini-4-neon-medium`, against `facts.md` and `reference/storytelling-guide.md` Part 10. The plan for the pictures and all later wording are by Claude. Full texts in `agy/s1/`: `draft_1.out.md`, `critic_1.out.md`, `factcheck_1.out.md`, `critic_2.out.md`, `visuals.out.md`, `final_check.out.md`; the questions are in the files of the same names without `.out`.

| Run | What it read | Storytelling (pass line 34) | What changed after it |
|---|---|---|---|
| critic 1 | narration, `draft_3.md` | 34 / 40, no zero | chapter two begins with Henry, the banker's money is out; the 300 temples are out; "No sun told them" and the heavy coats in June (3a); the ice cream truck and "read" instead of "drew" their brain waves (5b); "What if the shadow is the whale?" (5a) |
| fact check 1 | the same draft: 73 claims, 61 right, 12 listed | not scored | eleven of the twelve taken: "a young man", not "a student" (0a); "Many scientists", not "Most people" (2a); no fixed order of the waves (2b); "your eyes keep moving", not "only your eyes" (4b); "most likely dreaming" (5b); the man works with the robot car, he does not steer it (6b) |
| critic 2 | narration, `draft_5.md` | 33 / 40, no zero | the eye signal is counted out: "that was one … that was two" (0a); the steam no longer cools down (1b); the alarm clock comes before it is needed (3a); the brain "gives your arms and legs a rest" instead of "shuts them off" (4b); the light helps Nora fall asleep again (4b); before and after in Geneva shorter (5b); why they woke the woman (5c); "you had always been alone" is out (5c); sleeping to Mars like bears is out (6c) |
| last check | narration and picture lines, `draft_8.md` with `visuals_1.md`: 154 factual sentences, 9 listed | **39 / 40**, no zero (item 11: 1) | places, dates and names without a row were looked up and got rows S81 to S91, the words stayed; "a very old machine for brain waves. Its pens could draw eye movements, too." (4a); "special lamps" (3b); lamp and shadow at Nora's bed fit together; no picture comes before its word; a small light instead of a hand in the cloud (5c) |

**Nobody has scored the text after the last check.** Seven small changes in the words and ten changed picture lines came after it (`draft_9.md`, `visuals_2.md`, the current text). Code checked that words, pictures and files still fit together.

Kept against the critics:
- "terrible, night after night" (0a): people with severe nightmares are what the owner asked about.
- "How did we get from bread on your face to talking with somebody inside a dream?" (0a): the owner's own shape for an opening.
- Aristotle's dinner (1b), shorter: a wrong answer from the right place, and the steam is the picture of the chapter.
- one grown-up in twenty-five, and some children, too (5a): a child with nightmares is not the only one.
- the monster as small as an ant (5a): the example children understand at once.
- what they expected in the cave (3a) and Geneva's result (5b), both shorter.
- the bright screen in bed (3b): the one thing a child can use tonight.
- Euphanes, Henry and Armond keep their names: all three are children or teenagers.
- the sister who woke up too early (6b): critic 1 called it invented. The page has it (S76, AP 2012).

**Mistakes in outline 1, corrected here:** the woman's signal in 2026 only meant "I know that I am dreaming", she used it to call for help; the young man with the video game is nowhere called a student; in Geneva both groups heard the chord at night, only half had learned what it means.

**Counted by code:** 2,298 words, 246 sentences, 9.3 words on average, 4 sentences over 20 words, no paragraph over 78 words. All 214 words and phrases named in the 68 picture lines stand in the paragraph they belong to.
**Length:** about 15 minutes (outline: 13).
**Who worded it:** of the 246 sentences, 70 are agy's as drafted, 102 are edited from agy's draft, 74 are worded by Claude (counted by code, by shared words). Of the 68 picture lines, 46 are as agy wrote them from Claude's plan (`agy/s1/visuals_plan.md`), 22 are changed or added by hand.
**Facts:** `facts.md`, rows S1 to S91 (S92, the Greek words in the picture of the stone, was added on 31 December with four more quotes). 225 quotes found by code on their live pages, none missing: 109 for the outline (`outline_build/sources.json`), 116 for the script (`agy/script_sources.json`).
**Weak spots that stay:** the Geneva study had 36 people and we found no repeat; the call for help is one woman, reported in November 2026 and not yet checked by other scientists. The film says both.
