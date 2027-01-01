"""A small cry for "The City" (chapter 1 and the end): three short cries cut out of a recording in the public domain and made soft, as heard from inside a hut.
Source: "R15-26-Long Baby Cries.wav", an old film-sound library put on Freesound by craigsmith, CC0: https://freesound.org/s/479835/
  uv run --no-project --with numpy --with scipy --with soundfile python -X utf8 make_cry.py <479835.wav, 48 kHz mono>     -> assets/sfx/baby_cry_1..3.wav and their lines in manifest.json"""
import json, pathlib, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR, OUT = 48000, pathlib.Path(__file__).resolve().parents[3] / "assets" / "sfx"; a, sr = sf.read(sys.argv[1], dtype="float64"); assert sr == SR; rng = np.random.default_rng(12); L = []
f = lambda x, c, k: sosfilt(butter(2, c, k, fs=SR, output="sos"), x); room = rng.standard_normal(int(.35 * SR)) * np.exp(-np.arange(int(.35 * SR)) / (.075 * SR)); room = f(room, 2600, "low"); room /= np.sqrt((room ** 2).sum())
for i, (s, e) in enumerate([(2.02, 2.86), (3.36, 4.22), (8.62, 9.50)]):
    x = a[int(s * SR):int(e * SR)].copy(); n = len(x); u = np.arange(n) / SR; env = np.minimum(1, u / .07) * np.minimum(1, (u[-1] - u) / .22) ** 1.5; x = f(f(x * env, 260, "high"), 3800, "low"); y = np.concatenate([x, np.zeros(int(.35 * SR))]); w = fftconvolve(y, room)[:len(y)]; y = y + .33 * w * np.sqrt((y ** 2).sum() / (w ** 2).sum()); y *= .7 / np.abs(y).max()
    # the pitch, to be sure that it is a cry: the strongest repetition between 250 and 800 Hz
    q = x[int(.25 * SR):int(.25 * SR) + 4096] * np.hanning(4096); c = np.correlate(q, q, "full")[4095:]; k = np.arange(SR // 800, SR // 250); p = k[np.argmax(c[k])]
    st = np.stack([y, np.roll(y, 23)], 1); sf.write(OUT / f"baby_cry_{i + 1}.wav", st, SR, subtype="PCM_16"); L.append({"file": f"baby_cry_{i + 1}.wav", "duration": round(len(y) / SR, 2), "license": "cc0", "title": "R15-26-Long Baby Cries.wav", "credit": "craigsmith, https://freesound.org/s/479835/, public domain (CC0), cut by episodes/ep-012-city/build_r1/make_cry.py"}); print(L[-1]["file"], L[-1]["duration"], f"pitch {SR / p:.0f} Hz, how regular {c[p] / c[0]:.2f}", f"rms {20 * np.log10(np.sqrt((y ** 2).mean())):.1f} dB")
m = OUT / "manifest.json"; t = m.read_bytes().decode("utf-8"); d = json.loads(t); d["baby_cry"] = L; nl = "\r\n" if "\r\n" in t else "\n"; m.write_bytes((json.dumps(d, indent=1 if t.startswith("{\n \"") or t.startswith("{\r\n \"") else 2, ensure_ascii=False) + "\n").replace("\n", nl).encode("utf-8"))
