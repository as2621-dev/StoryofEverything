# The channel's own music

Eight original pieces for every video, written as notes in `score/pieces.py` and played by `tools/score_band.py` on
recordings of real instruments (public domain, CC0: no licence, no credit line).

**Status: draft 0.1, waiting for the owner's approval.** Listening page: https://claude.ai/artifact/GNqWXvpLmCTCGAUMwkMBgM
(notes in its db collection `notes-v1`; source `score/review/index.html`).

Owner, 2026-12-23: once approved, only these pieces may be used in this channel's videos. No stock, Lyria or other
generated music. `tools/score_mix.py` stops at any piece that is not in the library. On approval, fill in `approved`
(date) and `sha256` in `score/library.json`; from then on it also stops if `pieces.py` or `score_band.py` was changed.

| Name in a plan | Title | Mood | Use it for |
|---|---|---|---|
| `theme` | Page One | introduction | the opening of every video, while the first question is asked |
| `everyday` | Everyday | normal | the default: how something works, who did what |
| `curious` | How Come? | curious, interesting | a question, a strange fact, a closer look |
| `excited` | Full Sail | excited | races, celebrations, a plan that works |
| `sad` | What Was Lost | sad | loss, and the price somebody paid |
| `tense` | Trouble | tense | storms, danger, something going wrong |
| `wonder` | The Big Picture | wonder | the reveal, and anything huge |
| `outro` | Last Page | ending | the last lines of every video |
| `rest` | (silence) | - | the moment everything stops; the piece before it ends on its home chord and rings out |

Why they fit: one six-note tune retold from a different home note, the same seven notes (D E F# G A B C#), the same
band, and changes written as a bar of music (`page_turn` in `pieces.py`), never a crossfade.

## Score an episode

1. Write `episodes/<ep>/music_plan.json`: which piece starts at which paragraph of `audio/timeline.json`. Add a time in
   seconds when it should start inside the paragraph, in the narrator's pause nearest to that time.

       {"cues": [[0, "theme"], [4, "everyday"], [7, "excited"], [7, "tense", 105.0], [9, "rest"], [40, "outro"]]}

   Aim for a change about every 30 seconds, only where the story changes. Use `rest` rarely: two or three times a film.
2. Perform and mix it (about two minutes). The first folder holds `audio/`, `sections.json` and the build folder:

       uv run --no-project --python 3.12 --with numpy --with scipy --with soundfile --with soxr --with pyloudnorm \
         python tools/score_mix.py episodes/ep-004-cable/final_v3/ep build_r3 \
         --plan episodes/ep-004-cable/music_plan.json --out episodes/ep-004-cable/score_demo

3. Read what it prints. `changes_in_a_pause` must equal `changes`; `music_under_voice_db` should be about 20;
   `max_tempo_change_pct` should stay under 3. Then put `mix.wav` under the picture.

## Hear the pieces on their own

    (same uv command) python tools/score_render.py assets/music/library

## Get the instruments (several GB on disk, not in git)

Two public-domain collections. Every sample is measured on first use, into `assets/music/instruments/index.json`.

    git clone --filter=blob:none --no-checkout https://github.com/sgossner/VSCO-2-CE.git assets/music/instruments/vsco2ce
    git -C assets/music/instruments/vsco2ce sparse-checkout set --no-cone '/LICENSE*' '/Strings/Cello Section/' '/Strings/Viola Section/' '/Strings/Violin Section/' '/Strings/Solo Contrabass/' '/Woodwinds/Bassoon/'
    git -C assets/music/instruments/vsco2ce checkout 440300901dfe9275fd84e0b7763af1f8443ae62e

    git clone --filter=blob:none --no-checkout https://github.com/sgossner/VCSL.git assets/music/instruments/vcsl
    git -C assets/music/instruments/vcsl sparse-checkout set --no-cone '/LICENSE*' '/Chordophones/Zithers/Upright Piano, Knight/' '/Chordophones/Composite Chordophones/Folk Harp/' '/Chordophones/Composite Chordophones/Strumstick/' '/Aerophones/Edge-blown Aerophones/Baroque Tenor Recorder/' '/Idiophones/Struck Idiophones/' '/Membranophones/Struck Membranophones/'
    git -C assets/music/instruments/vcsl checkout c1ea7bcc3c7309650ab0da9d15c9cd1fbc4a4c7e
