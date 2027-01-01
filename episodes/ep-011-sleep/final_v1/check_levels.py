"""Effects and music against the voice, measured: where is an effect nearly as loud as the words, and how loud is each kind of effect?
  uv run --no-project --with numpy --with scipy --with soundfile python -X utf8 final_v1/check_levels.py"""
import json, pathlib, tempfile
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
M = pathlib.Path(tempfile.gettempdir()) / "slp/mix"; SR = 48000; hop = SR // 20; sos = butter(2, [200, 7000], "band", fs=SR, output="sos")
def env(f):
    x, sr = sf.read(f, dtype="float32", always_2d=True); assert sr == SR; x = sosfilt(sos, x.mean(1)); n = len(x) // hop; return 10 * np.log10((x[:n * hop] ** 2).reshape(n, hop).mean(1) + 1e-9)
v = env("final_v1/film/audio/narration.wav"); s = env(M / "sfx.wav"); m = env(M / "music.wav"); mix = env(M / "mix.wav"); n = min(map(len, (v, s, m, mix))); v, s, m, mix = v[:n], s[:n], m[:n], mix[:n]
sp = v > np.percentile(v[v > -70], 95) - 22; g = np.median((mix - v)[sp]); v = v + g; print(f"voice {np.median(v[sp]):.1f} dB while speaking; music {np.median(m[sp]):.1f}, effects {np.percentile(s[sp], 90):.1f} (90 %)")
J = json.loads(pathlib.Path("final_v1/cues.json").read_text(encoding="utf-8"))["sfx"]; print(J[0]); loud = np.flatnonzero(sp & (s > v - 5)); L = []
for i in loud:
    if L and i - L[-1][1] < 8: L[-1][1] = i
    else: L.append([i, i])
T = lambda q: q.get("t", q.get("at", 0)); print(len(L), "moments where an effect comes within 5 dB of the words:")
for a, b in sorted(L, key=lambda e: -(e[1] - e[0]))[:40]:
    t = a / 20; near = [q for q in J if t - 2.5 <= T(q) <= b / 20 + .1]; print(f"  {t:7.2f} s for {(b - a + 1) / 20:.2f} s, effect {s[a:b + 1].max():.0f}, voice {v[a:b + 1].max():.0f}:", "; ".join(f"{q.get('sfx')} ({q.get('note', '')})" for q in near[-3:]))
print(f"music in the pauses {np.median(m[~sp]):.1f}; effects under words 50/90/99 %: {np.percentile(s[sp], 50):.1f} {np.percentile(s[sp], 90):.1f} {np.percentile(s[sp], 99):.1f}; in pauses {np.percentile(s[~sp], 50):.1f} {np.percentile(s[~sp], 90):.1f} {np.percentile(s[~sp], 99):.1f}")
k = {}
for q in J: a = int(T(q) * 20); k.setdefault(q["sfx"], []).append(float(s[a:a + 16].max()))
print("peaks by kind:", ", ".join(f"{a} {max(b):.0f}/{np.median(b):.0f}" for a, b in sorted(k.items(), key=lambda e: -max(e[1]))))
