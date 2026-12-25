#!/usr/bin/env python3
"""Sounds the open libraries do not have, made from noise and struck resonances: a wing beat, a telegraph sounder, a deep
rumble, one slow wing beat, a radio ping, light running through glass, the deep sea.

  uv run --no-project --with numpy --with scipy --with soundfile python tools/synth_sfx.py

Writes assets/sfx/<name>_<n>.wav and adds the names to assets/sfx/manifest.json (licence "own"). Same seed, same sound.
"""
import json, pathlib
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

SR, OUT = 48000, pathlib.Path(__file__).resolve().parents[1] / "assets" / "sfx"
rng = np.random.default_rng(1850)


def band(x, lo, hi, n=2): return sosfilt(butter(n, [lo, hi], "band", fs=SR, output="sos"), x)
def low(x, f, n=2): return sosfilt(butter(n, f, "low", fs=SR, output="sos"), x)
def env(n, a, d, p=1.0): t = np.arange(n) / SR; return np.minimum(1, t / a) ** p * np.exp(-np.maximum(0, t - a) / d)
def wide(x, w=.25): n = len(x); s = np.roll(x, int(.0006 * SR)); return np.stack([x * (1 - w) + s * w, x * w + s * (1 - w)], 1)


def flap(f=1.0, air=.35):
    """one beat of a pigeon's wings: a soft push of air whose pitch falls, a small clap of feathers on top"""
    n = int(.3 * SR); x = rng.standard_normal(n); out = np.zeros(n)
    for i, (c, g) in enumerate([(950, .55), (620, .9), (380, 1.0), (240, .8)]): out += g * band(x, c * f * .72, c * f * 1.38) * np.roll(env(n, .012, .032), int(i * .011 * SR))
    clap = band(rng.standard_normal(n), 2200 * f, 6800) * env(n, .002, .011) * air
    body = np.sin(2 * np.pi * np.cumsum(np.linspace(118, 62, n)) / SR) * env(n, .008, .045) * .55
    return out / np.abs(out).max() * .8 + clap / np.abs(clap).max() * air * .5 + body


def tick(p=1.0, wood=.5):
    """the arm of a telegraph sounder striking its brass stop"""
    n = int(.16 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for f, d, a in [(1420, .016, .9), (2650, .011, 1.0), (4180, .008, .7), (6900, .005, .45)]: x += a * np.sin(2 * np.pi * f * p * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += rng.standard_normal(n) * np.exp(-t / .0012) * 1.4 + wood * 1.6 * np.sin(2 * np.pi * 205 * p * t) * np.exp(-t / .022)
    return x * np.minimum(1, t / .0004)


def put(buf, x, at, g=1.0): i = int(at * SR); buf[i:i + len(x)] += x[:len(buf) - i] * g


def morse(marks, unit=.082):
    """'.' and '-' with the click at the start and the softer clack at the end of each mark"""
    T = sum({".": 2, "-": 4, " ": 2}[m] for m in marks) * unit + .25; b = np.zeros(int(T * SR)); t = 0.0
    for m in marks:
        if m == " ": t += 2 * unit; continue
        L = unit * (1 if m == "." else 3); put(b, tick(1.0), t, .95 + .1 * rng.random()); put(b, tick(.86, .8), t + L, .6); t += L + unit
    return b


def rumble(sec, hit=True):
    n = int(sec * SR); t = np.arange(n) / SR; x = low(np.cumsum(rng.standard_normal(n)) * .02, 95) ; x = x - low(x, 22); mv = 1 + .45 * low(rng.standard_normal(n), 3.0) / .02 * .1
    y = x / np.abs(x).max() * np.minimum(1, t / (.05 if hit else sec * .4)) * np.exp(-np.maximum(0, t - sec * .25) / (sec * .3)) * mv
    y += low(rng.standard_normal(n), 420) * env(n, .02, sec * .16) * .35
    return y * np.minimum(1, (sec - t) / (.25 * sec))


def slow_wing(sec=6.5):
    """one wing beat stretched over the whole length: a heavy push of air on the way down, a lighter one on the way up"""
    n = int(sec * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); swell = lambda c, w: np.exp(-((t - c * sec) / (w * sec)) ** 2)
    return low(x, 210) * 2.6 * swell(.27, .13) + band(x, 260, 720) * swell(.29, .10) * .8 + band(x, 420, 1300) * swell(.76, .09) * .42


def ping(f=1180, echoes=5):
    """a short radio tone that comes back softer and softer"""
    b = np.zeros(int(1.9 * SR)); n = int(.11 * SR); t = np.arange(n) / SR; x = (np.sin(2 * np.pi * f * t) + .22 * np.sin(4 * np.pi * f * t)) * np.sin(np.pi * np.arange(n) / n) ** .6
    for i in range(echoes): put(b, low(x, 3800 - 520 * i), .004 + i * .23, .42 ** i)
    return b


def light(sec=1.7):
    """light running through glass: many tiny high bells, one after the other, rising"""
    b = np.zeros(int((sec + 1.0) * SR)); scale = np.array([1174.7, 1318.5, 1568.0, 1760.0, 2093.0, 2349.3, 2637.0, 3136.0, 3520.0])
    for i in range(30):
        u = i / 29; f = scale[min(8, int(u * 7 + rng.integers(0, 3)))]; n = int(.5 * SR); t = np.arange(n) / SR
        put(b, (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .03)) * np.exp(-t / .11) * np.minimum(1, t / .002), u * sec + .02 * rng.random(), .35 + .65 * np.sin(np.pi * u))
    return b


def deep(sec=12.0):
    """the water far down: a dark slow swell and a few bubbles"""
    n = int(sec * SR); t = np.arange(n) / SR; x = low(np.cumsum(rng.standard_normal(n)) * .02, 190); x = x - low(x, 28); x = x / np.abs(x).max() * (1 + .35 * np.sin(2 * np.pi * t / 5.1))
    for _ in range(11):
        m = int((.05 + .07 * rng.random()) * SR); u = np.arange(m) / m; f = 330 + 260 * rng.random(); put(x, np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * u)) / SR) * np.sin(np.pi * u) ** 2, rng.uniform(.4, sec - .6), .10 + .10 * rng.random())
    return x


def snap(f0=196):
    """a cable under load breaks: one hard crack, then the loose end twangs"""
    n = int(1.0 * SR); t = np.arange(n) / SR; x = rng.standard_normal(n) * np.exp(-t / .0035) * 1.5 + band(rng.standard_normal(n), 800, 3200) * np.exp(-t / .022) * 1.6
    ph = 2 * np.pi * np.cumsum(f0 * (.52 + .48 * np.exp(-t / .19)) * (1 + .035 * np.sin(2 * np.pi * 13 * t) * np.exp(-t / .3))) / SR
    return x + sum(a * np.sin(k * ph) * np.exp(-t / d) for k, a, d in [(1, .85, .24), (2, .5, .17), (3.02, .36, .12), (5.1, .2, .07)]) * np.minimum(1, t / .002)


takeoff = np.zeros(int(1.55 * SR))
for i in range(10): put(takeoff, flap(1.12 - .03 * i, .55 - .03 * i), .02 + i * .118 + .002 * i * i, 1.0 - .075 * i)
SOUNDS = {"wing_flap": [flap(1.0), flap(.92), flap(1.08), flap(.97)], "wing_takeoff": [takeoff], "telegraph_tap": [morse("."), morse("-")],
          "telegraph_run": [morse(".-- .... .- -"), morse("--. --- -.."), morse("-. . .-- ...")], "rumble": [rumble(5.5), rumble(4.0, False)],
          "wing_slow": [slow_wing()], "radio_ping": [ping(), ping(1420, 4)], "light_run": [light(), light(1.3)], "deep_sea": [deep()], "key_down": [tick(1.0), tick(1.05)], "key_up": [tick(.86, .8), tick(.9, .8)], "cable_snap": [snap(), snap(174)]}
man = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
for name, takes in SOUNDS.items():
    man[name] = []
    for i, x in enumerate(takes, 1):
        y = wide(x); y = y / np.abs(y).max() * .7; f = OUT / f"{name}_{i}.wav"; sf.write(f, y.astype(np.float32), SR, subtype="PCM_16")
        man[name].append({"file": f.name, "duration": round(len(y) / SR, 3), "license": "own", "title": name.replace("_", " "), "credit": "made for this channel with tools/synth_sfx.py"})
    print(name, [t["duration"] for t in man[name]])
(OUT / "manifest.json").write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
