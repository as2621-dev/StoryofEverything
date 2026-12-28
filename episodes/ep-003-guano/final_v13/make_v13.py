"""White Gold v13 = v12 with the changes the owner asks for on the v12 review page. So far one shot:
6b-1 (owner, 2026-12-27): the law book at the start is bigger and opens (final_v13/law_book.js). Its title stays inside the gilt frame, the two pages show
two different things, and the card that repeated the title is gone. The background, the timing, the sound and everything after the book are v12's own.
Only chapter 6 changes; v12 took it from v11.
Run from episodes/ep-003-guano:  python -X utf8 final_v13/make_v13.py [folder that holds build_v11]   (rebuilds build_v13/c6/proj, safe to rerun)"""
import pathlib, shutil, sys
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
A, B = SRC / 'build_v11/c6/proj', pathlib.Path('build_v13/c6/proj')
if B.exists(): shutil.rmtree(B)
shutil.copytree(A, B, ignore=shutil.ignore_patterns('chapter.mp4', 'snapshots', 'node_modules', '.hyperframes', '*.log'))


def patch(name, pairs):
    f = B / name; t = f.read_text(encoding='utf8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80]); t = t.replace(a, b)
    f.write_text(t, encoding='utf8', newline='\n')


js = (B / 'assets/c6/c6.js').read_text(encoding='utf8')
old = js[js.index('  // Bound statute book, closed'):js.index('  // Coin (gold disc) for money flows.')]
patch('assets/c6/c6.js', [(old, pathlib.Path('final_v13/law_book.js').read_text(encoding='utf8')), ('bookPieces: bookPieces', 'lawBook: lawBook')])
patch('compositions/c6b-fund.html', [(
    '''      // the statute book and its law card
      const book = C6.cut(st, { x: 560, y: 590 }, C6.bookPieces());
      book.place(tl, T(35.25), { from: "left", dist: 50 });
      const law = WG.card(st, { x: 900, y: 430, w: 820, eyebrow: "22 JUNE 1990", big: "The Petroleum *Fund* Act", bigSize: 66 });
      law.in(tl, T(36.9), "place");
      Kit.exit(tl, T(37.7), [law.el, book], { style: "lift", stagger: 0.06 });
''',
    '''      // v13 (owner note 6b-1): the law book lands closed on "In 1990", opens on "Norway passed" and is stamped on "law"
      const book = C6.lawBook(st, { x: 1040, y: 575 });
      book.place(tl, T(35.25), { from: "left", dist: 50 });
      book.open(tl, T(36.29), 0.46);
      book.stamp(tl, T(36.96));
      Kit.exit(tl, T(37.7), book, { style: "lift" });
''')])
print('build_v13/c6/proj ready')
