"""THE HAND: one grain of wheat = one million people. Draws single grains and heaps with an exact number of grains.
  python heaps.py   ->  ../shared/assets/city/grain-1..6.webp, heap-<n>.webp (all heaps share one frame, so a bigger one lies exactly over a smaller one), heaps.json {frame, bottom}
A heap is built grain by grain: each new one looks at a few places and takes the lowest, so the pile gets its natural round shape. The heap of 500 is the first 500 grains of the heap of 1,700."""
import json, math, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared/assets/city"; OUT.mkdir(parents=True, exist_ok=True)
SS = 4; GW, GH = 58, 27   # one grain, px in the film (the hand is about 1,200 px wide)
BODY = ["#D8A13F", "#E0AC4A", "#CF9636", "#DDA848", "#C98F33"]
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def mix(a, b, u): return tuple(round(x + (y - x) * u) for x, y in zip(a, b))
def sprite(col, back=False, w=GW, h=GH):
    """a grain lying to the right: an almond with a crease (front) or a smooth back; a hairline pale edge, no outline"""
    W, Q = int(w * SS * 1.2), int(h * SS * 1.5); im = Image.new("RGBA", (W, Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy = W / 2, Q / 2; c = rgb(col)
    def almond(kx, ky, dx=0, dy=0, a0=0, a1=2 * math.pi):
        P = []
        for i in range(80):
            t = a0 + (a1 - a0) * i / 79; x, y = math.cos(t), math.sin(t); y *= (1 - .22 * x) * (1 - .1 * x * x)   # one end a little rounder
            P.append((cx + dx + x * w * SS / 2 * kx, cy + dy + y * h * SS / 2 * ky))
        return P
    d.polygon(almond(1, 1), fill=mix(c, (255, 246, 214), .55) + (255,)); d.polygon(almond(.955, .9), fill=c + (255,))
    d.polygon(almond(.93, .86, 0, 0, math.pi, 2 * math.pi), fill=mix(c, (255, 240, 190), .3) + (255,))
    if back: d.polygon(almond(.5, .3, -w * SS * .02, -h * SS * .12), fill=mix(c, (255, 246, 214), .5) + (255,))
    else:
        P = [(cx - w * SS * .4 + w * SS * .8 * i / 30, cy + h * SS * .035 * math.sin(i / 30 * math.pi)) for i in range(31)]; d.line(P, fill=mix(c, (96, 52, 18), .55) + (255,), width=round(1.5 * SS)); d.polygon(almond(.8, .16, 0, h * SS * .12), fill=mix(c, (120, 70, 26), .2) + (255,))
    e = w * SS / 2 * .93; d.ellipse([cx - e - 1.7 * SS, cy - 2.2 * SS, cx - e + 3.4 * SS, cy + 2.2 * SS], fill=mix(c, (110, 64, 26), .45) + (255,)); return im
SP = [sprite(c, b) for c in BODY for b in (False, True)]
for i, k in enumerate([0, 3, 4, 7, 8, 1]):
    im = SP[k]; im = im.resize((im.width * 2 // SS, im.height * 2 // SS), Image.LANCZOS); im = im.crop(im.getbbox()); im.save(OUT / f"grain-{i + 1}.webp", quality=92, method=6)
ANG = 48; R = {}
def turned(k, a, sq):
    """sprite k, turned by a, seen a little from above (sq), at 2x"""
    q = (k, a, sq)
    if q not in R:
        im = SP[k].rotate(a * 360 / ANG, expand=True, resample=Image.BICUBIC); im = im.resize((max(1, im.width * 2 // SS), max(1, round(im.height * 2 / SS * sq / 10))), Image.LANCZOS); al = np.asarray(im)[..., 3]
        sh = Image.new("RGBA", im.size, (70, 38, 14, 0)); sh.putalpha(Image.fromarray((al * .42).astype("uint8")).filter(ImageFilter.GaussianBlur(1.6))); R[q] = (im, sh)
    return R[q]
def pile(n, rx, seed=7):
    """n grains: (x, y on the palm, height, sprite, turn, tilt) in the order they fall; the palm is a shallow bowl rx wide"""
    r = np.random.default_rng(seed); G = 6; S = int(1400 / G); hm = np.zeros((S, S), np.float32); yy, xx = np.mgrid[0:S, 0:S]; X, Y = (xx - S / 2) * G, (yy - S / 2) * G; bowl = 46 * np.clip((X / 520) ** 2 + (Y / 330) ** 2, 0, 1.6); hm += bowl.astype(np.float32); L = []
    for i in range(n):
        k = max(.2, (i / n) ** .37) * rx; best = None
        for _ in range(7):
            a, u = r.uniform(0, 2 * math.pi), r.random() ** .62; x, y = k * u * math.cos(a), k * .62 * u * math.sin(a); ix, iy = int(x / G + S / 2), int(y / G + S / 2); z = hm[iy - 2:iy + 3, ix - 3:ix + 4].max() + 9 * u * u
            if best is None or z < best[0]: best = (z, x, y, ix, iy)
        z, x, y, ix, iy = best; z = hm[iy - 1:iy + 2, ix - 2:ix + 3].mean(); t = int(r.integers(ANG)); an = t * 2 * math.pi / ANG; ca, sa = math.cos(an), -math.sin(an)
        for s in np.linspace(-.42, .42, 7):
            jx, jy = int((x + s * GW * ca) / G + S / 2), int((y + s * GW * sa) / G + S / 2); hm[jy - 1:jy + 2, jx - 1:jx + 2] = np.maximum(hm[jy - 1:jy + 2, jx - 1:jx + 2], z + 10)
        L.append((x, y, float(z), int(r.integers(len(SP))), t, int(r.integers(7, 11))))
    return L
FW, FH, CX, CY = 1100, 800, 550, 480   # the frame of every heap in film px; (CX, CY) = the middle of the palm
def draw(L, name, tilt=.62, up=.8):
    im = Image.new("RGBA", (FW * 2, FH * 2), (0, 0, 0, 0))
    for x, y, z, k, t, sq in sorted(L, key=lambda q: q[1] * .9 + q[2] * .75):
        g, sh = turned(k, t, sq); px, py = (CX + x) * 2, (CY + y * tilt / .62 * .8 - z * up) * 2
        im.alpha_composite(sh, (int(px - g.width / 2 + 3), int(py - g.height / 2 + 7))); im.alpha_composite(g, (int(px - g.width / 2), int(py - g.height / 2)))
    b = im.getbbox(); im = im.resize((FW * 3 // 2, FH * 3 // 2), Image.LANCZOS); im.save(OUT / f"heap-{name}.webp", quality=90, method=6); print(name, len(L), "grains, box", [v / 2 for v in b]); return im
if __name__ == "__main__":
    big = pile(1700, 352); sheets = []
    for n in (30, 45, 70, 140, 260, 500, 800, 1200, 1700): sheets.append(draw(big[:n], n))
    few = pile(18, 120, 5); json.dump({"frame": [FW, FH, CX, CY], "few": [[round(q[0], 1), round(q[1] * .8 - q[2] * .8, 1), round(q[4] * 360 / ANG, 1), q[3] % 6 + 1] for q in few]}, open(OUT.parent.parent.parent / "art/heaps.json", "w"))
    W = Image.new("RGB", (1650 * 2, 1200 * 2), "#C9966B")
    for i, s in enumerate((sheets[2], sheets[4], sheets[6], sheets[7])): W.paste(s, ((i % 2) * 1650, (i // 2) * 1200), s)
    W.resize((1650, 1200)).save(H / "heaps.jpg", quality=88)
