"""The sound of the film: tools/score_mix.py (voice, our own score, effects), then the channel's six notes (build_r1/t0/intro_music.wav) under the channel intro; the score is silent there.
  uv run --no-project --python 3.12 --with numpy --with scipy --with soundfile --with soxr --with pyloudnorm python -X utf8 final_v1/mix.py [--only-intro]
The effects of the parts come from build_r1/cN/proj/sfx.json. This episode has sounds of its own (build_r1/sfx8, made by make_sfx.py): score_mix.py reads one list of sounds,
assets/sfx/manifest.json, so while it lays the effects it gets a joined list from final_v1/_sfx. The shared list is not changed.
Writes final_v1/mix/{mix.wav,cues.json}; music.wav and sfx.wav stay in <temp>/ep8mix."""
import hashlib, json, pathlib, shutil, subprocess, sys, tempfile
import numpy as np, soundfile as sf
H = pathlib.Path(__file__).resolve().parent; EP = H.parent; ROOT = EP.parents[1]; R = EP / "build_r1"; SR = 48000
OUT = pathlib.Path(tempfile.gettempdir()) / "ep8mix"; OUT.mkdir(exist_ok=True); (H / "mix").mkdir(exist_ok=True)  # 1.5 GB of working files: on drive C, because E is nearly full
sys.path[:0] = [str(R), str(ROOT / "tools"), str(ROOT / "score")]
import score_mix as M
from plan8 import INTRO
if "--only-intro" not in sys.argv:
    T = H / "film" / "build"; T.mkdir(parents=True, exist_ok=True); shutil.copy(R / "plan.json", T / "plan.json")
    for c in json.loads((R / "plan.json").read_text(encoding="utf-8")): d = T / c["id"] / "proj"; d.mkdir(parents=True, exist_ok=True); shutil.copy(R / c["id"] / "proj" / "sfx.json", d / "sfx.json")
    S = ROOT / "assets" / "sfx"; man = {k: [dict(x, file=str(S / x["file"])) for x in v] for k, v in json.loads((S / "manifest.json").read_text(encoding="utf-8")).items()}
    man.update(json.loads((R / "sfx8" / "manifest.json").read_text(encoding="utf-8"))); J = H / "_sfx" / "assets" / "sfx"; J.mkdir(parents=True, exist_ok=True); (J / "manifest.json").write_text(json.dumps(man, ensure_ascii=False), encoding="utf-8")
    real = M.effects
    def effects(*a):
        keep, M.ROOT = M.ROOT, H / "_sfx"
        try: return real(*a)
        finally: M.ROOT = keep
    play = M.B.perform; KEEP = OUT / "played"; KEEP.mkdir(exist_ok=True)
    def perform(notes, beat, **k):  # a cue that was played before comes from the disk: after a change of the effects the mix takes about 3 minutes instead of 16
        f = KEEP / (hashlib.sha1(repr((notes, beat(1.0), sorted(k.items()))).encode()).hexdigest()[:20] + ".npz")
        if not f.exists(): np.savez(f, **play(notes, beat, **k))
        return dict(np.load(f))
    M.B.perform = perform; M.effects = effects; sys.argv = ["score_mix.py", str(H / "film"), "build", "--plan", str(EP / "music_plan.json"), "--out", str(OUT)]; M.main()
    for n in ("mix", "music"): shutil.copy(OUT / f"{n}.wav", OUT / f"_{n}_score.wav")  # before the tune is laid in
x, _ = sf.read(OUT / "_mix_score.wav", dtype="float64", always_2d=True); m, _ = sf.read(OUT / "_music_score.wav", dtype="float64", always_2d=True); t, sr = sf.read(R / "t0/intro_music.wav", dtype="float64", always_2d=True); assert sr == SR
a, z = int(INTRO * SR), int((INTRO + 6.2) * SR); env = np.ones(len(m)); f = int(.45 * SR); env[a:a + f] = np.cos(np.linspace(0, np.pi / 2, f)); env[a + f:z] = 0; k = int(.3 * SR); env[z:z + k] = np.linspace(0, 1, k)
d = m * (env[:, None] - 1); d[a:a + len(t)] += t; x, m = x + d, m + d; sf.write(OUT / "music.wav", m.astype(np.float32), SR, subtype="PCM_24"); pre = OUT / "_pre.wav"; sf.write(pre, x.astype(np.float32), SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(pre), "-af", "alimiter=limit=0.85:attack=1:release=50:level=false", "-ar", str(SR), "-c:a", "pcm_s24le", str(OUT / "mix.wav")], check=True); pre.unlink(); y, _ = sf.read(OUT / "mix.wav", dtype="float64", always_2d=True)
print(f"intro at {INTRO:.2f} s; {len(y) / SR:.2f} s, {M.lufs(y):.1f} LUFS, peak {20 * np.log10(np.abs(y).max()):.2f} dBFS; the intro alone {M.lufs(y[a:a + int(4.4 * SR)]):.1f} LUFS")
for n in ("mix.wav", "cues.json"): shutil.copy(OUT / n, H / "mix" / n)
