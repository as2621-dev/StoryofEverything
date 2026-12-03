#!/usr/bin/env python3
"""Generate the Lyria clips listed in <music_dir>/prompts.json (cue x variant x seed), 4 at a time, skipping clips
that already exist. Appends each clip (file, cue, variant, seed, prompt) to <music_dir>/clips.json.
  python tools/score_clips.py episodes/ep-003-guano/audio/music_v7 [--only c4/bleak] [--seeds 41,53]
"""
import argparse, json, pathlib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
ap = argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--only"); ap.add_argument("--seeds")
a = ap.parse_args(); d = pathlib.Path(a.dir); P = json.loads((d / "prompts.json").read_text(encoding="utf-8"))
ROOT = pathlib.Path(__file__).resolve().parents[1]
reg_f = d / "clips.json"; reg = json.loads(reg_f.read_text(encoding="utf-8")) if reg_f.exists() else []
have = {r["file"] for r in reg}; jobs = []
for cue, c in P["cues"].items():
    for var, txt in c["variants"].items():
        key = f"{cue}/{var}"
        if a.only and key not in a.only.split(","): continue
        seeds = [int(s) for s in a.seeds.split(",")] if a.seeds else P["seeds"].get(key, P["seeds"]["default"])
        for s in seeds:
            f = f"clips/{cue}_{var}_s{s}.wav"
            if f in have or (d / f).exists(): continue
            jobs.append(dict(file=f, cue=cue, variant=var, seed=s, prompt=c["base"] + " " + txt, negative=P["negative"]))
print(len(jobs), "clips to generate")
def run(j):
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "lyria_clip.py"), str(d / j["file"]), j["prompt"],
                        "--neg", j["negative"], "--seed", str(j["seed"])], capture_output=True, text=True)
    print(j["file"], "ok" if r.returncode == 0 else "FAIL " + r.stderr[-300:], flush=True)
    return j if r.returncode == 0 else None
with ThreadPoolExecutor(4) as ex:
    done = [j for j in ex.map(run, jobs) if j]
reg += done; reg_f.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")
print("registry", len(reg), "clips")
