"""White Gold v12 = v11 with one shot changed (owner, 2026-12-24: "the bird looks very bad"): in s02-birds the three code-drawn birds become cut-paper birds
made from real photos (final_v12/bird_art.py, publish/thumb_art.py side-flat; cut out with publish/key_bird.py). Only chapter 3 is rendered again;
voice, music, effects, timing and the other five chapters are v11's own files (final_v12/finish.sh).
Run from episodes/ep-003-guano:  python -X utf8 final_v12/make_v12.py   (rebuilds build_v12/c3/proj from build_v11, safe to rerun)"""
import pathlib, shutil
A, B = pathlib.Path('build_v11/c3/proj'), pathlib.Path('build_v12/c3/proj'); shutil.rmtree(B, ignore_errors=True)
shutil.copytree(A, B, ignore=shutil.ignore_patterns('chapter.mp4', 'snapshots', 'node_modules', '*.log'))
D = B / 'assets/c3/birds'; D.mkdir()
for n, f in dict(cormorant='publish/thumb_art/side-flat-cut.png', booby='final_v12/art/booby-1-cut.png', pelican='final_v12/art/pelican-1-cut.png').items(): shutil.copyfile(f, D / f'{n}.png')
f = B / 'compositions/s02-birds.html'; t = f.read_text(encoding='utf8')
for a, b in (
    ('      const big = names.map(', '      // v12: [width, height, x of the feet, 1 looks left / -1 looks right] of each bird picture on screen\n'
     '      const BIRD = { cormorant: [148, 195, 66, -1], booby: [161, 188, 66, -1], pelican: [209, 232, 95, 1] };\n      const big = names.map('),
    ('        const b = C.bird(st, k, { x, y, scale: s });\n', '        const [bw, bh, fx, dir] = BIRD[k], b = C.cut(st, null, { x, y: y + 6 });\n'
     '        C.S("image", { href: "assets/c3/birds/" + k + ".png", x: -fx, y: -bh, width: bw, height: bh, transform: "scale(" + dir + ",1)" }, b.art);\n')):
    assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
f.write_text(t, encoding='utf8', newline='\n'); print('build_v12/c3/proj ready')
