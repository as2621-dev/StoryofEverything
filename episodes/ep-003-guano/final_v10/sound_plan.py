"""White Gold v10 music plan: the v9 phrases moved to the final narration through build_v10/timemap.json (word-exact), written to
build_v10/audio/music_v10/cueplan.json. The effects (build_v10/c*/proj/sfx.json) are moved the same way by retime.py.
Always rebuilt from build_v9, so it is safe to rerun.   Run from episodes/ep-003-guano:  python final_v10/sound_plan.py"""
import json, os, pathlib, shutil
OLD, NEW = pathlib.Path('build_v9'), pathlib.Path('build_v10')
src, dst = OLD / 'audio/music_v9', NEW / 'audio/music_v10'; (dst / 'clips').mkdir(parents=True, exist_ok=True)
for f in ('prompts.json', 'clips.json', 'analysis.json'): shutil.copy2(src / f, dst / f)
for f in (src / 'clips').glob('*.wav'):
    if not (dst / 'clips' / f.name).exists(): os.link(f, dst / 'clips' / f.name)
start = {v: {x['id']: x['start_frame'] / 30 for x in json.load(open(d / 'plan.json'))} for v, d in (('old', OLD), ('new', NEW))}
MAP = json.load(open(NEW / 'timemap.json'))
def move(ch, t):
    """v9 film second -> v10 film second. c3 and c5 have two parts each, on either side of the air lines; a time inside the lines that
    left chapter 3 lands on the first word after them."""
    x = t - start['old'][ch]; parts = [m for k, m in MAP.items() if k[:2] == ch]
    m = next((m for m in parts if x <= m[-1][0]), parts[-1]); x = max(x, m[0][0])
    for (a, b), (c, d) in zip(m, m[1:]):
        if x <= c: return round(start['new'][ch] + b + (x - a) * (d - b) / (c - a), 3)
    return round(start['new'][ch] + m[-1][1] + x - m[-1][0], 3)
cp = json.load(open(src / 'cueplan.json', encoding='utf8'))
cp['_doc'] = cp['_doc'].replace('re-timed for the v9 cut by final_v9/sound_plan.py', 're-timed for the v10 cut by final_v10/sound_plan.py')
for x in cp['chapters']:
    ch = x['cue'][:2]
    for p in x['phrases']:
        a, b = p['in'], p['out']
        p['in'], p['out'] = move(ch, a), move(ch, b); p['phases'] = [[v, move(ch, t)] for v, t in p['phases']]
        if 'seq' in p: p['seq'] = [[f, move(ch, t), *r] for f, t, *r in p['seq']]
        print(f"{x['cue']:4} {a:7.2f}-{b:7.2f} -> {p['in']:7.2f}-{p['out']:7.2f}  ({b - a:5.1f} -> {p['out'] - p['in']:5.1f} s)", [(v, t) for v, t in p['phases']])
# With the slower final voice the mixer would pick other clips for some phrases. Keep the ones heard in v9, in the same order:
P = {x['cue']: x['phrases'] for x in cp['chapters']}
def pin(p, clips, chord):      # chord = where in the last clip the chord sits that closed the phrase in v9 (seconds)
    step = (p['out'] - p['decay'] - chord - p['in']) / (len(clips) - 1); p['seq'] = [[f, round(p['in'] + step * i, 3), False] for i, f in enumerate(clips)]
P['c3A'][0]['out'] = round(P['c3A'][0]['out'] - .4, 3)      # the coast: short enough again for its one clip
pin(P['c3A'][2], ['c3A_build_s23', 'c3A_buoyant_s53', 'c3A_buoyant_s41'], 22.37)
pin(P['c6'][0], ['c6_nordic_s11', 'c6_nordic_s23', 'c6_nordic_s37'], 29.61)
json.dump(cp, open(dst / 'cueplan.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
