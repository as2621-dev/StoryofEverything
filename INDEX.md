# Story of Everything — where everything lives

Animated explainer channel (paper-cutout HyperFrames / three.js kit, one-take narration). Formerly "Old Routes",
built in the `trade-routes` workspace and merged here with its history.

- **Working copy:** `E:\Youtube\Story of Everything` (this folder; moved from `C:\Users\ash\StoryofEverything` on
  2026-12-02). Git: https://github.com/as2621-dev/StoryofEverything, working branch `import/trade-routes`
  (`main` is still the template's first commit; merge when the owner says so).
- **In git:** all text — rules, guides, scripts, tools, prompts, plans, handoffs, saved artifacts.
  **Not in git (on disk here only):** video, audio, images, renders, chapter builds, review clips (see `.gitignore`).

| What | Where |
|---|---|
| Owner rules (global) | `C:\Users\ash\.claude\CLAUDE.md` (review links, Whisper-only audio checks, Storytelling Guide, agy on Neon Medium, one-take narration, audible structure) |
| Project rules | [`CLAUDE.md`](CLAUDE.md) (14-rule template); final-pass rules: [`reference/final-pass-rules.md`](reference/final-pass-rules.md) |
| Script craft | [`reference/storytelling-guide.md`](reference/storytelling-guide.md), [`reference/script-analysis.md`](reference/script-analysis.md) |
| Visual style | [`reference/style-analysis.md`](reference/style-analysis.md), [`design-references/RESOURCES.md`](design-references/RESOURCES.md) |
| Workflow / pipeline | "Pipeline" section of [`HANDOFF-ep001-nutmeg.md`](HANDOFF-ep001-nutmeg.md); current status in [`HANDOFF-ep002-cold-machine.md`](HANDOFF-ep002-cold-machine.md) |
| Episodes | `episodes/ep-001-run-and-manhattan` (nutmeg), `ep-002-cold-machine`, `ep-003-guano` (White Gold), `ep-004-cable` (The Cable), `ep-005-mauve`, `ep-006-gps` (The Dot, final v2) — each with `script_annotated.md` (truth), `facts.md`, `critique.md`, `sections.json`, `episode.json` |
| Kit | [`kit/`](kit/) (`KIT.md`, `KIT_API.md`, `assets/kit/kit.js`), starter in [`kit-starter/`](kit-starter/) |
| Music | [`score/README.md`](score/README.md) — the channel's own eight pieces, draft 0.1, waiting for the owner's approval; the instruments are not in git |
| Sound | [`assets/sfx/manifest.json`](assets/sfx/manifest.json), CC BY credits `assets/sfx/CREDITS.md` |
| Tools | [`tools/`](tools/) — `tts_onetake.py`, `align_cues.py`, `make_packets.py`, `sound_mix.py`, `assemble.py`, `make_review_clips.py`, `build_review_page.py` + `review_page.html`, `keyframes.py`, … |
| Experiments | [`experiments/`](experiments/) — cel-test, comix-style, flow-short, semmelweis-short. `experiments/zelva` is Goldilocks Studio material, kept on disk only (git-ignored). |
| Saved artifacts | [`docs/artifacts/INDEX.md`](docs/artifacts/INDEX.md) — review pages, outlines and scripts with their live links |
| Drive (finished and review cuts) | Links per video: `episodes/<ep>/DELIVERABLES.md`; everything else: [`docs/DELIVERABLES.md`](docs/DELIVERABLES.md). New files go to `H:\My Drive\Story of Everything` (the channel Drive). Older cuts are still in the personal Drive (`G:`). |
| Claude slash commands | [`.claude/commands/`](.claude/commands/), described in [`README.md`](README.md) / [`QUICKSTART.md`](QUICKSTART.md) |

Other repos the tools still reach into: `C:\Users\ash\youtube` (`.env` for Vertex TTS/Lyria in `tts_chunks.py`,
`lyria_clip.py`; Flow helpers in `flow_short.py`) and `C:\Users\ash\marked-in-red\.env` (ElevenLabs key in
`eleven_media.py`).
