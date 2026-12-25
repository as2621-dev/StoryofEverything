"""White Gold v11 sound: the channel's own score, performed to the narration by tools/score_mix.py (final_v11/music_plan.json). The voice
treatment and the sound effects are those of the approved v10 mix (tools/sound_mix_v2.py): breaths 8 dB down, silence after the last word,
no synthetic interface sounds, stamps by weight, surf capped, slow fades on beds.
Run from the repo root (about two minutes):
  uv run --no-project --python 3.12 --with numpy --with scipy --with soundfile --with soxr --with pyloudnorm python -X utf8 episodes/ep-003-guano/final_v11/mix.py"""
import json, pathlib, re, sys
import numpy as np
EP = pathlib.Path(__file__).resolve().parents[1] / 'build_v11'; sys.path.insert(0, str(EP.parents[2] / 'tools'))
import score_mix as M; from breaths import find_breaths  # noqa: E402,E702
SR = M.SR; _load = M.load
UI = {'ui_pop', 'ui_click_soft', 'ui_whoosh', 'ui_whoosh_short', 'ui_whoosh_cinematic', 'ui_riser', 'ui_typing'}

def load(f):
    x = _load(f)
    if pathlib.Path(f).name == 'narration.wav':
        g = np.zeros(len(x))
        for a, b, _ in find_breaths(x.mean(1), SR): g[int(a * SR):int(b * SR)] = -8
        x = x * (10 ** (M.smooth(g, .015) / 20))[:, None]; e = int((json.loads((EP / 'audio/words.json').read_text(encoding='utf8'))[-1]['e'] + .2) * SR)
        x[e:e + 960] *= np.linspace(1, 0, 960)[:, None]; x[e + 960:] = 0
    return x

def effects(ep, build, plan, turns, total_n, turn_db):
    D = M.ROOT / 'assets/sfx'; man = json.loads((D / 'manifest.json').read_text(encoding='utf8')); out = np.zeros((total_n, 2)); placed, turn, cache = [], {}, {}
    def get(fn):
        if fn not in cache: x = _load(D / fn); i = np.where(np.abs(x).max(1) > 3e-4)[0]; cache[fn] = x[i[0]:i[-1] + 1]
        return cache[fn]
    def add(y, t): a = int(max(0, t) * SR); y = y[int(max(0, -t) * SR):][:max(0, total_n - a)]; out[a:a + len(y)] += y
    def hit(x, T, db): y = M.gain(x, -1 - 20 * np.log10(np.abs(x).max() + 1e-9) + db); add(y, T + 1 / 30 - np.argmax(np.abs(y[:int(1.5 * SR)]).max(1)) / SR)
    for ch in plan:
        for c in json.loads((ep / build / ch['id'] / 'proj/sfx.json').read_text(encoding='utf8')):
            nm, g = c['sfx'], float(c.get('gain_db', 0)); assert nm in man, nm
            if nm in UI: assert not c.get('allow_ui'); continue
            if nm == 'stamp':
                w = c.get('weight') or ('heavy' if re.search(r'reveal|default', c.get('note', ''), re.I) else 'light')
                if w == 'heavy': nm, g = 'ui_impact_bass_1', -3.; c.pop('take', None)
                else: c['take'] = 0 if w == 'medium' else 1; g = min(g, -9) if w == 'light' else g
            if nm == 'waves': c.setdefault('take', 0); g = min(g, -12)
            k = turn.get(nm, 0); fn = man[nm][int(c.get('take', k)) % len(man[nm])]['file']; x = get(fn); T = ch['start_frame'] / 30 + float(c['t'])
            if ch['id'] == 'c2' or not c.get('note', '').startswith('chapter card'): turn[nm] = k + 1      # the new cards do not shift the takes v10 used (chapter 1's replaces an old one)
            if nm in M.BEDS or c.get('dur'):
                n = int(float(c.get('dur', min(len(x) / SR, 6))) * SR); y = M.gain(x, -19 - M.lufs(x)); s = np.linspace(0, np.pi / 2, SR)[:, None]
                while len(y) < n: y = np.concatenate([y[:-SR], y[-SR:] * np.cos(s) + y[:SR] * np.sin(s), y[SR:]])
                y = y[:n].copy(); fd = min(2 * SR, n // 4); s = np.linspace(0, np.pi / 2, fd)[:, None]; y[:fd] *= np.sin(s); y[-fd:] *= np.cos(s); add(M.gain(y, -13 + g), T)
            else: hit(x, T, -14 + g)
            placed.append(dict(ch=ch['id'], t=round(T, 3), sfx=nm, file=fn, note=c.get('note', '')))
    for T in turns: hit(get(man['ui_impact_bass_2'][0]['file']), T, turn_db); placed.append(dict(ch='turn', t=round(T, 3), sfx='ui_impact_bass_2', note='chapter turn'))
    return out, placed

M.load, M.effects = load, effects
sys.argv = ['score_mix.py', str(EP), '.', '--plan', str(EP.parent / 'final_v11/music_plan.json'), '--out', str(EP / 'audio/score')]
M.main()
