"""v10 final narration: one new take of the whole script, never stretched (owner rule 2026-11-18), laid out with v9's silences.
Chapters start on whole frames; every gap between paragraphs, and the lead-in and hold of every chapter, is v9's.

Run from episodes/ep-003-guano after tools/tts_onetake.py has read the takes (Whisper is local, on the GPU):
  uvx --with "google-genai>=2.32.0" --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" \
      --with numpy --with soundfile python -X utf8 final_v10/narration.py <take> [K=take,...]
Writes build_v10/audio/{narration.wav,timeline.json,words.json}, build_v10/plan.json and build_v10/words_local.txt."""
import json, pathlib, subprocess, sys
import numpy as np, soundfile as sf
ROOT = pathlib.Path('.').resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import tts_chunks as T, tts_onetake as O  # noqa: E402,E401
SR, FPS, A, B = 24000, 30, pathlib.Path('build_v9'), pathlib.Path('build_v10')
TAKE = int(sys.argv[1]); PATCH = {int(k): int(v) for k, v in (p.split('=') for p in (sys.argv[2] if len(sys.argv) > 2 else '').split(',') if p)}
maps = json.loads((B / 'map.json').read_text(encoding='utf8'))
old = json.loads((A / 'audio/timeline.json').read_text()); oplan = json.loads((A / 'plan.json').read_text())
items, _ = O.paragraphs(B)
assert [i['text'] for i in items] == [m['text'] for m in maps]
takes = {n: O.split_take(B / f'audio/onetake/take_{n}.wav', items) for n in {TAKE, *PATCH.values()}}

def fade(x, n=120):
    x = x.astype(np.float32).copy(); r = np.linspace(0, 1, n, dtype=np.float32); x[:n] *= r; x[-n:] *= r[::-1]; return x

wh = T.load_whisper()
def hear(seg):
    x16 = np.interp(np.arange(0, len(seg), SR / 16000), np.arange(len(seg)), seg).astype(np.float32)
    ss, _ = wh.transcribe(x16, language='en', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    return [dict(w=z.word.strip(), s=float(z.start), e=float(z.end)) for s in ss for z in s.words]

plan, timeline, words, parts, frame = [], [], [], [], 0
for c in oplan:
    ps = [m for m in maps if m['section'] in c['sections']]
    t0 = frame / FPS; cur = t0 + old[ps[0]['i']]['start'] - c['start']
    for k, m in enumerate(ps):
        i = m['i']; n = PATCH.get(i, TAKE)
        if k: cur += old[i]['start'] - old[i - 1]['end']
        seg = fade(takes[n][i][0]); d = len(seg) / SR
        if n != TAKE:                       # a swapped paragraph gets the level of the take around it (gain only)
            rms = lambda v: float(np.sqrt((v ** 2).mean())); g = rms(takes[TAKE][i][0]) / rms(seg); seg *= g; print('P%d from take %d, %.1f dB' % (i, n, 20 * np.log10(g)))
        parts.append((int(round(cur * SR)), seg))
        words += [dict(w=x['w'], s=round(cur + x['s'], 2), e=round(cur + x['e'], 2)) for x in hear(seg)]
        timeline.append(dict(index=i, section=m['section'], text=m['text'], start=round(cur, 3), end=round(cur + d, 3), wpm=round(len(m['text'].split()) / (d / 60)), take=n))
        cur += d
    hold = c['start'] + c['duration'] - old[ps[-1]['i']]['end']
    f = int(np.ceil((cur + hold - t0) * FPS - 1e-6))
    print(c['id'], 'start %.3f frames %d (v9 %d), hold after the last word %.2f s' % (t0, f, c['frames'], t0 + f / FPS - cur))
    plan.append(dict(id=c['id'], start=round(t0, 4), duration=round(f / FPS, 4), sections=c['sections'], start_frame=frame, frames=f)); frame += f
x = np.zeros(int(frame / FPS * SR), np.float32)
for i, seg in parts: x[i:i + len(seg)] += seg
raw = B / 'audio/onetake/assembled_v10.wav'; sf.write(raw, x, SR, subtype='PCM_16')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(raw), '-af', T.VOICE_CHAIN, '-ar', '48000', str(B / 'audio/narration.wav')], check=True)
(B / 'audio/timeline.json').write_text(json.dumps(timeline, indent=1)); (B / 'audio/words.json').write_text(json.dumps(words)); (B / 'plan.json').write_text(json.dumps(plan, indent=1))
out = []
for c in plan:
    out.append(f"#### {c['id']}  {c['frames']} frames  {c['duration']:.3f} s  root data-duration {(c['frames'] - .5) / 30:.4f}")
    for p in timeline:
        if p['section'] in c['sections']:
            ws = [w for w in words if p['start'] - .3 <= w['s'] <= p['end'] + .05]
            out.append(f"P{p['index']} {p['start'] - c['start']:.2f}-{p['end'] - c['start']:.2f}: " + ' '.join(f"{w['w']}@{w['s'] - c['start']:.2f}" for w in ws))
(B / 'words_local.txt').write_text('\n'.join(out), encoding='utf8')
r = sorted(t['wpm'] for t in timeline if len(t['text'].split()) >= 12)
print('film %.2f s = %d:%04.1f' % (frame / FPS, frame // 1800, frame / FPS % 60), 'narration file', sf.info(B / 'audio/narration.wav').duration, 'pace %d-%d wpm, median %d' % (r[0], r[-1], r[len(r) // 2]))
