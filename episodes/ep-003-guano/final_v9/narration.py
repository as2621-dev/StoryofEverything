"""v9 narration for review: unchanged paragraphs are cut from v8's own recording (take 1), changed ones come from takes 2 and 3
(each a full read of the v9 script). Nothing is stretched. Chapter starts sit on whole frames and every unchanged paragraph keeps
its v8 place inside its chapter, so v8 scenes keep their sync. Once the owner approves v9, the whole script is read in one take.

Run from episodes/ep-003-guano (Whisper is local, on the GPU):
  uvx --with "google-genai>=2.32.0" --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" \
      --with numpy --with soundfile python final_v9/narration.py
Writes build_v9/audio/{narration.wav,timeline.json,words.json}, build_v9/plan.json and build_v9/words_local.txt."""
import json, pathlib, subprocess, sys
import numpy as np, soundfile as sf
ROOT = pathlib.Path('.').resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import tts_chunks as T, tts_onetake as O  # noqa: E402,E401
SR, FPS, B = 24000, 30, pathlib.Path('build_v9')
maps = json.loads((B / 'map.json').read_text(encoding='utf8'))
old = json.loads(pathlib.Path('audio/timeline.json').read_text())
oldw = json.loads(pathlib.Path('audio/words.json').read_text())
asm = O.load('audio/onetake/assembled.wav', SR)
items, _ = O.paragraphs(B)
assert [i['text'] for i in items] == [m['text'] for m in maps]
takes = {n: O.split_take(B / f'audio/onetake/take_{n}.wav', items) for n in (2, 3)}

# which recording each changed paragraph comes from (v9 index): the read whose pace is nearest v8's; 25 has v8's exact words
USE = {0: 2, 2: 2, 11: 3, 18: 3, 19: 3, 21: 3, 22: 3, 23: 3, 24: 3, 40: 3}
AT, ADD = 77.75, 0.5             # the pause v8 added after "Start with the soil." (narration_edits.json)
active = lambda x: x[np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')) > 10 ** (-38 / 20)]
rms = lambda x: float(np.sqrt((active(x) ** 2).mean()))
ref = np.median([rms(asm[int(p['start'] * SR):int(p['end'] * SR)]) for p in old])
gain = {n: ref / np.median([rms(t[0]) for t in takes[n]]) for n in takes}
print('gain on takes 2, 3 to match take 1: %.2f, %.2f dB' % tuple(20 * np.log10(gain[n]) for n in (2, 3)))

def fade(x, n=120):
    x = x.copy(); r = np.linspace(0, 1, n, dtype=np.float32); x[:n] *= r; x[-n:] *= r[::-1]; return x

def piece(m):
    """samples and words (local times) of one v9 paragraph"""
    i, o = m['i'], old[m['old']]
    if i in USE:
        seg = takes[USE[i]][i][0] * gain[USE[i]]
        return fade(seg.astype(np.float32)), None
    a, b = o['start'], o['end']
    w = [dict(w=x['w'], s=x['s'] - a, e=x['e'] - a) for x in oldw if a - 0.3 <= x['s'] < b]
    seg = asm[int(round(a * SR)):int(round(b * SR))]
    if m['old'] == 24:           # without "Hold on to that thought."
        k = next(j for j, x in enumerate(w) if x['w'].startswith('Hold'))
        s0, s1 = int(w[k - 1]['s'] * SR), int((w[k]['s'] + 0.15) * SR)
        env = np.sqrt(np.convolve(seg ** 2, np.ones(480) / 480, 'same'))
        q = env[s0:s1] < 10 ** (-42 / 20); best = run = end = 0
        for j, v in enumerate(q):
            run = run + 1 if v else 0
            if run > best: best, end = run, j
        cut = s0 + end - best + int(0.06 * SR); print('P24 cut: %.2f s of silence before "Hold", cut at %.2f of %.2f s' % (best / SR, cut / SR, len(seg) / SR))
        assert best > 0.25 * SR
        seg, w = seg[:cut], w[:k]
    if m['old'] == 5:
        k = int(round((AT - a) * SR)); assert np.abs(seg[k - 480:k + 480]).max() < 0.01
        seg = np.concatenate([seg[:k], np.zeros(int(ADD * SR), np.float32), seg[k:]])
        w = [dict(x, s=x['s'] + (ADD if x['s'] >= AT - a else 0), e=x['e'] + (ADD if x['s'] >= AT - a else 0)) for x in w]
    return fade(seg.copy()), w

# chapters: (id, sections, first word's local time in v8, fixed frame count or None, seconds held after the last word)
CH = [('c1', ['1a', '1b'], 0.5, None, 2.4), ('c2', ['2a', '2b'], 0.81, 1846, None), ('c3', ['3a', '3b'], 0.8067, None, 2.4),
      ('c4', ['4a', '4b', '4c'], 0.7933, None, 2.4), ('c5', ['5a', '5b'], 0.7967, 2750, None), ('c6', ['6a', '6b', '6c'], 0.81, None, 4.0)]
# silence before a paragraph where v8 has no such pair; every other pair keeps its v8 gap
GAP = {18: 1.0, 22: 1.6, 23: 0.9, 24: 1.6, 25: 2.0, 26: 2.0}
plan, timeline, words, parts, frame, last_end = [], [], [], [], 0, 0.0
def put(t, seg):
    parts.append((int(round(t * SR)), seg))
wh = T.load_whisper()
for cid, secs, lead, fixed, tail in CH:
    t0, cur, prev = frame / FPS, frame / FPS + lead, None
    for m in [m for m in maps if m['section'] in secs]:
        seg, w = piece(m); d = len(seg) / SR
        if prev is not None:
            g = GAP.get(m['i']); cur += g if g is not None else old[m['old']]['start'] - old[prev['old']]['end']
        put(cur, seg)
        if w is None:
            x16 = np.interp(np.arange(0, len(seg), SR / 16000), np.arange(len(seg)), seg).astype(np.float32)
            ss, _ = wh.transcribe(x16, language='en', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
            w = [dict(w=z.word.strip(), s=float(z.start), e=float(z.end)) for s in ss for z in s.words]
        words += [dict(w=x['w'], s=round(cur + x['s'], 2), e=round(cur + x['e'], 2)) for x in w]
        timeline.append(dict(index=m['i'], section=m['section'], text=m['text'], start=round(cur, 3), end=round(cur + d, 3),
                             wpm=round(len(m['text'].split()) / (d / 60)), old=m['old'], take=USE.get(m['i'], 1)))
        cur += d; prev = m
    n = fixed or int(np.ceil((cur + tail - t0) * FPS))
    print(cid, 'start', round(t0, 3), 'frames', n, 'last word to chapter end %.2f s' % (t0 + n / FPS - cur))
    plan.append(dict(id=cid, start=round(t0, 4), duration=round(n / FPS, 4), sections=secs, start_frame=frame, frames=n)); frame += n
x = np.zeros(int(frame / FPS * SR), np.float32)
for i, seg in parts: x[i:i + len(seg)] += seg
raw = B / 'audio/onetake/assembled_v9.wav'; sf.write(raw, x, SR, subtype='PCM_16')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(raw), '-af', T.VOICE_CHAIN, '-ar', '48000', str(B / 'audio/narration.wav')], check=True)
(B / 'audio/timeline.json').write_text(json.dumps(timeline, indent=1)); (B / 'audio/words.json').write_text(json.dumps(words))
(B / 'plan.json').write_text(json.dumps(plan, indent=1))
out = []
for c in plan:
    out.append(f"#### {c['id']}  {c['frames']} frames  {c['duration']:.3f} s  root data-duration {(c['frames'] - .5) / 30:.4f}")
    for p in timeline:
        if p['section'] in c['sections']:
            ws = [w for w in words if p['start'] - .3 <= w['s'] <= p['end'] + .05]
            out.append(f"P{p['index']} (v8 P{p['old']}{'' if p['take'] == 1 else ' NEW'}) {p['start'] - c['start']:.2f}-{p['end'] - c['start']:.2f}: " + ' '.join(f"{w['w']}@{w['s'] - c['start']:.2f}" for w in ws))
(B / 'words_local.txt').write_text('\n'.join(out), encoding='utf8')
print('film %.2f s = %d:%04.1f' % (frame / FPS, frame // 1800, frame / FPS % 60), 'narration file', sf.info(B / 'audio/narration.wav').duration)
