"""Cut the sailor's pieces (gen7.py, sailor-kit) out of their ground -> ../shared/assets/v6/sailor-*.webp, and add them to v6/sizes.js. Same keying as cut7.py.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut8.py
-> sailor-head, sailor-torso (its dark armhole in the colour of the jacket: the sleeve is drawn over it), sailor-hand (relaxed), sailor-flat (the hand that shades his eyes), sailor-foot"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent
exec(compile((H / "cut7.py").read_text(encoding="utf-8").split('f, a, old = key("girl-kit")')[0].replace("__file__", repr(str(H / "cut7.py"))), "cut7", "exec"), globals())
f, a, old = key("sailor-kit"); old = main_part(old); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; P = parts(old, 5, 4); K = 2.0
write(f, a * P[0], "sailor-head", K)
z = np.zeros(a.shape, bool); z[205:332, 366:424] = True; med = lambda y, x: np.median(f[y - 7:y + 7, x - 7:x + 7].reshape(-1, 3), 0); was, now = med(270, 392), med(330, 450)
d1, d2 = (np.linalg.norm(f - c, axis=2) for c in (was, now)); m = z & (d1 < d2) & P[1]; print("armhole", was, "->", now, int(m.sum())); m = nd.gaussian_filter(nd.binary_dilation(m, iterations=1).astype(float), .8)[..., None]; f = f + m * (now - np.median(f[m[..., 0] > .9], 0))
write(f, a * P[1], "sailor-torso", K); write(f, a * P[2] * (yy >= 480), "sailor-hand", K); write(f, a * P[3] * (yy >= 592), "sailor-foot", K); write(f, a * P[4] * (xx >= 1087), "sailor-flat", K)
for nm, y, x in (("jacket", 330, 450), ("sleeve", 300, 705), ("sleeve edge", 330, 735), ("cuff", 455, 720), ("trouser", 400, 900), ("trouser shade", 430, 868), ("skin", 640, 895)): print(nm, "#%02X%02X%02X" % tuple(int(v) for v in np.median(f[y - 5:y + 5, x - 5:x + 5].reshape(-1, 3), 0)))
t = (OUT / "sizes.js").read_text(encoding="utf-8"); SZ = json.loads(re.search(r"\{.*\}", t, re.S).group(0))
for p in OUT.glob("sailor-*.webp"): SZ[p.stem] = ["v6/" + p.name, *Image.open(p).size]
(OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(dict(sorted(SZ.items()))) + ");\n", encoding="utf-8")
