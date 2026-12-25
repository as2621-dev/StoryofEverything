"""v11 narration: v10's approved one-take read, sample for sample, plus the new lines, cut from full reads of the v11 script
(same voice, same settings, never stretched; gain only): the five chapter call-outs and "Some of the money did real good."

Run from episodes/ep-003-guano after tools/tts_onetake.py has read the v11 takes (Whisper is local, on the GPU):
  uvx --with "google-genai>=2.32.0" --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" \
      --with numpy --with soundfile python -X utf8 final_v11/narration.py c2=1,c3=1,c4=1,c5=1,c6=1,money=1
Every chapter: 0.8 s of card, the call-out, GAP s, then v10's chapter as it was. "D" = how many frames later v10's picture starts.
Writes build_v11/audio/{narration.wav,timeline.json,words.json}, build_v11/plan.json, build_v11/cards.json."""
import json, pathlib, re, subprocess, sys
import numpy as np, soundfile as sf
ROOT = pathlib.Path('.').resolve().parents[1]; sys.path.insert(0, str(ROOT / 'tools'))
import tts_chunks as T, tts_onetake as O  # noqa: E402,E401
SR, FPS, LEAD, GAP = 24000, 30, .8, .9
A, B = pathlib.Path('build_v10'), pathlib.Path('build_v11')
USE = {k: int(v) for k, v in (p.split('=') for p in sys.argv[1].split(','))}
raw, sr = sf.read(A / 'audio/onetake/assembled_v10.wav', dtype='float32'); assert sr == SR
plan10, tl10, w10 = (json.loads((A / f).read_text()) for f in ('plan.json', 'audio/timeline.json', 'audio/words.json'))
items, _ = O.paragraphs(B); takes = {n: O.split_take(B / f'audio/onetake/take_{n}.wav', items) for n in set(USE.values())}
sec = {s: c['id'] for c in plan10 for s in c['sections']}
call = {sec[i['section']]: i['index'] for i in items if i['text'].startswith('Chapter ')}; money = next(i['index'] for i in items if i['text'].startswith('Some of the money'))
hop = int(.01 * SR)
def level(x): return np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, 'same') + 1e-12)
def fade(x, n=120): x = x.copy(); r = np.linspace(0, 1, n, dtype=np.float32); x[:n] *= r; x[-n:] *= r[::-1]; return x
def speech_rms(x): e = level(x); return float(np.sqrt((x[e > 10 ** (-38 / 20)] ** 2).mean()))
def onset(x, t0, t1): return t0 + int(np.argmax(level(x)[int(t0 * SR):int(t1 * SR)] > 10 ** (-36 / 20))) / SR
def quiet(x, t0, t1): return (int(t0 * SR) + int(np.argmin(level(x)[int(t0 * SR):int(t1 * SR)]))) / SR
wh = T.load_whisper()
def hear(seg):
    x16 = np.interp(np.arange(0, len(seg), SR / 16000), np.arange(len(seg)), seg).astype(np.float32)
    ss, _ = wh.transcribe(x16, language='en', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    return [dict(w=z.word.strip(), s=float(z.start), e=float(z.end)) for s in ss for z in s.words]

def new_line(key, idx, near):      # a line from a v11 take at the level of the v10 speech around it
    seg = takes[USE[key]][idx][0].astype(np.float32); ws = hear(seg)
    if key == 'money':             # only its first sentence
        k = next(i for i, w in enumerate(ws) if w['w'].lower().startswith('good')); seg = seg[:int(quiet(seg, ws[k]['s'] + .2, ws[k + 1]['e'] - .1) * SR)]; ws = ws[:k + 1]
        e = np.where(level(seg) > 10 ** (-46 / 20))[0]; seg = seg[:e[-1] + int(.06 * SR)]
    g = speech_rms(near) / speech_rms(seg); print(f'{key}: take {USE[key]}, {len(seg) / SR:.2f} s, {20 * np.log10(g):+.1f} dB, heard: {" ".join(w["w"] for w in ws)}'); return fade(seg * g), ws

plan, tl, words, cards, parts, frame = [], [], [], {}, [], 0
for c in plan10:
    x = raw[int(round(c['start'] * SR)):int(round((c['start'] + c['duration']) * SR))].copy(); t0 = frame / FPS
    ps = [dict(p, start=p['start'] - c['start'], end=p['end'] - c['start']) for p in tl10 if p['section'] in c['sections']]
    ws = [dict(w=w['w'], s=w['s'] - c['start'], e=w['e'] - c['start']) for w in w10 if c['start'] <= w['s'] < c['start'] + c['duration']]; D = 0
    if c['id'] in call:
        seg, cw = new_line(c['id'], call[c['id']], x[int(ps[0]['start'] * SR):int(ps[2]['end'] * SR)]); end = LEAD + len(seg) / SR
        if c['id'] == 'c2':        # "Start with the soil." goes
            k = next(i for i, w in enumerate(ws) if w['w'].startswith('Crops')); cut = quiet(x, ws[k - 1]['e'], ws[k]['s'] + .1); x[:int(cut * SR)] = 0; x[int(cut * SR):int(cut * SR) + 120] *= np.linspace(0, 1, 120, dtype=np.float32)
            first = onset(x, cut, ws[k]['e']); ws = ws[k:]; ps[0].update(text=ps[0]['text'].replace('Start with the soil. ', ''), start=first)
        elif c['id'] == 'c4':      # "Some of it did real good." -> "Some of the money did real good.", ending where the old line ended
            m, mw = new_line('money', money, x[int(ps[0]['start'] * SR):int(ps[0]['end'] * SR)]); k = next(i for i, w in enumerate(ws) if w['w'].startswith('good'))
            cut = quiet(x, ws[k]['s'] + .2, ws[k + 1]['e'] - .1); e = np.where(level(x[:int(cut * SR)]) > 10 ** (-46 / 20))[0][-1] / SR + .06; first = e - len(m) / SR; x[:int(cut * SR)] = 0
            pad = max(0, -first); assert pad == 0, 'the new line does not fit before the old picture'
            x[int(first * SR):int(first * SR) + len(m)] += m; ws = [dict(w=w['w'], s=first + w['s'], e=first + w['e']) for w in mw] + ws[k + 1:]
            ps[0].update(text=ps[0]['text'].replace('Some of it', 'Some of the money'), start=first)
        else: first = onset(x, max(0, ps[0]['start'] - .1), ps[0]['start'] + .5)
        D = int(np.ceil((end + GAP - first) * FPS)); name = next(w for w in cw if re.match(r'hungry|mountain|warning|air|heir|other', w['w'].lower()))
        cards[c['id']] = dict(n=int(c['id'][1]) - 1, D=D, chapter=round(LEAD + .03, 3), name=round(LEAD + name['s'], 3), end=round(end, 3), first=round(D / FPS + first, 3), out=round(max(end + .22, D / FPS + .05), 3))
        parts.append((int(round((t0 + LEAD) * SR)), seg)); it = items[call[c['id']]]
        tl.append(dict(section=it['section'], text=it['text'], start=round(t0 + LEAD, 3), end=round(t0 + end, 3), take=f'v11-{USE[c["id"]]}')); words += [dict(w=w['w'], s=round(t0 + LEAD + w['s'], 2), e=round(t0 + LEAD + w['e'], 2)) for w in cw]
    o = t0 + D / FPS; parts.append((int(round(o * SR)), x))
    tl += [dict(section=p['section'], text=p['text'], start=round(o + p['start'], 3), end=round(o + p['end'], 3), take=f'v10-{p["take"]}') for p in ps]; words += [dict(w=w['w'], s=round(o + w['s'], 2), e=round(o + w['e'], 2)) for w in ws]
    n = c['frames'] + D; plan.append(dict(id=c['id'], start=round(t0, 4), duration=round(n / FPS, 4), sections=c['sections'], start_frame=frame, frames=n)); frame += n
for i, p in enumerate(tl): p.update(index=i, wpm=round(len(p['text'].split()) / ((p['end'] - p['start']) / 60)))
assert [p['text'] for p in tl] == [i['text'] for i in items], [(a['text'][:60], b['text'][:60]) for a, b in zip(tl, items) if a['text'] != b['text']][:3]
y = np.zeros(int(round(frame / FPS * SR)) + SR, np.float32)
for i, seg in parts: y[i:i + len(seg)] += seg
y = y[:int(round(frame / FPS * SR))]; sf.write(B / 'audio/assembled_v11.wav', y, SR, subtype='PCM_16')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(B / 'audio/assembled_v11.wav'), '-af', T.VOICE_CHAIN, '-ar', '48000', str(B / 'audio/narration.wav')], check=True)
for f, v in (('audio/timeline.json', tl), ('audio/words.json', words), ('plan.json', plan), ('cards.json', cards)): (B / f).write_text(json.dumps(v, indent=1, ensure_ascii=False), encoding='utf8')
for k, v in cards.items(): print(k, v)
print('film %.2f s = %d:%04.1f, %d frames; narration file %.2f s' % (frame / FPS, frame // 1800, frame / FPS % 60, frame, sf.info(B / 'audio/narration.wav').duration))
