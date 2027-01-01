"""The sound of the final film: tools/score_mix.py (voice, our own score, effects), then the channel's six notes (ep-007's build_r3/t0/intro_music.wav) under the channel intro; the score is silent there.
  uv run --no-project --python 3.12 --with numpy --with scipy --with soundfile --with soxr --with pyloudnorm python -X utf8 final_v1/mix.py [--only-intro]
Writes mix/{mix,music,sfx}.wav and cues.json next to the rendered parts on C: (E: is nearly full); cues.json is also copied to final_v1/."""
import os, pathlib, shutil, subprocess, sys
import numpy as np, soundfile as sf
H = pathlib.Path(__file__).resolve().parent; EP = H.parent; ROOT = EP.parents[1]; OUT = pathlib.Path("C:/Users/ash/ep-009-trade-render/mix"); SR = 48000
sys.path[:0] = [str(EP / "build_r1"), str(ROOT / "tools"), str(ROOT / "score")]
if "--only-intro" not in sys.argv:
    subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "tools/score_mix.py"), str(H / "film"), str(EP / "build_r1"), "--plan", str(EP / "music_plan_v1.json"), "--out", str(OUT)], check=True)
    for n in ("mix", "music"): shutil.copy(OUT / f"{n}.wav", OUT / f"_{n}_score.wav")  # before the tune is laid in
from plan9 import INTRO
import score_mix as M
shutil.copy(OUT / "cues.json", H / "cues.json")
x, _ = sf.read(OUT / "_mix_score.wav", dtype="float64", always_2d=True); m, _ = sf.read(OUT / "_music_score.wav", dtype="float64", always_2d=True); t, sr = sf.read(ROOT / "episodes/ep-007-freezer/build_r3/t0/intro_music.wav", dtype="float64", always_2d=True); assert sr == SR
a, z = int(INTRO * SR), int((INTRO + 6.2) * SR); env = np.ones(len(m)); f = int(.45 * SR); env[a:a + f] = np.cos(np.linspace(0, np.pi / 2, f)); env[a + f:z] = 0; k = int(.3 * SR); env[z:z + k] = np.linspace(0, 1, k)
d = m * (env[:, None] - 1); d[a:a + len(t)] += t; x, m = x + d, m + d; sf.write(OUT / "music.wav", m.astype(np.float32), SR, subtype="PCM_24"); pre = OUT / "_pre.wav"; sf.write(pre, x.astype(np.float32), SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(pre), "-af", "alimiter=limit=0.85:attack=1:release=50:level=false", "-ar", str(SR), "-c:a", "pcm_s24le", str(OUT / "mix.wav")], check=True); pre.unlink(); y, _ = sf.read(OUT / "mix.wav", dtype="float64", always_2d=True)
print(f"intro at {INTRO:.2f} s; {len(y) / SR:.2f} s, {M.lufs(y):.1f} LUFS, peak {20 * np.log10(np.abs(y).max()):.2f} dBFS; the intro alone {M.lufs(y[a:a + int(4.4 * SR)]):.1f} LUFS")
