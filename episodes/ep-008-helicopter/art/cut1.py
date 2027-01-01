"""Cut the figures of the green sheets (gen2.py, raw/) and the places -> ../build_r1/shared/assets/h8/*.webp and sizes.js.
Worked on at twice the size of the drawing (smooth edges). parts.py lists the boxes; a name goes to every separate piece whose middle lies in its box.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 cut1.py [sheet ...]"""
import json, pathlib, sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "build_r1/shared/assets/h8"; OUT.mkdir(parents=True, exist_ok=True); K = 2
SHEETS = {
    "leo-poses": {"leo-up": (96, 84, 470, 720), "leo-level": (518, 122, 958, 720), "leo-push": (972, 38, 1226, 720)},
    "iowa-folk": {"dad-hide": (88, 148, 310, 716), "dad-throw": (396, 108, 648, 720), "boys-wait-a": (712, 272, 826, 714), "boys-wait-b": (832, 342, 934, 720), "boys-up": (972, 240, 1308, 718)},
    "igor": {"igor12": (152, 212, 360, 680), "igor20": (422, 138, 648, 680), "igor30": (698, 122, 906, 680), "igor83": (1014, 146, 1222, 680)},
    "brothers": {"bro-puzzle-a": (62, 202, 252, 674), "bro-puzzle-b": (248, 256, 410, 674), "bro-run-a": (444, 200, 870, 672), "bro-run-b": (900, 198, 1296, 672)},
    "kids": {"kid-china": (72, 214, 280, 642), "kid-wind": (286, 208, 528, 640), "kid-run-a": (546, 236, 836, 640), "kid-run-b": (834, 226, 1106, 640), "kid-stop": (1150, 206, 1272, 644)},
    "swivel": {"sw-seat": (106, 80, 454, 688), "sw-top": (534, 160, 810, 624), "sw-star": (898, 208, 1250, 550)},
    "vs300": {"vs300": (188, 186, 1262, 684)},
    "oldwings": {"breguet": (100, 96, 650, 362), "igor1909": (860, 50, 1128, 420), "big1913": (38, 472, 654, 688), "wright": (720, 496, 1306, 686)},
    "helpers": {"helper-a": (106, 130, 362, 688), "helper-b": (414, 130, 668, 688), "dog": (682, 370, 950, 698), "engine": (958, 272, 1268, 690)},
    "storm-folk": {"barge": (84, 78, 1258, 324), "rowers": (110, 444, 772, 690), "blankets": (922, 384, 1176, 708)},
    "rhinos": {"rhino": (74, 282, 648, 596), "rhino-sleep": (706, 192, 1282, 606)},
    "climb": {"climb-a": (66, 184, 370, 644), "climb-b": (412, 172, 646, 642), "guide-a": (690, 162, 980, 644), "guide-b": (1014, 160, 1250, 642)},
    "nowfolk": {"lakpa": (54, 83, 362, 688), "ctrl-woman": (420, 108, 646, 688), "mask-kid": (712, 206, 998, 688), "mimi16": (994, 130, 1270, 682)},
    "newwings": {"lama": (100, 104, 646, 336), "as350": (718, 104, 1292, 334), "ecopter": (100, 446, 630, 684), "dragonfly": (744, 410, 1238, 686)},
    "hands-a": {"hand-wire": (196, 36, 672, 378), "hand-let": (838, 120, 1341, 380), "glove-wire": (188, 416, 672, 753), "glove-let": (838, 492, 1341, 753)},
    "hands-b": {"joystick": (3, 52, 496, 378), "hand-block": (886, 3, 1341, 326), "rover": (156, 412, 630, 720), "toy-hang": (884, 386, 1120, 720)},
    "pedal": {"bike-a": (50, 200, 348, 604), "bike-b": (386, 194, 684, 604), "roof-family": (736, 164, 1100, 628), "mimi-paper": (1142, 184, 1304, 626)},
    "titankids": {"ti-home": (120, 146, 296, 688), "ti-suit": (382, 128, 614, 690), "ti-jump": (654, 84, 994, 610), "ti-kneel": (930, 250, 1272, 684)},
    "flyers": {"r5": (40, 112, 642, 328), "huey": (740, 112, 1266, 306), "drone": (124, 448, 598, 702), "marsheli": (822, 426, 1224, 714)},
    "hangers": {"man-line": (258, 44, 460, 364), "rhino-hang": (790, 40, 1176, 368), "net-oxygen": (292, 404, 444, 720), "net-trash": (866, 406, 1060, 720)},
    "mimi-team": {"mimi-lead": (86, 100, 540, 704), "mimi-five": (694, 82, 1234, 706)},
    "beachfolk": {"beach-a": (40, 286, 402, 538), "beach-b": (424, 284, 786, 538), "pilot-a": (810, 250, 1030, 538), "pilot-b": (1074, 250, 1288, 538)},
}
PLACES = ["leo-room", "iowa-room", "kyiv", "everest", "icefall", "chamber", "waiting"]  # pl-first = raw/first-picture.png in the same way


def key(n):
    im = Image.open(H / f"raw/{n}.png").convert("RGB"); f = np.asarray(im.resize((im.width * K, im.height * K), Image.LANCZOS)).astype(np.float32).clip(0, 255); o = np.maximum(f[..., 0], f[..., 2]); g = np.clip(f[..., 1] - o, 0, None); g0 = np.median(g[:40])
    al = np.clip((nd.gaussian_filter(np.clip(1.15 - 1.25 * g / g0, 0, 1), 1.1) - .5) * 1.5 + .5, 0, 1)
    u = np.clip(1 - g / g0, .25, 1)[..., None]; f = ((f - (1 - u) * np.median(f[:40].reshape(-1, 3), 0)) / u).clip(0, 255)  # the green that is mixed into the edge is taken out, so that a cream wing has no olive edge
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 2); al = np.clip((al - .12) / .88, 0, 1)
    # the last thin line of yellow-green: the outer 4 pixels take the colour of the figure just inside them; ropes and struts are too thin for that, there the green alone goes down
    d = nd.distance_transform_edt(al > .5); far, ix = nd.distance_transform_edt(d < 5, return_indices=True); w = np.clip((6 - d) / 2.5, 0, 1) * (far <= 9); w = w[..., None]; f = f * (1 - w) + f[tuple(ix)] * w
    r, g, b = f[..., 0], f[..., 1], f[..., 2]; y = (b < .86 * np.minimum(r, g)) & (g > .9 * r) & (w[..., 0] < .5) & (d < 7); f[..., 1] = np.where(y, .88 * r + .02 * b, g); return f, al


def save(f, al, name):
    ys, xs = np.where(al > .3); s = np.s_[max(0, ys.min() - 3):ys.max() + 4, max(0, xs.min() - 3):xs.max() + 4]; f, al = f[s], al[s]; i = nd.distance_transform_edt(al < .7, return_distances=False, return_indices=True); f = np.where((al < .7)[..., None], f[tuple(i)], f)
    im = Image.fromarray(np.dstack([f, al * 255]).round().clip(0, 255).astype("uint8"), "RGBA"); im.save(OUT / f"{name}.webp", quality=93, method=4); return im.size


def sizes(): d = {p.stem: ["h8/" + p.name, *Image.open(p).size] for p in sorted(OUT.glob("*.webp"))}; (OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d) + ");\n", encoding="utf-8"); print(len(d), "pictures")


if __name__ == "__main__":
    want = sys.argv[1:] or [*SHEETS, "places"]
    for n in want:
        if n not in SHEETS: continue
        f, al = key(n); lab, c = nd.label(nd.binary_dilation(al > .3, iterations=4)); ob = nd.find_objects(lab)
        for name, (x0, y0, x1, y1) in SHEETS[n].items():
            m = np.zeros(al.shape, bool)
            for i, s in enumerate(ob, 1):
                b = [s[1].start / K, s[0].start / K, s[1].stop / K, s[0].stop / K]
                if b[0] >= x0 - 8 and b[1] >= y0 - 8 and b[2] <= x1 + 8 and b[3] <= y1 + 8: m |= lab == i
            print(name, save(f, al * m, name))
    if "ink" in want or not sys.argv[1:]:  # Leonardo's pen drawing: only the ink is left, the paper is the film's own
        im = Image.open(H / "raw/page-ink.png").convert("RGB"); im = im.resize((im.width * K, im.height * K), Image.LANCZOS); f = np.asarray(im).astype(float).clip(0, 255); l = f.mean(-1); al = np.clip((244 - l) / 150, 0, 1); ys, xs = np.where(al > .3); q = np.s_[ys.min() - 4:ys.max() + 5, xs.min() - 4:xs.max() + 5]
        a = al[q]; c = np.broadcast_to(np.array([92, 58, 32.]), (*a.shape, 3)); im = Image.fromarray(np.dstack([c, a * 255]).round().astype("uint8"), "RGBA"); im.save(OUT / "ink-screw.webp", quality=95, method=6); print("ink-screw", im.size)
    if "places" in want:
        for n in PLACES: Image.open(H / f"raw/{n}.png").convert("RGB").resize((1920, 1080), Image.LANCZOS).save(OUT / f"pl-{n}.webp", quality=92, method=6)
    sizes()
