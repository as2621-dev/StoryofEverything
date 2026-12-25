# Handoff: Story of Everything, ep-001 "The nutmeg" (from the 2026-11-18 session)

Read this first, then continue. Delete it once the new session has taken over.

## Where things stand
- **Episode 1 is DONE as final cut v5 (11:55), waiting for the owner's "approved".**
  - Review page (clips + comment boxes, db notes): https://claude.ai/artifact/EGhudnx5YQUr92fTC49i3b
    (rebuilt 2026-12-21 on the new account, slug 6b782b54-fca3-48dc-a2f4-943c6f3ed02a; old BTj3v9hHrBwY2GMLfSLtn7 is gone)
    (new page reads `notes-v5`; the old notes-v1…v4 stayed with the old artifact).
    Each clip has **Attach files** (uploads in the artifact's assets; ids in the note's `files`, served at
    `/_blob/<id>`, read with `read_asset`) and **Send to Claude** (sets `sentAt`, pings this session through the
    comment channel). Per-note loop, started the moment a note arrives (owner ask 2026-12-21): set the note
    `status: "working"` → read note and attachments → change that shot's sources (script/cues/plates; drafting and
    image work through agy, Neon Medium) → render a preview of that shot → set `status: "done"`, a one-line `reply`,
    and `next`. Script changes get a scratch TTS for the preview only; the publish cut still gets the one-take
    narration pass.
  - **v6 changes so far** (live in build_r5; the v6 assembly still has to run `sound_mix.py` + `assemble.py`):
    1a-1 done 2026-12-21: `build_r5/c1/proj/compositions/c1-seed.html` (seed moves onto the grater on "We",
    strokes 3.62-4.46, flakes per stroke, shadows under bases, grater 10 px lower) + grater sfx 3.4 -> 3.62 in
    `build_r5/c1/proj/sfx.json` and `audio/sfx_placed.json`. Chapter render `build_r5/c1/chapter_v6.mp4`; preview
    `review/v6-preview/1a-1-v6-preview.mp4`. NOTE: edit `compositions/c1-seed.html` directly: `src/c1-seed.js` is
    older and `src/build.sh` would overwrite the composition with it.
    1b-1 done 2026-12-21: `compositions/c1-roadmap.html` (seed/flag/Manhattan +28%, reordered to spoken order, even
    columns, italic labels, pop-ins at word onsets; Manhattan redrawn at true proportions on a round inset). No sfx
    change. Preview `review/v6-preview/1b-1-v6-preview.mp4`.
    1b-2 done 2026-12-21: same file, dotted line replaced by a big "5 Chapters" title on "five" and large bold
    chapter names under the icons on each word (onsets 44.15/45.03/46.00/47.05/48.25); icon clicks in
    `build_r5/c1/proj/sfx.json` moved to match. Preview `review/v6-preview/1b-2-v6-preview.mp4` (its last 0.8 s is
    v5's c2, unchanged).
    1b-2 round 2: "5 Chapters" centred (y 470), shown 42.67-43.42 then faded 0.4 s; dotted line restored, drawn
    43.72-44.10 under the icons and names.
    2a-1 done 2026-12-21: `build_r5/c2/proj/compositions/c2-moluccas.html` opens on a cream cover card ("Chapter 1"
    on "Chapter" 0.86, reason icon 0 lit there, seed cutout + glow pulse + zoom on "seed" 2.02, "The Seed" label),
    faded out 2.34-2.76 before "Look"; corner map title hidden; map chip fades in with the map. sfx click added at
    c2 1.96. Chapter rendered to `build_r5/c2/chapter_v6.mp4`. Preview `review/v6-preview/2a-1-v6-preview.mp4`.
    2b-1 done 2026-12-21: `compositions/c2-route.html` same cream card ("Chapter 2" on "Chapter" 0.33 scene-local v5,
    reason icon 1 lit there, dhow + dashed red wake + glow + zoom on "route" 1.32, "The Route" label), faded 1.95-2.40
    before "Bandanese"; map zoom-out moved to start at the fade (inner `O(1.95)`); corner title hidden. sfx: zoom
    whoosh 38.77 -> 40.48, click added at 39.77. Preview `review/v6-preview/2b-1-v6-preview.mp4`.
    DECIDED 2026-12-21 (owner, in chat: "Add the pauses"): "Chapter one, the seed." and "Chapter two, the route." are
    now their own paragraphs, each followed by [PAUSE 1.8s] (about 1 s longer than the natural in-section gap), in
    `script_annotated.md`; `script.md` and `cues.json` regenerated with `tools/strip_script.py` (70 -> 72 paragraphs,
    90 -> 94 cues; pre-change copies `*.r5.*`). Takes effect at the v6 one-take re-record; the card timings in
    c2-moluccas / c2-route must then be re-timed to the new take (the cards can hold through the pause). No backup poll (cancelled 2026-12-21): if a ping misses, list `notes-v5` for sent notes still `open`.
  - Full cut on Drive: https://drive.google.com/file/d/1y1khKbte6m2JUSFzV59ASeMrYQPFuZZi/view
    (local: `E:\Youtube\Story of Everything\episodes\ep-001-run-and-manhattan\out\ep-001-nutmeg-v5-final.mp4`;
    Drive folder `G:\My Drive\Old Routes`).
- The channel was renamed from "Old Routes" to **Story of Everything** (wordmark, outro line).

## Where the work lives
- The trade-routes workspace (tools, kit, episodes) is merged into THIS repo with its history (2026-11-19),
  same layout, so the paths below are relative to the repo root. Media, audio and build outputs are git-ignored;
  on 2026-12-02 they were copied from `C:\Users\ash\trade-routes` into this repo's folder on disk
  (`E:\Youtube\Story of Everything`), which is now the ONE working copy.
  - Episode: `episodes/ep-001-run-and-manhattan/` — `script_annotated.md` (truth: narration + [VISUAL] cues),
    `script.md`, `facts.md`/`facts2.md`, `sections.json` (per section: narrative "chapter"), `cues_timed.json`,
    `audio/` (narration.wav, timeline.json, words.json, mix.wav, onetake/ takes), `build_r5/c1..c8/proj`
    (HyperFrames chapter projects, `plan.json`, packets, time maps, `sfx.json`), `review/`.
  - Tools: `tools/tts_onetake.py` (final one-take narration), `tools/sound_mix.py` (music turns + sfx mix),
    `tools/make_packets.py`, `tools/align_cues.py`, `tools/assemble.py`, `tools/make_review_clips.py`,
    `tools/build_review_page.py`, `tools/mix_intelligibility.py`, `tools/lyria_clip.py`, `tools/fetch_sfx.py`.
  - Kit: `kit/assets/kit/kit.js` (+ `kit/KIT_API.md`); sfx palette `assets/sfx/manifest.json`,
    CC BY credits for the video description in `assets/sfx/CREDITS.md`.
- ep-002 "cold machine" was started by a parallel session; its text files are in `episodes/ep-002-cold-machine/`.

## Pipeline (how a round is made)
script_annotated.md → `tools/strip_script.py` → narration (`tools/tts_onetake.py`, Vertex Gemini TTS, voice
"primary"; final pass = ONE take, never stretched) → `tools/align_cues.py` (local Whisper) →
`tools/make_packets.py <ep> build_rN` + frame plan → 8 builder agents (Opus 5.5, medium), one per chapter, from a
`BUILDER_BRIEF_RN.md` → `tools/sound_mix.py <ep> build_rN` → `tools/assemble.py <ep> build_rN` →
`tools/mix_intelligibility.py` → Drive copy → `tools/make_review_clips.py` + `tools/build_review_page.py` →
publish to the same artifact (≤255 files per publish; ≤512 per version; drop clip rounds older than N−1).

## Owner rules that matter here (all in `~/.claude/CLAUDE.md`)
- Review link = the artifact page; full cut on Drive. Whisper checks are local only (never an API).
- Scripts follow the Storytelling Guide (critic: 34/40; v5 scored 34/40).
- NEW 2026-11-18: final narration is one never-stretched take; structure must be audible (≈3 s chapter breaks,
  1.6 s section breaks, music resolves and restarts per chapter, signposts, list items land on their words);
  review pages keep two clip rounds. Also committed as `reference/final-pass-rules.md` on branch
  `rules/final-narration-pass` in The Stranded Files and Marked in Red (pushed, no PR).

## Next steps
1. Wait for the owner's notes on v5 (read `notes-v5` on the page) or "approved".
2. On "approved": the upload kit — title, description (with the CC BY sound credits from `CREDITS.md`),
   YouTube chapter timestamps from `audio/timeline.json` chapter starts, thumbnail.
3. Work continues here (`E:\Youtube\Story of Everything`); `C:\Users\ash\trade-routes` is no longer used.

### v6 notes worked 2026-12-21 (batch: 2a-2, 2b-5, 3a-1)
- 2a-2 (sound only): c2 sfx.json: quill 13.53 and pop 16.17 replaced by waves 13.58, gulls 13.62, thud 14.38 ("volcanic"), clicks 16.2 (Run) and 16.9 (Western end). Backup sfx.r6pre2a2.json.
- 2b-5: c2-route.html: cape line reversed (Europe -> Banda); an eastIndiaman rides it on "sailed" (outer 32.84), coins + glow + "Rich" at Banda on "rich" (34.70). sfx: quill 71.24 -> ship_creak 71.37, coins 73.26. Backup c2-route.r6pre2b5.html.
- 3a-1: c3-portugal.html: chapter card (Chapter 3, VOC flag, "The Company"), fades at 2.58 before "The Portuguese"; old "The company" title hidden. sfx icon click 0.6 -> 0.89, flag click 1.9. Script: "Chapter three, the company." own paragraph + [PAUSE 1.8s] (73 paragraphs). Backup c3-portugal.r6pre3a1.html.
- Renders: c2/chapter_v6.mp4 (render_v6c.log), c3/chapter_v6.mp4 (render_v6.log), both EXIT 0. 3a-2 had text but was not sent: not worked.

## v6 notes worked 2026-12-21 (batch 2: 3a-2, 3a-3, 4a-1, 5b-3, 5b-4, 6a-1, 6b-9)
- 3a-2 `c3/proj/compositions/c3-council.html`: side-view Portuguese fort (wall, towers, flag) replaces the star; Bandanese attack with arrows, flash, fire, smoke; fort sags. Backup `*.r6pre3a2.*`.
- 3a-3 same file: speech bubbles round the council table, village huts linked by dotted lines, "Village councils" label, gold coins on "rich men".
- 4a-1 `c4/proj/compositions/c4-posts.html`: Chapter 4 card, Run island cutout on "the island". Script pause in `script_annotated.md`.
- 5b-3 `c5/proj/compositions/run.html`: cows removed; stumps left where trees fall; English ship returns on "an English return"; struck sack + NOTHING TO SELL on "nothing to sell". Backup `run.r6pre5b3.html`.
- 5b-4 same file: clear-out moved after the 5b-4 cut (fade at chapter 103.4) so 5b-3's last frame = 5b-4's first.
- 6a-1 `c6/proj/compositions/c6-globe.html`: Chapter 5 card with treaty scroll; stage starts on icon 4, lights 5 on "Chapter". Needs the `[PAUSE 1.8s]` after "Chapter five, the treaty." in the script.
- 6b-9 `c6/proj/compositions/c6-claims.html`: "About 100 years" card (1667 → c. 1770 bar) fades in, counts, fades out before the chapter's hold.
- 7b-1 `c8/proj/assets/c8/c8.js` (`kitchen1a`): mug shadow is now the 1a-1 tight contact ellipse (cx 12, cy 246, rx 128, ry 12); affects both kitchen bookends (price.html, end.html). Backup `c8.r6pre7b1.js`.
- 7b-5 `c8/proj/compositions/home.html`: `mhInset()` draws Manhattan as in 1b-1 (true proportions, red fort dot, round water plate) on the world map/balance (scale 0.74) and the economy card (scale 1). Backup `home.r6pre7b5.html`.
- 7b-7 `c8/proj/compositions/end.html`: seed rubbed down the grater in four strokes from "grate" (Whisper word times), paired flakes to the foam, seed drops to the table and glows on "seed"; grater sfx 65.99 (dur 1.2) + click 68.58. Backup `end.r6pre7b7.html`, `sfx.r6pre7b7.json`.

## v6 final 2026-12-21 (owner: duck the music, tighten slow spots)
- Music duck (`tools/sound_mix.py`): -17 dB under speech (was -14), dip starts 0.4 s before each paragraph, plus a
  voice-keyed dip (music kept >= 22 dB under the voice's 1 s level, up to 8 dB more). Voice over music, per paragraph:
  median 18.6 -> 28.3 dB, worst 1 s window 7.0 -> 18.3 dB. Whisper intelligibility: 15/70 below 0.90 (v5: 18), all
  number/name spelling only.
- Pacing (`tools/tighten_pauses.py`): only silence edited, never the speech. Targets: chapter 3.0 s, section 1.6,
  paragraph 1.0, in-paragraph 0.75, title 1.8 (the "Add the pauses" decision); scripted [PAUSE] kept at their length.
  Cuts only where the picture is still (jump <= 0.8). 122 edits, 714.8 -> 683.1 s. Edits: `final_v6/edits.json`.
  The narration is the v5 one-take (words unchanged); only silences changed.
- Final: `episodes/ep-001-run-and-manhattan/final_v6/ep-001-nutmeg-v6-final.mp4`; Drive (personal, too big for the
  connector): https://drive.google.com/file/d/18A35ODtBkJCdlOXdWWMwubQJdRjDNAVw/view ; channel Drive copy (use this one): https://drive.google.com/file/d/1onqU0L4pg-BKs1DWA2XRELsbCcT9AHYa/view

## v6 review page 2026-12-21
- https://claude.ai/artifact/BTj3v9hHrBwY2GMLfSLtn7 (slug 54b6a397-48a3-45d6-839f-b06d2b47b36c) now holds v6: it is NOT
  gone, it belongs to the account this session's artifact connector uses. EGhudnx5YQUr92fTC49i3b is not reachable there.
- Notes collection `notes-v6`. "Send to Claude" does not wake the session (wake not_armed): read `notes-v6` when asked.
- Shot times: `review/clips.v6.json` = v5 `clips.json` mapped through `final_v6/edits.json`. Posters are embedded in
  index.html (one publish takes at most 256 paths); v4 clips removed, v5 kept.
- 2026-12-21, later: the owner's own page https://claude.ai/artifact/EGhudnx5YQUr92fTC49i3b (slug 6b782b54-…, account of
  the nutmeg session, holds the 18 v5 notes) now also holds v6: same `review/index.html` and `v6/clips`, collection
  `notes-v6`, prev `notes-v5`. This is the link given to the owner. The BTj3… page above is a second v6 page on another
  account: check BOTH `notes-v6` collections if a note seems missing.

## v7 changes (notes on the v6 page, collection `notes-v6`)
- 1a-1 done 2026-12-21: `build_r5/c1/proj/compositions/c1-seed.html`: after the last stroke (4.46) the seed glides back
  to its start (4.58-5.38). Backup `c1-seed.r7pre1a1.html`. Render `build_r5/c1/chapter_v7.mp4`; preview
  `review/v7-preview/1a-1.mp4`. No sfx change.
- 1a-2 done: `c1-seed.html`: "400 YEARS AGO" title upper right, words at 8.70/9.02/9.40, fades 10.5-11.1. Backup
  `c1-seed.r7pre1a2.html`. No sfx. In `build_r5/c1/chapter_v7.mp4`.
- 2b-2: `c2-route.html` distance counter 14,400 -> 14,000 km (also in script_annotated.md and cues.json visual cues).
  facts.md 2.9 keeps the calculated 14,400. Backup `c2-route.r7pre2b2.html`. Render `build_r5/c2/chapter_v7.mp4`.
- 3a-1 done: `c3-portugal.html`: carrack sails Malacca -> just west of Banda once (2.60-4.15, on "The Portuguese came
  first") and stays; return trip and nutmeg sacks removed. c3 sfx: waves 1.48 -> 2.6 (dur 4), sack paper_slide 3.26
  removed. Backups `*.r7pre3a1.*`. Render `build_r5/c3/chapter_v7.mp4`. c3 check: the same 5 old overlap errors.
- `tools/tighten_pauses.py` now takes the newest `chapter_vN.mp4` per chapter. v7 mix inputs and mix: `final_v7/ep`.
- v7 final built 2026-12-21: `final_v7/ep-001-nutmeg-v7-final.mp4` (683.1 s), on the channel Drive (`H:`, see DELIVERABLES.md). Later
  paper_slide cues use the next take in the rotation because the sack slide is gone; same timings.
- `build_r5/` compositions are git-ignored: the shot animation sources exist only on this PC.

## v7 review page 2026-12-22
- https://claude.ai/artifact/BTj3v9hHrBwY2GMLfSLtn7 now holds v7: collection `notes-v7`, prev `notes-v6`, shot times
  `review/clips.v7.json`. v5 clips removed, v6 kept.
- NOT IN v7: the owner's v6 notes on this page for 1a-3 (script line "The people who grew it were massacred", Banda in
  red; needs re-recording) and 2a-1 (Moluccas gold, cloves before nutmeg; also changes the opening of 2a-2). Only preview
  clips exist (asset ids in the notes' `preview`); no changed source was found under build_r5 c1/c2. Carried into
  `notes-v7` as open; they must go into v8.

## v8 final and review page 2026-12-22 (notes on the v7 page, collection `notes-v7`)
- Current cut: `final_v8/ep-001-nutmeg-v8-final.mp4` (11:22). Links in the episode's `DELIVERABLES.md`. Review page: the
  same artifact BTj3v9hHrBwY2GMLfSLtn7, now v8; new notes land in `notes-v8`. v6 clips removed from it (kept in Drive).
- Done: 1a-3 (new line, Banda close-up in red), 2a-1 (region coloured, cloves then nutmeg), 7b-6 ("Tell us in the
  comments"), 7b-8 (channel name "Story of Everything Interesting", spoken and in the corner logo of all chapters).
- Rebuild: `bash episodes/ep-001-run-and-manhattan/build_v8.sh [chapter numbers]` from the repo root (no numbers = all 8).
- Narration patches: `audio/take_v8.py`, `audio/patch_v8.py` (take 5). `audio/narration.wav` and `timeline.json` are now
  v8; the earlier ones are `narration.v5.wav`, `timeline.v5.json`. Chapter sources before v8: `*.r8pre*` in `build_r5/`.
- Open: the shared `kit/assets/kit/kit.js` still has the old channel name, so other episodes show it until changed.
