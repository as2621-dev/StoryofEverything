#!/usr/bin/env python3
"""The sounds of "The Sleep": the breath of a sleeper, crickets, a small dog that barks in its sleep, an alarm clock, a lamp switch, bowling pins, thunder, a whale (all CC0 recordings from Freesound, cut and cleaned here),
and our own: the pens of the brain wave machine, one piano chord, the soft tone of the golden ring, a tomato. Adds them to assets/sfx and its manifest.json. Nothing else is touched.

  uv run --no-project --with numpy --with scipy --with soundfile python -X utf8 make_sfx.py [out folder: only write them there]
"""
import json, os, pathlib, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, resample_poly, sosfilt, sosfiltfilt
SR = 48000; H = pathlib.Path(__file__).resolve().parent; SFX = H.parents[2] / "assets" / "sfx"; RAW = H / "sfx_try"; rng = np.random.default_rng(1953)
low = lambda x, f, n=2: sosfilt(butter(n, f, "low", fs=SR, output="sos"), x); high = lambda x, f, n=2: sosfilt(butter(n, f, "high", fs=SR, output="sos"), x)
band = lambda x, a, b, n=2: sosfilt(butter(n, [a, b], "band", fs=SR, output="sos"), x); noise = lambda n: rng.standard_normal(n); T = lambda sec: np.arange(int(sec * SR)) / SR
wide = lambda x, w=.2: np.stack([x * (1 - w) + np.roll(x, 31) * w, x * w + np.roll(x, 31) * (1 - w)], 1); edge = lambda x, a=.004, b=.03: x * np.clip(np.arange(len(x)) / (a * SR), 0, 1) * np.clip((len(x) - np.arange(len(x))) / (b * SR), 0, 1)
load = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(RAW / f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float)
cut = lambda x, a, b: x[int(a * SR):int(b * SR)]
def put(x, y, at, g=1.0):
    i = int(at * SR); n = min(len(y), len(x) - i)
    if n > 0: x[i:i + n] += y[:n] * g


def breath(a, b, c, d, gap=.35):
    """one breath of a sleeper: in, a short rest, out; the noise of the room between them is taken away"""
    s = band(load("breath_b.mp3"), 260, 6500); i, o = edge(cut(s, a, b), .35, .3), edge(cut(s, c, d), .12, 1.1); x = np.zeros(int((b - a + gap + d - c) * SR) + 8); put(x, i / np.abs(i).max(), 0, .62); put(x, o / np.abs(o).max(), b - a + gap, .8); return low(x, 4200)
def crickets(): return edge(band(load("crick_b.mp3"), 2300, 9500, 4)[2 * SR:16 * SR], 1.2, 1.6)
def dog(f, a, b): return edge(low(cut(load(f), a, b), 2600), .006, .12)   # soft: it barks with its mouth closed
def alarm(): return edge(cut(load("alarm_b.mp3"), .1, 1.75), .004, .12)
def lamp(): x = load("lamp_a.mp3"); i = int(np.argmax(np.abs(x))); return edge(x[max(0, i - int(.012 * SR)):i + int(.16 * SR)], .002, .08)
def bowling(): return edge(low(load("bowl_a.mp3"), 8000), .01, .3)
def thunder(): return edge(low(cut(load("thun_a.mp3"), 2.9, 8.4), 2400), .5, 2.2)
def whale(a, b, k=4 / 3):
    """one call of the whale, a fourth higher than recorded so that small loudspeakers have it too, in a big room"""
    x = band(cut(load("whale_b.mp3"), a, b), 60, 1500, 3); p, q = 3, 4; x = resample_poly(x, p, q); n = len(x); x = edge(x / np.abs(x).max(), .3, .7); t = T(2.2); ir = low(noise(len(t)) * np.exp(-t / .55), 1400); ir /= np.sqrt((ir ** 2).sum()); y = np.zeros(n + len(ir)); y[:n] += x; w = np.fft.irfft(np.fft.rfft(x, n + len(ir)) * np.fft.rfft(ir, n + len(ir)), n + len(ir)); return edge(y + .5 * w, .02, .8)


def pens(sec, hits):
    """pens on running paper: the soft hum of the motor, the paper, and a scratch for every stroke (time, length, strength)"""
    t = T(sec); x = .018 * low(noise(len(t)), 900) / .2 + .02 * np.sin(2 * np.pi * 50 * t) + .02 * np.sin(2 * np.pi * 100 * t + 1); pap = band(noise(len(t)), 2200, 6000); x += .05 * pap / pap.std() * .3
    for at, d, g in hits:
        n = int(d * SR); u = np.arange(n) / n; f = band(noise(n), 1500 + 900 * rng.random(), 5200); put(x, f / (np.abs(f).max() + 1e-9) * np.sin(np.pi * u) ** .8, at, g)
    return edge(x, .25, .4)
def calm(sec=4.0): return pens(sec, [(.1 + i * .098 * rng.uniform(.9, 1.1), .07, .16 * rng.uniform(.6, 1.2)) for i in range(int((sec - .4) / .098))])
def wild(sec=4.0):
    h, at = [], .12
    while at < sec - .5: h.append((at, rng.uniform(.1, .2), rng.uniform(.55, 1))); at += rng.uniform(.17, .3)
    return pens(sec, h)
def slow(sec=6.0): return pens(sec, [(.15 + i * .5, .46, .5 * rng.uniform(.8, 1.1)) for i in range(int((sec - .8) / .5))])


def key(f, d=2.6, g=1.0):
    """one string of a soft piano: uneven partials, the high ones die first, two strings a hair apart, a soft hammer"""
    t = T(d); x = np.zeros(len(t)); B = .0004
    for n in range(1, 10):
        fn = n * f * np.sqrt(1 + B * n * n)
        if fn > 6000: break
        a = np.exp(-.62 * (n - 1)) * (1 - .3 * (n % 5 == 0)); dec = (1.5 / (1 + .35 * (n - 1))) * (262 / f) ** .4; x += a * (np.sin(2 * np.pi * fn * t) + .8 * np.sin(2 * np.pi * fn * 1.0009 * t + .6)) * (.6 * np.exp(-t / (dec * .35)) + .4 * np.exp(-t / dec))
    k = band(noise(int(.03 * SR)), 200, 1800) * np.exp(-np.arange(int(.03 * SR)) / (.006 * SR)); x[:len(k)] += .5 * k; return g * x * np.clip(t / .004, 0, 1)
def chord():
    """C6/9, the chord of the study in Geneva, played softly"""
    x = np.zeros(int(3.0 * SR))
    for i, (f, g) in enumerate([(130.81, .8), (261.63, .9), (329.63, .8), (392.0, .8), (440.0, .75), (587.33, .85)]): put(x, key(f, 2.9, g), .012 * i)
    return edge(low(x, 3600), .002, .9)
def glow():
    """the golden ring: an open fifth that swells and goes"""
    t = T(3.0); x = sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t / d) for f, a, d, p in [(293.66, .5, 1.3, 0), (440, .45, 1.1, .4), (587.33, .6, .9, 1), (880, .32, .7, 2), (1174.7, .18, .5, .7), (1762, .07, .35, 1.7)]); a = band(noise(len(t)), 3000, 8000); return edge(x * (1 - np.exp(-t / .07)) * (1 + .05 * np.sin(2 * np.pi * 4.2 * t)) + .02 * a / a.std() * .3 * np.exp(-t / .5), .02, .9)
def splat(k):
    """a ripe tomato: a soft knock, then wet drops"""
    t = T(.42); x = np.sin(2 * np.pi * np.cumsum(70 + 150 * np.exp(-t / .02)) / SR) * np.exp(-t / .045); w = band(noise(len(t)), 500, 3200); x += .7 * w / np.abs(w).max() * np.exp(-t / .05)
    for i in range(5):
        n = int(rng.uniform(.02, .045) * SR); u = np.arange(n) / SR; f = rng.uniform(500, 1100) * k; put(x, np.sin(2 * np.pi * np.cumsum(f * (1 + 9 * u)) / SR) * np.sin(np.pi * np.arange(n) / n), .05 + i * .055 * rng.uniform(.7, 1.3), .32 * .8 ** i)
    return x


FS = lambda id, title, who: ("cc0", f'"{title}" by {who}, CC0, https://freesound.org/people/{who}/sounds/{id}'); OWN = ("own", "made for this channel with episodes/ep-011-sleep/build_r1/make_sfx.py")
S = {
    "sleep_breath": ([breath(1.15, 3.0, 4.6, 7.0), breath(9.5, 11.5, 13.1, 15.4)], FS(554074, "breathingsleeping.wav", "?"), .5),
    "crickets": ([crickets()], FS(210540, "crickets.wav", "Sclolex"), .4),
    "dog_bark": ([dog("dog_a.mp3", .04, .46), dog("dog_b.mp3", .68, 1.12)], ("cc0", '"Single Dog Bark (King Charles Spaniel)" by JovianSounds, CC0, https://freesound.org/people/JovianSounds/sounds/502655; "single bark - small to medium dog" by haulaway, CC0, https://freesound.org/people/haulaway/sounds/630648'), .5),
    "alarm_ring": ([alarm()], FS(536774, "Ring.ogg", "egomassive"), .5),
    "lamp_click": ([lamp()], FS(440499, "Light Switch Turn Off Sound", "ChrisTutorials"), .5),
    "bowling": ([bowling()], FS(514385, "Bowling Strike", "?"), .7),
    "thunder": ([thunder()], FS(559804, "Booming Thunder in Distance", "?"), .8),
    "whale_call": ([whale(1.2, 5.0), whale(5.4, 9.3)], FS(171945, "LowWhalesong.wav", "RebekahDay"), .6),
    "pens_calm": ([calm()], OWN, .35), "pens_wild": ([wild()], OWN, .5), "pens_slow": ([slow()], OWN, .45),
    "piano_chord": ([chord()], OWN, .6), "glow": ([glow()], OWN, .5), "splat": ([splat(1), splat(1.25)], OWN, .6),
}
WHO = {554074: None, 514385: None, 559804: None}
if __name__ == "__main__":
    who = json.loads((RAW / "who.json").read_text(encoding="utf-8")); out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SFX; out.mkdir(parents=True, exist_ok=True); rows = {}
    for name, (xs, (lic, cred), lvl) in S.items():
        for k, v in who.items():
            if f"/sounds/{k}" in cred: cred = cred.replace("by ?,", f"by {v},").replace("/people/?/", f"/people/{v}/")
        assert "?" not in cred, cred; rows[name] = []
        for i, x in enumerate(xs, 1):
            x = x - x.mean(); x = x / np.abs(x).max() * lvl; f = f"{name}_{i}.wav"; sf.write(out / f, wide(x), SR, subtype="PCM_16"); w = int(.05 * SR); r = np.sqrt(np.convolve(x * x, np.ones(w) / w, "same").max()); print(f"{f:20s} {len(x) / SR:5.2f} s  peak {20 * np.log10(lvl):5.1f}  loudest 50 ms {20 * np.log10(r):5.1f} dB"); rows[name].append({"file": f, "duration": round(len(x) / SR, 3), "license": lic, "title": name.replace("_", " "), "credit": cred})
    if out == SFX:  # the list is shared: read it again right before writing, put only these rows in
        NL = chr(10); p = SFX / "manifest.json"; raw = p.read_bytes().decode("utf-8"); crlf = chr(13) + NL in raw[:200]; flat = raw.replace(chr(13), ""); m = json.loads(flat); m.update(rows); ind = len(flat[2:40]) - len(flat[2:40].lstrip(" ")); q = p.with_suffix(".tmp11")
        q.write_text(json.dumps(m, indent=ind, ensure_ascii=False) + (NL if flat.endswith(NL) else ""), encoding="utf-8", newline=chr(13) + NL if crlf else NL); os.replace(q, p); print("manifest:", len(m), "names, indent", ind)
