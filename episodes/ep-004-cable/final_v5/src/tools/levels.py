"""Loudness and noise per paragraph of audio/narration.wav, and anything that sounds after a paragraph's last word."""
import json, pathlib, sys, numpy as np, soundfile as sf, pyloudnorm as pyln
EP = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2]); x, sr = sf.read(EP / "audio" / "narration.wav", always_2d=True); x = x.mean(1); tl = json.loads((EP / "audio" / "timeline.json").read_text(encoding="utf-8")); m = pyln.Meter(sr)
L = []
for p in tl:
    s = x[int(p["start"] * sr):int(p["end"] * sr)]; L.append(m.integrated_loudness(s) if len(s) > .5 * sr else np.nan)
L = np.array(L); big = np.array([len(p["text"].split()) >= 12 for p in tl]); print("paragraph loudness LUFS: mean %.1f sd %.2f min %.1f (p%d) max %.1f (p%d)" % (np.nanmean(L[big]), np.nanstd(L[big]), np.nanmin(np.where(big, L, np.nan)), np.nanargmin(np.where(big, L, np.nan)), np.nanmax(np.where(big, L, np.nan)), np.nanargmax(np.where(big, L, np.nan))))
print(" ".join(f"{k}:{v:.1f}" for k, v in enumerate(L)))
for k, p in enumerate(tl):  # the last 0.5 s of each paragraph: is there a gap and then a burst?
    s = x[int((p["end"] - .7) * sr):int((p["end"] + .05) * sr)]; h = int(.01 * sr); r = 20 * np.log10(np.sqrt((s[:len(s) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-9); on = r > -38; q = np.flatnonzero(on)
    if len(q) > 1:
        g = np.diff(q); j = np.flatnonzero(g > 6)
        if len(j) and q[-1] - q[j[-1] + 1] < 25: print(f"p{k} ends with a separate burst: gap {g[j[-1]] * 10} ms, burst {(q[-1] - q[j[-1] + 1] + 1) * 10} ms, peak {r[q[j[-1] + 1]:].max():.0f} dB | …{p['text'][-40:]}")
