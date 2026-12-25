"""Write the v10 script from v9's: the owner's one note on the v9 review page (shot 3a-4): the Earth's-air lines leave chapter 3a
and are "saved for later", so they now stand in 5a, where Crookes names the air as the way out.
Run from episodes/ep-003-guano:  python -X utf8 final_v10/make_script_v10.py   -> build_v10/{script.md,script_annotated.md,sections.json,map.json}
map.json: every v10 paragraph with the v9 paragraph it matches ("old", same numbers) and whether its words changed ("new")."""
import json, pathlib, shutil
A, B = pathlib.Path('final_v9/build_v9'), pathlib.Path('build_v10')
rd = lambda f: (A / f).read_text(encoding='utf8')
script, ann = rd('script.md'), rd('script_annotated.md')

def swap(s, a, b):
    assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)

AIR = " The air is almost four fifths nitrogen, but locked in tight chemical pairs. Most crops cannot use them."
OUT, IN = 'He sees one way out: the nitrogen in the air. "It is the chemist,"', ('He sees one way out: the air. Almost four fifths of it '
      'is nitrogen, but locked in tight chemical pairs that most crops cannot use. "It is the chemist,"')
for a, b in ((AIR, ''), (OUT, IN)):
    script, ann = swap(script, a, b), swap(ann, a, b)
ann = swap(ann, ' (v2) At "The air", a paper sky packed with gold N tokens locked in pairs (N≡N), label "AIR · ≈78% NITROGEN"; a wheat stalk reaches up and cannot take them.]', ' (v2)]')
ann = swap(ann, 'At "one way out", the paper sky of locked N≡N pairs from 3a returns over thin wheat.', 'At "one way out", a paper sky packed with nitrogen in locked N≡N pairs drops in over thin wheat; at "four fifths", label "AIR · ≈78% NITROGEN"; at "locked", the pairs pulse; at "most crops cannot use", a pair comes down to each of four stalks and is crossed out.')
head, rest = ann.split('\n## 1a ', 1)
head = """# White Gold (ep-003, guano, about 10½ minutes): annotated script, v10 (final)

v10 (2026-12-23) = v9 with the owner's one note on the v9 review page (shot 3a-4): the lines about the nitrogen in the air leave 3a
and stand in 5a, where the air becomes the way out. The narration is one new take of this whole script. The full notes on spine,
clues and kit grammar are in `../script_annotated.md` (v8); they still hold, except: named people are now Malthus, Pardo, Crookes,
Haber and, once, Carl Bosch (Peck and Meiggs are out). Fact base: `../facts.md` (F102: the air; F122–F123: the 1795 riot and bread).
"""
(B / 'script.md').write_text(script, encoding='utf8'); (B / 'script_annotated.md').write_text(head + '\n## 1a ' + rest, encoding='utf8')
shutil.copy2(A / 'sections.json', B / 'sections.json')
old = json.loads(rd('map.json'))
paras = [(b.split()[0], p.strip()) for b in script.split('## ')[1:] for p in b.partition('\n')[2].split('\n\n') if p.strip()]
assert len(paras) == len(old) == 43 and [s for s, _ in paras] == [m['section'] for m in old]
mp = [dict(i=i, section=s, old=i, new=t != old[i]['text'], text=t) for i, (s, t) in enumerate(paras)]
(B / 'map.json').write_text(json.dumps(mp, indent=1, ensure_ascii=False), encoding='utf8')
print(len(mp), 'paragraphs,', sum(len(t.split()) for _, t in paras), 'words; changed:', [m['i'] for m in mp if m['new']])
for m in mp:
    if m['new']: print(m['i'], m['text'])
