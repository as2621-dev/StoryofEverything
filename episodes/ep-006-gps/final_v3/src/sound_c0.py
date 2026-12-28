"""The sound of the start (shots 1 to 5), cut v3: the old effects go out of the finished mix of cut v2, the new ones come in, at the times of the words as the voice says them; music and voice stay as they were.
  uv run --no-project --with numpy --with scipy --with soundfile --with pyloudnorm python -X utf8 sound_c0.py [--write]
First proof: the old sound of 0-37 s, made again from the stems, has to be the old mix. Writes c0/mix.wav (0-62 s) and c0/start.json"""
import json, pathlib, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
R = pathlib.Path(__file__).resolve().parent; REPO = R.parents[2]; V2 = pathlib.Path(r"E:/Youtube/Story of Everything/episodes/ep-006-gps/final_v2")
sys.path.insert(0, str(REPO / "tools")); sys.path.insert(0, str(R))
from score_mix import SR, gain, load, lufs, loud, smooth
from lib6 import MAN, TRIM, w
from plan6 import SFX, SFX_OLD, at
D, N = V2.parents[2] / "assets" / "sfx", 62 * SR; part = lambda f: sf.read(f, frames=N, dtype="float64")[0]
mix, music, sfx, voice = (part(V2 / p) for p in ("mix/mix.wav", "mix/music.wav", "mix/sfx.wav", "ep/audio/narration.wav")); voice = voice if voice.ndim == 2 else np.repeat(voice[:, None], 2, 1)

# ---------------------------------------------------------------- the effects, as in tools/score_mix.py
def step(k):  # a rubber sole on the platform, made in code: heel, then toe
    r = np.random.default_rng(60 + k); t = np.arange(int(.16 * SR)) / SR; y = np.zeros(len(t))
    for t0, a, lo, hi, dec in ((0, 1, 90, 420, .020), (.052 + .004 * (k % 2), .55, 160, 900, .016)):
        n = sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), r.standard_normal(len(t))); u = t - t0; y += a * n / np.abs(n).max() * np.where(u > 0, (1 - np.exp(-np.maximum(u, 0) / .0015)) * np.exp(-np.maximum(u, 0) / dec), 0)
    s = sosfilt(butter(2, [1800, 5200], "band", fs=SR, output="sos"), r.standard_normal(len(t))); y += .05 * s / np.abs(s).max() * np.exp(-((t - .045) / .03) ** 2); return np.repeat((y / np.abs(y).max())[:, None], 2, 1)
trim = lambda x: x[np.where(np.abs(x).max(1) > 3e-4)[0][0]:np.where(np.abs(x).max(1) > 3e-4)[0][-1] + 1]
def effects(L):
    out, turn = np.zeros((N, 2)), {}
    def add(y, t): a = int(max(0, t) * SR); y = y[int(max(0, -t) * SR):][:max(0, N - a)]; out[a:a + len(y)] += y
    for q in sorted(L, key=lambda q: q[0]):
        T, nm, g = q[0], q[1], q[2] + TRIM.get(q[1], 0); k = turn.get(nm, 0); turn[nm] = k + 1; x = step(k) if nm == "step" else trim(load(D / MAN[nm][k % len(MAN[nm])]["file"]))
        if len(q) > 4:
            dur = q[4]; y = gain(x, -19 - lufs(x))[:int(dur * SR)].copy(); fd = min(int(.6 * SR), len(y) // 3); y[:fd] *= np.linspace(0, 1, fd)[:, None]; y[-fd:] *= np.linspace(1, 0, fd)[:, None]; add(gain(y, -13 + g), T)
        else: y = gain(x, -1 - 20 * np.log10(np.abs(x).max() + 1e-9) - 14 + g); add(y, T + 1 / 30 - np.argmax(np.abs(y[:int(1.5 * SR)]).max(1)) / SR)
    return out
END = at("c0", "years"); OLD = sorted(SFX_OLD["c0"], key=lambda q: q[0]); KEEP = [q for q in SFX["c0"] if 5 < q[0] < at("c0", "far") - .05 or q[0] > END]  # KEEP: the same sounds as in cut v2
T0, VM = .5, 5 / (2.66 - (.24 + .34) / 2); land = [T0 + .12 + k / VM for k in range(1, 5)] + [T0 + 2.66 - .06]  # arrive.js: a foot comes down at every whole phase
NEW = [(.0, "rumble", -14, "the train stops", .75), (.14, "hiss", -14, "the doors open")] + [(t, "step", -9 - (k < 1) * 2, "a step") for k, t in enumerate(land)] + \
      [(3.62, "paper_rustle", -11, "the hand in the pocket"), (3.98, "ui_whoosh_short", -13, "the phone comes up")]
g_, n_ = w(1, "gps"), w(2, "not one of them"); s_ = w(2, "the satellites")  # far.js: the same words, the same offsets
NEW += [(at("c0", "far") + .05, "ui_whoosh", -15, "that dot, alone"), (w(1, "dot"), "ui_pop", -12, "that dot"), (w(1, "comes") + .3, "ui_whoosh_cinematic", -12, "out to the satellites")] + \
       [(g_ + .02 + k * .1, "glass_clink", -15, "a piece of the dot leaves") for k in range(4)] + [(g_ + 1.0, "ui_pop", -7, "the pieces are the dot"), (w(1, "twelve and a half") - .2, "ui_whoosh_short", -14, "further out"),
        (w(1, "twelve and a half") + .2, "clock_tick", -11, "the miles run", 1.1), (w(1, "miles up"), "stamp", -8, "12,500 miles"), (w(1, "that is about") + .5, "ui_whoosh", -14, "the ruler lies down"), (w(1, "side"), "ui_click_soft", -10, "the other side"), (w(1, "side") + .06, "ui_pop", -15, "its pin"),
        (w(1, "so it is") + .1, "ui_whoosh", -14, "back to you"), (w(1, "easy to think") - .3, "ui_pop", -14, "you"), (w(1, "looking"), "ui_click_soft", -11, "the eyes open"), (w(1, "looking") + .14, "ui_click_soft", -14, "the eyes open"), (w(1, "down at you") + .1, "ui_whoosh_short", -15, "they look at you"),
        (w(2, "not"), "thud", -11, "the eyes shut")] + [(n_ + .1 + k * .17, "ui_click_soft", -15, "no") for k in range(4)] + [(w(2, "your phone") - .15, "ui_whoosh", -11, "down to your phone"), (w(2, "is there"), "ui_pop", -13, "it is there")] + \
       [(s_ + .2 + k * .11, "glass_clink", -20, "the satellites") for k in range(4)] + [(w(2, "only send") + .12, "radio_ping", -11, "they send"), (w(2, "send"), "ui_click_soft", -12, "only send"), (w(2, "only send") + 1.1, "radio_ping", -14, "it arrives"),
        (w(2, "only listens"), "ui_click_soft", -12, "only listens"), (w(2, "listens"), "ui_pop", -8, "and there is the dot"), (w(2, "listens") + .3, "radio_ping", -18, "it listens")]

# ---------------------------------------------------------------- the proof: old effects x gain = the old stem; voice + music + effects, limited = the old mix
e0 = effects(OLD); a, b = 0, int((END - .1) * SR); g = float((e0[a:b] * sfx[a:b]).sum() / (e0[a:b] ** 2).sum()); r = sfx[a:b] - g * e0[a:b]; db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
print(f"gain of the film {20 * np.log10(g):+.2f} dB; old effects made again: {db(r):.1f} dB of difference, against {db(sfx[a:b]):.1f} dB of effects")
def limit(x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.85:attack=1:release=50:level=false", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout; return np.frombuffer(p, np.float32).reshape(-1, 2).astype(float)
m0 = limit(g * voice + music + sfx); n = min(len(m0), N) - SR; lag = max(range(-300, 301), key=lambda s: (m0[SR + s:9 * SR + s, 0] * mix[SR:9 * SR, 0]).sum()); m0 = m0[max(0, lag):]; n = min(n, len(m0)); print(f"old mix made again: {db(m0[:n] - mix[:n]):.1f} dB of difference, against {db(mix[:n]):.1f} dB of film; shift {lag} samples")
# ---------------------------------------------------------------- the new start
e1 = effects(NEW + KEEP); s1 = sfx + g * (e1 - e0); duck = lambda s, m: 10 ** (-smooth(np.clip(loud(s) - loud(m), 0, 4), .3) / 20)[:, None]; raw = music.copy()
for _ in range(25): raw = music / duck(sfx, raw)  # the music before it gave way to the old effects
print(f"music without the old giving way, made again: {db(raw * duck(sfx, raw) - music):.1f} dB of difference"); J = 61.5; far = np.arange(N) / SR > J - .15; u1 = raw * duck(s1, raw); u1[far] = music[far]
new = limit(g * voice + u1 + s1); new = new[max(0, lag):]; new = np.pad(new, ((0, max(0, N - len(new))), (0, 0)))[:N]; c, d = int(J * SR), int((J + .03) * SR); f = np.linspace(0, 1, d - c)[:, None]; out = np.concatenate([new[:c], new[c:d] * (1 - f) + mix[c:d] * f, mix[d:]])
print(f"from {J:.2f} s on the sound is the old mix (difference there before the join {db(new[c:c + SR] - mix[c:c + SR]):.1f} dB, film {db(mix[c:c + SR]):.1f} dB); peak {20 * np.log10(np.abs(out).max()):.2f} dBFS, voice against the rest: " + ", ".join(f"{x}-{y} s {db(g * voice[x * SR:y * SR]) - db((u1 + s1)[x * SR:y * SR]):.1f} dB (was {db(g * voice[x * SR:y * SR]) - db((music + sfx)[x * SR:y * SR]):.1f})" for x, y in ((0, 5), (15, 28), (28, 37))))
for q in NEW:
    i = int(q[0] * SR); f = slice(max(0, i - 960), i + int(.18 * SR)); top = lambda x: 20 * np.log10(np.sqrt((x[f][: len(x[f]) // 480 * 480] ** 2).mean(1).reshape(-1, 480).mean(1).max()) + 1e-6); print(f"{q[0]:5.2f} {q[3]:22s} effect {top(s1):6.1f}  music {top(u1):6.1f}  voice {top(g * voice):6.1f} dB")
sf.write(R / "c0" / "mix.wav", out.astype(np.float32), SR, subtype="PCM_24"); (R / "c0" / "start.json").write_text(json.dumps([list(q[:4]) for q in NEW], indent=1), encoding="utf-8")
