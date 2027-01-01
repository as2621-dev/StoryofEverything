#!/usr/bin/env python3
"""Our own sounds for "The City": one grain that falls into a hand, a long stream of grain, water poured out of a jar, a reed pressed into wet clay, a brick set on a brick.
Adds them to assets/sfx and its manifest.json (licence "own"). Nothing else is touched.

  uv run --no-project --with numpy --with scipy --with soundfile python -X utf8 make_sfx.py [name ...]     all of them, or only the ones named
"""
import json, pathlib, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR, OUT = 48000, pathlib.Path(__file__).resolve().parents[3] / "assets" / "sfx"; rng = np.random.default_rng(2300)
low = lambda x, f, n=2: sosfilt(butter(n, f, "low", fs=SR, output="sos"), x); high = lambda x, f, n=2: sosfilt(butter(n, f, "high", fs=SR, output="sos"), x)
wide = lambda x, w=.22: np.stack([x * (1 - w) + np.roll(x, 29) * w, x * w + np.roll(x, 29) * (1 - w)], 1)


def put(x, y, at, g=1.0):
    i = int(at * SR); n = min(len(y), len(x) - i)
    if n > 0: x[i:i + n] += y[:n] * g


def tick(f=2600, d=.007, soft=0.):
    """one dry grain on skin or on other grains: a very short knock with a little hiss"""
    n = int(.05 * SR); t = np.arange(n) / SR; k = np.sin(2 * np.pi * f * t) * np.exp(-t / d) + .5 * np.sin(2 * np.pi * f * 1.71 * t + 1.1) * np.exp(-t / (d * .6)); h = high(rng.standard_normal(n), 2500) * np.exp(-t / (d * .8)); return low(k + .4 * h, 9000 - 5000 * soft)


def grain(f):
    """one grain falls into the palm: the touch, and a small second touch"""
    x = np.zeros(int(.3 * SR)); put(x, tick(f, .012, .6), .004); put(x, tick(f * 1.2, .007, .4), .085, .35); put(x, tick(f * 1.35, .005, .4), .135, .16); return x


def pour(sec, rate=420):
    """thousands of grains: every one a tick, close together; it swells and thins out"""
    x = np.zeros(int(sec * SR)); T = [tick(rng.uniform(1500, 4200), rng.uniform(.002, .006), rng.uniform(0, .8)) for _ in range(60)]; n = int(sec * rate)
    for a in np.sort(rng.uniform(0, sec - .06, n)): put(x, T[rng.integers(60)], a, rng.lognormal(-1.2, .8) * min(1, a / .25 + .15) * min(1, (sec - a) / .7))
    return low(x, 8500)


def water(sec=3.2):
    """a thin stream from a jar into a shallow pool: many small bubbles (short tones that slide up) over a soft hiss"""
    n = int(sec * SR); t = np.arange(n) / SR; x = np.zeros(n); env = np.clip(t / .12, 0, 1) * np.clip((sec - t) / .5, 0, 1)
    for a in np.sort(rng.uniform(0, sec - .12, int(sec * 95))):
        m = int(rng.uniform(.018, .06) * SR); u = np.arange(m) / SR; f = rng.uniform(420, 1900); d = m / SR / 3.2; put(x, np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * u / u[-1])) / SR) * np.exp(-u / d) * np.clip(u / .0015, 0, 1), a, rng.lognormal(-1.3, .7) * (700 / f) ** .4)
    h = high(low(rng.standard_normal(n), 5200), 900); wob = low(rng.standard_normal(n), 7); wob = 1 + .5 * wob / np.abs(wob).max(); return (x / np.abs(x).max() + .10 * h / np.abs(h).max() * wob) * env


def clay(f):
    """a reed goes into wet clay: a soft, damp press"""
    n = int(.26 * SR); t = np.arange(n) / SR; b = np.sin(2 * np.pi * f * t * (1 - .25 * t / .26)) * np.exp(-t / .035); w = high(low(rng.standard_normal(n), 1700), 260); g = np.clip(t / .02, 0, 1) * np.exp(-t / .055); return low(b + .8 * w / np.abs(w).max() * g, 2400)


def brick(f):
    """a brick is set down on bricks: dry, dull, short"""
    n = int(.3 * SR); t = np.arange(n) / SR; r = lambda q, d, p=0.: np.sin(2 * np.pi * f * q * t + p) * np.exp(-t / d); c = high(low(rng.standard_normal(n), 4200), 500); x = r(1, .030) + .7 * r(2.35, .018, .7) + .5 * r(3.9, .011, .2) + .9 * c / np.abs(c).max() * np.exp(-t / .012); g = high(low(rng.standard_normal(n), 3000), 900); put(x, .16 * g[: int(.12 * SR)] / np.abs(g).max() * np.hanning(int(.12 * SR)), .05); return low(x, 4200)


SOUNDS = {"grain_tick": lambda: [grain(2100), grain(2450), grain(1880)], "grain_pour": lambda: [pour(4.6), pour(3.0, 520)], "water_pour": lambda: [water()], "clay_press": lambda: [clay(118), clay(104), clay(131)], "brick": lambda: [brick(190), brick(172), brick(207)]}
P = OUT / "manifest.json"; new = {}
for name in sys.argv[1:] or SOUNDS:
    new[name] = []
    for i, x in enumerate(SOUNDS[name](), 1):
        y = wide(x); y = y / np.abs(y).max() * .7; f = OUT / f"{name}_{i}.wav"; sf.write(f, y.astype(np.float32), SR, subtype="PCM_16")
        new[name].append({"file": f.name, "duration": round(len(y) / SR, 3), "license": "own", "title": name.replace("_", " "), "credit": "made for this channel with episodes/ep-012-city/build_r1/make_sfx.py"})
    print(name, [t["duration"] for t in new[name]])
man = json.loads(P.read_text(encoding="utf-8")); before = set(man); man.update(new); assert before <= set(man)  # read again just before writing: other sessions add sounds too
P.write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
