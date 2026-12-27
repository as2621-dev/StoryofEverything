# How we choose the next film

Draft 2, 27 December 2026. Waiting for the owner's changes.
Use this file whenever a new topic is needed: "find topics", "what should we make next", "propose a video".
It replaces draft 1 (eight yes-or-no checks) and the topic rules of the older Topic & Script Playbook (linked in
`docs/artifacts/INDEX.md`), which was built from war-history channels and wants culprits, not inventions.

**In one line:** every story gets 1 to 5 on the same eight things, the matrix ranks them, and three last checks decide
between the ones at the top.

| What | Where |
|---|---|
| The matrix: every story's card and results | `reference/topic-matrix.json` |
| Today's ranking | `python tools/topic_check.py rank`, or the page below |
| The page for the owner | [Next film and topics](https://claude.ai/artifact/4dyX4RYSeJkPQ6zK977Zoo), saved in `docs/artifacts/next-film/` |
| The owner's marks | on that page (collection `answers`): yes, maybe or no and a comment per story, and `weights` |

## 1. Collect ideas

Start from things people use every day and ask what one job they do. Look for the ones that are changing right now.

## 2. Does it fit us?

A story is one thing people know, doing **one job**, made possible by **five inventions in time order**, each one made to
fix what was wrong with the one before. The Cable is the model. If it does not fit, change it once or drop it.

## 3. Write the card

One line in `reference/topic-matrix.json`, short and in plain words. Write "None" where there is nothing. Never invent a
value to fill a gap.

| Field | What goes in |
|---|---|
| `job` | the one job all five steps do, at most seven words |
| `surprise` | one true sentence most people would not expect |
| `steps` | the five steps in time order: things you can touch, not ideas |
| `faults` | what was wrong with steps one to four |
| `number` | one measure, with its value and year at each step |
| `people` | who we could show in a scene |
| `first` | what is on screen in the first ten seconds |
| `title` | the strongest of five titles |
| `now` | the dated thing that is happening, its source link and its score |
| `told` | after the last check below: has a big video told it already, which one, its link |
| `phrases`, `subject` | four YouTube searches, and what a video must be about to count |

**Titles.** Write five, each true, under 60 characters, and about the whole film: a title about one scene or one step
does not count. `python tools/topic_check.py titles "The Story" "Title one" "Title two"` compares them. What wins: a
question left open, or a true "never / no / most" claim. What loses: a person's name, or this week's news.

## 4. Score the eight things

`python tools/topic_check.py score "The Story"` does all of them except Now, which has to be looked up.

| | Question | Counts | How it is scored |
|---|---|---|---|
| **What makes people click** | | | |
| Title | Would people click it? | ×3 | against the title of every other story |
| Surprise | Does it go against what people believe? | ×1 | against every other story |
| Subject | Do many people already watch videos about it? | ×1 | long videos with over 1 million views, really about it: 20 or more is a 5, then 10, 5, 2 |
| Now | Is something really happening, with a date? | ×1 | within 3 months is a 5, within a year 4, later or only an anniversary 3, coming without a date 2, nothing 1 |
| **What makes them stay** | | | |
| Links (`chain` in the matrix) | Does each step fix what was wrong with the one before? | ×2 | the four links between the five steps: all hold is a 5, none a 1 |
| Number | Does one number get better from step to step? | ×2 | better four times is a 5, never a 1 |
| People | Is somebody in danger, cheated, or trying something risky? | ×1 | against every other story |
| Pictures | Can you see it at once? | ×2 | first picture and steps, against every other story |

"Against every other story": two judges or more see two stories at a time, only the line that the question is about,
never the name. Winning 80% is a 5, 60% a 4, 40% a 3, 20% a 2, less a 1.

## 5. Rank them

Total = each score × how much it counts, added up, out of 100.
One step on the title is worth almost 5 points, and scoring everything again moved a total by 3 points on average. So
**anything within 5 points of the top is a tie**.

## 6. Three last checks on the ones that tie

1. **The facts.** Open the source of the surprise, the title and every value of the number.
2. **Not the same again.** Is it unlike our last two films?
3. **Not told already.** Search YouTube for the answer to the title, not only for the subject, and for the title itself.
   Then read the captions of the big ones, because a title does not show what is inside:
   `uvx yt-dlp --skip-download --write-auto-subs --sub-langs en "<link>"`. If a video with several million views explains
   our answer, take the next story; a sentence in passing is fine. Write the result into the card (`told`).

Give the owner **one** proposal as a five-chapter outline, with its weak side, and the spares.

## 7. Before the script

Look at the story's lowest score. That is what the script has to fix.

## 8. After the film is out

28 days after it goes up, write its views divided by the channel's usual views into its card. After five films, see which
of the eight separated the good ones from the weak ones, and change how much they count.

## Why they do not count the same

204 pairs of real videos, each pair from one channel, one that did well and one that did not. Blind judges saw the two
titles and answered one question at a time. How often each question found the one that did well:

| Title | Pictures | Subject | Surprise | People | Now |
|---|---|---|---|---|---|
| 75% | 57% | 54% | 53% | 48% | 44% |

A coin gets 50%, and each figure can be off by about 7 points. The rule was fixed before the results: 65% or more counts
three times, 55% or more twice, the rest once. So only the title is proven; pictures may still be luck. Links and Number
cannot be read from a title. They count twice because they are what makes The Cable work. That is a judgement.

## What testing changed

- **Yes or no became 1 to 5.** Yes or no can drop a story, but it cannot rank the ones that pass.
- **Links is a 5 for all 20 new ideas,** because only ideas that fit get in. It sets them apart from our older films, not
  from each other.
- **Titles play each other.** Draft 1 put them against 24 strong titles from other channels. There our own films moved by
  8 to 12 points from one run to the next, and real hits (51%) and real flops (39%) came out close together.
- **Every story must come by equally often.** The tool first put a new story in every third pair, and The Photo's pictures
  fell from 82% to 58%. Three titles of one story in the same deck did the same: 80% became 59%. Now everybody plays
  everybody once, and each title gets full rounds of its own. Measured like that, the same title came back at 82%.
- **Everything was compared twice.** The second round put The Photo first again, but moved the other totals by 3 points on
  average and by 8 at most. The matrix holds the average of both rounds: eight runs for the title, four for the rest.
- **Captions, not titles.** The Tower looked free until we read what a film on mile-high towers says (4 million views).
- **White Gold was "0 of 6" in draft 1** because of an old outline. As the film was made, three of its four links hold.

## What we do not know

- The judges are AI. Only the views of our own films can show whether they are right.
- "Not told already" knocked out four of the best five on 27 December 2026, more than any score did, and it is a judgement:
  nobody has tested whether a big video on the same thing hurts us or helps.
- A story is as good as its card. The Photo's was worked on the longest; the other ideas are first drafts, and most of
  their facts are not checked yet.
- YouTube gives a slightly different list each time. The Photo had 5, 4 and 3 big videos on three counts, which is worth
  1.5 points. It was the only score that changed when the finished tool did The Photo again from nothing: 83 instead of 85.
