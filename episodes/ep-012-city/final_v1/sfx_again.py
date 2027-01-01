"""New effects in the finished mix without playing the score again (the score takes twenty minutes, the effects one).
  uv run --no-project --python 3.12 --with numpy --with scipy --with soundfile --with soxr --with pyloudnorm python -X utf8 final_v1/sfx_again.py
Takes the voice, the music of the last full mix (mix/_music_score.wav) and every part's sfx.json as it is now; then run mix.py --only-intro (done here at the end).
After a new full mix delete mix/level.json. A number as argument: dB to put on the old music first."""
import json, pathlib, shutil, subprocess, sys
import numpy as np, soundfile as sf
H = pathlib.Path(__file__).resolve().parent; EP = H.parent; ROOT = EP.parents[1]; OUT = H / "mix"; F = H / "film"; B = EP / "build_r1"; SR = 48000; sys.path[:0] = [str(B), str(ROOT / "tools"), str(ROOT / "score")]
import score_mix as M
for c in ("c0", "c1", "c2", "c3", "c4", "c5", "c6"): shutil.copy(B / c / "proj/sfx.json", F / "build" / c / "proj/sfx.json")
plan = json.loads((F / "build/plan.json").read_text()); N = sum(c["frames"] for c in plan) * SR // 30; tl = json.loads((F / "audio/timeline.json").read_text(encoding="utf-8")); chap = {s["id"]: s.get("chapter", s["id"]) for s in json.loads((F / "sections.json").read_text(encoding="utf-8"))}; cfg = json.loads((F / "episode.json").read_text(encoding="utf-8")); todo = json.loads((EP / "music_plan.json").read_text(encoding="utf-8"))
rd = lambda p: sf.read(p, dtype="float64", always_2d=True)[0]; v = M.load(F / "audio/narration.wav"); v = np.pad(v, ((0, max(0, N - len(v))), (0, 0)))[:N].astype(float)
for a, b in todo.get("mute_voice", []): v[int(a * SR):int(b * SR)] = 0
mu, old = (rd(OUT / n)[:N] for n in ("_music_score.wav", "sfx.wav")); LV = OUT / "level.json"
if LV.exists(): g = json.loads(LV.read_text())["voice"]
else:  # after a full mix: the music's level under the voice is written down in cues.json, so the music in the mix tells how loud the voice is in it
    from scipy.ndimage import maximum_filter1d
    hop = int(.02 * SR); nf = N // hop; lv = 10 * np.log10((v[:nf * hop].mean(1) ** 2).reshape(nf, hop).mean(1) + 1e-12); sp = maximum_filter1d((lv > np.percentile(lv[lv > -80], 95) - 30).astype(np.uint8), 7) > 0; ed = np.flatnonzero(np.diff(np.r_[0, sp, 0].astype(int)))
    for e, a in zip(ed[1::2], ed[2::2]):
        if (a - e) * .02 < .45: sp[e:a] = True
    sp = np.repeat(sp, hop); sp = np.pad(sp, (0, N - len(sp))); mu *= 10 ** (float(sys.argv[1]) / 20) if len(sys.argv) > 1 else 1; g = 10 ** ((M.lufs(mu[sp]) + json.loads((OUT / "cues.json").read_text(encoding="utf-8"))["music_under_voice_db"] - M.lufs(v[sp])) / 20)
print(f"the last mix had the voice at {20 * np.log10(g):+.2f} dB", flush=True)
turns = [b["start"] - .8 for x, b in zip(tl, tl[1:]) if chap[x["section"]] != chap[b["section"]]]; s, placed = M.effects(F, "build", plan, turns, N, cfg.get("turn_db", -21)); s = np.asarray(s) * g; print(len(placed), "effects; loudness of the effects", round(M.lufs(old), 1), "->", round(M.lufs(s), 1), flush=True)
x = v * g + mu + s; q = 10 ** ((-15 - M.meter.integrated_loudness(x)) / 20); print(f"level corrected by {20 * np.log10(q):+.2f} dB", flush=True)
sf.write(OUT / "sfx.wav", (s * q).astype(np.float32), SR, subtype="PCM_24"); sf.write(OUT / "_music_score.wav", (mu * q).astype(np.float32), SR, subtype="PCM_24"); p = OUT / "_pre.wav"; sf.write(p, (x * q).astype(np.float32), SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(p), "-af", "alimiter=limit=0.85:attack=1:release=50:level=false", "-ar", str(SR), "-c:a", "pcm_s24le", str(OUT / "_mix_score.wav")], check=True); p.unlink()
LV.write_text(json.dumps({"voice": g * q}))
r = json.loads((OUT / "cues.json").read_text(encoding="utf-8")); r["sfx"] = placed; r["effects"] = len(placed); (OUT / "cues.json").write_text(json.dumps(r, indent=1, ensure_ascii=False), encoding="utf-8")
subprocess.run([sys.executable, "-X", "utf8", str(H / "mix.py"), "--only-intro"], check=True)
