# The Sleep: production log (for whoever works on it next)

Owner's go: "proceed with the video" (2026-12-30, 23:23), then "Once the video is created then make sure that you push and commit."
Script 1 as it stands, 15:55, working title "You Can Talk to Someone Inside Their Dream".

| Step | State |
|---|---|
| Voice | done: one take, never stretched (`final_v1/`) |
| Word times | done, corrected from the loudness (`build_r1/voice_starts.py`) |
| Scenes | 104 scenes in `build_r1/c0..c6/*.js`; kits in `build_r1/shared/assets/s/{sleep,places,more11,more12,more13}.js` |
| Pictures | done: drawn on this PC with FLUX.2 klein 4B (Apache 2.0); lists by `art/klein_jobs.py` -> `art/queue`, `art/later`; run `art/klein3.py` behind `build_r1/gpu.sh`; cut out with `art/cut2.py`. After `cut2.py`: `art/heads.py` (the three lying heads, enlarged before they are cut out; `sizes.js` keeps their small numbers), `art/desk.py` (the scientist's desk without the scientist), `art/legs.py` (metal legs of `nm-table`). Used names that differ from the raw file: `nora-walk-2=nora-stand2-2`, `gamer-2=gamer-stand-2`, `euph-walk-2=euph-stand`, `kl-sun-2=kl-stand-2`, `st-sun-2=st-stand-2`, `sci-up-2=x-sci-up-3`, `sl-6-up=sl-6-awake`, `fam-table=fam-table-h-3`, `fam-jump=fam-jump-h-4`, `kl-dem=kl-dem-5` |
| Sounds | list in `build_r1/sounds.py`; new ones made by `build_r1/make_sfx.py` (CC0 recordings and our own), rows added to `assets/sfx/manifest.json` |
| Music | our own score, `music_plan.json`; mix with `final_v1/mix.py` (big files in %TEMP%/slp/mix) |
| Render | in `build_r1`: `merge.py m1 c0 c1 c2`, `merge.py m2 c3 c4`, `merge.py m3 c6 +c5:1822-2322 +c0:0-1171 +c4:2481-2731` (several parts in one project, so that they wait only once; the last three are a corrected piece of c5, the new opening and a piece of c4 with the two scientists; more than about 25 scenes in one project make every frame slower), then `bash render_all.sh c5 m1 m2 m3`, `split.py m3 c6=0-3260 c5b=3500-4000 c0a=4250-5421 c4b=5750-6000`, `split.py m1 m1b=1171-10476`, `split.py m2 m2a=0-5549 m2b=5799-7819` and `split.py c5 c5a=0-1822 c5c=2322-7095`. Files in `%TEMP%/slp/parts`. HyperFrames itself lets one render run at a time on this PC, so since 31 December 12:31 nobody uses `E:/Youtube/_render_lock` any more (agreed with ep-008, 009, 010, 012); small fixes with `patch7.py`; then `final_v1/join.sh` (films go to `%TEMP%/slp/final` on drive C:, because E: is nearly full) |
| Checks | before the render, straight from the built scenes: `final_v1/overview.py` (one still every 4 s), `beats_still.py` (one still per cue word), `check_poses.js` (two drawings half visible at once), `check_scale.js` (pictures shown larger than they are), `check_labels.py`. After it: `check_blink.py`, `check_flash.py`, `check_beats.py`. Sound: `check_voice.py`, `check_levels.py` |
| Review page, YouTube kit | built and tested: `review/build_v1_page.py` -> `review/index.cut-v1.html` + `review/cut-v1/` (97 clips), `publish/build_page.py` -> `publish/index.html`. Not online yet: that needs a session with the artifact tool and the owner's yes for the folder. Afterwards: links into `publish/artifacts.json`, then `final_v1/deliverables.py --write`, `publish/build_page.py`, `final_v1/to_drive.py --go` |
| Drive, `DELIVERABLES.md`, commit, push | done on 2026-12-31. Proof after the commit: `final_v1/prove_src.py` builds the whole film again from git and Drive and compares it (118 project files and 244 loaded files, all the same) |

Notes
- agy pictures: only three were made (whale, heads, eyes-a), then stopped, because less than 25 % of the week's quota was left. No more agy jobs without the owner's yes.
- Stone at the temple: the real Greek words of the boy's story (facts.md S92), in rows of our own; the dream book has plain strokes.
- Look at stills: `cd build_r1; python -X utf8 build.py c5; node still.js out.png 4 640 'c5/table@+1' 'c5/table@W(47,"shadow")+.5'`.
