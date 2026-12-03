#!/usr/bin/env python3
"""Composed-score mixer (ep-003 v7 on). tools/sound_mix.py stays as it was for ep-001/ep-002.

  python tools/sound_mix_v2.py episodes/ep-003-guano build_v6 --score audio/music_v7 [--no-sfx]

Music: <score>/cueplan.json (phrases per chapter cue, silent between them) built from the Lyria clips in
<score>/clips.json, judged by <score>/analysis.json (tools/score_analyze.py). Each phrase starts on a clip's first
bar, chains different clips with long equal-power crossfades (never the same clip twice in a row, nor two clips that
correlate > SIM_MAX), and ends with a chord that rings and decays into silence by the phrase's 'out' time.
Level: music sits MUSIC_UNDER dB (integrated, measured) below the narration while words are spoken, rises GAP_UP dB
in word gaps, dips at section changes; its 1-4 kHz band is cut CARVE dB under speech.
Narration is never re-timed or edited; the only voice change is VOICE_GATE (mute after the last word, which removes
a TTS click after "a year" in ep-003; see NOTES.md).
SFX: as sound_mix.py (each chapter's proj/sfx.json, names from assets/sfx/manifest.json), beds fade over
min(2 s, dur/4) instead of 0.6 s. Writes audio/mix.wav, <score>/manifest.json, <score>/stems/*.wav.
"""
import json, math, pathlib, re, subprocess, sys
import numpy as np, pyloudnorm as pyln, soundfile as sf
from scipy.signal import butter, sosfiltfilt

SR = 48000
ep = pathlib.Path(sys.argv[1]); BUILD = sys.argv[2]; NO_SFX = "--no-sfx" in sys.argv
SD = ep / sys.argv[sys.argv.index("--score") + 1]
ROOT = pathlib.Path(__file__).resolve().parents[1]
MUSIC_UNDER, GAP_UP, SECTION_DIP, CARVE, XF_MIN, XF_MAX, SIM_MAX = 21.0, 5.0, -4.0, -6.0, 5.0, 12.0, 0.55
SYNTH_UI = {"ui_pop", "ui_click_soft", "ui_whoosh", "ui_whoosh_short", "ui_whoosh_cinematic", "ui_riser", "ui_typing"}
UI_MAX_PER_CH, UI_GAIN_CAP, SURF_CAP = 2, -12.0, -12.0  # synthetic UI only with "allow_ui": true; waves beds capped
BEDS = {"waves", "fire", "gulls", "ship_creak", "march", "clock_tick", "flag", "ui_typing", "quill", "storm"}
meter = pyln.Meter(SR)


def load(f):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.float32).reshape(-1, 2).copy()


def gain(x, db): return x * (10 ** (db / 20))
def lufs(x): return meter.integrated_loudness(x) if len(x) > SR * 0.5 else 20 * np.log10(np.abs(x).max() + 1e-9) - 3


def trim_silence(x, thr=1e-3):
    idx = np.where(np.abs(x).max(1) > thr)[0]
    return x[idx[0]:idx[-1] + 1] if len(idx) else x


def smooth(v, sec):
    k = max(1, int(sec * SR)); cs = np.concatenate([[0.0], np.cumsum(np.pad(v, (k // 2, k - k // 2 - 1), mode="edge"))])
    return (cs[k:] - cs[:-k]) / k


timeline = json.loads((ep / "audio" / "timeline.json").read_text())
words = json.loads((ep / "audio" / "words.json").read_text())
plan = json.loads((ep / BUILD / "plan.json").read_text())
total_n = sum(c["frames"] for c in plan) * SR // 30
voice = load(ep / "audio" / "narration.wav")
voice = np.pad(voice, ((0, max(0, total_n - len(voice))), (0, 0)))[:total_n]
VOICE_GATE = words[-1]["e"] + 0.2
# narrator inhales (tools/breaths.py): BREATH_DB of gain over each, 15 ms ramps; speech is never cut, moved or stretched
sys.path.insert(0, str(ROOT / "tools")); from breaths import find_breaths
BREATH_DB = 0.0 if "--no-breath-gain" in sys.argv else -8.0
breaths = find_breaths(voice.mean(1), SR)
bg = np.zeros(total_n)
for a, b, _ in breaths: bg[int(a * SR):int(b * SR)] = BREATH_DB
voice *= (10 ** (smooth(bg, 0.015) / 20))[:, None]
g0 = int(VOICE_GATE * SR); voice[g0:g0 + 960] *= np.linspace(1, 0, 960)[:, None]; voice[g0 + 960:] = 0

# ---------------- clips: load, judge, normalise
cp = json.loads((SD / "cueplan.json").read_text(encoding="utf-8"))
reg = json.loads((SD / "clips.json").read_text(encoding="utf-8"))
an = json.loads((SD / "analysis.json").read_text(encoding="utf-8"))
HALLU = {"thank you", "im sorry", "i love you", "piano music", "piano plays softly"}


def reject_reason(a):
    if a["perc"] > 0.15: return f"percussive share {a['perc']}"
    if a["hh_rate"] > 1.2 and a["beat_reg"] > 0.6: return f"hi-hat/shaker groove (hh {a['hh_rate']}/s, beat {a['beat_reg']})"
    txt = [t for t in a.get("vocal_text", "").split(" | ") if t]
    real = [t for t in txt if "".join(c for c in t.lower() if c.isalnum() or c == " ").strip() not in HALLU
            and "transcript" not in t.lower() and "www" not in t.lower()]
    if real and sum(len(t.split()) for t in real) > 6: return "vocals heard by Whisper: " + " | ".join(real)
    return None


clips = {}
for r in reg:
    a = an[r["file"]]; rr = reject_reason(a)
    clips[r["file"]] = dict(r, analysis={k: a[k] for k in ("lufs", "band_1_4k", "perc", "hh_rate", "onset_rate", "tempo", "beat_reg", "energy_thirds")},
                            rejected=rr, used=[])
audio, feats = {}, {}


def clip_audio(f):
    if f not in audio:
        x = trim_silence(load(SD / f)); audio[f] = gain(x, -24 - lufs(x))
        m = x.mean(1)[::4]; sr4 = SR // 4  # light features for neighbour checks: mel-ish band energies + chroma-ish
        hop = 2048; fr = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(m, 4096)[::hop] * np.hanning(4096), axis=1)) ** 2
        fq = np.fft.rfftfreq(4096, 1 / sr4)
        edges = np.geomspace(40, 5000, 33); bands = np.stack([fr[:, (fq >= lo) & (fq < hi)].sum(1) for lo, hi in zip(edges[:-1], edges[1:])], 1)
        lb = 10 * np.log10(bands + 1e-9); lb -= lb.mean(0)
        pc = np.zeros(12); ok = (fq > 60) & (fq < 2000)
        midi = np.round(69 + 12 * np.log2(fq[ok] / 440)).astype(int) % 12
        np.add.at(pc, midi, fr[:, ok].sum(0)); pc /= np.linalg.norm(pc)
        on = onsets(x)
        feats[f] = dict(spec=lb.ravel(), chroma=pc, onsets=on)
    return audio[f]


def onsets(x):
    m = np.abs(x.mean(1)); hop = 480
    e = np.sqrt(np.add.reduceat(m ** 2, np.arange(0, len(m), hop)) / hop + 1e-12)
    d = np.maximum(0, np.diff(20 * np.log10(e + 1e-9))); thr = d.mean() + 2 * d.std()
    pk = [i for i in range(1, len(d) - 1) if d[i] > thr and d[i] >= d[i - 1] and d[i] >= d[i + 1]]
    return [((i + 1) * hop / SR, float(d[i])) for i in pk]


def sim(a, b):
    fa, fb = feats[a]["spec"], feats[b]["spec"]; n = min(len(fa), len(fb))
    return float(np.corrcoef(fa[:n], fb[:n])[0, 1])


def pick(cue, variant, prev, used_in_cue):
    pool = [f for f, c in clips.items() if c["cue"] == cue and c["variant"] == variant and not c["rejected"]]
    for f in pool: clip_audio(f)
    best = None
    for f in pool:
        if f == prev: continue
        s = sim(f, prev) if prev else 0.0
        if prev and s > SIM_MAX: continue
        a = clips[f]["analysis"]
        score = 10 * a["band_1_4k"] + 3 * a["perc"] + 1.5 * max(0, s) + 2.0 * used_in_cue.count(f)
        if prev: score -= 1.0 * float(feats[f]["chroma"] @ feats[prev]["chroma"])
        if best is None or score < best[0]: best = (score, f)
    if best is None:  # every candidate too close to the previous clip: take the least similar one that differs
        rest = [f for f in pool if f != prev] or pool
        f = min(rest, key=lambda f: sim(f, prev) if prev else 0); print(f"  note: {cue}/{variant}: {f} is close to {prev}")
        return f
    return best[1]


def variant_at(phases, t):
    v = phases[0][0]
    for name, t0 in phases:
        if t >= t0: v = name
    return v


music = np.zeros((total_n, 2)); phrase_log = []; seq_gain = {}
for ch in cp["chapters"]:
    cue = ch["cue"]; used_in_cue = []; prev = None
    for ph in ch["phrases"]:
        t_in, t_out, dec = ph["in"], ph["out"], ph["decay"]; C = t_out - dec; span = C - t_in
        L = 32.0
        # how many clips: evenly spaced starts with step in [L-XF_MAX, L-XF_MIN]
        N = 1 if span <= L - 3 else 1 + math.ceil((span - (L - 6)) / (L - XF_MIN - 1))
        seq = []
        for i in range(N):
            mid = t_in + (span / N) * (i + 0.5)
            f = pick(cue, variant_at(ph["phases"], mid), prev, used_in_cue); seq.append(f); used_in_cue.append(f); prev = f
        last = seq[-1]; on = feats[last]["onsets"]; Ll = len(audio[last]) / SR
        # place the last clip so one of its strong onsets lands at the resolving chord (window [C-1.5, C])
        best = None
        for t_on, strength in on:
            if t_on + dec > Ll - 0.2 or t_on < 3: continue
            s_last = None
            if N == 1:
                if not (span - 1.5 <= t_on <= span): continue
                s_last = t_in
            else:
                s_last = C - t_on
                step = (s_last - t_in) / (N - 1)
                Ls = min(len(audio[f]) / SR for f in seq[:-1])
                if not (Ls - XF_MAX <= step <= Ls - XF_MIN): continue
            sc = strength - 0.5 * abs((C - (s_last + t_on)))
            if best is None or sc > best[0]: best = (sc, s_last, t_on)
        if best is None:  # no onset fits: keep even spacing, decay from C anyway
            step = (L - 7) if N > 1 else 0; s_last = t_in + step * (N - 1); chord = C
        else:
            _, s_last, t_on = best; chord = s_last + t_on
        starts = [t_in + (s_last - t_in) * i / max(1, N - 1) for i in range(N)] if N > 1 else [t_in]
        if ph.get("seq"):  # composer override: [clip, time, align]; align=True puts the clip's strongest onset
            for f in seq: used_in_cue.remove(f)  # in its first 10 s on 'time' (e.g. a low-string hit on a stamp)
            seq, starts = [], []
            for item in ph["seq"]:
                f, tt, align = item[:3]; f = "clips/" + f + ".wav"; clip_audio(f); off = 0.0
                if len(item) > 3: seq_gain[(f, round(tt, 2))] = float(item[3])
                if align:
                    early = [o for o in feats[f]["onsets"] if o[0] < 10]
                    off = max(early, key=lambda o: o[1])[0] if early else 0.0
                seq.append(f); starts.append(max(t_in, tt - off)); used_in_cue.append(f)
            N = len(seq); prev = seq[-1]; chord = C
        extra = {i: seq_gain[k] for k in seq_gain for i, f in enumerate(seq) if k[0] == f and ph.get("seq") and abs(ph["seq"][i][1] - k[1]) < 0.01}
        # render the phrase
        a0 = int(t_in * SR); b0 = int(t_out * SR); seg = np.zeros((b0 - a0, 2))
        for i, (f, s) in enumerate(zip(seq, starts)):
            x = audio[f] * (10 ** ((cp["phase_gain_db"].get(clips[f]["variant"], 0) + extra.get(i, 0)) / 20))
            o = int((s - t_in) * SR); x = x[:max(0, len(seg) - o)].copy(); env = np.ones(len(x))
            if i > 0:  # equal-power crossfade in over the overlap with the previous clip
                ov = int((starts[i - 1] + len(audio[seq[i - 1]]) / SR - s) * SR); ov = max(1, min(ov, len(x)))
                env[:ov] = np.sin(np.linspace(0, np.pi / 2, ov))
            else:
                fi = int((0.25 if t_in == 0 or ph is ch["phrases"][0] else 0.6) * SR); env[:fi] = np.sin(np.linspace(0, np.pi / 2, fi))
            if i < N - 1:
                ov = int((s + len(audio[f]) / SR - starts[i + 1]) * SR); ov = max(1, min(ov, len(x)))
                env[-ov:] = np.minimum(env[-ov:], np.cos(np.linspace(0, np.pi / 2, ov)))
            seg[o:o + len(x)] += x * env[:, None]
            clips[f]["used"].append(dict(cue=cue, at=round(s, 2), until=round(min(t_out, s + len(audio[f]) / SR), 2), variant=clips[f]["variant"]))
        # the resolving chord: let the attack through, then an exponential decay to -40 dB by 'out', silence after
        t = np.arange(len(seg)) / SR + t_in; d0 = chord + 0.12; tau = max(0.1, (t_out - d0) / (ph.get("floor_db", 40) / 8.69))
        env = np.where(t < d0, 1.0, np.exp(-(t - d0) / tau)); env[t >= t_out] = 0
        seg *= env[:, None]
        music[a0:b0] += seg
        phrase_log.append(dict(cue=cue, t_in=t_in, t_out=t_out, chord=round(chord, 2), clips=[f[6:-4] for f in seq], starts=[round(s, 2) for s in starts]))
        print(f"{cue:4s} {t_in:7.2f}-{t_out:7.2f} chord {chord:7.2f}  " + "  ".join(f"{f[6:-4]}@{s:.1f}" for f, s in zip(seq, starts)))

# ---------------- level: under speech MUSIC_UNDER dB below the voice, up in gaps, dips at section changes
speech = np.zeros(total_n, bool)
for w in words:
    speech[int(max(0, w["s"] - 0.08) * SR):int((w["e"] + 0.12) * SR)] = True
# close short word gaps (< 0.5 s): the music should not pump between words
edges = np.flatnonzero(np.diff(speech.astype(np.int8)))
for a, b in zip(edges[1::2], edges[2::2]):
    if (b - a) < 0.5 * SR: speech[a:b + 1] = True
lvl = np.where(speech, 0.0, GAP_UP)
sec_of = {p["index"]: p["section"] for p in timeline}
for a_, b_ in zip(timeline, timeline[1:]):
    if a_["section"] != b_["section"]:
        lvl[int(a_["end"] * SR):int(b_["start"] * SR)] = SECTION_DIP
lvl = smooth(lvl, 0.35)
# carve 1-4 kHz under speech
sos = butter(4, [1000, 4000], btype="band", fs=SR, output="sos")
band = sosfiltfilt(sos, music, axis=0); rest = music - band
carve = smooth(np.where(speech, CARVE, 0.0), 0.25)
music_c = rest + band * (10 ** (carve / 20))[:, None]
music_c *= (10 ** (lvl / 20))[:, None]
# calibrate: integrated loudness of music vs voice over the spoken stretches
def over(mask, x):
    return meter.integrated_loudness(x[mask])
Lv = over(speech, voice); Lm = over(speech, music_c)
off = (Lv - MUSIC_UNDER) - Lm; music_c = gain(music_c, off)
print(f"voice under speech {Lv:.1f} LUFS, music {over(speech, music_c):.1f} LUFS -> {Lv - over(speech, music_c):.1f} dB under")

# ---------------- sfx
sfx = np.zeros_like(voice); placed = []
if not NO_SFX:
    SFXDIR = ROOT / "assets" / "sfx"
    manifest = json.loads((SFXDIR / "manifest.json").read_text(encoding="utf-8"))
    cache, turn, ui_used, dropped = {}, {}, {}, []
    for ch in plan:
        f = ep / BUILD / ch["id"] / "proj" / "sfx.json"
        if not f.exists(): print("no sfx.json for", ch["id"]); continue
        for c in json.loads(f.read_text(encoding="utf-8")):
            c = dict(c); name = c["sfx"]
            if name not in manifest: print("unknown sfx", ch["id"], name); continue
            # rule 1: synthetic UI sounds clash with the acoustic score: dropped unless allowed, then capped
            if name in SYNTH_UI:
                if not c.get("allow_ui") or ui_used.get(ch["id"], 0) >= UI_MAX_PER_CH:
                    dropped.append((ch["id"], c["t"], name)); continue
                ui_used[ch["id"]] = ui_used.get(ch["id"], 0) + 1; c["gain_db"] = min(float(c.get("gain_db", 0)), UI_GAIN_CAP)
            # rule 2: stamps by weight. heavy (reveal / DEFAULT unless the cue says otherwise): no stamp, the low
            # impact instead; medium: stamp_1; light (every other label): stamp_2x, capped -9
            if name == "stamp":
                w = c.get("weight") or ("heavy" if re.search(r"reveal|default", c.get("note", ""), re.I) else "light")
                if w == "heavy":
                    name = "ui_impact_bass_1"; c["gain_db"] = -3; c.pop("take", None)
                else:
                    c["take"] = 0 if w == "medium" else 1
                    if w == "light": c["gain_db"] = min(float(c.get("gain_db", 0)), -9)
            # rule 3: surf: waves beds use the smooth take and are capped
            if name == "waves":
                c.setdefault("take", 0); c["gain_db"] = min(float(c.get("gain_db", 0)), SURF_CAP)
            takes = manifest[name]; k_ = turn.get(name, 0); turn[name] = k_ + 1
            fn = takes[int(c["take"]) % len(takes)]["file"] if "take" in c else takes[k_ % len(takes)]["file"]
            if fn not in cache: cache[fn] = trim_silence(load(SFXDIR / fn), 3e-4)
            x = cache[fn]; T = ch["start_frame"] / 30 + float(c["t"])
            if name in BEDS or c.get("dur"):
                dur = float(c.get("dur", min(len(x) / SR, 6)))
                y = gain(x, -19 - lufs(x))
                while len(y) < dur * SR: y = np.concatenate([y[:-SR], y[-SR:] * np.cos(np.linspace(0, np.pi / 2, SR))[:, None] + y[:SR] * np.sin(np.linspace(0, np.pi / 2, SR))[:, None], y[SR:]])
                y = y[:int(dur * SR)].copy(); fd = min(int(2.0 * SR), len(y) // 4)
                y[:fd] *= np.sin(np.linspace(0, np.pi / 2, fd))[:, None]; y[-fd:] *= np.cos(np.linspace(0, np.pi / 2, fd))[:, None]
                y = gain(y, -13 + float(c.get("gain_db", 0))); start = T
            else:
                y = gain(x, -1 - 20 * np.log10(np.abs(x).max() + 1e-9)); y = gain(y, -14 + float(c.get("gain_db", 0)))
                pk = np.argmax(np.abs(y[:int(1.5 * SR)]).max(1)) / SR; start = T + 1 / 30 - pk
            a = int(max(0, start) * SR); y = y[int(max(0, -start) * SR):][:max(0, total_n - a)]
            sfx[a:a + len(y)] += y
            placed.append({"ch": ch["id"], "t_global": round(T, 3), "sfx": name, "file": fn, "note": c.get("note", "")})
    chap = {x["id"]: x.get("chapter", x["id"]) for x in json.loads((ep / "sections.json").read_text())}
    turns = [b_["start"] - 0.8 for a_, b_ in zip(timeline, timeline[1:]) if chap[a_["section"]] != chap[b_["section"]]]
    imp = trim_silence(load(SFXDIR / manifest["ui_impact_bass_2"][0]["file"]), 3e-4)
    for T in turns:
        y = gain(gain(imp, -1 - 20 * np.log10(np.abs(imp).max() + 1e-9)), -21)
        pk = np.argmax(np.abs(y[:int(1.5 * SR)]).max(1)) / SR
        a = int(max(0, T + 1 / 30 - pk) * SR); y = y[:max(0, total_n - a)]; sfx[a:a + len(y)] += y
        placed.append({"ch": "turn", "t_global": round(T, 3), "sfx": "ui_impact_bass_2", "file": manifest["ui_impact_bass_2"][0]["file"], "note": "chapter turn"})
    if dropped: print("synthetic UI dropped:", dropped)
    (ep / "audio" / "sfx_placed.json").write_text(json.dumps(placed, indent=1, ensure_ascii=False), encoding="utf-8")

mix = voice + music_c + sfx
g = -15 - meter.integrated_loudness(mix); mix = gain(mix, g)
(SD / "stems").mkdir(exist_ok=True)
for nm, x in (("voice", voice), ("music", music_c), ("sfx", sfx)):
    sf.write(SD / "stems" / f"{nm}.wav", gain(x, g).astype(np.float32), SR, subtype="FLOAT")
out = ep / "audio" / "mix_pre.wav"; sf.write(out, mix.astype(np.float32), SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out), "-af", "alimiter=limit=0.85:attack=1:release=50:level=false",
                "-ar", str(SR), "-c:a", "pcm_s24le", str(ep / "audio" / "mix.wav")], check=True)
man = dict(prompts=json.loads((SD / "prompts.json").read_text(encoding="utf-8")), phrases=phrase_log,
           settings=dict(MUSIC_UNDER=MUSIC_UNDER, GAP_UP=GAP_UP, SECTION_DIP=SECTION_DIP, CARVE_1_4k=CARVE, XF=[XF_MIN, XF_MAX],
                         SIM_MAX=SIM_MAX, VOICE_GATE=round(VOICE_GATE, 2), BREATH_DB=BREATH_DB,
                         UI_MAX_PER_CH=UI_MAX_PER_CH, UI_GAIN_CAP=UI_GAIN_CAP, SURF_CAP=SURF_CAP),
           breaths=breaths,
           clips=list(clips.values()))
(SD / "manifest.json").write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8")
fin = load(ep / "audio" / "mix.wav")
print(f"mix {len(fin)/SR:.2f}s  {meter.integrated_loudness(fin):.1f} LUFS  peak {20*np.log10(np.abs(fin).max()):.2f} dBFS  sfx {len(placed)}")
