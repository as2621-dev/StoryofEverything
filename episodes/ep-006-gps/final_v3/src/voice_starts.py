"""Where the voice is silent for .16 s or longer, in film seconds -> silences.json. lib6.py uses it: Whisper lists the word after a pause at the start of the pause.
  uv run --no-project --with numpy --with soundfile python -X utf8 voice_starts.py"""
import json, pathlib
import numpy as np, soundfile as sf
R = pathlib.Path(__file__).resolve().parent; x, sr = sf.read(r"E:/Youtube/Story of Everything/episodes/ep-006-gps/final_v2/ep/audio/narration.wav", always_2d=True); x = x.mean(1)
n = int(.01 * sr); m = len(x) // n; e = 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-7); v = e > max(e.max() - 38, -52); out, i = [], 0
while i < m:
    j = i + 1
    while j < m and v[j] == v[i]: j += 1
    if not v[i] and (j - i) * .01 >= .16: out.append([round(i * .01, 2), round(j * .01, 2)])
    i = j
(R / "silences.json").write_text(json.dumps(out), encoding="utf-8"); print(len(out), "silences")
