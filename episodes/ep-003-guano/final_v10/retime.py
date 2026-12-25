"""White Gold v10 pictures and effects: the v9 scenes moved onto the final one-take narration, word by word.
Two changes of content (owner note on v9, shot 3a-4):
  - chapter 3 loses the "Earth's air" scene (s06-air) and goes from the manure comparison straight to 1802;
  - its two facts (the air is almost four fifths nitrogen; most crops cannot use it) now stand in chapter 5, where Crookes names the air.
Also: the corner date of s08-wait follows its counter (1802–1832; it stayed on 1802 in v9), and the label EUROPE in s07-voyage stands clear of the ship.

Run from episodes/ep-003-guano:  python -X utf8 final_v10/retime.py      (reads build_v9, build_v8/c5, build_v10/{plan,timemap}.json)
Writes build_v10/c1..c6/proj. Nothing of v9 is touched."""
import json, math, pathlib, re, shutil
V9, V10, FPS = pathlib.Path('build_v9'), pathlib.Path('build_v10'), 30
SRC = {c: V9 / c / 'proj' for c in ('c1', 'c2', 'c3', 'c4', 'c6')} | {'c5': pathlib.Path('build_v8/c5/proj')}
T = json.loads((V10 / 'timemap.json').read_text()); PLAN = {c['id']: c for c in json.loads((V10 / 'plan.json').read_text())}
WARP = pathlib.Path('final_v10/warp.js').read_text(encoding='utf8')

def at(p, x):
    if x <= p[0][0]: return p[0][1] + x - p[0][0]
    if x >= p[-1][0]: return p[-1][1] + x - p[-1][0]
    i = next(i for i in range(1, len(p)) if p[i][0] >= x); (a, b), (c, d) = p[i - 1], p[i]; return b + (x - a) * (d - b) / (c - a)
frame = lambda t, f=round: f(t * FPS - (1e-6 if f is math.ceil else 0)) / FPS
sub1 = lambda s, a, b: (s.replace(a, b) if s.count(a) == 1 else (_ for _ in ()).throw(AssertionError((s.count(a), a[:90]))))

# chapter 5: from the "the" of "the air" the scene runs at the pace of the new words, and everything from the quote on waits ADD s longer
(CO, CN), (QO, QN) = T['c5A'][-1], T['c5B'][0]; ADD = round((QN - CN) - (QO - CO), 3); SAY = lambda t: round(CO + t - CN, 2)   # new chapter time -> scene clock
AIR = T['c5A'] + [[x + ADD, y] for x, y in T['c5B']]
def part(ch, sid):
    if ch == 'c3': return T['c3A'] if sid < 's06' else T['c3B']
    if ch == 'c5': return AIR if sid == 'air' else T['c5A']
    return T[ch]

def air(s):
    """chapter 5's air beat: the share on "four fifths", the pairs pulse on "tight chemical pairs", four crops cannot use them on "cannot use" """
    w = {k: SAY(v) for k, v in W5.items()}
    s = sub1(s, '  <script src="assets/c5/c5art.js"></script>', '  <script src="assets/c5/c5art.js"></script>\n  <script src="assets/c3/c3.js"></script>')
    s = sub1(s, 'air.drift(tl, 28.6, 37.0, 6);', f'air.drift(tl, 28.6, {37 + ADD:.2f}, 6);')
    s = sub1(s, '      airLab.in(tl, 29.5);\n      tl.to(airLab.el, { opacity: 0, duration: 0.4 }, 36.3);\n', '')
    s = sub1(s, '      Kit.exit(tl, 38.6, thin, { style: "lift", stagger: 0.03 });\n', '')
    s = sub1(s, 'WG.quote(st, { x: 500, y: 410, w: 920, size: 50,', 'WG.quote(st, { x: 500, y: 350, w: 920, size: 50,')      # room for the crossed pairs under it
    return sub1(s, '      tl.to({}, { duration: 0.01 }, 91.64);\n', f'''      tl.to({{}}, {{ duration: 0.01 }}, 91.64);

      // ---------------- v10 (owner note 3a-4): the two facts about the air, saved from chapter 3, land here before the chemist's quote
      const ADD = {ADD};
      tl.shiftChildren(ADD, false, 31.0);                        // the quote and all that follows wait for them
      airLab.in(tl, {w['four'] - .05:.2f});                                    // "four fifths of it is nitrogen"
      // "locked in tight chemical pairs": the lowest row tightens, pair by pair
      air.pairs.slice(-8).forEach((q, k) => tl.fromTo(q.art, {{ scale: 1, transformOrigin: "50% 50%" }}, {{ scale: 1.28, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1, transformOrigin: "50% 50%", immediateRender: false }}, {w['locked']:.2f} + k * 0.15));
      // "that most crops cannot use": the bed of four crops from chapter 3; a locked pair comes down to each and is crossed out on "cannot"
      tl.to(airLab.el, {{ opacity: 0, duration: 0.3 }}, {w['that'] - .45:.2f});
      Kit.exit(tl, {w['that'] - .45:.2f}, thin, {{ style: "lift", stagger: 0.015, dur: 0.3 }});
      const bed = C3.cut(st, [{{ d: "M-590,-4 C-400,-14 -200,2 0,-8 C200,-16 400,2 590,-6 L590,140 L-590,140Z", fill: "#7A5A3A" }}, {{ d: "M-590,-4 C-400,-14 -200,2 0,-8 C200,-16 400,2 590,-6 L590,16 L-590,16Z", fill: "#94693F", flat: true }}], {{ x: 830, y: 915 }});
      bed.place(tl, {w['that'] - .2:.2f}, {{ from: "bottom" }});
      const beds = [bed], locked = [];
      [["WHEAT", () => WG.icons.wheat().map((q) => Object.assign({{}}, q)), 2.3, -101], ["MAIZE", C3.maize, 1.6, 0], ["POTATO", C3.potato, 1.45, 0], ["TURNIP", C3.turnip, 1.3, 0]].forEach(([name, art, sc, dy], i) => {{
        const x = 410 + i * 280, y = 915 + dy, c = C3.cut(st, art, {{ x, y, scale: sc }});
        c.place(tl, {w['that'] - .05:.2f} + i * 0.09, {{ from: "bottom" }});
        const lab = WG.label(st.top, [x, 1043], name, {{ anchor: "middle", size: 32, color: "#F1EBDC", halo: false }});
        lab.in(tl, {w['that'] + .1:.2f} + i * 0.09); beds.push(c, lab.el);
        const pair = WG.n2(st, {{ x, y: 515, size: 74 }});
        tl.fromTo(pair.el, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15, immediateRender: true }}, {w['crops'] - .1:.2f} + i * 0.05);
        pair.moveTo(tl, {w['crops'] - .1:.2f} + i * 0.05, {{ y: 644 }}, 0.42, "power2.in");
        const cross = C3.cut(st, [{{ d: "M-46,-40 L46,40 M46,-40 L-46,40", stroke: "#C0392B", sw: 15 }}], {{ x, y: 644 }});
        cross.place(tl, {w['cannot'] + .12:.2f} + i * 0.08, {{ from: "top", dist: 16, dur: 0.35 }}); locked.push(pair, cross);
      }});
      Kit.exit(tl, 35.9 + ADD, locked, {{ style: "lift", stagger: 0.02, dur: 0.35 }});      // with the quote card
      Kit.exit(tl, 38.6 + ADD, beds, {{ style: "lift", stagger: 0.03 }});
''')

al = json.loads((V10 / 'align.json').read_text())['v10'][28]; t5 = PLAN['c5']['start']
W5 = {k: next(w[1] for w in al if w[0].strip('.,"“”') == k) - t5 for k in ('four', 'locked', 'that', 'crops', 'cannot')}
for ch, src in SRC.items():
    dst = V10 / ch / 'proj'; shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns('chapter.mp4', 'render.log', '.hyperframes', 'snapshots', 'renders', 'sfx.json', 's06-air.html', 's1-england.html'))
    h = (src / 'index.html').read_text(encoding='utf8')
    if ch == 'c3': h, k = re.subn(r'      <div id="s06-air".*?</div>\n', '', h, flags=re.S); assert k == 1
    tag = re.compile(r'<div id="([\w-]+)"[^>]*?data-composition-src[^>]*?data-start="([\d.]+)" data-duration="([\d.]+)"', re.S)
    sc = [(m[1], float(m[2]), float(m[3])) for m in tag.finditer(h)]; root = (PLAN[ch]['frames'] - .5) / FPS; new, maps = {}, {}
    for i, (sid, s0, D) in enumerate(sc):
        m = part(ch, sid); n0 = max(0.0, frame(at(m, s0))) if s0 else 0.0
        end = frame(at(m, s0 + D + (ADD if sid == 'air' else 0)), math.ceil)
        if i + 1 < len(sc) and sid != 'peril': nx = sc[i + 1]; end = max(end, frame(at(part(ch, nx[0]), nx[1] + .5), math.ceil) + 1 / FPS)    # stay under the next scene until it has faded in
        if i == len(sc) - 1: end = root
        new[sid] = (n0, end - n0); L = D + (ADD if sid == 'air' else 0)
        xs = [0.0] + [x - s0 for x, _ in m if .02 < x - s0 < L - .02] + [L]; maps[sid] = [[round(x, 3), round(at(m, x + s0) - n0, 3)] for x in xs]
    h = tag.sub(lambda m: re.sub(r'data-start="[\d.]+" data-duration="[\d.]+"', 'data-start="%.4f" data-duration="%.4f"' % new[m[1]], m[0]), h)
    h, k = re.subn(r'(data-composition-id="main" data-start="0" data-duration=")[\d.]+', r'\g<1>%.4f' % root, h); assert k == 1
    h, k = re.subn(r'<!-- White Gold v\d+.*?-->', f'<!-- White Gold v10, chapter {ch}: {PLAN[ch]["frames"]} frames. The v9 scenes on the final one-take narration (final_v10/retime.py). -->', h, flags=re.S); assert k == 1
    (dst / 'index.html').write_text(h, encoding='utf8', newline='\n')
    (dst / 'assets/warp.js').write_text(WARP.replace('/*MAP*/{}', json.dumps(maps)), encoding='utf8', newline='\n')
    for f in sorted((dst / 'compositions').glob('*.html')):
        s = f.read_text(encoding='utf8'); assert f.stem in new, f
        s = sub1(s, '<script src="assets/vendor/gsap.min.js"></script>', '<script src="assets/vendor/gsap.min.js"></script>\n  <script src="assets/warp.js"></script>')
        s, k = re.subn(r'window\.__timelines\[([^\]]+)\] = (tl|outer);', r'window.__timelines[\1] = WARP(\1, \2);', s); assert k == (0 if ch == 'c6' else 1), (f, k)
        if f.stem == 'air': s = air(s)
        if f.stem == 's07-voyage': s = sub1(s, '"EUROPE", { size: 36, pos: "r" }', '"EUROPE", { size: 36, pos: "r", dx: 62, dy: 40 }')      # the docked ship covered the E
        if f.stem == 's08-wait': s = sub1(s, '      // dust settles on the sack\n', '      Kit.setDate(tl, w(63.4), "1802–1832");              // v10: the corner date follows the counter\n      // dust settles on the sack\n')
        f.write_text(s, encoding='utf8', newline='\n')
    if ch == 'c6': f = dst / 'assets/c6/c6.js'; f.write_text(sub1(f.read_text(encoding='utf8'), 'window.__timelines[id] = sc.tl;', 'window.__timelines[id] = WARP(id, sc.tl);'), encoding='utf8', newline='\n')
    if ch == 'c5': (dst / 'assets/c3').mkdir(); shutil.copy2(SRC['c3'] / 'assets/c3/c3.js', dst / 'assets/c3/c3.js')
    # effects: same sounds on the same words
    fx = json.loads((V9 / ch / 'proj/sfx.json').read_text(encoding='utf8')); out = []
    for x in fx:
        t = x['t']
        if ch == 'c3' and T['c3A'][-1][0] < t < T['c3B'][0][0] - .5: print('  effect left out with its scene:', t, x['note']); continue
        m = T[ch] if ch in T else T['c3A'] if ch == 'c3' and t <= T['c3A'][-1][0] else T['c3B'] if ch == 'c3' else T['c5A'] if t <= CO else T['c5B']
        y = dict(x, t=round(at(m, t), 3))
        if 'dur' in x: y['dur'] = round(at(m, t + x['dur']) - at(m, t), 2)
        out.append(y)
    if ch == 'c5': out += [dict(t=round(W5['that'] - .2, 3), sfx='paper_slide', gain_db=-13, note='the bed of four crops placed'), dict(t=round(W5['cannot'] + .1, 3), sfx='paper_rustle', gain_db=-12, note='locked pairs crossed out over the crops')]
    out.sort(key=lambda x: x['t']); (dst / 'sfx.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf8')
    print(ch, PLAN[ch]['frames'], 'frames;', ' '.join('%s %.2f+%.2f' % (a, *b) for a, b in new.items()), ';', len(out), 'effects')
print('chapter 5 waits %.2f s for the air beat; scene clock of its words:' % ADD, {k: SAY(v) for k, v in W5.items()})
