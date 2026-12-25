#!/usr/bin/env python3
"""Two sounds of our own for "The Dot": Sputnik's beep (steady, and with the pitch that falls as it flies past) and a fire engine that
passes, its siren falling the same way. Adds them to assets/sfx and its manifest.json (licence "own"). Nothing else is touched.

  uv run --no-project --with numpy --with scipy --with soundfile python -X utf8 make_sfx.py
"""
import json, pathlib
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR, OUT = 48000, pathlib.Path(__file__).resolve().parents[3] / "assets" / "sfx"; rng = np.random.default_rng(1957)
low = lambda x, f, n=2: sosfilt(butter(n, f, "low", fs=SR, output="sos"), x); high = lambda x, f, n=2: sosfilt(butter(n, f, "high", fs=SR, output="sos"), x)
wide = lambda x, w=.22: np.stack([x * (1 - w) + np.roll(x, 29) * w, x * w + np.roll(x, 29) * (1 - w)], 1)


def beeps(sec, f, on=.3, off=.3):
    """f(t) in Hz; a tone of 0.3 s, a pause of 0.3 s, a little radio noise under it"""
    n = int(sec * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f(t)) / SR; u = t % (on + off); g = np.clip(np.minimum(u / .012, (on - u) / .02), 0, 1) * (u < on)
    x = (np.sin(ph) + .16 * np.sin(2 * ph) + .05 * np.sin(3 * ph)) * g; h = high(low(rng.standard_normal(n), 3200), 500); return low(x, 3600) + h / np.abs(h).max() * .05 * np.clip(np.minimum(t / .1, (sec - t) / .2), 0, 1)


def siren(sec=3.4, at=2.1):
    """hi-lo siren and motor; nearest at `at` seconds, where the pitch falls"""
    n = int(sec * SR); t = np.arange(n) / SR; x = (t - at) / .42; dop = 1 - .115 * x / np.sqrt(1 + x * x); hi = (np.sin(2 * np.pi * t / .84) > 0).astype(float); hi = low(hi, 26); ph = 2 * np.pi * np.cumsum((640 + 215 * hi) * dop) / SR
    s = low(np.sin(ph) + .5 * np.sin(2 * ph) + .28 * np.sin(3 * ph) + .12 * np.sin(5 * ph), 2600); m = low(rng.standard_normal(n), 170) * 5 + .4 * np.sin(2 * np.pi * np.cumsum(62 * dop) / SR)
    g = 1 / np.sqrt(1 + ((t - at) / .62) ** 2); return (s + .55 * m / np.abs(m).max()) * g * np.clip(np.minimum(t / .25, (sec - t) / .5), 0, 1)


# the mixer puts a sound's loudest point on its cue, so the first of the three beeps is a touch louder than the others
SOUNDS = {"sputnik_beep": [beeps(1.8, lambda t: 1040 + 0 * t) * np.linspace(1, .93, int(1.8 * SR))], "sputnik_pass": [beeps(6.0, lambda t: 1040 * (1 - .13 * ((t - 3) / 1.1) / np.sqrt(1 + ((t - 3) / 1.1) ** 2)))], "engine_pass": [siren()]}
P = OUT / "manifest.json"; man = json.loads(P.read_text(encoding="utf-8")); before = set(man)
for name, takes in SOUNDS.items():
    man[name] = []
    for i, x in enumerate(takes, 1):
        y = wide(x); y = y / np.abs(y).max() * .7; f = OUT / f"{name}_{i}.wav"; sf.write(f, y.astype(np.float32), SR, subtype="PCM_16")
        man[name].append({"file": f.name, "duration": round(len(y) / SR, 3), "license": "own", "title": name.replace("_", " "), "credit": "made for this channel with episodes/ep-006-gps/build_r1/make_sfx.py"})
    print(name, [t["duration"] for t in man[name]])
assert before <= set(man); P.write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
