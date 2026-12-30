# How we make an outline

For every new film: the outline comes first, and no script, voice or picture is made before the owner says go.
Learned on The Helicopter (ep-008). Its second page is the example: `episodes/ep-008-helicopter/outline-v2.html`, made by
the files in `episodes/ep-008-helicopter/outline_build/v2/`.

## What the owner looks for

They read the page quickly and answer in the chat in one or two sentences about the big picture. They look for:

1. **The opening.** The first person who tries it, a cut to the furthest point today, and the question how we got from there
   to here. A strong scene from the middle of the story was turned down as an opening.
2. **The trajectory.** Five steps in time order. Each one solves what stopped the one before.
3. **One structure** that holds the film together and comes back after every chapter. The Helicopter has one sheet of paper
   with five red circles that are crossed off.
4. **Chapters that do not look alike.** Their note on outline 2, 29 December 2026: "the engine, the tail and the jet looks very
   similar. can you merge these then add new topics help me figure out what it will be?" Three better versions of one machine
   are one chapter. Every chapter has its own place, its own look and its own question. **Put the five pictures side by side
   before you write. If two of them could be swapped, merge them.**
5. **The whole story:** how it began, how it works, why it matters, where it is today, where it goes next, out into space.
6. **Right for children,** because many watch: nothing a child could copy and get hurt by; death, bodies and cruelty only
   where the story needs them, honestly and with care.
7. **Plain words.** No jargon, no trivia, no side stories, no lines that sound like an AI wrote them.

The film runs 12 to 13 and a half minutes: an opening that names the chapters aloud, five chapters, an ending on the best
picture. It is flat 2D paper animation. The model is The Cable (`episodes/ep-004-cable/`).

Memory notes to open before you start: `story-order-first-things-first`, `opening-first-try-then-today`,
`kids-watch-broad-topics`, `cable-video-is-the-model`, `script-plain-no-ai-lines`, `facts-need-a-counter-search`,
`people-and-things-really-move`, `review-pages-must-take-notes`.

## From the brief to the outline

1. **Research on agy** (owner's rule: Gemini 4 Neon Medium, the channel's account, nothing else). Two or three jobs at once.
   Ask for each fact in one sentence, the exact sentence from the page, and the real address. Patterns:
   `episodes/ep-008-helicopter/agy/v3/facts_rope.md` and `topics_1.md`.
2. **Open every source page yourself** with `python tools/outline/page_says.py <url> <pattern>`. agy sees only search
   summaries, and its addresses are often redirects.
3. **Look for the source that disagrees** with every first, record, still, never, holiday and height. A fact can be on its page
   and still be wrong.
4. Write the facts into `facts.md` (number, fact, source, how to say it, what not to say) and the pages with their patterns
   into `outline_build/sources.json`.
5. **Choose the chapters.** List ten or more possible ones, judge them by look, new question, path to the ending, a child
   telling a friend, and the owner's own wishes. Take the best five, keep three or four as spares.
6. **Write the text of each chapter** the way the film would tell it: a real scene first, then how it works, shown with one
   thing from home, then what it was good for, then what stops it. At most about 1,900 words in all, 140 a minute.
7. **Two critics on agy** with the 20-point list. Best prompt: `episodes/ep-008-helicopter/agy/critic_8.md` (it tells the critic
   what the owner has fixed). The score moves by 3 points on the same text, so use the reasons, not the number. Outline 2 of
   The Helicopter had about 31 of 40; a script needs 34 and no zero on items 1, 2, 5, 7, 11 and 18.
8. **One fact check on agy** of the page's final words (`tools/outline/page_text.py` gives them). Look at every objection yourself.
9. **The title:** five to ten that are true and about the whole film, compared with
   `python tools/topic_check.py titles "The Story" "Title one" "Title two"`.

## The page

Copy `episodes/ep-008-helicopter/outline_build/v2/` to `episodes/<episode>/outline_build/` and replace all of its content. Give
the page the colors and drawings of its own film; nobody should think of the helicopter. The parts, in this order:

1. The question as the headline, with two pictures: the first try, and today. Above it "Story of Everything · Episode N · Name, outline 1".
2. The opening, shot by shot in small pictures, with its text.
3. **The five chapters side by side:** one picture each, the question it answers, place and year.
4. The structure.
5. What I need from you: two questions at most.
6. Every chapter: time, text, what it gave us, what we see, and a note box.
7. Other chapters you could swap in: three or four, each with a picture and one or two sentences.
8. What I decided, and why. Where something is uncertain, say so.
9. Where the facts come from.

Notes are saved in the page's database, collection `outline-v1`, and `outline-v2` for the next version (two places in the script
of the template). Words on the page are written for the owner: short and plain.

Checks, all of them before it goes online:

```
NODE_PATH="$(npm root -g)" node tools/outline/look.js  <outline.html> <folder>      # five sizes; every list empty; look at the pictures
NODE_PATH="$(npm root -g)" node tools/outline/notes.js <outline.html> outline-v1    # must end with OK
python tools/outline/check_sources.py <sources.json>                                # every fact found
```

## Online, on Drive, in the lists

1. `publish_files` without a slug makes a new page, private to the owner. Title: "Story of Everything, Episode N: The Name
   outline". Then `declare_capabilities` with `{"db": {}}`, otherwise the note boxes save nothing. Compare the live page with
   the file. A new version goes to the same link (slug and `base_version`), after the old page and its builder files are saved
   as `outline-v1.html` and `outline_build/v1/`.
2. Drive: `python tools/outline/to_drive.py <account> <episode>/outline-v1 <link> "The Name outline" <outline.html>=index.html`, then
   the link from the global rules' `drive_link.py`. The account is the channel's one in the global rules. If Drive is stuck, mark
   the row NOT UPLOADED and say so.
3. Lists: `episodes/<episode>/DELIVERABLES.md` (pattern: ep-008), one row in `docs/artifacts/INDEX.md`, one line in
   `docs/DELIVERABLES.md`, and the status at the top of `brief.md`.

## Five sessions at the same time

Since 29 December 2026 five sessions work in this folder, on the same branch: The Helicopter (ep-008), The Trade (ep-009), The Map
(ep-010), The Sleep (ep-011) and The City (ep-012).

- Change only your own episode folder. `reference/`, `tools/`, the other episodes and the page "Next film and topics" stay as
  they are; if something there is wrong, tell the owner.
- In a shared list, read the file again right before you write, change only your own row, and write once.
- What the owner says about your film goes into a memory file of its own, with one line in `MEMORY.md`.
- All five share one agy quota. Check the account and `/usage` before the first job, use about a dozen jobs for an outline, and
  stop and tell the owner when less than 25% of the week is left.
- Commit and push only when the owner asks, and then only your own files.

## The reply

Short and plain, the answer first: the link, the five chapters in five short lines, the questions (two at most), where the Drive
copy is, and what comes next. Say plainly what is not certain or not done.
