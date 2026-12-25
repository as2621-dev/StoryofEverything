"""White Gold v11 script = v10 plus the owner's request of 2026-12-24: every chapter is called out ("Chapter one, the hungry soil."),
as in the approved nutmeg film. Two old lines make room for the call-outs: "Start with the soil." goes (the call-out says it) and
"Some of it did real good" becomes "Some of the money did real good" ("it" pointed across the chapter break).
Run from episodes/ep-003-guano:  python -X utf8 final_v11/make_script_v11.py   -> build_v11/{script.md,script_annotated.md,sections.json}"""
import pathlib, re, shutil
B = pathlib.Path('build_v11'); B.mkdir(exist_ok=True)
CALL = [('2a', 1, 'one', 'the hungry soil', 'wheat'), ('3a', 2, 'two', 'the mountain', 'white heap'), ('4a', 3, 'three', 'the warning', 'hourglass'),
        ('5a', 4, 'four', 'the air', 'two rings'), ('6a', 5, 'five', 'the other treasure', 'drop of oil')]
def sub(t, a, b):
    assert t.count(a) == 1, (t.count(a), a); return t.replace(a, b)
for f in ('script.md', 'script_annotated.md'):
    t = (pathlib.Path('final_v10/build_v10') / f).read_text(encoding='utf8').replace('\r\n', '\n'); ann = 'annotated' in f
    t = sub(t, 'Start with the soil. Crops need', 'Crops need'); t = sub(t, 'Some of it did real good.', 'Some of the money did real good.')
    for sec, n, word, name, icon in CALL:
        line = f'Chapter {word}, {name}.'; m = re.search(rf'^## {sec} .*\n\n', t, re.M); head = m.group(0)
        if ann:
            card = f'[VISUAL: a clean cream card, as in ep-001: "Chapter {n}" lands on "Chapter", the {icon} and "{name.title()}" on the name; square {n} at the top right lights up on "Chapter". The card fades into the first picture.]'
            t = sub(t, head + '[PAUSE 3s]\n\n', f'{head}[PAUSE 3s]\n\n{card}\n\n{line}\n\n[PAUSE 1s]\n\n')
        else: t = sub(t, head, head + line + '\n\n')
    if ann:
        t = sub(t, '# White Gold (ep-003, guano, about 10½ minutes): annotated script, v10 (final)\n', '# White Gold (ep-003, guano, about 11 minutes): annotated script, v11 (final)\n\nv11 (2026-12-24) = v10 plus the owner\'s request: no squares at the top until the five chapters are named, and every chapter called out,\nin the voice and on a card. "Start with the soil." is gone and "Some of it" is now "Some of the money". The channel\'s own music (`score/`).\n')
        t = sub(sub(t, '`../script_annotated.md` (v8)', '`script_annotated.v8.md`'), '`../facts.md`', '`facts.md`')
    (B / f).write_text(t, encoding='utf8', newline='\n')
shutil.copy2('build_v10/sections.json', B / 'sections.json')
