"""Exact word times in the v9 and v10 narrations: the known text is force-aligned to the sound (wav2vec2 CTC, local, CPU).
Whisper folds pauses into words, so its starts are not good enough to move pictures by. After a pause a word starts where the sound does.

Run from episodes/ep-003-guano:
  uvx --python 3.12 --with torch==2.6.0 --with torchaudio==2.6.0 --with numpy --with soundfile python -X utf8 final_v10/align.py
Writes build_v10/align.json: {"v9": [paragraph: [[word, start, end, score], ...]], "v10": ...} in film seconds."""
import json, pathlib, re
import numpy as np, soundfile as sf, torch, torchaudio
import torchaudio.functional as F
B = torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H; model = B.get_model().eval(); D = {c: i for i, c in enumerate(B.get_labels())}; SR = 24000
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
two = lambda n: ONES[n] if n < 20 else TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
def say(w):
    m = re.fullmatch(r'(\d\d)(\d\d)(s?)', re.sub(r'[^0-9s]', '', w)) if re.search(r'\d{4}', w) else None
    if not m: return re.sub(r"[^A-Z' ]", ' ', w.upper().replace('’', "'")).strip()
    a, b = int(m[1]), int(m[2])
    if m[0] == '2001': return 'TWO THOUSAND AND ONE' if SAY2001 else 'TWO THOUSAND ONE'
    t = two(a) + ' ' + ('hundred' if b == 0 else 'o ' + ONES[b] if b < 10 else two(b)); return (t[:-1] + 'ies' if m[3] else t).upper()
def quiet(x, least=0.12):
    env = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same'))[::240]; q = env < np.percentile(env, 95) * 10 ** (-30 / 20)
    e = np.flatnonzero(np.diff(np.r_[0, q.astype(int), 0])); return [(a * .01, b * .01) for a, b in zip(e[::2], e[1::2]) if (b - a) * .01 >= least]
def words(x, text):
    """[[word, start, end, score]] of one paragraph, in s from its first sample"""
    pad = int(.3 * SR); y = np.r_[np.zeros(pad, np.float32), x, np.zeros(pad, np.float32)]
    w16 = torchaudio.functional.resample(torch.from_numpy(y)[None], SR, 16000)
    with torch.inference_mode(): em = torch.log_softmax(model(w16)[0], -1)
    toks, owner, ws = [], [], text.replace('—', ' — ').split(); ws = [w for w in ws if re.search(r'\w', w)]
    for i, w in enumerate(ws):
        for part in say(w).split():
            if toks: toks.append(D['|']); owner.append(-1)
            toks += [D[c] for c in part]; owner += [i] * len(part)
    al, sc = F.forced_align(em, torch.tensor([toks]), blank=0); sp = F.merge_tokens(al[0], sc[0].exp()); assert len(sp) == len(toks)
    k = w16.shape[1] / 16000 / em.shape[1]; out = []
    for i, w in enumerate(ws):
        s = [z for z, o in zip(sp, owner) if o == i]; out.append([w, s[0].start * k - .3, s[-1].end * k - .3, float(np.mean([z.score for z in s]))])
    q = quiet(x)
    for i, w in enumerate(out):                # a word after a pause starts where the sound does
        g = [(a, b) for a, b in q if (out[i - 1][1] if i else -1) < b <= w[1] + .12 and b > w[1] - .25]
        if g: w[1] = g[-1][1]
    for i, w in enumerate(out):                # and a word before a pause ends where the sound does
        nx = out[i + 1][1] if i + 1 < len(out) else len(x) / SR; g = [a for a, b in q if a > w[1] + .03 and b <= nx + .02]; w[2] = g[0] if g else min(max(w[2], w[1] + .02), nx)
    out[0][1] = max(0.0, min(out[0][1], .15)) if not q or q[0][0] > .02 else out[0][1]
    return out
res = {}
for lab, d, raw in (('v9', 'build_v9', 'assembled_v9.wav'), ('v10', 'build_v10', 'assembled_v10.wav')):
    tl = json.loads(pathlib.Path(d, 'audio/timeline.json').read_text(encoding='utf8')); x, _ = sf.read(f'{d}/audio/onetake/{raw}', dtype='float32'); res[lab] = []
    for p in tl:
        seg = x[int(p['start'] * SR):int(p['end'] * SR)]; best = None
        for SAY2001 in ((0, 1) if '2001' in p['text'] else (0,)):
            r = words(seg, p['text']); m = np.mean([w[3] for w in r]); best = (m, r) if best is None or m > best[0] else best
        res[lab].append([[w[0], round(p['start'] + w[1], 3), round(p['start'] + w[2], 3), round(w[3], 2)] for w in best[1]])
    sc = [w[3] for r in res[lab] for w in r]; print(lab, len(sc), 'words, mean score %.2f; weak:' % np.mean(sc), [(i, w[0], w[1], w[3]) for i, r in enumerate(res[lab]) for w in r if w[3] < .35])
pathlib.Path('build_v10/align.json').write_text(json.dumps(res))
