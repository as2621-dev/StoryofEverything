"""Cut the pictures for shot 34 (gen9.py) out of their ground -> ../shared/assets/v6/*.webp, and add them to v6/sizes.js. Same keying as cut7.py.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut9.py
engineers-kit -> eng-sit, eng-arm (with the soldering iron), eng-stand, eng-point      lab-kit -> eng-woman, lab-rack, lab-tubes      mit-kit -> mit-dome, bomber
The people and the machines come with a dark line round their outside; the film's paper pieces have none, so it is cut away (thin parts such as fingers and the iron keep theirs)"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent
exec(compile((H / "cut7.py").read_text(encoding="utf-8").split('f, a, old = key("girl-kit")')[0].replace("__file__", repr(str(H / "cut7.py"))), "cut7", "exec"), globals())
def disk(r): y, x = np.mgrid[-r:r + 1, -r:r + 1]; return x * x + y * y <= r * r + r * .6
def line_of(name):  # the picture is a JPEG: its colours are coarse, its light and dark are sharp. The outer edge is found where the ground turns into the dark line, at twice the size -> how deep each point lies behind it
    im = Image.open(H / "raw" / f"{name}.png").convert("RGB"); q = np.asarray(im.resize((im.width * 2, im.height * 2), Image.LANCZOS)).astype(float); r, g, b = q[..., 0], q[..., 1], q[..., 2]; s = nd.gaussian_filter(g - np.maximum(r, b), 1); y = q @ [.299, .587, .114]
    ground = nd.binary_propagation(s > 170, mask=(y > 98) & (s > 45)); d = nd.distance_transform_edt(~ground) - nd.distance_transform_edt(ground); return nd.gaussian_filter(np.clip(d, -12, 24), 2.2) / 2
def peel(f, a, D, cut=2.5, back=5.0):  # the outline goes: the edge moves in behind it, and its colour comes from the paper there
    b = a > .5; thin = b & ~nd.binary_dilation(nd.binary_opening(b, disk(5)), disk(5)); lab, n = nd.label(thin, np.ones((3, 3))); size = np.r_[0, nd.sum(thin, lab, range(1, n + 1))]; thin = size[lab] >= 14; thick = b & ~nd.binary_dilation(thin, disk(3))
    d = D.reshape(D.shape[0] // 2, 2, -1, 2).mean((1, 3)); soft = np.clip((D - cut) * 1.3 + .5, 0, 1).reshape(D.shape[0] // 2, 2, -1, 2).mean((1, 3))
    i = nd.distance_transform_edt(~(b & (d > back) & thick), return_indices=True, return_distances=False); g = f[i[0], i[1]]; m = (b & (d <= back) & thick) | (~b & (nd.distance_transform_edt(~b) < 4)); m = nd.gaussian_filter(m.astype(float), .7)[..., None]
    t = nd.gaussian_filter(thick.astype(float), 1.5); near = nd.distance_transform_edt(~b) < 1.5; return f * (1 - m) + g * m, np.where(b | near, soft * t + a * (1 - t), 0)
def recolour(f, box, was, now, reach):  # an armhole gets the colour of the cloth
    y0, y1, x0, x1 = box; z = np.zeros(f.shape[:2], bool); z[y0:y1, x0:x1] = True; was, now = (np.array(c, float) for c in (was, now)); m = z & (np.linalg.norm(f - was, axis=2) < np.linalg.norm(f - now, axis=2)) & (np.linalg.norm(f - was, axis=2) < reach)
    m = nd.gaussian_filter(nd.binary_dilation(nd.binary_opening(m, disk(2)), disk(2)).astype(float), .8)[..., None]; print("  recoloured", int((m > .5).sum())); return f + m * (now - np.median(f[m[..., 0] > .9], 0))
med = lambda f, y, x, r=6: np.median(f[y - r:y + r, x - r:x + r].reshape(-1, 3), 0)
K = 1.6; BOX = {}
D = line_of("engineers-kit"); f, a, old = key("engineers-kit"); old = main_part(old); P = parts(old, 4, 5)
print("armholes", med(f, 285, 192), med(f, 360, 190), med(f, 235, 887), med(f, 196, 893, 3))
f = recolour(f, (236, 330, 160, 224), med(f, 285, 192), med(f, 360, 190), 40); f = recolour(f, (192, 280, 858, 916), med(f, 235, 887), med(f, 230, 1200), 40)
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; P[1] &= ~(((xx < 632) & (xx > 575) & (yy < 353 - (xx - 575) * .06) & (yy > 300)) | ((yy > 393) & (xx < 602)))  # the cable of the iron is drawn in the scene
for nm, p in zip(("eng-sit", "eng-arm", "eng-stand", "eng-point"), P): g, b = peel(f, a * p, D); BOX[nm] = write(g, b, nm, K)
D = line_of("lab-kit"); f, a, old = key("lab-kit"); old = main_part(old); P = parts(old, 3, 5)
P[2] &= np.mgrid[0:a.shape[0], 0:a.shape[1]][0] < 487  # its loose wires are drawn in the scene
for nm, p in zip(("eng-woman", "lab-rack", "lab-tubes"), P): g, b = peel(f, a * p, D); BOX[nm] = write(g, b, nm, K)
f, a, old = key("mit-kit", True); yy = np.mgrid[0:a.shape[0], 0:a.shape[1]][0]; xx = np.mgrid[0:a.shape[0], 0:a.shape[1]][1]; up = (yy < 262) & ~((yy > 198.5) & (xx > 632) & (xx < 664));  # without the round thing under its belly
BOX["bomber"] = write(f, a * up, "bomber", K); BOX["mit-dome"] = write(f, a * (yy >= 262), "mit-dome", K)
print(BOX); t = (OUT / "sizes.js").read_text(encoding="utf-8"); add = {n: ["v6/" + n + ".webp", *Image.open(OUT / f"{n}.webp").size] for n in BOX}; t = "".join(l + "\n" for l in t.splitlines() if '"eng-sit"' not in l) + "Object.assign(window.V4_SIZES, " + json.dumps(add) + ");\n"; (OUT / "sizes.js").write_text(t, encoding="utf-8", newline="\n")
