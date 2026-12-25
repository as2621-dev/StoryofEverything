# Builder brief, ROUND 5 (final, publish version): Story of Everything ep-001, the nutmeg

The owner liked v4. This round fixes rhythm, not content. The WHOLE narration was re-recorded as ONE take (no more
speed-ups and slow-downs), with real pauses: about 3.2 s at every chapter break, 1.6 s between sections, natural gaps
between paragraphs. The music now resolves into each chapter break and a new cue starts with the next chapter. So
every time moved again. Your job: re-time your v4 chapter to the new voice, give each chapter a clear opening and
closing beat, and fix the listed sync notes. The look and content stay as v4 unless a note below says otherwise.

## Start from your round-4 project (already copied)
- Project: `C:\Users\ash\trade-routes\episodes\ep-001-run-and-manhattan\build_r5\<ch>\proj` (the v4 project, same kit).
  Never overwrite `assets/kit/kit.js`. Work only inside `build_r5\<ch>`.
- NEW packet: `build_r5\<ch>\packet.md` (frame count at the top; local times; `word@seconds`).
- **Time map:** `build_r5\<ch>\timemap.json` = `[[v4_local_s, v5_local_s], ...]` at every spoken word (monotonic,
  first and last rows are the chapter edges). Piecewise-linear interpolation of it turns any v4 time into the v5 time
  for the same moment of narration. Use it to re-time mechanically (every `data-start`, `data-duration`, tween time,
  keyframe and cue constant), then CHECK each cue against the packet's word times (±0.15 s) and fix by hand.
- `proj/sfx.json` has ALREADY been remapped through the time map. Check it against your re-timed scenes; adjust,
  add or drop cues where your animation changed. Keep the first 0.6 s free of hits (the mixer puts one soft low
  impact on every chapter's first frame).

## Rhythm rules (all chapters; the owner said "it all looks like a blur")
- **Opening beat (c2–c8):** your chapter now starts 0.8 s BEFORE its first word. Use it: the establishing frame and
  the chapter card / icon-bar highlight land in that silence; the narration then starts on a settled frame.
- **Closing beat (c1–c7):** after your last word there are about 1.5–2.4 s left (the break). Let everything SETTLE:
  no new element, label or camera move starts in the last 1.2 s; finish moves, then hold a calm frame. The music is
  fading out under it. c8 ends on its calm end-card hold as before.
- **Section breaks inside your chapter** (1.6 s silence): finish the scene's motion before the gap and start the next
  scene's first move on or just before its first word, so the change reads as a new beat, not a continuous slide.
- Every list the narration says out loud lands item by item on its word (one visual change per named item).

## Per-chapter notes
- **c1:** re-time only.
- **c2:** re-time only (keep the flower-opening fruit).
- **c3:** re-time only.
- **c4:** re-time only (Courthope's crossing stays one continuous shot).
- **c5:** 5a now says "In March sixteen twenty-one, the Dutch landed…": the DATE: MARCH 1621 change lands at
  "In March"; the landing at "the Dutch landed".
- **c6:** re-time only. Small fix if cheap: in the Run-over-Central-Park shot, keep the "3 KM" scale bar fully on
  screen and keep the neighbouring islet clear of the chapter icon bar.
- **c7 — sync fix (owner note):** "They did the real damage. They dug up seedlings, packed them in soil, and shipped
  them to Penang, to Ceylon, to Singapore. From there, nutmeg reached Grenada" was OUT OF SYNC in v4. Re-cut it word
  by word per the cue in `script_annotated.md` (sapling lifts at "dug up"; pot loads at "packed them in soil"; one
  arrow reaching PENANG on "Penang", CEYLON on "Ceylon", SINGAPORE on "Singapore"; the long arrow to GRENADA on
  "Grenada"). Snapshot at each of those word times and LOOK. Also NEW first line "Then it cracked.": the hairline
  crack in the orange VOC line splits open on "cracked", before France comes in.
- **c8:** NEW first line "Now, back to the kitchen.": the kitchen table, mug and grater from 1a slide back in on it,
  then the price cards as v4. Rest re-timed.

## Unchanged from round 4
Channel wordmark STORY OF EVERYTHING; VOC flags fly outward; `prinsenvlag` for non-VOC Dutch; Courthope silhouette;
deaths silent and bloodless; date top-left, logo bottom-right, icon bar top-right; finished elements lifted off.
Truth on screen: every number, date, name and label matches `script_annotated.md` / `facts.md` / `facts2.md`.

## Project and output
- 1920×1080, 30 fps, no audio. Root `data-duration` = EXACTLY `(frames - 0.5) / 30` from the top of your packet.
- Render: `npx hyperframes render -o chapter.mp4 --quality standard` (long timeout, 45 min; renders share a machine
  lock, so wait). Frame check: `C:\Users\ash\anaconda3\envs\rubberband\Library\bin\ffprobe.exe -v error -count_frames
  -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 chapter.mp4`.
- Quality loop: build → `npx hyperframes check --json` (fix errors) → snapshot one frame per cue plus your first and
  last second → fix (max 3 rounds) → render → frame count → validate sfx.json (JSON, palette names, 0.6 ≤ t ≤ dur−0.5).

Final message (under 12 lines): path, frame count, render time, sfx cue count, anything you could not realise.
