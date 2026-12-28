"""The sound of shots 6 to 10 (start of chapter one), cut v3: new effects join the ones of cut v2, nothing goes out; three of shot 9 move to their new pictures.
  uv run --no-project --with numpy --with scipy --with soundfile --with pyloudnorm --with soxr python -X utf8 sound_c1.py
First proof: the old effects, made again, have to be the old stem. Writes c1/mix.wav: 0 s = the start of the part = 59.30 s of the film"""
import pathlib, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
R = pathlib.Path(__file__).resolve().parent; REPO = R.parents[2]; V2 = pathlib.Path(r"E:/Youtube/Story of Everything/episodes/ep-006-gps/final_v2")
sys.path.insert(0, str(REPO / "tools")); sys.path.insert(0, str(R))
from score_mix import SR, gain, load, lufs, loud, smooth
from lib6 import FPS, MAN, PLAN, TRIM, w
from plan6 import SFX, at
OFF = next(c["start_frame"] for c in PLAN if c["id"] == "c1") / FPS; W0, W1 = 52, 116; N = (W1 - W0) * SR; D = V2.parents[2] / "assets" / "sfx"; part = lambda f: sf.read(f, start=W0 * SR, frames=N, dtype="float64")[0]
mix, music, sfx, voice = (part(V2 / p) for p in ("mix/mix.wav", "mix/music.wav", "mix/sfx.wav", "ep/audio/narration.wav")); voice = voice if voice.ndim == 2 else np.repeat(voice[:, None], 2, 1); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)

def foot(k):  # a bare foot on a wooden deck, made in code: a soft heel, the ball of the foot, a little of the board
    r = np.random.default_rng(80 + k); t = np.arange(int(.22 * SR)) / SR; y = np.zeros(len(t))
    for t0, a, lo, hi, dec in ((0, 1, 60, 260, .026), (.066 + .005 * (k % 2), .5, 120, 620, .018)):
        n = sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), r.standard_normal(len(t))); u = t - t0; y += a * n / np.abs(n).max() * np.where(u > 0, (1 - np.exp(-np.maximum(u, 0) / .002)) * np.exp(-np.maximum(u, 0) / dec), 0)
    f = 148 + 9 * (k % 3); y += .22 * np.sin(2 * np.pi * f * t) * np.exp(-t / .045); return np.repeat((y / np.abs(y).max())[:, None], 2, 1)
trim = lambda x: x[np.where(np.abs(x).max(1) > 3e-4)[0][0]:np.where(np.abs(x).max(1) > 3e-4)[0][-1] + 1]
def effects(L):  # as in tools/score_mix.py; film time; the turn of a sound with several recordings counts from the start of the film
    out, turn = np.zeros((N, 2)), {}
    def add(y, t): t -= W0; a = int(max(0, t) * SR); y = y[int(max(0, -t) * SR):][:max(0, N - a)]; out[a:a + len(y)] += y
    for q in sorted(L, key=lambda q: q[0]):
        T, nm, g = q[0], q[1], q[2] + TRIM.get(q[1], 0); k = turn.get(nm, 0); turn[nm] = k + 1
        if T > W1 or T + (q[4] if len(q) > 4 else 8) < W0: continue
        x = foot(k) if nm == "foot" else trim(load(D / MAN[nm][k % len(MAN[nm])]["file"]))
        if len(q) > 4:
            dur = q[4]; y = gain(x, -19 - lufs(x))[:int(dur * SR)].copy(); fd = min(int(.6 * SR), len(y) // 3); y[:fd] *= np.linspace(0, 1, fd)[:, None]; y[-fd:] *= np.linspace(1, 0, fd)[:, None]; add(gain(y, -13 + g), T)
        else: y = gain(x, -1 - 20 * np.log10(np.abs(x).max() + 1e-9) - 14 + g); add(y, T + 1 / 30 - np.argmax(np.abs(y[:int(1.5 * SR)]).max(1)) / SR)
    return out
OLD = list(SFX["c0"]) + [(q[0] + OFF,) + tuple(q[1:]) for q in SFX["c1"]]
e0 = effects(OLD); a, b = int((OFF - W0 + 16.5) * SR), int((88.4 - W0) * SR)  # from 16.5 s on: before that the low hit of the chapter turn still rings, which is not in the list
g = float((e0[a:b] * sfx[a:b]).sum() / (e0[a:b] ** 2).sum())
print(f"gain of the film {20 * np.log10(g):+.2f} dB; old effects made again: {db(sfx[a:b] - g * e0[a:b]):.1f} dB of difference, against {db(sfx[a:b]):.1f} dB of effects")

A, t0, t1 = at("c1", "pole"), at("c1", "pole") + .12, w(6, "a sailor") + .1; V = 3 / (t1 - t0 - (.35 + .5) / 2)  # pole.js: three steps, a foot comes down at every whole phase
NEW = [(.75, "waves", -13, "the sea under the card", 3.1), (w(5, "the star") + .3, "glass_clink", -17, "the star flares")] + [(t, "foot", -5 - (k == 2) * 2, "a bare foot on the deck") for k, t in enumerate((t0 + .175 + 1 / V, t0 + .175 + 2 / V, t1 - .1))] + \
      [(w(6, "had the sky"), "ui_whoosh_short", -13, "he looks up"), (w(6, "the sky") + .1, "glass_clink", -19, "the sky lights up"), (w(6, "pole star") + .35, "glass_clink", -16, "the Pole Star flares")]
tE, tWe, tSay = w(7, "east"), w(7, "west"), w(7, "say"); NEW += [(tE + .22, "ui_click_soft", -15, "Europe"), (tWe + .22, "ui_click_soft", -15, "America"), (w(7, "much") + .05, "ui_whoosh_short", -17, "here, or here, or here"), (w(7, "harder"), "thud", -14, "the question mark"), (w(7, "a ship near europe"), "ui_whoosh_short", -17, "the coast of Europe")]
MOVE = {"east": tE, "west": tWe, "a ship": tSay - .32}; MOVED = [(MOVE[q[3]] + OFF,) + tuple(q[1:]) if OFF + 29 < q[0] < OFF + 35 and q[3] in MOVE else q for q in OLD]
turns = lambda L: {n: [q[3] for q in sorted(L, key=lambda q: q[0]) if q[1] == n] for n in {q[1] for q in L}}; assert sum(a != b for a, b in zip(OLD, MOVED)) == 3 and turns(OLD) == turns(MOVED), "each sound has to keep its place in the turn of its recordings"
def limit(x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.85:attack=1:release=50:level=false", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout; return np.frombuffer(p, np.float32).reshape(-1, 2).astype(float)
m0 = limit(g * voice + music + sfx); n = min(len(m0), N) - SR; lag = max(range(-300, 301), key=lambda s: (m0[SR + s:9 * SR + s, 0] * mix[SR:9 * SR, 0]).sum()); m0 = m0[max(0, lag):]; n = min(n, len(m0)); print(f"old mix made again: {db(m0[SR:n] - mix[SR:n]):.1f} dB of difference, against {db(mix[SR:n]):.1f} dB of film; shift {lag} samples")
e1 = effects([(q[0] + OFF,) + tuple(q[1:]) for q in NEW]) + effects(MOVED) - e0; s1 = sfx + g * e1; duck = lambda s, m: 10 ** (-smooth(np.clip(loud(s) - loud(m), 0, 4), .3) / 20)[:, None]; raw = music.copy()
for _ in range(25): raw = music / duck(sfx, raw)
print(f"music without the old giving way, made again: {db(raw * duck(sfx, raw) - music):.1f} dB of difference"); u1 = raw * duck(s1, raw); new = limit(g * voice + u1 + s1)[max(0, lag):]; new = np.pad(new, ((0, max(0, N - len(new))), (0, 0)))[:N]
c, d = int((OFF - W0) * SR), int((OFF - W0 + 55) * SR); sec = lambda x, p, q: x[int((OFF - W0 + p) * SR):int((OFF - W0 + q) * SR)]
print(f"peak {20 * np.log10(np.abs(new[c:d]).max()):.2f} dBFS; voice against the rest: " + ", ".join(f"{p}-{q} s {db(g * sec(voice, p, q)) - db(sec(u1 + s1, p, q)):.1f} dB (was {db(g * sec(voice, p, q)) - db(sec(music + sfx, p, q)):.1f})" for p, q in ((0, 3.42), (3.42, 14.5), (14.5, 29), (29.12, 47.9), (47.9, 54.7))) + f"; shot 8 against cut v2: {db(sec(new - mix, 15.5, 29)):.1f} dB of difference")
for q in NEW:
    i = int((q[0] + OFF - W0) * SR); f = slice(max(0, i - 960), i + int(.18 * SR)); top = lambda x: 20 * np.log10(np.sqrt((x[f][: len(x[f]) // 480 * 480] ** 2).mean(1).reshape(-1, 480).mean(1).max()) + 1e-6); print(f"{q[0]:5.2f} {q[3]:24s} effect {top(g * e1):6.1f}  music {top(u1):6.1f}  voice {top(g * voice):6.1f} dB")
sf.write(R / "c1" / "mix.wav", new[c:d].astype(np.float32), SR, subtype="PCM_24"); print("c1/mix.wav", round((d - c) / SR, 2), "s")
