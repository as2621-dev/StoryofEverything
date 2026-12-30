"""The channel intro's music: the six notes of "Page One" (score/pieces.py), played once by our own band, 4.4 s. Written for the picture in c0/intro.js: B4, the leap, is the block on the compass; A4 is the name.
  uv run --no-project --python 3.12 --with numpy --with scipy --with soundfile --with soxr --with pyloudnorm python -X utf8 score_intro.py out.wav"""
import pathlib, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
R = pathlib.Path(__file__).resolve().parents[3]; sys.path[:0] = [str(R / "tools"), str(R / "score")]
import score_band as B
from pieces import p
BPM, T0, LEN = 96, .10, 5.6; beat = lambda b: T0 + b * 60 / BPM  # A3 .10, D4 .41, E4 .73, F#4 1.35, B4 1.66, A4 2.60
TUNE = [(0, .5, "A3", .50), (.5, .5, "D4", .56), (1, 1, "E4", .62), (2, .5, "F#4", .60), (2.5, 1.5, "B4", .84), (4, 3.2, "A4", .70)]
n = []
for b, l, k, v in TUNE:
    n.append((b, l, p(k), v, "felt", "melody", {"rel": 1.4, "ring": b >= 2.5})); n.append((b, l, p(k) + 12, v * .62, "glock", "melody", {"ring": True}))
    if b >= 1: n.append((b, l, p(k) + 12, v * .5, "vibes", "melody", {"ring": True}))
low = lambda b, l, ch, v: [(b, l, p(k), v, "felt", "bed", {"rel": 1.4, "late": .02 * i, "ring": True}) for i, k in enumerate(ch.split())]
n += low(1, 1.5, "D2 A2 D3", .42) + low(2.5, 1.5, "G2 D3 G3", .55) + low(4, 3, "D2 A2 D3 F#3", .50)
for b, l, ch, sw in ((1, 1.5, "D3 F#3 A3", (.15, .7, 1)), (2.5, 1.5, "G2 D3 B3 G4", (.8, 1, .9)), (4, 2.6, "D3 A3 D4 F#4", (.95, .8, .0))):  # strings: they lift the leap and settle
    for i, k in enumerate(ch.split()): n.append((b, l + .1, p(k), .40, "vc" if p(k) < p("G3") else "va" if p(k) < p("D4") else "vn", "bed", {"swell": sw}))
n += [(2.5 + i * .25, 1, p(k), .42 + .03 * i, "harp", "rhythm", {"ring": True}) for i, k in enumerate("G4 B4 D5 G5 B5 D6".split())] + [(4, 2, p("D6"), .5, "harp", "rhythm", {"ring": True}), (4.06, 2, p("A5"), .42, "harp", "rhythm", {"ring": True})]
n += [(b, .4, p(k), .5, "marimba", "rhythm", {}) for b, k in ((1, "D4"), (1.5, "A4"), (2, "D5"))] + [(b, 1, p(k), .62, "bass_pz", "bed", {"ring": True}) for b, k in ((1, "D2"), (2.5, "G2"), (4, "D2"))] + [(2.5, 1, None, .62, "frame", "rhythm", {}), (4, 1, None, .4, "bdrum", "rhythm", {})]
x = sum(B.perform(n, beat, seed=5, tail=2.4, rubato=0, lilt=0).values()); a = int(B.PRE * B.SR); x = x[a:a + int(LEN * B.SR)]; f = int(1.3 * B.SR); x = x.copy(); x[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))[:, None]
x *= 10 ** ((-17.5 - pyln.Meter(B.SR).integrated_loudness(x[:int(4.4 * B.SR)])) / 20); pk = np.abs(x).max(); x = x if pk < .8 else np.tanh(x / .8) * .8
sf.write(sys.argv[1], x, B.SR, subtype="PCM_24"); e = np.sqrt(np.convolve((x ** 2).mean(1), np.ones(480) / 480, "same")); print("peak", round(float(np.abs(x).max()), 2), "loudness", round(pyln.Meter(B.SR).integrated_loudness(x), 1)); print("level every .1 s:", [round(20 * np.log10(e[int(t * B.SR)] + 1e-6)) for t in np.arange(.02, LEN, .1)])
