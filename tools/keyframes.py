#!/usr/bin/env python3
"""Silent keyframe video of a finished cut for Gemini video review (owner rule 2026-11-16: never send the raw cut).

  python tools/keyframes.py episodes/ep-004-cable out/ep-004-cable.mp4 review/gemini_v1

One labelled frame per shot (review/clips.json from make_review_clips.py) plus one every 4 s inside long shots, 1 s
each. Writes <out>/keyframes.mp4, <out>/keyframes.json (keyframe index -> cut timecode, shot id) and <out>/shots.md
(shot id, timecode, script line) to hand Gemini with the video. Adapted from history-podcast/tools/keyframes.py.
"""
import json
import pathlib
import subprocess
import sys

ep = pathlib.Path(sys.argv[1])
cut, out = ep / sys.argv[2], ep / sys.argv[3]
out.mkdir(parents=True, exist_ok=True)
clips = json.loads((ep / "review" / "clips.json").read_text(encoding="utf-8"))
points = []
for c in clips:
    d = c["end"] - c["start"]
    points += [(round(c["start"] + t, 2), c["id"]) for t in [min(0.6, d / 2)] + list(range(4, int(d), 4))]
kdir = out / "kf"
kdir.mkdir(exist_ok=True)
for i, (t, sid) in enumerate(points):
    label = f"KF {i:03d}  shot {sid}  t={t:.1f}s"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(cut), "-frames:v", "1", "-vf",
                    f"scale=1280:-2,drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='{label}':fontsize=28:"
                    "fontcolor=yellow:x=20:y=h-50:box=1:boxcolor=black@0.7", str(kdir / f"{i:03d}.png")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "1", "-i", str(kdir / "%03d.png"), "-c:v", "libx264",
                "-pix_fmt", "yuv420p", "-r", "1", str(out / "keyframes.mp4")], check=True)
(out / "keyframes.json").write_text(json.dumps([{"kf": i, "t": t, "shot": s} for i, (t, s) in enumerate(points)], indent=1))
(out / "shots.md").write_text("\n".join(f"- {c['id']} ({c['start']:.1f}-{c['end']:.1f} s): {c['text']}" for c in clips) + "\n",
                              encoding="utf-8")
print(f"{len(points)} keyframes -> {out / 'keyframes.mp4'}")
