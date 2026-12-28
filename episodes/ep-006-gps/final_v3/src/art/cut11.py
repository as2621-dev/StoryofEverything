"""Shots 41 and 42: take the two pictures apart (canteen.webp, radio-men.webp), so that the people can nod, talk, point and drink, and the two physicists can walk in. No new picture is made: every piece is cut from the picture of cut v2; what lay hidden behind a piece is filled with the colour next to it.
  uv run --no-project --with pillow --with numpy --with scipy --with scikit-image python -X utf8 art/cut11.py [canteen|radio]
Pieces -> ../shared/assets/v6/ct-*.webp, rm-*.webp and pieces11.js (name: [file, left, top, width, height] in units of the whole picture)."""
import sys, json, pathlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared/assets/v6"; LOOK = H.parent / "../../../.up/s1"
SHIFT = {**{f"ct-h{i}": (0, -6) for i in range(1, 7)}, "rm-legs1": (-150, 0), "rm-body1": (-150, 0), "rm-head1": (-150, -8), "rm-arm1": (-150, 0), "rm-man2": (60, 0)}
want = sys.argv[1:] or ["canteen", "radio"]; P11 = H / "pieces11.json"; PC = json.loads(P11.read_text(encoding="utf-8")) if P11.exists() else {}

def load(n): return np.asarray(Image.open(OUT / f"{n}.webp").convert("RGBA")).astype(float)
def poly(shape, pts, soft=0.0):
    """a polygon as a mask 0..1, drawn four times as large, so that its edge is smooth"""
    k = 4; m = Image.new("L", (shape[1] * k, shape[0] * k)); ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in pts], fill=255)
    a = np.asarray(m.resize((shape[1], shape[0]), Image.BOX)).astype(float) / 255; return nd.gaussian_filter(a, soft) if soft else a
def spread(rgb, know, zone):
    """in the zone every pixel gets the colour of the nearest known pixel, a little blurred"""
    i = nd.distance_transform_edt(~know, return_distances=False, return_indices=True); f = rgb[i[0], i[1]]; b = np.stack([nd.gaussian_filter(f[..., c], 2.2) for c in range(3)], -1); o = rgb.copy(); o[zone] = b[zone]; return o
def even(rgb, zone, patch):
    """the zone in the middle colour of the patch, with the patch's own fine grain"""
    o = rgb.copy(); m = np.median(patch.reshape(-1, 3), 0); g = patch - nd.gaussian_filter(patch, (3, 3, 0)); ys, xs = np.nonzero(zone); o[ys, xs] = m + np.clip(g[ys % g.shape[0], xs % g.shape[1]], -7, 7); return o
def save(name, rgb, a, pad=3):
    ys, xs = np.nonzero(a > .02); y0, y1, x0, x1 = max(0, ys.min() - pad), min(a.shape[0], ys.max() + pad + 1), max(0, xs.min() - pad), min(a.shape[1], xs.max() + pad + 1)
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(a, 0, 1) * 255])[y0:y1, x0:x1].round().astype("uint8"), "RGBA"); im.save(OUT / f"{name}.webp", quality=90, method=6, exact=False); PC[name] = [f"v6/{name}.webp", int(x0), int(y0), im.width, im.height]; print(f"  {name:10s} {im.width}x{im.height} at {x0},{y0}  {(OUT / f'{name}.webp').stat().st_size // 1024} KB")

def canteen():
    im = load("canteen"); rgb, A = im[..., :3], im[..., 3] / 255; sh = A.shape; R, G, B = [nd.gaussian_filter(rgb[..., c], .8) for c in range(3)]
    cream = (np.minimum(np.minimum(R, G), B) > 172) & (R - B < 44); red = (R > 128) & (G < 92) & (R - B > 55); base = A.copy(); rgbB = rgb.copy()
    HEADS = {"h1": [(150, 28), (312, 28), (312, 204), (262, 204), (240, 196), (225, 209), (204, 190), (183, 164), (160, 152)], "h2": [(476, -4), (612, -4), (612, 122), (582, 153), (556, 173), (532, 166), (504, 139), (476, 112)], "h3": [(812, 5), (968, 5), (968, 128), (940, 170), (908, 174), (880, 184), (850, 162), (830, 140), (812, 120)],
             "h4": [(1050, 14), (1222, 14), (1222, 158), (1182, 157), (1172, 176), (1122, 178), (1100, 158), (1050, 150)], "h5": [(1398, -4), (1534, -4), (1534, 118), (1510, 148), (1470, 180), (1430, 148), (1398, 118)], "h6": [(1694, 30), (1862, 30), (1862, 158), (1826, 158), (1796, 206), (1768, 206), (1746, 198), (1694, 192)]}
    NECK = {"h1": (192, 250), "h2": (506, 576), "h3": (846, 916), "h4": (1114, 1182), "h5": (1434, 1504), "h6": (1762, 1820)}; yy, xx = np.mgrid[:sh[0], :sh[1]]
    for n, pts in HEADS.items():
        z = poly(sh, pts); low = np.arange(sh[0])[:, None] > max(y for _, y in pts) - 78
        cloth = (cream | (red if n == "h4" else np.zeros(sh, bool))) & low; cloth = nd.binary_opening(cloth, iterations=1); lab, k = nd.label(cloth & (z > .5)); keep = np.zeros(sh, bool)   # cloth only where it touches the rim of the polygon: teeth and eyes stay with the head
        rim = (z > .5) & ~nd.binary_erosion(z > .5, iterations=3)
        for i in range(1, k + 1):
            if (lab == i).sum() > 60 and (rim & (lab == i)).any(): keep |= lab == i
        head = (z > .5) & ~nd.binary_dilation(keep, iterations=1); lab, k = nd.label(head); sz = nd.sum(head, lab, range(1, k + 1)); head = lab == 1 + int(np.argmax(sz)); head = nd.binary_fill_holes(head)
        a = nd.gaussian_filter(head.astype(float), .7) * A; x0, x1 = NECK[n]; bot = max(y for _, y in pts); zone = nd.binary_dilation(head, iterations=22) & (xx > x0) & (xx < x1) & (yy > bot - 60) & (A > .5) & ~head
        skin = head & (yy > bot - 62) & (xx > x0) & (xx < x1) & (R - B > 60); tone = np.median(rgb[skin], 0); f = rgb.copy(); f[zone] = tone; e = nd.binary_dilation(head, iterations=2) & ~head; f[e & zone] = tone; full = np.maximum(a, nd.gaussian_filter(zone.astype(float), .8)); save("ct-" + n, f, full); print("     skin", tone.round())
        base = np.where(nd.binary_dilation(head, iterations=1) & ~keep, 0, base)
    # what lies behind the necks: the same skin, still
    ARMS = {"a1": [(256, 372), (262, 300), (326, 238), (326, 204), (432, 204), (432, 262), (356, 316), (306, 352), (284, 374)], "a4": [(984, 148), (1026, 148), (1044, 214), (1050, 244), (1098, 296), (1092, 336), (1046, 338), (1026, 300), (984, 226)], "a6": [(1604, 200), (1692, 200), (1702, 252), (1772, 300), (1766, 350), (1720, 350), (1656, 292), (1604, 276)]}
    JOINT = {"a1": (290, 334), "a4": (1066, 314), "a6": (1742, 326)}; yy, xx = np.mgrid[:sh[0], :sh[1]]
    for n, pts in ARMS.items():
        z = poly(sh, pts, .6); a = z * A
        if n == "a1": a *= ~((R < 150) & (R - B < 70) & (xx > 380) & (yy > 232) & ~((R > 180)))
        save("ct-" + n, rgb, a); far = np.hypot(xx - JOINT[n][0], yy - JOINT[n][1]) > 30; hole = (z > .3) & far
        if n == "a1":   # the finger tips lie on the brown sleeve, the sleeve on the table's far edge
            sl = hole & (xx > 384) & (yy > 214); rgbB = spread(rgbB, (xx > 424) & (xx < 470) & (yy > 180) & (yy < 300) & (A > .9), sl); base = np.where(hole & ~sl, 0, base)
        else: base = np.where(hole, 0, base)
    save("ct-base", rgbB, base)
    return ["ct-h1", "ct-h2", "ct-h3", "ct-h4", "ct-h5", "ct-h6", "ct-base", "ct-a1", "ct-a4", "ct-a6"], sh

def radio():
    im = load("radio-men"); rgb, A = im[..., :3], im[..., 3] / 255; sh = A.shape; R, G, B = [nd.gaussian_filter(rgb[..., c], .8) for c in range(3)]; yy, xx = np.mgrid[:sh[0], :sh[1]]
    cream = (np.minimum(np.minimum(R, G), B) > 168) & (R - B < 46); P = lambda pts, s=0: poly(sh, pts, s)
    for n, q in {"table": (700, 690), "table edge": (700, 725), "hand": (520, 650), "hand low": (545, 684), "arm": (540, 590), "arm low": (500, 632), "panel": (665, 590), "trousers": (200, 800)}.items(): print("     ", n, rgb[q[1], q[0]].round())
    # the man who stands: all of him
    two = P([(1112, -4), (1712, -4), (1712, 1016), (1383, 1016), (1383, 735), (1381, 700), (1352, 672), (1238, 560), (1112, 540)]) > .5; save("rm-man2", rgb, A * nd.gaussian_filter(two.astype(float), .5) * two); left = ~two
    # the seated man: his head, the arm that turns the dial
    z = P([(284, 94), (538, 94), (538, 215), (524, 322), (482, 388), (432, 381), (408, 370), (374, 404), (352, 406), (322, 332), (300, 299), (284, 252)]); cl = nd.binary_opening(cream & (yy > 270), iterations=1); lab, k = nd.label(cl & (z > .5)); rim = (z > .5) & ~nd.binary_erosion(z > .5, iterations=3); keep = np.zeros(sh, bool)
    for i in range(1, k + 1):
        if (lab == i).sum() > 60 and (rim & (lab == i)).any(): keep |= lab == i
    head = (z > .5) & (A > .3) & ~nd.binary_dilation(keep, iterations=1); lab, k = nd.label(head); head = nd.binary_fill_holes(lab == 1 + int(np.argmax(nd.sum(head, lab, range(1, k + 1))))); zone = nd.binary_dilation(head, iterations=30) & (xx > 312) & (xx < 398) & (yy > 330) & (yy < 440) & (A > .5) & ~head
    tone = np.median(rgb[head & (yy > 330) & (xx > 330) & (xx < 400) & (R - B > 60)], 0); f = rgb.copy(); f[zone] = tone; save("rm-head1", f, np.maximum(nd.gaussian_filter(head.astype(float), .7) * A, nd.gaussian_filter(zone.astype(float), .8))); print("      neck", tone.round())
    armz = P([(420, 668), (424, 640), (430, 570), (450, 566), (598, 536), (640, 486), (738, 476), (742, 514), (716, 531), (716, 557), (692, 581), (622, 596), (438, 668)]) > .5; skin = (R > 196) & (R - B > 62) & (G > 118); arm = nd.binary_opening(armz & skin, iterations=1); arm = nd.binary_fill_holes(nd.binary_closing(nd.binary_dilation(arm, iterations=2) & armz & ~cream, iterations=2)); lab, k = nd.label(arm); arm = lab == 1 + int(np.argmax(nd.sum(arm, lab, range(1, k + 1)))); save("rm-arm1", rgb, nd.gaussian_filter(arm.astype(float), .7) * A)
    # the desk with radio and recorder: brown or grey right of the line of his sleeve; what he covers is filled
    top = P([(323, 709), (441, 616), (1263, 616), (1380, 709), (1380, 743), (323, 743)]) > .5; desk = left & (A > .3) & (P([(323, 709), (441, 616), (600, 616), (600, 360), (838, 360), (838, 220), (1052, 220), (1052, 360), (1104, 360), (1104, 616), (1263, 616), (1382, 709), (1382, 745), (1342, 745), (1342, 1014), (1196, 1014), (1196, 820), (428, 820), (428, 1014), (361, 1014), (361, 745), (323, 745)]) > .5)
    brown = (R - B > 40) & (R < 199) & (R > 60) & (G < 150); man = nd.binary_opening(desk & (xx < 612) & ~brown, iterations=1) & (yy < 748); lab, k = nd.label(man | (arm & desk)); man = nd.binary_dilation(np.isin(lab, [i for i in range(1, k + 1) if (lab == i).sum() > 80]), iterations=2) & desk & (xx < 760) & ((xx < 604) | nd.binary_dilation(arm, iterations=3)); on = man & (yy > 612) & (xx < 606)
    f = even(rgb, (nd.binary_dilation(on, iterations=16) | (R < np.median(rgb[684:700, 640:1200, 0]) - 14)) & top & desk & (yy < 705) & (xx < 604), rgb[684:700, 640:1200]); f = np.where(((on & (yy >= 706))[..., None]), spread(rgb, desk & ~nd.binary_dilation(man, iterations=2) & brown & (yy > 712) & (yy < 738) & (xx < 700), on & (yy >= 706)), f)
    mir = rgb[:, ::-1]; off = 1703 - (sh[1] - 1); pan = np.median(rgb[560:574, 862:876].reshape(-1, 3), 0); hid = (nd.binary_dilation(man, iterations=2) | ((xx < 661) & (yy > 440) & (yy < 630)) | ((xx >= 661) & (xx < 690) & (yy > 560) & (yy < 592) & (rgb.mean(-1) < pan.mean() - 9))) & (xx >= 605) & (yy <= 672); src = np.clip(1703 - xx, 0, sh[1] - 1); f = np.where((hid & (xx < 661))[..., None], rgb[yy, src], f); f = np.where((hid & (xx >= 661))[..., None], even(rgb, hid & (xx >= 661), rgb[560:574, 862:876]), f); desk = desk & ~((xx < 605) & (yy < 612)); save("rm-desk", f, np.maximum(nd.gaussian_filter(desk.astype(float), .5) * np.where(man, 1, A), 0) * nd.binary_dilation(desk))
    # his body in front of the table, his legs behind it
    rest = left & (A > .3) & ~nd.binary_dilation(arm, iterations=1) & ~nd.binary_erosion(head, iterations=1) & (xx < 612); belt = yy > np.interp(xx, [0, 45, 268, 300, 301, 700], [676, 684, 713, 716, 740, 740]); body = rest & ~belt & ((~desk) | (man & ~arm)); body = nd.binary_opening(body, iterations=1); lab, k = nd.label(body); body = np.isin(lab, [i for i in range(1, k + 1) if (lab == i).sum() > 300]); save("rm-body1", rgb, nd.gaussian_filter(body.astype(float), .6) * A)
    stool = (R - B > 40) & (R > 90) & (yy > 850) & (xx < 340); legs = rest & belt & ~desk & ~nd.binary_dilation(stool, iterations=2); legs = nd.binary_opening(legs, iterations=1); lab, k = nd.label(legs); legs = np.isin(lab, [i for i in range(1, k + 1) if (lab == i).sum() > 300]); hz = (P([(258, 722), (363, 762), (470, 806), (520, 846), (508, 1014), (320, 1014), (322, 930), (180, 912), (60, 880), (60, 800)]) > .5) & ~legs; core = nd.binary_erosion(legs, iterations=3); hz = hz | (legs & ~core & nd.binary_dilation(hz, iterations=5)); f = even(rgb, hz, rgb[790:830, 180:250]); save("rm-legs1", f, np.maximum(nd.gaussian_filter(legs.astype(float), .6) * A, nd.gaussian_filter(hz.astype(float), .8)))
    for n, x in (("rm-reel1", 889), ("rm-reel2", 997)): save(n, rgb, np.clip(51.5 - np.hypot(xx - x, yy - 277.5), 0, 1) * A)
    return ["rm-legs1", "rm-desk", "rm-body1", "rm-head1", "rm-arm1", "rm-man2"], sh

for what in want:
    names, sh = {"canteen": canteen, "radio": lambda: radio()}[what]()
    P11.write_text(json.dumps(PC), encoding="utf-8"); (OUT / "pieces11.js").write_text("/* made by art/cut11.py: the pieces of the two pictures of shots 41 and 42 */\nwindow.V6_PIECES = " + json.dumps(PC) + ";\n", encoding="utf-8")
    S = Image.new("RGB", (sh[1], sh[0]), (150, 160, 166))   # a look: every piece a little away from its place
    for i, n in enumerate(names): q = Image.open(OUT / f"{n}.webp"); S.paste(q, (PC[n][1] + SHIFT.get(n, (0, 0))[0], PC[n][2] + SHIFT.get(n, (0, 0))[1]), q)
    S = S.crop((0, 0, sh[1], 460)) if what == "canteen" else S; S.resize((1200, round(1200 * S.height / S.width))).save(LOOK / f"cut11-{what}.jpg", quality=55)
