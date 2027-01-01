#!/usr/bin/env python3
"""The sounds of "The Helicopter" that the channel did not have: rotors of every kind, the bat's paper blades, an old engine, a drone, the hum on Mars, a telephone, torn paper, a bicycle chain, a pump.
All made here in code (licence "own"). They stay in this episode: build_r1/sfx8/*.wav and manifest.json; assets/sfx is not touched (mix.py puts both lists together).

  uv run --no-project --with numpy --with scipy --with soundfile python -X utf8 make_sfx.py
"""
import json, pathlib
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR, OUT = 48000, pathlib.Path(__file__).resolve().parent / "sfx8"; OUT.mkdir(exist_ok=True); rng = np.random.default_rng(1907); TAU = 2 * np.pi
low = lambda x, f, n=2: sosfilt(butter(n, f, "low", fs=SR, output="sos"), x); high = lambda x, f, n=2: sosfilt(butter(n, f, "high", fs=SR, output="sos"), x)
noise = lambda n, a, b: (lambda y: y / (np.abs(y).max() + 1e-9))(high(low(rng.standard_normal(n), b), a)); T = lambda sec: np.arange(int(sec * SR)) / SR
wide = lambda x, w=.22: np.stack([x * (1 - w) + np.roll(x, 31) * w, x * w + np.roll(x, 31) * (1 - w)], 1)


def drift(n, hz, amount):
    """a slow, uneven change around 1"""
    k = max(4, int(n / SR * hz) + 3); return 1 + amount * np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.uniform(-1, 1, k))


def beats(sec, rate, shape, wob=.03):
    """the pulse of the blades: one bump for each blade that passes; shape = how sharp"""
    n = int(sec * SR); ph = np.cumsum(rate * drift(n, .8, wob)) / SR; u = ph % 1; return np.exp(-((u - .28) / shape) ** 2) + .35 * np.exp(-((u - .62) / (shape * 1.5)) ** 2), ph


def rotor(sec, rate, sharp=.11, body=(55, 420), air=(300, 1900), air_g=.35, tone=0, tone_g=0.0, whine=0, whine_g=0.0):
    """a helicopter a little way off: thump and swish of each blade; below it the engine"""
    n = int(sec * SR); t = T(sec); e, ph = beats(sec, rate, sharp); x = noise(n, *body) * e + air_g * noise(n, *air) * (.25 + .75 * np.roll(e, int(.02 * SR)))
    x = .75 * x + .22 * np.sin(TAU * 62 * t + .8 * np.sin(TAU * ph)) * e
    if tone: f = tone * drift(n, .6, .012); p = TAU * np.cumsum(f) / SR; x += tone_g * high(low(sum(np.sin(k * p + k * k) / k ** .45 for k in range(1, 22)), 1500), 70) * (.8 + .2 * e)
    if whine: p = TAU * np.cumsum(whine * drift(n, .4, .004)) / SR; x += whine_g * (np.sin(p) + .4 * np.sin(2.01 * p)) * (.85 + .15 * e)
    return low(x, 3800)


def engine_old(sec, start=True):
    """a small engine of 1909: it coughs, then it runs, putt-putt-putt"""
    n = int(sec * SR); x = np.zeros(n); at = .03; gaps = [.22, .17, .20, .13, .10] if start else []
    def put(t0, g):
        m = int(.09 * SR); i = int(t0 * SR); tt = np.arange(m) / SR; y = (.6 * np.sin(TAU * 96 * tt * (1 - .8 * tt)) + .5 * np.sin(TAU * 410 * tt) * np.exp(-tt / .01) + 1.1 * noise(m, 260, 2600)) * np.exp(-tt / .016); k = min(m, n - i)
        if k > 0: x[i:i + k] += g * y[:k]
    for g in gaps: put(at, rng.uniform(.75, 1)); at += g
    while at < sec: put(at, rng.uniform(.7, 1)); at += 1 / (17.5 if start else 21) * rng.uniform(.93, 1.07)
    return low(x, 3000) * np.clip((sec - np.arange(n) / SR) / .3, 0, 1)


def hum(sec, freqs, parts, top, wob=.006, am=0.0):
    """motors that hum together, each a little off the other"""
    n = int(sec * SR); x = np.zeros(n)
    for f in freqs: p = TAU * np.cumsum(f * drift(n, 1.7, wob)) / SR + rng.uniform(0, 6); x += sum(np.sin(k * p + k * 1.3) / k ** parts for k in range(1, 12)) * drift(n, 2.1, .12)
    x = x / np.abs(x).max() + .10 * noise(n, 500, 3500); return low(x * (1 + am * np.sin(TAU * 7.3 * T(sec))), top)


def flutter(sec, r0, r1, band, soft=.16, creak=0.0):
    """paper blades that turn: a quick light flapping that gets slower"""
    n = int(sec * SR); t = T(sec); r = r0 * (r1 / r0) ** (t / sec); u = (np.cumsum(r) / SR) % 1; e = np.exp(-((u - .3) / soft) ** 2); x = noise(n, *band) * (.12 + e) + .25 * noise(n, 180, 700) * e
    if creak: x += creak * np.sin(TAU * np.cumsum(240 + 30 * np.sin(TAU * 9 * t)) / SR) * e
    return x * np.clip(t / .06, 0, 1) * np.clip((sec - t) / .45, 0, 1)


def tear(sec=.75):
    """a sheet of paper is torn in two"""
    n = int(sec * SR); t = T(sec); g = np.zeros(n); at = .01
    while at < sec - .05: i = int(at * SR); m = int(rng.uniform(.004, .012) * SR); g[i:i + m] += rng.uniform(.4, 1); at += rng.uniform(.004, .013)
    g = low(g, 420); return (noise(n, 900, 9000) * g + .3 * noise(n, 300, 2000) * g) * (.5 + .7 * t / sec) * np.clip((sec - t) / .07, 0, 1)


def telephone(sec=1.7):
    """an old telephone: two small bells, a hammer between them"""
    n = int(sec * SR); x = np.zeros(n); i = 0; at = .02
    while at < 1.0:
        a = int(at * SR); tt = np.arange(n - a) / SR; f = (1180, 1430)[i % 2]; x[a:] += .16 * sum(np.sin(TAU * f * k * tt + k) * np.exp(-tt * d) * g for k, d, g in ((1, 5, 1), (2.41, 9, .5), (4.1, 16, .28))) * (.8 + .4 * rng.random()); at += .047; i += 1
    return x * np.clip((sec - T(sec)) / .4, 0, 1)


def chain(sec=3.0, rate=15):
    """pedals and a bicycle chain: small clicks and a soft purr"""
    n = int(sec * SR); x = .10 * noise(n, 700, 3200) * (.6 + .4 * np.sin(TAU * 1.7 * T(sec))); at = .02
    while at < sec - .04:
        i = int(at * SR); m = int(.02 * SR); tt = np.arange(m) / SR; k = min(m, n - i); x[i:i + k] += (rng.uniform(.35, .75) * (np.sin(TAU * 2450 * tt) + .6 * np.sin(TAU * 3720 * tt + 1) + .5 * noise(m, 1500, 6000)) * np.exp(-tt / .0032))[:k]; at += 1 / rate * rng.uniform(.9, 1.1)
    return x


def pump(sec=5.0):
    """a big pump behind a wall: a steady low motor and the air that leaves, less and less"""
    n = int(sec * SR); t = T(sec); return .8 * hum(sec, [49, 98.6, 147.5], .5, 1400, .003) + .55 * noise(n, 500, 4200) * np.clip(1 - t / sec, 0, 1) ** 1.3 * (.85 + .15 * np.sin(TAU * 3.1 * t))


def jet_pass(sec=3.4):
    """an airliner passes at a distance: only air, no whistle; the bright part comes first, the rumble stays a little longer"""
    n = int(sec * SR); t = T(sec); e = lambda m, w: np.exp(-((t - m) / w) ** 2); return .32 * noise(n, 900, 2600) * e(1.15, .5) + .8 * noise(n, 220, 950) * e(1.35, .7) + 1.0 * noise(n, 55, 260) * e(1.65, .95)


SOUNDS = {
    "rotor_heli": (rotor(6, 12.5, .12, air_g=1.25, whine=980, whine_g=.05), "a helicopter of today, a little way off"),
    "rotor_far": (low(rotor(6, 11.5, .13, air_g=.9), 1100), "a helicopter far away"),
    "rotor_old": (rotor(6, 9.2, .13, air_g=1.2, tone=46, tone_g=.42), "the first helicopters: slow blades and an engine with pistons"),
    "rotor_quiet": (rotor(6, 3.1, .17, body=(90, 380), air=(350, 1900), air_g=1.5), "big slow blades with an electric motor"),
    "rotor_giant": (rotor(6, 1.15, .20, body=(90, 320), air=(300, 1500), air_g=1.7), "giant blades that turn very slowly"),
    "drone_hum": (hum(6, [151, 154.5, 163, 166, 171.5, 178, 183, 187.5], .8, 2600), "a drone with eight motors"),
    "drone_small": (hum(5, [214, 219, 233, 238.5], .7, 3200), "small electric rotors"),
    "mars_whirr": (low(hum(6, [84.6, 85.1], .75, 1300, .004) + .3 * rotor(6, 21, .2, air_g=1.2), 1300), "the blades on Mars: a soft low hum"),
    "toy_whirr": (flutter(2.4, 34, 19, (700, 4200), creak=.05), "the bat: paper blades and a rubber band"),
    "paper_spin": (flutter(2.8, 13, 8, (500, 3000), .2), "a paper screw that turns"),
    "engine_old": (engine_old(4.2), "an old engine starts"),
    "engine_run": (engine_old(4.0, False), "an old engine runs"),
    "paper_tear": (tear(), "a sheet of paper is torn"),
    "telephone": (telephone(), "an old telephone"),
    "bike_chain": (chain(), "pedals and a chain"),
    "vac_pump": (pump(), "a pump takes the air out"),
    "jet_pass": (jet_pass(), "an airliner passes, a little way off")}
man = {}
for name, (x, what) in SOUNDS.items():
    y = wide(x / np.abs(x).max() * .7); f = 240; y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]; p = OUT / f"{name}_1.wav"; sf.write(p, y.astype(np.float32), SR, subtype="PCM_16")
    man[name] = [{"file": str(p).replace("\\", "/"), "duration": round(len(y) / SR, 3), "license": "own", "title": what, "credit": "made for this channel with episodes/ep-008-helicopter/build_r1/make_sfx.py"}]
    s = np.abs(np.fft.rfft(y[:, 0])) ** 2; fr = np.fft.rfftfreq(len(y), 1 / SR); print(f"{name:12s} {len(y) / SR:5.2f} s  rms {20 * np.log10(np.sqrt((y ** 2).mean())):6.1f} dB  centre {int((s * fr).sum() / s.sum())} Hz, above 300 Hz {100 * s[fr > 300].sum() / s.sum():.0f} %")
(OUT / "manifest.json").write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8")
