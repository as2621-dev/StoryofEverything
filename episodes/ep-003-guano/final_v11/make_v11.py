"""White Gold v11 projects = v10's, every picture at its old moment inside its chapter, plus the owner's requests of 2026-12-24:
  - the channel's full name in the corner of every shot (kit text and lettering as in ep-001),
  - no squares at the top until the five chapters are named; then each square appears on its name,
  - every chapter opens with a card that calls it out (final_v11/card.html), timed by build_v11/cards.json from final_v11/narration.py.
Run from episodes/ep-003-guano:  python -X utf8 final_v11/make_v11.py   (rebuilds build_v11/c1..c6/proj from build_v10, so it is safe to rerun)"""
import json, pathlib, re, shutil
A, B = pathlib.Path('build_v10'), pathlib.Path('build_v11')
cards = json.loads((B / 'cards.json').read_text(encoding='utf8')); plan = {c['id']: c for c in json.loads((B / 'plan.json').read_text())}
OLD, NEW = '"STORY OF EVERYTHING"', '"STORY OF EVERYTHING INTERESTING"'
INFO = {'c2': ('wheat', 'The Hungry Soil', 'ENGLAND, 1700s'), 'c3': ('rock', 'The Mountain', 'PERU'), 'c4': ('hourglass', 'The Warning', 'PERU, 1854'),
        'c5': ('rings', 'The Air', 'BRISTOL, 1898'), 'c6': ('oil', 'The Other Treasure', 'NORTH SEA, 23 DECEMBER 1969')}
def edit(f, *pairs):
    t = f.read_text(encoding='utf8')
    for a, b in pairs:
        assert t.count(a) == 1, (str(f), t.count(a), a); t = t.replace(a, b)
    f.write_text(t, encoding='utf8', newline='\n')
for c in plan:
    P = B / c / 'proj'; shutil.rmtree(P, ignore_errors=True)
    shutil.copytree(A / c / 'proj', P, ignore=shutil.ignore_patterns('chapter.mp4', 'snapshots', 'node_modules', '*.log'))
    for f in [*P.rglob('*.html'), *P.rglob('*.js')]:
        if 'vendor' in f.parts: continue
        t = f.read_text(encoding='utf8')
        if OLD in t: f.write_text(t.replace(OLD, NEW), encoding='utf8', newline='\n')
    edit(P / 'assets/kit/kit.css', ('font-size: 18px; font-weight: 600; letter-spacing: 0.3em; line-height: 1; }', 'font-size: 15px; font-weight: 600; letter-spacing: 0.08em; line-height: 1; }'))
    C = P / 'compositions'
    if c == 'c1':
        for s in ('s1-map', 's1-mob', 's1-book', 's2-globe', 's3-peru'): edit(C / f'{s}.html', ('reasons: WG.reasons, active: -1,', 'reasons: false,'))
        edit(C / 's4-questions.html',
             ('      st.fadeIn(tl, 0, 0.45);\n', '      st.fadeIn(tl, 0, 0.45);\n      const bar = st.reasons; bar.items.forEach((it) => gsap.set(it.el, { opacity: 0 }));   // v11: no squares until each chapter is named\n'),
             ('        Kit.setReason(tl, T(w), i, st);\n', '        tl.fromTo(bar.items[i].el, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, T(w));\n        Kit.setReason(tl, T(w), i, st);\n'),
             ('      tl.to({}, { duration: 0.01 }, LEN - 0.01);', '      Kit.setReason(tl, T(73.6), -1, st);   // v11: none lit until "Chapter one"\n\n      tl.to({}, { duration: 0.01 }, LEN - 0.01);'))
        continue
    k = cards[c]; d = k['D'] / 30; icon, title, date = INFO[c]; ln = round(k['out'] + .45, 3)
    if c == 'c2':          # v8's own opening card ("The Soil", no spoken chapter then) makes way for the chapter card
        f = C / 'soil.html'; s, m = re.subn(r'      // ---------- opening card .*?(?=      outer\.add\(tl, SHIFT\);)', '', f.read_text(encoding='utf8'), flags=re.S); assert m == 1
        f.write_text(s, encoding='utf8', newline='\n')
    if c == 'c3': edit(C / 's01-coast.html', ('active: 0,', 'active: 1,'))
    if c == 'c5': edit(C / 'peril.html', ('date: "1879", reasons: WG.reasons, active: 2,', 'date: "BRISTOL, 1898", reasons: WG.reasons, active: 3,'), ('      Kit.setDate(tl, 0.1, "BRISTOL, 1898");\n', ''))
    if c == 'c6': edit(C / 'c6a-rig.html', ('active: 3 }', 'active: 4 }'))
    par = dict(n=k['n'], icon=icon, title=title, date=date, chapter=k['chapter'], name=k['name'], out=k['out'], len=ln)
    (C / 'card.html').write_text(pathlib.Path('final_v11/card.html').read_text(encoding='utf8').replace('/*CARD*/{}', json.dumps(par)), encoding='utf8', newline='\n')
    t = (P / 'index.html').read_text(encoding='utf8'); root = re.search(r'<div id="root".*?>', t).group(0)
    body = t.split(root)[1]; body = re.sub(r'data-start="([\d.]+)"', lambda m: f'data-start="{float(m.group(1)) + d:.4f}"', body)
    card = f'\n      <div id="card" class="clip" data-composition-id="card" data-composition-src="compositions/card.html"\n        data-start="0.0000" data-duration="{ln:.4f}" data-track-index="9" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: 50"></div>'
    t = t.split(root)[0] + re.sub(r'data-duration="[\d.]+"', f'data-duration="{(plan[c]["frames"] - .5) / 30:.4f}"', root) + card + body
    t = re.sub(r'<!-- White Gold v10, chapter (c\d): \d+ frames\..*?-->', lambda m: f'<!-- White Gold v11, chapter {c}: {plan[c]["frames"]} frames. The chapter card, then the v10 scenes {k["D"]} frames later (final_v11/make_v11.py). -->', t)
    (P / 'index.html').write_text(t, encoding='utf8', newline='\n')
    S = json.loads((P / 'sfx.json').read_text(encoding='utf8')); n0 = len(S)
    if c == 'c2': S = [x for x in S if x['t'] > 1]        # the soil no longer lands on an opening card: it waits under the chapter card
    for x in S: x['t'] = round(x['t'] + d, 3)
    S.insert(0, dict(t=round(k['name'], 3), sfx='paper_slide', gain_db=-8, note='chapter card: the picture lands on the name'))
    (P / 'sfx.json').write_text(json.dumps(S, indent=1, ensure_ascii=False), encoding='utf8', newline='\n'); print(c, plan[c]['frames'], 'frames, scenes', k['D'], 'frames later,', n0, '->', len(S), 'effects')
left = [str(f) for f in B.glob('c*/proj/**/*') if f.suffix in ('.html', '.js') and OLD in f.read_text(encoding='utf8', errors='ignore')]; assert not left, left
