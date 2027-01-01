"""Where the voice is silent for .16 s or longer, in film seconds -> silences.json. lib8.py uses it: Whisper lists the word after a pause at the start of the pause.
  uv run --no-project --with numpy --with soundfile python -X utf8 voice_starts.py
A sound in a pause that never gets louder than -30 dB (a breath, a click) counts as silence."""
import json, os, pathlib
import numpy as np, soundfile as sf
R = pathlib.Path(__file__).resolve().parent; x, sr = sf.read(str(R.parent / "final_v1/film" / "audio/narration.wav"), always_2d=True); x = x.mean(1)
n = int(.01 * sr); m = len(x) // n; e = 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-7); v = e > max(e.max() - 38, -52)


def runs(v):
    i = 0
    while i < m:
        j = i + 1
        while j < m and v[j] == v[i]: j += 1
        yield i, j, bool(v[i]); i = j


for i, j, on in list(runs(v)):
    if on and e[i:j].max() < -30: v[i:j] = False
out = [[round(i * .01, 2), round(j * .01, 2)] for i, j, on in runs(v) if not on and (j - i) * .01 >= .16]
(R / "silences.json").write_text(json.dumps(out), encoding="utf-8"); print(len(out), "silences")
