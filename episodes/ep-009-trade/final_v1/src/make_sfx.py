#!/usr/bin/env python3
"""Ten sounds of our own for "The Trade": the bell of a donkey, a bow drill in stone, a ship's horn, the motor of a crane, a wooden block, small hard grains that pour,
a bead, a scratch in stone, a screen that goes dark, a 3D printer. Adds them to assets/sfx and its manifest.json (licence "own"). Nothing else is touched.

  uv run --no-project --with numpy --with scipy --with soundfile python -X utf8 make_sfx.py [out folder: only write them there, to listen]
"""
import json, os, pathlib, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000; SFX = pathlib.Path(__file__).resolve().parents[3] / "assets" / "sfx"; rng = np.random.default_rng(1750)
low = lambda x, f, n=2: sosfilt(butter(n, f, "low", fs=SR, output="sos"), x); high = lambda x, f, n=2: sosfilt(butter(n, f, "high", fs=SR, output="sos"), x)
band = lambda x, a, b, n=2: sosfilt(butter(n, [a, b], "band", fs=SR, output="sos"), x); noise = lambda n: rng.standard_normal(n); T = lambda sec: np.arange(int(sec * SR)) / SR
wide = lambda x, w=.2: np.stack([x * (1 - w) + np.roll(x, 31) * w, x * w + np.roll(x, 31) * (1 - w)], 1); edge = lambda x, a=.004, b=.03: x * np.clip(np.arange(len(x)) / (a * SR), 0, 1) * np.clip((len(x) - np.arange(len(x))) / (b * SR), 0, 1)
def put(x, y, at, g=1.0):
    i = int(at * SR); n = min(len(y), len(x) - i)
    if n > 0: x[i:i + n] += y[:n] * g


def tink(f, d=.5):
    """one stroke of a small hammered bell: uneven partials, the high ones die first"""
    t = T(d); return sum(a * np.sin(2 * np.pi * f * r * t + p) * np.exp(-t / (d * q)) for r, a, q, p in [(1, 1, .24, 0), (1.52, .55, .17, 1), (2.31, .42, .11, 2), (3.17, .3, .07, .5), (4.6, .18, .04, 1.5)])
def bell(f, sec=2.2, step=.52):
    """the bell at the neck of a donkey that walks: two loose strokes for every step"""
    x = np.zeros(int(sec * SR)); at = .02
    while at < sec - .35: put(x, tink(f * rng.uniform(.992, 1.008)), at, rng.uniform(.7, 1)); put(x, tink(f * 1.03, .34), at + .13 * rng.uniform(.8, 1.2), rng.uniform(.25, .5)); at += step * rng.uniform(.93, 1.07)
    return low(x, 7000)
def bow(sec=3.0, step=.42):
    """a bow drill in stone: the bow goes to and fro, the stick hums, the point grinds"""
    t = T(sec); u = (t % step) / step; k = np.floor(t / step); g = np.sin(np.pi * u) ** .7; h = band(noise(len(t)), 1500, 5200); wob = np.cumsum(48 + 34 * np.sin(np.pi * u)) / SR; wood = band(np.sign(np.sin(2 * np.pi * wob)) * .5 + .4 * noise(len(t)), 140, 620)
    return (h / np.abs(h).max() * (.55 + .45 * np.sin(2 * np.pi * wob * 3)) + .8 * wood / np.abs(wood).max()) * g * np.where(k % 2 == 0, 1, .74) * np.clip((sec - t) / .4, 0, 1)
def horn(sec=3.4):
    """a big ship's horn, far off: two low notes that beat against each other"""
    t = T(sec); f = 98 * (1 - .02 * np.exp(-t / .15)); x = sum(np.sin(2 * np.pi * np.cumsum(f * r) / SR + p) * a for r, a, p in [(1, .8, 0), (1.259, .6, 1), (2, .6, .3), (2.52, .4, 2), (3, .42, 1), (4, .24, .5), (5, .14, 2), (6.3, .08, 0)]); e = np.clip(t / .16, 0, 1) ** 1.4 * np.clip((sec - .9 - t) / .25, 0, 1); x = low(x * e, 1500); y = x.copy()
    for d, g in [(.19, .3), (.41, .2), (.73, .12)]: y += np.concatenate([np.zeros(int(d * SR)), low(x, 700)[:len(x) - int(d * SR)]]) * g
    return y
def crane(sec=3.0):
    """an electric crane: the motor winds up, runs, winds down"""
    t = T(sec); v = np.clip(t / .5, 0, 1) * np.clip((sec - t) / .6, 0, 1); ph = np.cumsum(60 + 170 * v) / SR; x = sum(np.sin(2 * np.pi * ph * k + k) / k ** 1.1 for k in (1, 2, 3, 5, 8)) + .5 * band(noise(len(t)), 500, 2400); return low(x * v, 2800)
def block(f):
    """a wooden toy block on a table"""
    t = T(.22); k = np.sin(2 * np.pi * f * t) * np.exp(-t / .018) + .6 * np.sin(2 * np.pi * f * 2.72 * t + .4) * np.exp(-t / .009) + .45 * np.sin(2 * np.pi * 172 * t) * np.exp(-t / .035); return k + .4 * low(noise(len(t)), 4200) * np.exp(-t / .004)
def pour(sec, dens, f0):
    """small hard grains on a heap: many tiny ticks, first more, then fewer"""
    x = np.zeros(int(sec * SR)); n = int(dens * sec)
    for a in np.sort(rng.beta(1.6, 2.3, n)) * (sec - .1):
        d = T(.02); f = f0 * rng.uniform(.7, 1.6); put(x, np.sin(2 * np.pi * f * d + rng.uniform(0, 6)) * np.exp(-d / rng.uniform(.0012, .004)), a, rng.uniform(.15, 1) ** 2)
    return high(x, 900) + .35 * band(noise(len(x)), 2500, 8000) * np.sin(np.pi * np.clip(np.arange(len(x)) / len(x), 0, 1) ** .6) ** 2 * .12
def bead(f):
    """a small stone bead touches another one"""
    t = T(.16); return np.sin(2 * np.pi * f * t) * np.exp(-t / .014) + .5 * np.sin(2 * np.pi * f * 1.71 * t + 1) * np.exp(-t / .008) + .3 * np.sin(2 * np.pi * f * 2.9 * t) * np.exp(-t / .004)
def scratch(sec=2.4):
    """a point scratches letters into a stone wall: short strokes"""
    x = np.zeros(int(sec * SR)); at = .03
    while at < sec - .3: d = rng.uniform(.13, .26); n = T(d); y = band(noise(len(n)), 1800, 6000); r = (.6 + .4 * np.sign(np.sin(2 * np.pi * rng.uniform(90, 150) * n))); put(x, y / np.abs(y).max() * r * np.sin(np.pi * n / d) ** .6, at, rng.uniform(.6, 1)); at += d + rng.uniform(.05, .13)
    return low(x, 6500)
def dark(f):
    """a screen goes dark: a small click and a tone that sinks"""
    t = T(.42); p = np.cumsum(f * (.35 + .65 * np.exp(-t / .07))) / SR; return (np.sin(2 * np.pi * p) + .3 * np.sin(4 * np.pi * p)) * np.exp(-t / .12) * np.clip(t / .003, 0, 1) + .5 * high(noise(len(t)), 3000) * np.exp(-t / .0025)
def printer(sec=3.6):
    """a 3D printer: two step motors that sing, line after line"""
    t = T(sec); x = np.zeros(len(t)); at, i = 0.02, 0; L = [392, 440, 587, 392, 494, 330, 440, 587, 554]
    while at < sec - .3: d = [.34, .16, .42, .22, .3][i % 5]; n = T(d); f = L[i % 9]; y = sum(np.sin(2 * np.pi * f * k * n) / k for k in (1, 3, 5)) + .4 * np.sin(2 * np.pi * f * 1.5 * n); put(x, edge(y, .012, .02), at, .8); at += d + .03; i += 1
    return low(x, 3600) + .06 * band(noise(len(t)), 300, 1800)


MAKE = {"bell": [bell(1180), bell(1390)], "bow_drill": [bow()], "ship_horn": [horn()], "crane_motor": [crane()], "wood_block": [block(610), block(700), block(540)], "grains": [pour(1.5, 260, 3400), pour(1.2, 210, 2700)], "bead": [bead(2900), bead(3350), bead(2550)], "stone_scratch": [scratch()], "screen_dark": [dark(620), dark(540), dark(700)], "printer_3d": [printer()]}
LVL = {"bell": .3, "bow_drill": .4, "ship_horn": .55, "crane_motor": .35, "wood_block": .6, "grains": .45, "bead": .45, "stone_scratch": .4, "screen_dark": .45, "printer_3d": .22}
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SFX; out.mkdir(parents=True, exist_ok=True); rows = {}
    if out == SFX:
        have = json.loads((SFX / "manifest.json").read_text(encoding="utf-8")); assert not set(MAKE) & set(have) or all("ep-009-trade" in v["credit"] for k in set(MAKE) & set(have) for v in have[k]), sorted(set(MAKE) & set(have))
    for name, L in MAKE.items():
        rows[name] = []
        for i, x in enumerate(L, 1):
            x = edge(x, .002, .03); x = x / np.abs(x).max() * LVL[name]; f = f"{name}_{i}.wav"; sf.write(out / f, wide(x), SR, subtype="PCM_16"); rows[name].append({"file": f, "duration": round(len(x) / SR, 3), "license": "own", "title": name.replace("_", " "), "credit": "made for this channel with episodes/ep-009-trade/build_r1/make_sfx.py"})
    print({k: [v["duration"] for v in r] for k, r in rows.items()})
    if out == SFX:  # the list is shared: read it again right before writing, put only these rows in
        NL = chr(10); p = SFX / "manifest.json"; raw = p.read_bytes().decode("utf-8"); crlf = chr(13) + NL in raw[:200]; flat = raw.replace(chr(13), ""); m = json.loads(flat); m.update(rows); ind = len(flat[2:40]) - len(flat[2:40].lstrip(" ")); q = p.with_suffix(".tmp9")
        q.write_text(json.dumps(m, indent=ind, ensure_ascii=False) + (NL if flat.endswith(NL) else ""), encoding="utf-8", newline=chr(13) + NL if crlf else NL); os.replace(q, p); print("manifest:", len(m), "names, indent", ind)
