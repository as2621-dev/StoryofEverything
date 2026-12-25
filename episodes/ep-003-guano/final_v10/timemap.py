"""Time map from the v9 cut to the v10 narration, so that every v9 picture cue lands on the same word of the new take.
Its points are the word starts, and the ends of words before a pause, that final_v10/align.py measured in both recordings. They are
thinned to the few that keep every word within TOL, so the pictures play at an even speed.

Run from episodes/ep-003-guano:  uvx --with numpy python -X utf8 final_v10/timemap.py
Writes build_v10/timemap.json: {part: [[old, new], ...]} in chapter seconds, for c1, c2, c3A, c3B, c4, c5A, c5B, c6. Chapters 3 and 5 come in
two parts because their text changed: c3A ends with "manure." (the two air sentences that followed are gone), c3B starts on "In 1802"; c5A ends
on the first word after "one way out:", c5B starts on "It is the chemist"."""
import json, pathlib
import numpy as np
A, B, TOL = pathlib.Path('build_v9'), pathlib.Path('build_v10'), 0.07
rd = lambda f: json.loads(f.read_text(encoding='utf8'))
al, ot, op, np_ = rd(B / 'align.json'), rd(A / 'audio/timeline.json'), rd(A / 'plan.json'), rd(B / 'plan.json')
ow, nw, sec = al['v9'], al['v10'], {p['index']: p['section'] for p in ot}
at = lambda ws, phrase: next(i for i in range(len(ws)) if [w[0] for w in ws[i:i + len(phrase.split())]] == phrase.split())

def thin(p):
    """Douglas-Peucker on the new time: keep the points that hold every other point within TOL"""
    p = np.array(p); keep = {0, len(p) - 1}; todo = [(0, len(p) - 1)]
    while todo:
        a, b = todo.pop()
        if b - a < 2: continue
        x = p[a:b + 1]; d = np.abs(np.interp(x[:, 0], x[[0, -1], 0], x[[0, -1], 1]) - x[:, 1]); k = int(d.argmax())
        if d[k] > TOL: keep.add(a + k); todo += [(a, a + k), (a + k, b)]
    return p[sorted(keep)]

out = {}
for c, d in zip(op, np_):
    parts, cur = [], [(c['start'], d['start'])]
    for i in [k for k, s in sec.items() if s in c['sections']]:
        o, n = ow[i], nw[i]; m = min(len(o), len(n)); cut = m
        if i == 12: cut = at(o, 'The air is'); assert cut == len(n)
        if i == 28: cut = at(o, 'the nitrogen'); assert n[cut][0] == 'the' and n[cut + 1][0] == 'air.'
        assert [w[0] for w in o[:cut]] == [w[0] for w in n[:cut]], i
        def add(o, n, cur):
            for k, (u, v) in enumerate(zip(o, n)):
                cur.append((u[1], v[1])); nx = k + 1 < len(o)
                if not nx or o[k + 1][1] - u[2] > .15 or n[k + 1][1] - v[2] > .15: cur.append((u[2], v[2]))
        add(o[:cut], n[:cut], cur)
        if i == 12: parts.append(cur); cur = []
        if i == 28:
            cur.append((o[cut][1], n[cut][1])); parts.append(cur); cur = []; add(o[at(o, '“It is' if '“It' in [w[0] for w in o] else '"It is'):], n[at(n, '“It is' if '“It' in [w[0] for w in n] else '"It is'):], cur)
    cur.append((c['start'] + c['duration'], d['start'] + d['duration'])); parts.append(cur)
    for part, ab in zip(parts, 'AB' if len(parts) > 1 else [' ']):
        r = []
        for x, y in sorted((x - c['start'], y - d['start']) for x, y in part):
            if not r or (x > r[-1][0] + .02 and y > r[-1][1] + .02): r.append((x, y))
        t = thin(r); r = np.array(r); err = np.abs(np.interp(r[:, 0], t[:, 0], t[:, 1]) - r[:, 1]); k = (c['id'] + ab).strip(); out[k] = [[round(float(x), 3), round(float(y), 3)] for x, y in t]
        sp = np.diff(t[:, 0]) / np.diff(t[:, 1]); w = np.diff(t[:, 1]); o_ = np.argsort(sp); cw = np.cumsum(w[o_]) / w.sum(); q = lambda f: sp[o_][min(len(sp) - 1, np.searchsorted(cw, f))]
        print('%-4s%4d -> %3d points, words off by at most %.3f s; picture speed (share of the time) 2%%: %.2f  10%%: %.2f  median %.2f  90%%: %.2f  98%%: %.2f, extremes %.2f..%.2f' % (k, len(r), len(t), err.max(), q(.02), q(.1), q(.5), q(.9), q(.98), sp.min(), sp.max()))
(B / 'timemap.json').write_text(json.dumps(out))
