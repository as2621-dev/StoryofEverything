#!/usr/bin/env python3
"""Four sounds of our own for "The Freezer": a horse that walks on frozen ground, a hand saw in ice, a water drop, and the knocking of a hospital scanner.
Adds them to assets/sfx and its manifest.json (licence "own"). Nothing else is touched.

  uv run --no-project --with numpy --with scipy --with soundfile python -X utf8 make_sfx.py
"""
import json, pathlib
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR, OUT = 48000, pathlib.Path(__file__).resolve().parents[3] / "assets" / "sfx"; rng = np.random.default_rng(1806)
low = lambda x, f, n=2: sosfilt(butter(n, f, "low", fs=SR, output="sos"), x); high = lambda x, f, n=2: sosfilt(butter(n, f, "high", fs=SR, output="sos"), x)
wide = lambda x, w=.22: np.stack([x * (1 - w) + np.roll(x, 29) * w, x * w + np.roll(x, 29) * (1 - w)], 1)


def put(x, y, at, g=1.0):
    i = int(at * SR); n = min(len(y), len(x) - i)
    if n > 0: x[i:i + n] += y[:n] * g


def hoof(f):
    """one hoof on hard snow: a short knock with two resonances and a little crunch"""
    n = int(.16 * SR); t = np.arange(n) / SR; k = np.sin(2 * np.pi * f * t) * np.exp(-t / .016) + .55 * np.sin(2 * np.pi * f * 1.83 * t + .6) * np.exp(-t / .010)
    c = high(low(rng.standard_normal(n), 3400), 700); return low(k, 2600) + .5 * c / np.abs(c).max() * np.exp(-t / .022)


def hoofs(sec=3.0):
    """a walk: four beats, a little uneven, the first one the loudest"""
    x = np.zeros(int(sec * SR)); at = .02; i = 0
    while at < sec - .2: put(x, hoof([560, 640, 520, 690][i % 4] * rng.uniform(.96, 1.04)), at, (1.0 if i == 0 else rng.uniform(.62, .86)) * min(1, (sec - at) / .8)); at += [.30, .25, .31, .25][i % 4] * rng.uniform(.95, 1.05); i += 1
    return x


def saw(sec=2.6, step=.34):
    """a long hand saw in ice: to and fro, a rough hiss"""
    n = int(sec * SR); t = np.arange(n) / SR; h = high(low(rng.standard_normal(n), 6200), 1300); h /= np.abs(h).max(); u = (t % step) / step; k = np.floor(t / step)
    g = np.clip(np.sin(np.pi * u), 0, 1) ** .8 * np.where(k % 2 == 0, 1.0, .68) * np.clip((sec - t) / .5, 0, 1); teeth = .62 + .38 * np.sign(np.sin(2 * np.pi * (74 + 26 * np.sin(np.pi * u)) * t)); return low(h * low(teeth, 900) * g, 5200)


def drip(f):
    """plip: a short tone that slides up, and its small echo"""
    n = int(.5 * SR); t = np.arange(n) / SR; fr = f * (1 + .75 * np.clip(t / .05, 0, 1)); y = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / .034) * np.clip(t / .002, 0, 1); x = y.copy(); d = int(.115 * SR); x[d:] += .22 * low(y, 2200)[:-d]; return x


def scanner(sec=2.6, rate=5.6):
    """knock, knock, knock: soft bursts of a low buzz"""
    n = int(sec * SR); t = np.arange(n) / SR; u = t % (1 / rate); b = np.clip(np.minimum(u / .004, (.082 - u) / .02), 0, 1) * (u < .082); s = np.sign(np.sin(2 * np.pi * 196 * t)) * .6 + np.sin(2 * np.pi * 98 * t); return low(low(s, 1100) * b, 1500) * np.clip(np.minimum(t / .02, (sec - t) / .6), 0, 1) * np.linspace(1, .9, n)


SOUNDS = {"hoofs": [hoofs(), hoofs()], "ice_saw": [saw()], "drip": [drip(820), drip(690), drip(980)], "mri": [scanner()]}
P = OUT / "manifest.json"; man = json.loads(P.read_text(encoding="utf-8")); before = set(man)
for name, takes in SOUNDS.items():
    man[name] = []
    for i, x in enumerate(takes, 1):
        y = wide(x); y = y / np.abs(y).max() * .7; f = OUT / f"{name}_{i}.wav"; sf.write(f, y.astype(np.float32), SR, subtype="PCM_16")
        man[name].append({"file": f.name, "duration": round(len(y) / SR, 3), "license": "own", "title": name.replace("_", " "), "credit": "made for this channel with episodes/ep-007-freezer/build_r1/make_sfx.py"})
    print(name, [t["duration"] for t in man[name]])
assert before <= set(man); P.write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
