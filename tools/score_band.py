#!/usr/bin/env python3
"""The band: plays written notes on recorded acoustic instruments (public-domain samples) in one shared room.

Every piece in score/pieces.py is performed by this module, so all music of the channel has the same players and the
same room. Samples: assets/music/instruments/{vsco2ce,vcsl} (both CC0-1.0, github.com/sgossner). They are git-ignored;
score/README.md says how to fetch them. First use measures every sample (pitch, loudness, attack) into index.json.

A note is a tuple  (beat, length_in_beats, midi, velocity 0-1, instrument, stem, options)
  stem     "bed" | "rhythm" | "melody" (the mixer moves the melody back while the narrator speaks)
  options  dict: "ring" True = let it ring past its length; "swell" (start, peak, end) level shape for held notes;
           "fade" seconds of fade-in; "rel" seconds to die away; "late" seconds after the beat (rolled chords)
The players are not a grid: they breathe with the phrase (rubato), lean on off-beats (lilt), wander a little together,
leave out or accent a weak note now and then, shape the tune by its contour, and the strings sit at two desks.
"""
import json, pathlib, re
import numpy as np, soundfile as sf, soxr
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, lfilter

SR = 48000
ROOT = pathlib.Path(__file__).resolve().parents[1]
LIB = ROOT / "assets" / "music" / "instruments"
STEMS = ("bed", "rhythm", "melody")
PRE = .5  # perform() puts beat 0 this many seconds into its arrays, so bows can start moving before the beat
_N = {"C": 0, "C#": 1, "DB": 1, "D": 2, "D#": 3, "EB": 3, "E": 4, "F": 5, "F#": 6, "GB": 6, "G": 7, "G#": 8, "AB": 8,
      "A": 9, "A#": 10, "BB": 10, "B": 11}


def midi(name):
    m = re.fullmatch(r"([A-Ga-g][#b]?)(-?\d)", name)
    return _N[m[1].upper()] + 12 * (int(m[2]) + 1)


# ---------------------------------------------------------------- instruments
# dir: folder; oct: semitones to add to the file's note name; layers: soft -> loud file-name tags; kind: ring | sus
# gain: level in the band (dB); rng: dB between velocity 0 and 1; pan -1..1; wid stereo width; send reverb (dB)
# lp/hp/shelf: tone; jit: timing looseness (s); rel: seconds to die away once released
V, C = "vsco2ce/", "vcsl/"
KN = C + "Chordophones/Zithers/Upright Piano, Knight/"
INST = {
    "felt":    dict(dir=KN + "Sustains", oct=12, layers=["_vl1_", "_vl2_"], kind="ring", gain=0, rng=26, pan=-0.05, wid=0.8, send=-8.5, lp=2600, hp=45, jit=0.013, rel=.35),
    "felt_rel": dict(dir=KN + "Releases", oct=12, layers=["_rel_"], kind="ring", gain=-25, rng=20, pan=-0.05, wid=0.8, send=-9, lp=3500, hp=60, jit=.01, rel=.3),
    "harp":    dict(dir=C + "Chordophones/Composite Chordophones/Folk Harp", oct=12, layers=["_v2_", "_v3_"], kind="ring", gain=-3, rng=24, pan=.35, wid=.7, send=-8.5, lp=7000, hp=60, jit=0.009, rel=.9),
    "vibes":   dict(dir=C + "Idiophones/Struck Idiophones/Vibraphone/Soft Mallets", oct=12, layers=["_v1_", "_v2_"], kind="ring", gain=-6, rng=20, pan=.25, wid=.8, send=-8, lp=5000, hp=120, jit=.006, rel=.6),
    "marimba": dict(dir=C + "Idiophones/Struck Idiophones/Marimba", oct=12, layers=["_med_"], kind="ring", gain=-4, rng=22, pan=-.3, wid=.7, send=-6, lp=5200, hp=60, jit=0.015, rel=.5),
    "glock":   dict(dir=C + "Idiophones/Struck Idiophones/Glockenspiel", oct=12, layers=["_soft_", "_medium_"], kind="ring", gain=-16, rng=20, pan=.3, wid=.8, send=-7, lp=9000, hp=300, jit=.006, rel=1.2),
    "stick":   dict(dir=C + "Chordophones/Composite Chordophones/Strumstick/Finger", oct=12, layers=["_vl1_", "_vl2_", "_vl3_"], kind="ring", gain=-5, rng=24, pan=-.22, wid=.8, send=-4.5, lp=2600, hp=90, jit=0.015, rel=.5),
    "rec":     dict(dir=C + "Aerophones/Edge-blown Aerophones/Baroque Tenor Recorder/SusVib", oct=12, layers=[""], kind="sus", gain=-7, rng=16, pan=-.1, wid=.6, send=-5.5, lp=5000, hp=200, jit=.014, rel=.14),
    "bass_pz": dict(dir=V + "Strings/Solo Contrabass/Pizz", oct=12, layers=["_v1_", "_v3_"], kind="ring", gain=-1, rng=18, pan=.08, wid=.5, send=-13, lp=2500, hp=62, jit=0.012, rel=.25),
    "vc_pz":   dict(dir=V + "Strings/Cello Section/pizzT", oct=12, layers=["_v1_", "_v2_"], kind="ring", gain=-2, rng=20, pan=.28, wid=.8, send=-5.5, lp=5000, hp=50, jit=0.015, rel=.4),
    "va_pz":   dict(dir=V + "Strings/Viola Section/pizz", oct=12, layers=["_v2_"], kind="ring", gain=-3, rng=20, pan=.12, wid=.8, send=-5, lp=6000, hp=90, jit=0.017, rel=.4),
    "vn_pz":   dict(dir=V + "Strings/Violin Section/Pizz", oct=12, layers=["_v1_", "_v2_"], kind="ring", gain=-4, rng=20, pan=-.3, wid=.8, send=-5, lp=6500, hp=140, jit=0.017, rel=.4),
    "vc_sp":   dict(dir=V + "Strings/Cello Section/spic", oct=12, layers=["_v1_", "_v2_"], kind="ring", gain=-3, rng=20, pan=.28, wid=.8, send=-9, lp=5000, hp=50, jit=0.011, rel=.2),
    "va_sp":   dict(dir=V + "Strings/Viola Section/spic", oct=12, layers=["_v1_", "_v2_"], kind="ring", gain=-4, rng=20, pan=.12, wid=.8, send=-8.5, lp=5500, hp=90, jit=0.012, rel=.2),
    "bass":    dict(dir=V + "Strings/Solo Contrabass/SusVib", oct=12, layers=["_v1_", "_v3_"], kind="sus", gain=-1, rng=26, pan=.08, wid=.5, send=-13, lp=2200, hp=32, jit=.015, rel=.5),
    "vc":      dict(dir=V + "Strings/Cello Section/susvib", oct=12, layers=["_v1_", "_v3_"], kind="sus", gain=0.5, rng=28, pan=.28, wid=.85, send=-10.5, lp=5200, hp=50, jit=.018, rel=.55),
    "va":      dict(dir=V + "Strings/Viola Section/susvib", oct=12, layers=["_v1_", "_v2_"], kind="sus", gain=-1.5, rng=28, pan=.12, wid=.85, send=-10, lp=5000, hp=90, jit=.020, rel=.6),
    "vn":      dict(dir=V + "Strings/Violin Section/susVib", oct=12, layers=["_v1", "_v2"], kind="sus", gain=-2.5, rng=28, pan=-.3, wid=.85, send=-10, lp=5200, hp=140, jit=.020, rel=.6),
    "vn_tr":   dict(dir=V + "Strings/Violin Section/Trem", oct=12, layers=["_v1", "_v2"], kind="sus", gain=-6, rng=26, pan=-.3, wid=.9, send=-7, lp=4200, hp=160, jit=.02, rel=.6),
    "vc_tr":   dict(dir=V + "Strings/Cello Section/trem", oct=12, layers=["_v1", "_v3"], kind="sus", gain=-3, rng=26, pan=.28, wid=.85, send=-9, lp=3200, hp=45, jit=.02, rel=.6),
    "bsn":     dict(dir=V + "Woodwinds/Bassoon/vib", oct=12, layers=["_v1_", "_v2_"], kind="sus", gain=-4, rng=18, pan=.18, wid=.5, send=-8, lp=3800, hp=50, jit=.011, rel=.16),
    "bsn_st":  dict(dir=V + "Woodwinds/Bassoon/stac", oct=12, layers=["_v1_", "_v2_"], kind="ring", gain=-4, rng=18, pan=.18, wid=.5, send=-6.5, lp=4200, hp=50, jit=0.011, rel=.1),
}
LIVELY = {"vc_pz", "va_pz", "vn_pz", "bass_pz", "vc_sp", "va_sp", "bsn_st", "marimba", "stick"}  # repeated short notes
SHEEN = {"felt": 4, "stick": -3, "bass_pz": 6, "vc_pz": 7, "va_pz": 4, "vn_pz": 2, "vc_sp": 2, "marimba": 7, "vibes": 6, "harp": 3, "bsn": 6}  # dB of presence above 1.8 kHz: fingers, felt and wood
P1, P2 = C + "Idiophones/Struck Idiophones/", C + "Membranophones/Struck Membranophones/"
PERC = {  # name: folder, soft -> loud file tags, level dB, pan, send, low-pass
    "wood":    (P1 + "Woodblock", ["wood_click_pp", "wood_click_mp"], -12, -.35, -9, 6000),
    "shaker":  (P1 + "Shaker, Small", ["Mid_ShakerLowFaster_Down", "Mid_ShakerLowFaster_Up"], -16, .4, -14, 9000),
    "frame":   (P2 + "Frame Drum", ["HDrumL_Hit_v2", "HDrumL_Hit_v3"], -4, .05, -11, 3500),
    "frame_m": (P2 + "Frame Drum", ["HDrumS_HitMuted_v2", "HDrumS_HitMuted_v3"], -9, .15, -11, 5000),
    "bdrum":   (P2 + "Bass Drum 2", ["bassdrum_hit_pp", "bassdrum_hit_mp"], -7, 0, -10, 900),
    "swell2":  (P1 + "Suspended Cymbal 1", ["susCymb1_cresc_2s"], -19, -.2, -8, 7000),
}

# ---------------------------------------------------------------- measuring the samples (once)
_K = [np.array([[1.53512485958697, -2.69169618940638, 1.19839281085285, 1, -1.69065929318241, .73248077421585]]),
      np.array([[1.0, -2.0, 1.0, 1, -1.99004745483398, .99007225036621]])]


def k_db(x):
    y = sosfilt(_K[1], sosfilt(_K[0], x, axis=0), axis=0)
    return 10 * np.log10(np.mean(y ** 2) + 1e-14)


def _tune(y, sr, m):
    """cents between the recorded pitch and midi m (autocorrelation peak within +-80 cents), and its strength"""
    n = min(len(y), int(sr * .7)); y = (y[:n] - y[:n].mean()) * np.hanning(n)
    ac = np.fft.irfft(np.abs(np.fft.rfft(y, 4 * n)) ** 2)[:n]; ac = ac / (ac[0] + 1e-12) / (1 - np.arange(n) / n + 1e-3)
    f = 440 * 2 ** ((m - 69) / 12); lo, hi = max(2, int(sr / (f * 2 ** (.8 / 12)))), int(sr / (f * 2 ** (-.8 / 12))) + 2
    if hi >= n - 1 or hi - lo < 2: return 0.0, 0.0
    # high notes: a lag of a few samples is too coarse, so use the 8th period
    k8 = 8 if sr / f * 8 * 1.05 < n * .5 and sr / f < 200 else 1
    lo, hi = int(lo * k8 if k8 == 1 else sr * k8 / (f * 2 ** (.45 / 12))), int(hi * k8 if k8 == 1 else sr * k8 / (f * 2 ** (-.45 / 12)) + 2)
    k = lo + int(np.argmax(ac[lo:hi])); a, b, c = ac[k - 1], ac[k], ac[k + 1]; d = a - 2 * b + c
    k = max(1.0, k + (.5 * (a - c) / d if d else 0))
    return float(1200 * np.log2(sr * k8 / k / f)), float(b)


def _measure(p, kind, m):
    x, sr = sf.read(p, always_2d=True, dtype="float64"); y = x.mean(1); e = np.abs(y); pk = e.max()
    on = int(np.argmax(e > pk * (.04 if kind == "ring" else .02)))
    if kind == "ring":
        a, b, att = on, on + int(.4 * sr), 0.0
    else:
        w = int(.04 * sr); env = np.sqrt(np.convolve(y ** 2, np.ones(w) / w, "same"))
        ref = np.median(env[on + int(.4 * sr):on + int(1.6 * sr)]); att = float(np.argmax(env[on:] > .7 * ref) / sr)
        a, b = on + int(.3 * sr), on + int(1.6 * sr)
    cents, st = _tune(y[on + int(.04 * sr):], sr, m) if m is not None else (0.0, 0.0)
    if abs(cents) > 70 or st < .3: cents = 0.0  # unreliable reading: trust the file name
    return dict(file=str(p.relative_to(LIB)).replace("\\", "/"), sr=sr, on=round(max(0, on / sr - .002), 4),
                att=round(att, 3), db=round(k_db(x[a:b]), 2), cents=round(cents, 1), dur=round(len(y) / sr - on / sr, 2))


def build_index():
    idx = {}
    for name, s in INST.items():
        d = LIB / s["dir"]; rows = []
        for p in sorted(d.glob("*.wav")):
            m = re.findall(r"(?:^|[_\-])([A-G][#b]?)(-?\d)(?=[_\-]|$)", p.stem)
            if not m: continue
            lay = [i for i, t in enumerate(s["layers"]) if t in p.stem + "_"]
            if not lay: continue
            note = _N[m[0][0].upper()] + 12 * (int(m[0][1]) + 1) + s["oct"]
            r = _measure(p, s["kind"], note); r.update(midi=note, layer=lay[-1]); rows.append(r)
        if not rows: raise SystemExit(f"no samples for {name} in {d}")
        idx[name] = rows
    for name, (d, tags, *_r) in PERC.items():
        idx[name] = [dict(_measure(p, "ring", None), layer=i) for i, t in enumerate(tags) for p in sorted((LIB / d).glob(t + "*.wav"))]
        if not idx[name]: raise SystemExit(f"no samples for {name}")
    (LIB / "index.json").write_text(json.dumps(idx, indent=0))
    return idx


_idx = None
_cache = {}


def index():
    global _idx
    if _idx is None:
        f = LIB / "index.json"; _idx = json.loads(f.read_text()) if f.exists() else build_index()
    return _idx


# ---------------------------------------------------------------- one note
def _raw(r, shift):
    """sample r moved by `shift` semitones (its own tuning error removed), at 48 kHz, 0 dB K-weighted level"""
    key = (r["file"], round(shift, 3))
    if key not in _cache:
        x, sr = sf.read(LIB / r["file"], always_2d=True, dtype="float32")
        x = x[int(r["on"] * sr):][:12 * sr]  # nothing in the score rings longer than 12 s
        x = soxr.resample(x, sr * 2 ** (shift / 12), SR, "HQ") if abs(shift) > 1e-4 or sr != SR else x
        if x.shape[1] == 1: x = np.repeat(x, 2, 1)
        _cache[key] = (x * 10 ** (-r["db"] / 20)).astype(np.float32)
    return _cache[key]


def _dull(r, shift):
    key = (r["file"], round(shift, 3), "dull")
    if key not in _cache:
        _cache[key] = sosfilt(butter(1, 700, fs=SR, output="sos"), _raw(r, shift) + 1e-12, axis=0).astype(np.float32)
    return _cache[key]


class Player:
    """picks samples (nearest pitch, right loudness layer, alternating takes) and shapes each note"""

    def __init__(self, seed):
        self.rng = np.random.default_rng(seed); self.turn = {}

    def pick(self, name, m, vel, desk2=False):
        rows = index()[name]; nl = max(r["layer"] for r in rows) + 1
        lay = min(nl - 1, int(vel * nl * (.78 if name == "felt" else .95))) if m is not None else int(vel > .55) * (nl - 1)
        pool = [r for r in rows if r["layer"] == lay] or rows
        if m is not None:
            near = min(abs(r["midi"] - m) for r in pool); wide = 2.1 if name in LIVELY or desk2 else .01
            pool = [r for r in pool if abs(r["midi"] - m) <= near + wide]
        k = self.turn.get((name, m), self.rng.integers(8)); self.turn[(name, m)] = k + (1 if len(pool) < 4 else int(self.rng.integers(1, 3)))
        return pool[k % len(pool)]

    def note(self, name, m, vel, sec, opt, desk2=False):
        if name in PERC:
            r = self.pick(name, None, vel); x = _raw(r, float(self.rng.uniform(-.15, .15))); g = (vel - 1) * 20
            return x * 10 ** (g / 20), 0.0
        s = INST[name]; r = self.pick(name, m, vel, desk2); x = _raw(r, m - r["midi"] - r["cents"] / 100 + (.07 if desk2 else 0))
        g = 10 ** ((vel - 1) * s["rng"] / 20); rel = opt.get("rel", s["rel"])
        if s["kind"] == "ring":
            dark = float(np.clip(.45 - .8 * vel + self.rng.normal(0, .07), 0, .4))
            if name != "glock": x = x * (1 - dark) + _dull(r, m - r["midi"] - r["cents"] / 100) * dark
            sec *= float(self.rng.uniform(.88, 1.1)); n = len(x) if opt.get("ring") else min(len(x), int((sec + rel * 3) * SR)); y = x[:n].copy()
            if not opt.get("ring"):
                a = int(sec * SR)
                if a < n: y[a:] *= np.exp(-np.arange(n - a) / (rel * SR / 2.3))[:, None]
            f = min(int(.25 * SR), len(y)); y[-f:] *= np.linspace(1, 0, f)[:, None]
            if name == "felt": y[:240] *= np.sin(np.linspace(.25, np.pi / 2, 240))[:, None]  # felt over the strings: 5 ms softer hammer
            return y * g, 0.0
        # held notes: start early by the bow/breath attack so the note SOUNDS on the beat; re-bow when it outlasts the take
        early = min(r["att"], .22); need = int((sec + early + rel * 2.5) * SR); y = x[int(max(0, r["att"] - early) * SR):]
        while len(y) < need:
            xf = int(.5 * SR); t = np.linspace(0, np.pi / 2, xf)[:, None]; b = x[int(.3 * SR):]
            y = np.concatenate([y[:-xf], y[-xf:] * np.cos(t) + b[:xf] * np.sin(t), b[xf:]])
        y = y[:need].copy(); a0, pk, a1 = opt.get("swell", (.85, 1.0, .8)); k = int((sec + early) * SR)
        c = np.interp(np.arange(k), [0, k * .5, k], [a0, pk, a1]); env = np.empty(need); env[:k] = c
        env[k:] = a1 * np.exp(-np.arange(need - k) / (rel * SR / 2.3)); fi = int(opt.get("fade", .03) * SR)
        env[:fi] *= np.sin(np.linspace(0, np.pi / 2, fi)); env[-480:] *= np.linspace(1, 0, 480)
        return y * (env * g)[:, None], early


# ---------------------------------------------------------------- the room and the desk
def _room():
    """a small wooden hall, 1.5 s: early reflections, then a tail whose highs die faster than its lows"""
    rng = np.random.default_rng(7); n = int(2.6 * SR); ir = np.zeros((n, 2)); t = np.arange(n) / SR
    bands = [(20, 200, 1.75), (200, 500, 1.6), (500, 1200, 1.45), (1200, 2500, 1.2), (2500, 5000, .9), (5000, 11000, .55)]
    for lo, hi, rt in bands:
        nz = sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), rng.standard_normal((n, 2)), axis=0)
        ir += nz / nz.std() * (np.exp(-6.91 * t / rt) * (1 - np.exp(-t / .02)))[:, None] * np.sqrt(hi - lo) ** .35
    ir[:int(.018 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)); er = np.zeros((n, 2))
    for k in range(14):
        a = int((.009 + .062 * (k / 14) ** 1.2 + rng.uniform(0, .004)) * SR); g = .5 * np.exp(-k / 6)
        pan = rng.uniform(.25, .75); er[a, 0] += g * np.cos(pan * np.pi / 2); er[a, 1] += g * np.sin(pan * np.pi / 2)
    er = sosfilt(butter(1, 5500, fs=SR, output="sos"), er, axis=0)
    return (ir + .55 * er).astype(np.float32)


_ir = None


def desk(name, x):
    """one instrument's channel: tone, width, place on the stage. returns (dry, to_room)"""
    if name in PERC:
        d, tags, gain, pan, send, lp = PERC[name]; wid, hp = .8, 30
    else:
        s = INST[name]; gain, pan, send, lp, hp, wid = (s[k] for k in ("gain", "pan", "send", "lp", "hp", "wid"))
    x = sosfilt(np.vstack([butter(1, hp, "high", fs=SR, output="sos"), butter(1, min(16000, lp * 2), fs=SR, output="sos")]), x + 1e-12, axis=0)  # 1e-12: filters crawl on exact silence
    if name in SHEEN: x = x + (10 ** (SHEEN[name] / 20) - 1) * sosfilt(butter(1, 1800, "high", fs=SR, output="sos"), x, axis=0)
    for names, lo, hi, cut in ((("vc", "bass", "bsn"), 170, 380, .35), (("vc_sp", "vc_tr"), 150, 330, .5), (("va",), 230, 420, .25), (("vn",), 2200, 4200, .3)):
        if name in names: x = x - cut * sosfilt(butter(1, [lo, hi], "band", fs=SR, output="sos"), x, axis=0)  # mud, nose
    mid, side = x.mean(1), (x[:, 0] - x[:, 1]) / 2 * wid; th = (pan + 1) * np.pi / 4
    y = np.stack([(mid + side) * np.cos(th), (mid - side) * np.sin(th)], 1) * np.sqrt(2) * 10 ** (gain / 20)
    return y, y * 10 ** (send / 20)


def perform(notes, beat_time, seed=1, tail=3.5, rubato=.02, lilt=.03):
    """notes -> {stem: stereo array at 48 kHz}, beat 0 at PRE seconds; beat_time maps beats to seconds. rubato: how much the
    tempo breathes within a 4-bar phrase (.02 = 2 %; the first and last beat stay in place); lilt: off-beats late by this
    share of a beat. Level: roughly -23 LUFS, unmastered."""
    global _ir
    if _ir is None: _ir = _room()
    pl = Player(seed); rng = pl.rng; bus, drift, tune = {}, {}, {}; last = max(n[0] for n in notes); w16 = 2 * np.pi / 16

    def when(b):
        hold = np.clip(min(b, last - b) / 4, 0, 1)
        return beat_time(b) + (beat_time(1) - beat_time(0)) * hold * rubato / w16 * (np.sin(-6 * w16) - np.sin((b - 6) * w16))

    def put(name, stem, y, t, swap=False):
        a = int(max(0, t + PRE) * SR); y = y[:max(0, N - a)]; b = bus.setdefault((name, stem), np.zeros((N, 2), np.float32)); b[a:a + len(y)] += y[:, ::-1] if swap else y

    N = int((PRE + max(when(n[0] + n[1]) for n in notes) + tail + 1) * SR); beat = beat_time(1) - beat_time(0)
    for b, length, m, vel, name, stem, opt in sorted(notes, key=lambda n: (n[0], n[2] or 0)):
        weak = round(b % 4, 2) not in (0.0, 2.0); tail_note = b > last - 5
        if name in LIVELY and stem != "melody" and weak and name != "bass_pz" and not tail_note and rng.random() < .07: continue  # a breath
        t0, t1 = when(b), when(b + length); jit = INST[name]["jit"] if name in INST else .005
        drift[name] = .7 * drift.get(name, 0) + .7 * rng.normal(0, jit)  # players wander together, not note by note
        ph = (b % 16) / 16; arc = .9 + .18 * np.sin(np.pi * min(1, ph * 1.15)); own = rng.uniform(0, jit * .8) + (lilt * beat if round(b % 1, 2) == .5 else lilt * beat * .5 if b % .5 else 0)
        if stem == "melody" and m is not None:  # the tune rises and falls with its own line, a hair ahead of the band
            mid = tune.get(name, m); tune[name] = .8 * mid + .2 * m; w = float(np.clip(1 + .03 * (m - mid), .74, 1.22)); own -= .012
        else:
            mid = tune.get((name, 0), m or 0); tune[name, 0] = .85 * mid + .15 * (m or 0); lift = float(np.clip(1 + .012 * ((m or 0) - mid), .85, 1.15)) if INST.get(name, {}).get("kind") == "ring" else 1
            w = lift * {0.0: 1.08, 2.0: 1.0, 1.0: .92, 3.0: .95}.get(round(b % 4, 2), .84) * (1.22 if weak and rng.random() < .08 else 1)  # strong and weak beats
        v = float(np.clip(vel * arc * w * (1 + rng.normal(0, .13 if name in LIVELY else .07)), .05, 1)); y, early = pl.note(name, m, v, max(.05, t1 - t0), opt)
        t = t0 + drift[name] + own - early + opt.get("late", 0)
        if name in ("vc", "va", "vn") and stem == "bed":  # second desk: another take, a touch late, sitting on the other side
            put(name, stem, y * .8, t); y2, e2 = pl.note(name, m, v * .95, max(.05, t1 - t0), opt, desk2=True); put(name, stem, y2 * .62, t + early - e2 + rng.uniform(.012, .035), swap=True)
        else: put(name, stem, y, t)
        if name == "felt" and not opt.get("ring"): put("felt_rel", stem, pl.note("felt_rel", m, .5 + .4 * v, .3, {})[0], t1 + drift[name] + .02)  # the key comes up
    out = {s: np.zeros((N, 2), np.float32) for s in STEMS}; wet = {s: np.zeros((N, 2), np.float32) for s in STEMS}
    for (name, stem), x in bus.items():
        d, w = desk(name, x); out[stem] += d.astype(np.float32); wet[stem] += w.astype(np.float32)
    for s in STEMS:
        if wet[s].any():
            r = np.stack([fftconvolve(wet[s][:, c], _ir[:, c])[:N] for c in (0, 1)], 1); out[s] += r.astype(np.float32)
        out[s] += ((.35 if s == "rhythm" else 1.0) * sosfilt(butter(1, 5000, "high", fs=SR, output="sos"), out[s] + 1e-12, axis=0)).astype(np.float32)  # a little air
        f = int(1.0 * SR); out[s][-f:] *= np.cos(np.linspace(0, np.pi / 2, f))[:, None]
        out[s] *= 10 ** (-23 / 20)
    return out


if __name__ == "__main__":  # python tools/score_band.py -> (re)measure the samples and print a summary
    for k, rows in build_index().items():
        print(f"{k:8s} {len(rows):3d} samples  level {min(r['db'] for r in rows):6.1f}..{max(r['db'] for r in rows):6.1f} dB  "
              f"tuning {min(r['cents'] for r in rows):5.1f}..{max(r['cents'] for r in rows):5.1f} cents  attack max {max(r['att'] for r in rows):.2f} s")
