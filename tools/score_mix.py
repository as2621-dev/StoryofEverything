#!/usr/bin/env python3
"""The conductor: performs the channel's own score (score/pieces.py) to an episode's narration, then mixes it.

  python tools/score_mix.py <episode folder> <build folder> --plan <music_plan.json> --out <folder> [--no-sfx]

music_plan.json   {"cues": [[paragraph index, "mood"], [paragraph index, "mood", seconds], ...], "mute_voice": [[from, to]], "end_up": dB more for the film's last chord}
A mood starts with that paragraph (or, with seconds, in the narrator's pause nearest to that time inside it) and lasts
until the next entry. Moods: theme everyday curious excited sad tense wonder outro, and rest = no music: the piece
before it ends on its home chord and rings out. Only pieces of the library can be used; any other name stops the run.
Nothing is looped, faded across or stretched: every cue is played by the band at the tempo and number of bars that fit, so
  - a mood change is written into the music: the last bar turns the page (rhythm stops, the pivot chord holds, the harp
    leads up) and the new piece's first beat falls just before the new paragraph's first word;
  - a new section always gets a page turn, even in the same mood;
  - a cue of 8 bars or more grows: its rhythm players join after the first bars;
  - a chapter ends on the piece's home chord right after its last word, rings out, and the next chapter starts afresh
    CH_LEAD s before its first word, with one soft low hit on the turn (owner rule 2026-11-18).
Levels: music UNDER dB below the voice (measured, cue by cue, then evened out by a slow fader), its tune a little further
back while the narrator speaks, everything up GAP_UP dB in the pauses, 1-4 kHz carved under speech, up to 4 dB down under a louder effect. Effects: as
tools/sound_mix.py.
Writes <out>/{mix,music,sfx}.wav and <out>/cues.json (what was played where, tempo, and the checks).
"""
import argparse, hashlib, json, pathlib, subprocess, sys
import numpy as np, pyloudnorm as pyln, soundfile as sf
from scipy.ndimage import maximum_filter1d
from scipy.signal import butter, sosfilt, sosfiltfilt

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "score"), str(ROOT / "tools")]
import pieces as P, score_band as B

SR = 48000
UNDER, GAP_UP, TUNE_BACK, CARVE = 22.5, 6.5, -3.0, -5.0
MOOD_DB = {"theme": 1.0, "excited": .5, "everyday": -.5, "tense": -.5, "outro": -1.0}
CH_LEAD, END_AFTER = .9, .15
BEDS = {"waves", "fire", "gulls", "ship_creak", "march", "clock_tick", "flag", "ui_typing", "quill", "storm"}
meter = pyln.Meter(SR)


def load(f):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.float32).reshape(-1, 2).copy()


def gain(x, db): return x * 10 ** (db / 20)
def lufs(x): return meter.integrated_loudness(x) if len(x) > SR * .5 else 20 * np.log10(np.abs(x).max() + 1e-9) - 3


def smooth(v, sec):
    k = max(1, int(sec * SR)); cs = np.concatenate([[0.0], np.cumsum(np.pad(v, (k // 2, k - k // 2 - 1), mode="edge"))])
    return (cs[k:] - cs[:-k]) / k


def loud(x): return 10 * np.log10(smooth((x ** 2).sum(1), .3).clip(1e-12))


def ride(x, target, talk):
    """a hand on the fader: a slow one (3 s) evens out most of the difference between loud and soft bars, a quick one (0.8 s)
    pulls down whatever still rises more than 1.5 dB over the target while the narrator speaks"""
    y = x + 1e-9
    for k in B._K: y = sosfilt(k, y, axis=0)
    p = (y ** 2).sum(1); slow, fast = (10 * np.log10(smooth(p, s).clip(1e-12)) - .691 for s in (3.0, .8))
    g = np.clip((slow - target + 12) / 6, 0, 1) * np.clip(.65 * (target - slow), -5, 2.5)  # leaves a dying note alone
    return x * 10 ** ((g + np.clip(target + 1.5 - fast - g, -9, 0) * talk[:, 0]) / 20)[:, None]


def check_library():
    """the scores and the band must be the ones the owner approved"""
    lib = json.loads((ROOT / "score" / "library.json").read_text(encoding="utf-8"))
    now = {f: hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest() for f in ("score/pieces.py", "tools/score_band.py")}
    if lib["approved"] and now != lib["sha256"]: sys.exit("The score library is not the approved one (score/library.json). Ask the owner before changing a piece.")
    if not lib["approved"]: print("NOTE: score library is a draft, not yet approved by the owner")
    return lib["version"]


# ---------------------------------------------------------------- planning
def plan_cues(tl, chap, moods, total, pauses):
    """split the film into cues at every mood change, section change and chapter break; pauses = the voice's silences (s)"""
    unknown = {m for _, m, *_ in moods} - set(P.PIECES) - {"rest"}
    if unknown: sys.exit(f"not in the score library: {sorted(unknown)}. Use {sorted(P.PIECES)} or rest")
    cues, cur = [], None

    def change(i, t, prev_end, new_ch):
        after_rest = not cues or cues[-1]["out"] == "rest"
        if cues and not cues[-1]["out"]:
            stop = "chapter" if new_ch else "rest" if cur == "rest" else ""
            cues[-1].update(out=stop or "turn", t1=prev_end + END_AFTER if stop else t)
        if cur != "rest": cues.append(dict(mood=cur, p0=i, t0=t, into="film" if i == 0 and not cues else "chapter" if new_ch or after_rest else "turn", out=None))

    for i, x in enumerate(tl):
        new_ch = i == 0 or chap[x["section"]] != chap[tl[i - 1]["section"]]; was = cur
        for j, m, *s in moods: cur = m if j == i and not s else cur
        if i == 0: change(0, 0.0, 0.0, False)
        elif new_ch or cur != was or x["section"] != tl[i - 1]["section"]:
            e = tl[i - 1]["end"]; change(i, x["start"] - (CH_LEAD if new_ch else min(.25, (x["start"] - e) / 3)), e, new_ch)
        for j, m, *s in moods:
            if j == i and s:
                e, st = min((p for p in pauses if x["start"] < p[0] and p[1] < x["end"]), key=lambda p: abs(sum(p) / 2 - s[0])); cur = m
                change(i, st - min(.25, (st - e) / 3), e, False)
    if not cues[-1]["out"]: cues[-1].update(out="film", t1=tl[-1]["end"] + END_AFTER)
    for a, b in zip(cues, cues[1:]): a["next"], a["next_t0"] = b["mood"], b["t0"]
    cues[-1].update(next=None, next_t0=total + 1)
    return cues


def write_cue(c, played):
    """notes (beat 0 = first downbeat) and seconds per beat, so that the last beat lands exactly on t1"""
    pc = P.PIECES[c["mood"]]; spb = 60 / pc["bpm"]; beats = (c["t1"] - c["t0"]) / spb
    nb = max(0, int((beats - 2.5) // 4)); last = max(1.0, round((beats - 4 * nb) * 2) / 2); spb = (c["t1"] - c["t0"]) / (4 * nb + last)
    k = played.get(c["mood"], 0); notes, b = [], 0
    if c["into"] == "film" and pc.get("open") and nb > 8: notes += pc["open"](0); b = 4
    body = P.bars(c["mood"], nb - b, k); grow = 0 if c["mood"] in ("excited", "tense") and c["into"] == "turn" or nb < 8 else 8 if nb < 14 else 16
    notes += P.shift([n for n in body if n[5] != "rhythm" or n[0] >= grow], b * 4); played[c["mood"]] = k + max(1, round((nb - b) / 8))
    if c["out"] == "turn": notes += P.shift(P.page_turn(c["next"], last, 60 / spb), nb * 4)
    else: notes += P.shift(P.cadence(c["mood"], last) , nb * 4) + P.shift(P.ending(c["mood"], last=c["out"] == "film"), nb * 4 + last)
    c.update(bars=nb, last_bar_beats=last, bpm=round(60 / spb, 1), tempo_change_pct=round(100 * (60 / spb / pc["bpm"] - 1), 1), title=pc["title"])
    return notes, spb


# ---------------------------------------------------------------- effects (same behaviour as tools/sound_mix.py)
def effects(ep, build, plan, turns, total_n, turn_db):
    D = ROOT / "assets" / "sfx"; man = json.loads((D / "manifest.json").read_text(encoding="utf-8")); out = np.zeros((total_n, 2)); placed, turn, cache = [], {}, {}

    def trim(x):
        i = np.where(np.abs(x).max(1) > 3e-4)[0]; return x[i[0]:i[-1] + 1]

    def hit(x, T, db):
        y = gain(x, -1 - 20 * np.log10(np.abs(x).max() + 1e-9) + db); pk = np.argmax(np.abs(y[:int(1.5 * SR)]).max(1)) / SR; add(y, T + 1 / 30 - pk)

    def add(y, t):
        a = int(max(0, t) * SR); y = y[int(max(0, -t) * SR):][:max(0, total_n - a)]; out[a:a + len(y)] += y

    for ch in plan:
        f = ep / build / ch["id"] / "proj" / "sfx.json"
        if not f.exists(): print("no sfx.json for", ch["id"]); continue
        for c in json.loads(f.read_text(encoding="utf-8")):
            nm = c["sfx"]
            if nm not in man: print("unknown sfx", ch["id"], nm); continue
            k = turn.get(nm, 0); turn[nm] = k + 1; fn = man[nm][k % len(man[nm])]["file"]
            if fn not in cache: cache[fn] = trim(load(D / fn))
            x = cache[fn]; T = ch["start_frame"] / 30 + float(c["t"]); g = float(c.get("gain_db", 0))
            if nm in BEDS or c.get("dur"):
                dur = float(c.get("dur", min(len(x) / SR, 6))); y = gain(x, -19 - lufs(x))
                while len(y) < dur * SR:
                    n = int(min(1.0, len(y) / SR / 3) * SR); s = np.linspace(0, np.pi / 2, n)[:, None]
                    y = np.concatenate([y[:-n], y[-n:] * np.cos(s) + y[:n] * np.sin(s), y[n:]])
                y = y[:int(dur * SR)].copy(); fd = min(int(.6 * SR), len(y) // 3); y[:fd] *= np.linspace(0, 1, fd)[:, None]; y[-fd:] *= np.linspace(1, 0, fd)[:, None]
                add(gain(y, -13 + g), T)
            else: hit(x, T, -14 + g)
            placed.append(dict(ch=ch["id"], t=round(T, 3), sfx=nm, note=c.get("note", "")))
    imp = trim(load(D / man["ui_impact_bass_2"][0]["file"]))
    for T in turns: hit(imp, T, turn_db); placed.append(dict(ch="turn", t=round(T, 3), sfx="ui_impact_bass_2", note="chapter turn"))
    return out, placed


def main():
    a = argparse.ArgumentParser(); a.add_argument("ep", type=pathlib.Path); a.add_argument("build"); a.add_argument("--plan", type=pathlib.Path, required=True)
    a.add_argument("--out", type=pathlib.Path, required=True); a.add_argument("--no-sfx", action="store_true"); a = a.parse_args()
    ver = check_library(); a.out.mkdir(parents=True, exist_ok=True)
    tl = json.loads((a.ep / "audio" / "timeline.json").read_text(encoding="utf-8")); plan = json.loads((a.ep / a.build / "plan.json").read_text())
    sections = json.loads((a.ep / "sections.json").read_text(encoding="utf-8")); chap = {s["id"]: s.get("chapter", s["id"]) for s in sections}
    cfg = json.loads((a.ep / "episode.json").read_text(encoding="utf-8")) if (a.ep / "episode.json").exists() else {}
    N = sum(c["frames"] for c in plan) * SR // 30; total = N / SR
    voice = load(a.ep / "audio" / "narration.wav"); voice = np.pad(voice, ((0, max(0, N - len(voice))), (0, 0)))[:N]
    todo = json.loads(a.plan.read_text(encoding="utf-8"))
    for t0, t1 in todo.get("mute_voice", []): voice[int(t0 * SR):int(t1 * SR)] = 0  # noise in the narration file
    # where the narrator is speaking (from the voice itself), short word gaps closed
    hop = int(.02 * SR); nf = N // hop; lv = 10 * np.log10((voice[:nf * hop].mean(1) ** 2).reshape(nf, hop).mean(1) + 1e-12)
    sp = maximum_filter1d((lv > np.percentile(lv[lv > -80], 95) - 30).astype(np.uint8), 7) > 0
    ed = np.flatnonzero(np.diff(np.r_[0, sp, 0].astype(int)))
    pauses = [(e * .02 - .06, s * .02 + .06) for e, s in zip(ed[1::2], ed[2::2]) if (s - e) * .02 > .15]
    for x in tl: x["end"] = min(x["end"], max((e * .02 for e in ed[1::2] if x["start"] < e * .02 <= x["end"] + .1), default=x["end"]))
    for e, s in zip(ed[1::2], ed[2::2]):
        if (s - e) * .02 < .45: sp[e:s] = True
    speech = np.repeat(sp, hop); speech = np.pad(speech, (0, N - len(speech)))
    v_lufs = lufs(voice[speech])

    cues = plan_cues(tl, chap, todo["cues"], total, pauses); played = {}
    music = np.zeros((N, 2), np.float32); talk = smooth(maximum_filter1d(speech.astype(float), int(.35 * SR)), .35)  # fully down before the first and until after the last sound of a phrase
    sos = butter(2, [1000, 4000], "band", fs=SR, output="sos")
    for i, c in enumerate(cues):
        notes, spb = write_cue(c, played); r, l = P.PIECES[c["mood"]]["feel"]; st = B.perform(notes, lambda x, s=spb: x * s, seed=100 + c["p0"], rubato=r, lilt=l)
        o = int(round((c["t0"] - B.PRE) * SR)); L = len(st["bed"]); s0, s1 = max(0, o), min(N, o + L)
        t = talk[s0:s1][:, None]; cut = slice(s0 - o, s1 - o); k = int(c["t1"] * SR) - s0
        if c["out"] != "turn":  # the last chord dies away by itself: not pulled down when the next words start, and lifted less if they come at once
            soon = any(p <= c["t1"] <= q < p + .9 for p, q in pauses); t = np.concatenate([t[:k], np.minimum.accumulate(t[k:]).clip(.6 if soon else 0)])
        x = st["bed"][cut] + st["rhythm"][cut] + st["melody"][cut] * 10 ** (TUNE_BACK * t / 20)
        band = sosfiltfilt(sos, x, axis=0); x = x + band * (10 ** (CARVE * t / 20) - 1)
        # level: this cue against the voice, measured where both sound
        m = speech[s0:s1] & (np.arange(s0, s1) / SR < c["t1"]) & (np.arange(s0, s1) / SR > c["t0"])
        want = v_lufs - UNDER + MOOD_DB.get(c["mood"], 0); x = ride(gain(x, want - lufs(x[m]) if m.sum() > SR else 0), want, t)
        x = x * 10 ** (GAP_UP * (1 - t) / 20)
        if c["out"] != "turn":  # and is gone when the next chapter speaks
            tt = np.arange(s0, s1) / SR; f0, f1 = c["t1"] + 1.0, max(c["t1"] + 1.6, min(c["next_t0"] + .6, c["t1"] + 5, total)); x = x * np.cos(np.clip((tt - f0) / (f1 - f0), 0, 1) * np.pi / 2)[:, None]
        if c["out"] == "film" and todo.get("end_up"): x = x * 10 ** (todo["end_up"] * np.clip((np.arange(s0, s1) / SR - c["t1"] + .25) / .3, 0, 1) / 20)[:, None]  # dB: the film's last chord, with nobody speaking over it
        music[s0:s1] += x.astype(np.float32)
        print(f"{int(c['t0'] // 60)}:{c['t0'] % 60:04.1f}  {c['title']:16s} {c['bars']:2d} bars at {c['bpm']:5.1f} ({c['tempo_change_pct']:+.1f}%)  -> {c['out']}{' to ' + P.PIECES[c['next']]['title'] if c['out'] == 'turn' else ''}", flush=True)

    turns = [b["start"] - .8 for x, b in zip(tl, tl[1:]) if chap[x["section"]] != chap[b["section"]]]
    sfx, placed = (np.zeros((N, 2)), []) if a.no_sfx else effects(a.ep, a.build, plan, turns, N, cfg.get("turn_db", -21))
    music *= 10 ** (-smooth(np.clip(loud(sfx) - loud(music), 0, 4), .3) / 20)[:, None]  # gives way, up to 4 dB, to an effect louder than itself
    mix = voice + music + sfx; g = -15 - meter.integrated_loudness(mix)
    for nm, x in (("music", music), ("sfx", sfx)): sf.write(a.out / f"{nm}.wav", gain(x, g).astype(np.float32), SR, subtype="PCM_24")
    pre = a.out / "_pre.wav"; sf.write(pre, gain(mix, g).astype(np.float32), SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(pre), "-af", "alimiter=limit=0.85:attack=1:release=50:level=false", "-ar", str(SR), "-c:a", "pcm_s24le", str(a.out / "mix.wav")], check=True); pre.unlink()

    # ---- checks: do the changes line up?
    def gap(t): return any(p - .05 <= t <= q + .05 for p, q in pauses + [(tl[-1]["end"], total)])
    ch = [c["t1"] for c in cues[:-1]] + [c["t0"] for c in cues[1:] if c["into"] == "chapter"]; under = v_lufs - lufs(music[speech])
    rep = dict(library=ver, total=round(total, 2), changes=len(ch), changes_in_a_pause=sum(map(gap, ch)), max_tempo_change_pct=float(max(abs(c["tempo_change_pct"]) for c in cues)),
               music_under_voice_db=round(float(under), 1), pieces_used=sorted({c["mood"] for c in cues}), effects=len(placed), cues=cues, sfx=placed)
    (a.out / "cues.json").write_text(json.dumps(rep, indent=1, ensure_ascii=False), encoding="utf-8"); fin = load(a.out / "mix.wav")
    print({k: v for k, v in rep.items() if k not in ("cues", "sfx")}); print(f"mix {len(fin) / SR:.2f} s  {meter.integrated_loudness(fin):.1f} LUFS  peak {20 * np.log10(np.abs(fin).max()):.2f} dBFS")


if __name__ == "__main__":
    main()
