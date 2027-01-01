"""Six small things drawn in code, because the picture model could not do them: cut/{stone,pepper,clove,ivory,redbead,chili}.png
  uv run --no-project --with skia-python --with numpy --with pillow --with scipy python -X utf8 things.py [name ...]
stone: a splinter of volcanic glass, the same kind of kite with facets as the one on the string in the channel intro. pepper: a dried peppercorn, a ball with a net of wrinkles.
clove: a dried bud: stem, four pointed leaves, a round head. ivory: two curved tusks. redbead: a long red bead with a white pattern, as from the graves of Ur."""
import pathlib, sys
import numpy as np, skia
from PIL import Image
from scipy.ndimage import gaussian_filter
H = pathlib.Path(__file__).resolve().parent; K = 2
col = lambda h, a=255: skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), a)
blur = lambda r: skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)


def poly(p, close=True):
    q = skia.Path(); q.moveTo(*p[0]); [q.lineTo(*x) for x in p[1:]]
    if close: q.close()
    return q


def curve(p, cs, close=True):
    q = skia.Path(); q.moveTo(*p)
    for a in cs: q.cubicTo(*a) if len(a) == 6 else q.quadTo(*a) if len(a) == 4 else q.lineTo(*a)
    if close: q.close()
    return q


def board(w, h):
    s = skia.Surface(w * K, h * K); c = s.getCanvas(); c.clear(0); c.scale(K, K); return s, c


fill = lambda c, p, h, a=255, b=0: c.drawPath(p, skia.Paint(AntiAlias=True, Color=col(h, a), **({"MaskFilter": blur(b)} if b else {})))
line = lambda c, p, h, w, a=255, b=0: c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color=col(h, a), **({"MaskFilter": blur(b)} if b else {})))


def save(name, a, w, h, grain=2.4):
    r = np.random.default_rng(len(name)); a = a.astype(np.float32); n = r.normal(0, 1, a.shape[:2]); s = gaussian_filter(r.normal(0, 1, a.shape[:2]), 9); a[..., :3] += (n * grain + s / s.std() * 1.6)[..., None]
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA").resize((w, h), Image.LANCZOS); im = im.crop(im.getbbox()); im.save(H / "cut" / f"{name}.png"); print(name, im.size)


arr = lambda s: s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)


def stone():
    w, h = 860, 920; s, c = board(w, h)
    O = [(418, 22), (560, 70), (705, 212), (742, 300), (836, 452), (792, 566), (752, 598), (690, 716), (540, 838), (452, 896), (352, 846), (196, 716), (92, 560), (24, 418), (66, 356), (112, 250), (262, 96)]
    I = [(398, 210), (560, 296), (604, 470), (470, 690), (300, 560), (246, 372)]
    F = [([O[16], O[0], O[1], I[1], I[0]], "#2F3748"), ([O[1], O[2], O[3], I[1]], "#1C222E"), ([O[3], O[4], O[5], I[2], I[1]], "#12161F"), ([O[5], O[6], O[7], O[8], I[3], I[2]], "#0A0C12"), ([O[8], O[9], O[10], I[3]], "#07090F"), ([O[10], O[11], O[12], I[4], I[3]], "#121724"), ([O[12], O[13], O[14], O[15], I[5], I[4]], "#20273A"), ([O[15], O[16], I[0], I[5]], "#3C475E")]
    fill(c, poly(O), "#0C0F18")
    for p, k in F: fill(c, poly(p), k); line(c, poly(p), k, 2)
    fill(c, poly(I), "#161A25"); c.save(); c.clipPath(poly(I), True)  # the middle, with the rings that broken glass has
    for i, r in enumerate((150, 235, 320, 405)): c.drawCircle(300, 200, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=20 - 3 * i, Color=col("#262D3F", 210 - 30 * i)))
    fill(c, curve((470, 690), [(604, 470), (560, 296), (520, 420, 480, 560, 470, 690)]), "#0B0E16", 170); c.restore()
    for p, k in F: line(c, poly(p), "#6B7B9E", 2.2, 90)
    line(c, poly(I), "#8494B8", 3, 150)
    fill(c, poly([(136, 262), (268, 126), (318, 170), (190, 316)]), "#EEF4FB", 240); fill(c, poly([(118, 366), (172, 336), (188, 398), (134, 432)]), "#C9D6E8", 190)  # two hard glints
    fill(c, poly([(446, 64), (540, 92), (572, 128), (462, 96)]), "#C9D6E8", 150); fill(c, poly([(738, 470), (786, 482), (760, 550), (716, 560)]), "#7E90B4", 150)
    line(c, poly(O[12:] + O[:3], False), "#9FB0D0", 4, 170); save("stone", arr(s), w, h, 2.0)


def pepper():
    n = 860; S = n * K; y, x = np.mgrid[0:S, 0:S].astype(np.float32); u, v = (x / K - n / 2) / 400, (y / K - n / 2) / 400; r = np.random.default_rng(11)
    th = np.arctan2(v, u); R = 1 - .014 * np.sin(5 * th + .6) - .011 * np.sin(9 * th + 2) - .008 * np.sin(14 * th + 4); q = np.sqrt(u * u + v * v) / R; ins = q < 1; z = np.sqrt(np.clip(1 - q * q, 0, 1))
    w1, w2 = [gaussian_filter(r.normal(0, 1, (S // 4, S // 4)), 13) for _ in "ab"]; w1, w2 = [np.asarray(Image.fromarray((w / w.std()).astype(np.float32)).resize((S, S), Image.BICUBIC)) for w in (w1, w2)]
    X, Y = u / R + .042 * w1, v / R + .042 * w2; P = []
    while len(P) < 34:  # corners of the cells: spread evenly over the ball, so that they get narrow towards the rim
        g = r.normal(0, 1, 3); g /= np.linalg.norm(g)
        if g[2] > -.25 and all(np.dot(g, p) < .945 for p in P): P.append(g)
    D = np.sort(np.stack([np.arccos(np.clip(X * p[0] + Y * p[1] + z * p[2], -1, 1)) for p in P[:]]), 0)[:2]; e = D[1] - D[0]
    ridge = np.clip((.15 - e) / .10, 0, 1); ridge = gaussian_filter(ridge, 1.2 * K); gy, gx = np.gradient(gaussian_filter(ridge, 2.4 * K)); lit = -(gx + gy) * 34 * K
    ball = np.clip(.62 - .5 * (u * .62 + v * .7) - .34 * q ** 3, 0, 1); t = .30 + .52 * ball + .30 * (ridge - .3) + np.clip(lit, -.34, .34); t = np.floor(t.clip(0, .999) * 6) / 5  # six sheets of paper
    c0 = np.array([[10, 8, 9], [21, 17, 17], [35, 28, 27], [53, 43, 39], [75, 61, 54], [101, 85, 75]], np.float32); a = c0[(t * 5).round().astype(int).clip(0, 5)]
    a = np.stack([gaussian_filter(a[..., i], .9 * K) for i in range(3)], -1); al = np.clip((1 - q) * 400 * K / 1.6, 0, 1) * 255; save("pepper", np.dstack([a, al]), n, n, 2.0)


def clove():
    w, h = 620, 1080; s, c = board(w, h); cx = 310
    back = curve((cx - 40, 330), [(cx - 70, 250, cx - 30, 150, cx + 4, 92), (cx + 44, 150, cx + 74, 250, cx + 40, 330)]); fill(c, back, "#4B2B1E")  # the leaf behind the head
    c.drawCircle(cx, 236, 116, skia.Paint(AntiAlias=True, Color=col("#A06C43"))); c.save(); q = skia.Path(); q.addCircle(cx, 236, 116); c.clipPath(q, True)
    fill(c, curve((cx + 10, 100), [(cx + 90, 160, cx + 80, 320, cx - 20, 372), (cx + 180, 380), (cx + 180, 90)]), "#7F5231"); line(c, curve((cx - 6, 118), [(cx + 26, 180, cx + 22, 260, cx - 10, 340)], False), "#5F3A22", 6); line(c, curve((cx - 104, 214), [(cx - 40, 246, cx + 40, 246, cx + 108, 206)], False), "#5F3A22", 6)
    fill(c, curve((cx - 84, 190), [(cx - 66, 150, cx - 40, 136, cx - 22, 140), (cx - 40, 160, cx - 54, 184, cx - 60, 212)]), "#D09A68", 210); c.restore()
    for k in (-1, 1):  # the leaves left and right
        p = curve((cx + k * 18, 400), [(cx + k * 60, 372, cx + k * 120, 300, cx + k * 214, 208), (cx + k * 226, 300, cx + k * 190, 412, cx + k * 92, 470)]); fill(c, p, "#6E4128" if k < 0 else "#55301F"); line(c, curve((cx + k * 70, 420), [(cx + k * 130, 360, cx + k * 170, 300, cx + k * 200, 232)], False), "#8F5C3C" if k < 0 else "#6E4128", 7)
    st = curve((cx - 104, 420), [(cx - 90, 560, cx - 66, 820, cx - 36, 1040), (cx - 24, 1062, cx + 18, 1062, cx + 28, 1040), (cx + 62, 820, cx + 92, 560, cx + 104, 420), (cx + 60, 372, cx - 60, 372, cx - 104, 420)]); fill(c, st, "#7A4A2E"); c.save(); c.clipPath(st, True)
    fill(c, curve((cx + 22, 380), [(cx + 40, 560, cx + 22, 820, cx + 2, 1070), (cx + 180, 1070), (cx + 180, 380)]), "#5A3521"); fill(c, curve((cx - 74, 430), [(cx - 62, 600, cx - 44, 800, cx - 24, 1000), (cx - 34, 1000), (cx - 58, 800, cx - 88, 600, cx - 96, 430)]), "#A0683F", 200)
    for dx, y0, y1 in ((-30, 520, 700), (-8, 610, 860), (46, 540, 660), (30, 720, 900), (-44, 640, 740), (64, 610, 720)): line(c, curve((cx + dx, y0), [(cx + dx * .9 + 6, (y0 + y1) / 2, cx + dx * .78, y1)], False), "#4B2B1E", 5, 150)
    c.restore(); fr = curve((cx - 74, 452), [(cx - 62, 380, cx - 30, 330, cx + 2, 286), (cx + 34, 330, cx + 64, 380, cx + 74, 452), (cx + 30, 482, cx - 30, 482, cx - 74, 452)]); fill(c, fr, "#2E1A12", 90, 9); fill(c, fr, "#8A5636"); fill(c, curve((cx + 2, 286), [(cx + 34, 330, cx + 64, 380, cx + 74, 452), (cx + 44, 472, cx + 22, 474, cx + 6, 474)]), "#6B3F27"); save("clove", arr(s), w, h)


def ivory():
    w, h = 1000, 820; s, c = board(w, h)
    for M in ((1, 0), (-1, 1000)):  # two tusks that cross
        c.save(); c.translate(M[1], 0); c.scale(M[0], 1); T = curve((60, 640), [(150, 780, 420, 790, 640, 640), (800, 530, 900, 330, 930, 40), (820, 300, 700, 440, 540, 530), (380, 610, 230, 600, 170, 540), (130, 540, 70, 590, 60, 640)])
        fill(c, T, "#3A2A1C", 70, 12); fill(c, T, "#F1E6CC"); c.save(); c.clipPath(T, True); fill(c, curve((40, 700), [(200, 800, 440, 780, 660, 630), (820, 510, 910, 320, 940, 30), (1010, 400, 700, 860, 300, 860), (100, 860, 40, 760, 40, 700)]), "#D9C7A2"); c.translate(0, 0)
        line(c, curve((190, 590), [(330, 660, 480, 620, 600, 550), (740, 460, 830, 340, 890, 190)], False), "#FFFBEF", 16, 200, 3)
        for i in range(3): line(c, curve((130 + 26 * i, 560 + 34 * i), [(170 + 26 * i, 620 + 26 * i, 200 + 30 * i, 660 + 20 * i, 230 + 36 * i, 700 + 14 * i)], False), "#C5B188", 5, 120)
        c.restore(); e = skia.Path(); e.addOval(skia.Rect.MakeXYWH(-62, -36, 124, 72)); m = skia.Matrix(); m.setTranslate(113, 592); m.preRotate(-44); e.transform(m); fill(c, e, "#CDB98F"); m2 = skia.Path(); m2.addOval(skia.Rect.MakeXYWH(-40, -21, 80, 42)); m2.transform(m); fill(c, m2, "#7A6243"); line(c, T, "#B79F74", 3, 170); c.restore()
    save("ivory", arr(s), w, h)


def redbead():
    w, h = 1040, 330; s, c = board(w, h); cy = 165; T = curve((54, cy - 62), [(200, 34, 360, 12, 520, 12), (680, 12, 840, 34, 986, cy - 62), (1006, cy - 40, 1006, cy + 40, 986, cy + 62), (840, h - 34, 680, h - 12, 520, h - 12), (360, h - 12, 200, h - 34, 54, cy + 62), (34, cy + 40, 34, cy - 40, 54, cy - 62)])
    fill(c, T, "#C4452B"); c.save(); c.clipPath(T, True)
    fill(c, curve((20, cy + 34), [(260, h - 80, 780, h - 80, 1020, cy + 34), (1020, 340), (20, 340)]), "#9C2F1C"); fill(c, curve((20, cy + 66), [(260, h - 34, 780, h - 34, 1020, cy + 66), (1020, 340), (20, 340)]), "#7D2416"); fill(c, curve((40, cy - 30), [(260, 60, 780, 60, 1000, cy - 30), (1000, 0), (40, 0)]), "#D9603F"); fill(c, curve((330, 60), [(470, 100, 560, 250, 520, 330), (690, 330), (700, 220, 610, 110, 500, 40)]), "#E08A55", 70, 14)
    WH = "#F7ECD9"
    for x, d in ((150, 1), (178, 1), (862, -1), (890, -1)): line(c, curve((x, -10), [(x - 30 * d, 100, x - 30 * d, 230, x, 340)], False), WH, 11, 240)
    for x, r in ((346, 62), (520, 74), (694, 62)):
        for q, t in ((r, 11), (r - 26, 9)): c.drawCircle(x, cy, q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=t, Color=col(WH, 240)))
        c.drawCircle(x, cy, 11, skia.Paint(AntiAlias=True, Color=col(WH, 240)))
    for x in (250, 433, 607, 790):
        for y in (cy - 74, cy + 74): c.drawCircle(x, y + (0 if x in (433, 607) else -14 if y > cy else 14), 9, skia.Paint(AntiAlias=True, Color=col(WH, 230)))
    fill(c, curve((130, 86), [(300, 38, 480, 30, 620, 34), (630, 44, 610, 52, 480, 52), (330, 56, 220, 78, 150, 106), (128, 110, 122, 96, 130, 86)]), "#FFFFFF", 120, 3); c.restore()
    for x in (47, 993): c.drawOval(skia.Rect.MakeXYWH(x - 13, cy - 56, 26, 112), skia.Paint(AntiAlias=True, Color=col("#7D2416"))); c.drawOval(skia.Rect.MakeXYWH(x - 7, cy - 20, 14, 40), skia.Paint(AntiAlias=True, Color=col("#2A0F0A")))
    line(c, T, "#6B1E12", 3, 120); save("redbead", arr(s), w, h)


def chili():
    w, h = 920, 330; s, c = board(w, h); T = curve((150, 104), [(196, 44, 290, 58, 392, 84), (530, 118, 700, 112, 872, 48), (888, 44, 896, 58, 884, 70), (750, 206, 566, 272, 384, 262), (252, 254, 156, 214, 134, 158), (128, 136, 134, 118, 150, 104)])
    fill(c, T, "#C9343B"); c.save(); c.clipPath(T, True)
    fill(c, curve((120, 170), [(190, 250, 420, 262, 600, 206), (720, 166, 820, 110, 900, 40), (930, 300), (120, 330)]), "#A3242D"); fill(c, curve((150, 214), [(250, 268, 430, 276, 610, 226), (740, 186, 830, 120, 900, 50), (940, 330), (130, 330)]), "#7F1A24")
    fill(c, curve((170, 96), [(230, 52, 330, 76, 420, 100), (560, 134, 700, 124, 850, 66), (720, 146, 560, 164, 420, 142), (320, 126, 230, 110, 170, 130)]), "#DE5650"); fill(c, curve((214, 108), [(236, 84, 288, 86, 300, 104), (306, 122, 250, 140, 226, 134), (208, 130, 204, 118, 214, 108)]), "#F6C1B6", 235); fill(c, curve((330, 112), [(380, 118, 430, 132, 470, 138), (480, 146, 470, 152, 456, 150), (410, 146, 360, 136, 328, 126), (320, 120, 322, 112, 330, 112)]), "#F6C1B6", 200); c.restore(); line(c, T, "#6B141D", 3, 130)
    S0 = curve((138, 134), [(96, 128, 62, 96, 44, 40)], False); line(c, S0, "#3F6A36", 34); line(c, curve((134, 126), [(98, 118, 68, 90, 50, 40)], False), "#6B9A4C", 20); c.drawOval(skia.Rect.MakeXYWH(26, 22, 38, 22), skia.Paint(AntiAlias=True, Color=col("#A9C481")))
    G = curve((116, 122), [(122, 84, 160, 72, 190, 82), (214, 88), (196, 108, 200, 120, 222, 132), (192, 138, 190, 156, 208, 182), (180, 178, 168, 186, 170, 212), (140, 196, 108, 166, 116, 122)]); fill(c, G, "#5C8C43"); c.save(); c.clipPath(G, True); fill(c, curve((108, 150), [(140, 176, 170, 172, 230, 176), (230, 230), (100, 230)]), "#3F6A36"); fill(c, curve((128, 108), [(140, 90, 164, 84, 186, 88), (170, 98, 150, 108, 140, 122)]), "#86AF62", 220); c.restore(); line(c, G, "#2F5229", 2.6, 130); save("chili", arr(s), w, h)


def furpelt():
    w, h = 940, 800; s, c = board(w, h); cx, cy = 470, 395
    R = [(0, -330), (52, -338), (84, -286), (118, -236), (190, -252), (282, -312), (352, -318), (362, -262), (286, -190), (222, -130), (232, -30), (226, 70), (276, 136), (356, 198), (398, 262), (348, 300), (252, 246), (166, 200), (96, 236), (50, 262), (34, 330), (0, 372)]
    P = np.array([(cx + x, cy + y) for x, y in R] + [(cx - x, cy + y) for x, y in R[-2:0:-1]], np.float32); n = len(P); Q = []
    for i in range(n):  # a soft line through all points
        a, b, d, e = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        for t in np.linspace(0, 1, 26, endpoint=False): Q.append(.5 * ((2 * b) + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3))
    Q = np.array(Q); T = poly([tuple(map(float, q)) for q in Q]); r = np.random.default_rng(4); g = np.roll(Q, -1, 0) - np.roll(Q, 1, 0); g /= np.linalg.norm(g, axis=1)[:, None]; N_ = np.stack([g[:, 1], -g[:, 0]], 1)
    for i in range(0, len(Q), 2):  # hair along the edge
        p, m = Q[i], N_[i] * r.uniform(10, 21) + np.array([r.uniform(-4, 4), 9 * r.uniform(.3, 1)]); line(c, poly([tuple(map(float, p - N_[i] * 8)), tuple(map(float, p + m))], False), ("#6B5140", "#7D6250", "#5B4435")[i % 3], 6)
    fill(c, T, "#8B6D58"); c.save(); c.clipPath(T, True)
    fill(c, curve((cx - 74, -20), [(cx - 116, 200, cx - 122, 520, cx - 40, 800), (cx + 40, 800), (cx + 122, 520, cx + 116, 200, cx + 74, -20)]), "#6B5140", 170, 14); fill(c, curve((cx - 20, 0), [(cx - 40, 240, cx - 40, 520, cx - 10, 780), (cx + 10, 780), (cx + 40, 520, cx + 40, 240, cx + 20, 0)]), "#4C382C", 170, 6)
    for i in range(520):  # hair on the pelt, combed outward and down
        x, y = r.uniform(20, w - 20), r.uniform(10, h - 10); k = np.sign(x - cx) or 1; l = r.uniform(14, 30); line(c, curve((x, y), [(x + k * l * .5, y + l * .3, x + k * l * .7, y + l)], False), ("#A88A72", "#6B5140", "#5B4435", "#9B7C65")[i % 4], 3.2, 150)
    c.restore(); save("furpelt", arr(s), w, h, 2.0)


D = dict(stone=stone, pepper=pepper, clove=clove, ivory=ivory, redbead=redbead, chili=chili, furpelt=furpelt); N = sys.argv[1:] or list(D)
for n in N: D[n]()
S = Image.new("RGB", (1980, 390), (216, 200, 170)); x = 10
for n in D:
    f = H / "cut" / f"{n}.png"
    if f.exists(): im = Image.open(f).convert("RGBA"); k = min(272 / im.width, 370 / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); S.paste(im, (x, 10), im)
    x += 282
S.save("C:/Users/ash/AppData/Local/Temp/trade9/things.png")
