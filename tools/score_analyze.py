#!/usr/bin/env python3
"""Judge Lyria clips by code (we cannot listen): loudness, 1-4 kHz share, onset rate, percussive share (HPSS),
hi-hat band transients, beat regularity, tempo, energy slope, natural tail decay, and local Whisper for vocals.
Writes <music_dir>/analysis.json and prints a table; flags rejects (drums / beat / vocals).
  python tools/score_analyze.py episodes/ep-003-guano/audio/music_v7 [--no-whisper]
"""
import glob, json, os, pathlib, site, subprocess, sys
import numpy as np, librosa, pyloudnorm as pyln
d = pathlib.Path(sys.argv[1]); WH = "--no-whisper" not in sys.argv
reg = json.loads((d / "clips.json").read_text(encoding="utf-8"))
old = json.loads((d / "analysis.json").read_text()) if (d / "analysis.json").exists() else {}
SR = 22050; meter = pyln.Meter(SR)
if WH:
    for sp in site.getsitepackages():
        for b in glob.glob(os.path.join(sp, "nvidia", "*", "bin")):
            os.environ["PATH"] = b + os.pathsep + os.environ["PATH"]; os.add_dll_directory(b)
    from faster_whisper import WhisperModel
    wm = WhisperModel("large-v3", device="cuda", compute_type="float16")
out = {}
for r in reg:
    f = d / r["file"]
    if r["file"] in old and old[r["file"]].get("mtime") == f.stat().st_mtime and (not WH or "vocal_text" in old[r["file"]]):
        out[r["file"]] = old[r["file"]]; continue
    y, _ = librosa.load(f, sr=SR, mono=True)
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512)) ** 2; fr = librosa.fft_frequencies(sr=SR, n_fft=2048)
    band = S[(fr >= 1000) & (fr <= 4000)].sum() / S.sum()
    H, P = librosa.decompose.hpss(np.abs(librosa.stft(y)), margin=2.0)
    perc = float((P ** 2).sum() / ((H ** 2).sum() + (P ** 2).sum()))
    hh = S[fr >= 6000].sum(0); hh_flux = np.maximum(0, np.diff(hh)); hh_rate = float((hh_flux > hh_flux.mean() + 3 * hh_flux.std()).sum() / (len(y) / SR))
    oenv = librosa.onset.onset_strength(y=y, sr=SR)
    on = librosa.onset.onset_detect(onset_envelope=oenv, sr=SR); rate = len(on) / (len(y) / SR)
    tempo = float(np.atleast_1d(librosa.feature.tempo(onset_envelope=oenv, sr=SR))[0])
    ac = librosa.autocorrelate(oenv - oenv.mean()); ac /= ac[0] + 1e-9
    lag = slice(int(0.25 * SR / 512), int(2.0 * SR / 512)); beat_reg = float(ac[lag].max())  # periodic pulse strength
    rms = librosa.feature.rms(y=y, hop_length=SR // 2)[0]; db = 20 * np.log10(rms + 1e-6)
    n = len(db); thirds = [float(np.mean(db[i * n // 3:(i + 1) * n // 3])) for i in range(3)]
    tail = float(np.mean(db[-4:]) - np.mean(db[:-4]))
    row = dict(mtime=f.stat().st_mtime, dur=round(len(y) / SR, 2), lufs=round(meter.integrated_loudness(y), 1),
               band_1_4k=round(float(band), 3), perc=round(perc, 3), hh_rate=round(hh_rate, 2), onset_rate=round(rate, 2),
               tempo=round(tempo, 1), beat_reg=round(beat_reg, 3), energy_thirds=[round(t, 1) for t in thirds],
               tail_db=round(tail, 1))
    if WH:
        y16 = librosa.resample(y, orig_sr=SR, target_sr=16000)
        segs, _ = wm.transcribe(y16, language="en", vad_filter=False, beam_size=1)
        txt = [s.text.strip() for s in segs if s.no_speech_prob < 0.4 and len(s.text.split()) >= 2]
        row["vocal_text"] = " | ".join(txt)
    out[r["file"]] = row
(d / "analysis.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(f"{'clip':34s} dur  lufs  1-4k  perc  hh/s  ons/s tempo beatR  thirds            tail vocals")
for k, v in out.items():
    print(f"{k[6:-4]:34s} {v['dur']:4.1f} {v['lufs']:5.1f} {v['band_1_4k']:.3f} {v['perc']:.3f} {v['hh_rate']:5.2f} {v['onset_rate']:5.2f} "
          f"{v['tempo']:5.1f} {v['beat_reg']:.2f} {str(v['energy_thirds']):18s} {v['tail_db']:5.1f} {v.get('vocal_text','')[:40]}")
