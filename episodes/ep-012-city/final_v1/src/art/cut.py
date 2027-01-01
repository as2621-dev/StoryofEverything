"""raw/*.png -> ../shared/assets/city/*.webp, sizes.js (and fig.js: where a walker's hip, hem and ankles are).   uv run --no-project --with pillow --with numpy --with scipy python -X utf8 cut.py [name ...]
f-...  a figure on plain green: the green goes away, the green light on its edges too, green clothes stay (only what is joined to the border of the picture is background)
p- e- h-  a whole picture: saved as it is, 1920 px wide            still-<name>: the approved stills of art/raw, 1920 px wide
More than one figure in a picture (PARTS): cut into name-1, name-2 ... from left to right."""
import json, pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; RAW = H / "raw"; OUT = H.parent / "shared/assets/city"; STILL = H.parents[1] / "art/raw"
PARTS = json.loads((H / "parts.json").read_text(encoding="utf-8")) if (H / "parts.json").exists() else {}  # {name: number of figures}
PLACE = json.loads((H / "place.json").read_text(encoding="utf-8")) if (H / "place.json").exists() else {}  # {name: [x, y, w, h] in the drawing}


GREEN = {"f-" + n for n in "weed father bay4 help2 place1 win1 bay1 bay9 folk2 oxman reap2-b".split()}  # these have green of their own; in every other figure green is only light from the ground
CLAY = {"f-ubowl": .76, "f-loaf": .72, "f-loaf2": .7, "f-basket0": .87, "f-basketw": .87}
SAT = {"f-tiffin": .3, "f-dough": .4}  # {name: how strong the orange may be}: a grey or pale thing on orange, whose shadow is orange too
SHADE = {"f-weed-b": (200, 880, 660, 960)}  # {name: (x0, y0, x1, y1)}: here a dark green is only a shadow on the ground, although the rest of the picture has leaves
ONE = {"f-jo-b", "f-father-b", "f-bread12", "f-dough", "f-reap1-b"}  # only the biggest piece stays (a loose thing in the air goes away)
KEEP = {"f-weed": (22, .86), "f-place1": (22, .86), "f-help2": (30, .5)}  # {name: (how far from the ground colour, how dark a shadow may be)}; for pictures with real leaves or grass

CALM = {"f-bay9": .62, "f-bay14": .8, "f-child15": .8, "f-tiffin": .3}  # colours that shout beside the other pictures: how much of their strength stays


def key(im, name=""):
    """colour and alpha of a drawing on an even background (green or any other plain colour). The ground may get lighter or darker and a figure may throw a shadow on it: only the tint counts"""
    a = np.asarray(im.convert("RGB")).astype(float); h, w = a.shape[:2]; rim = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)]); m0 = np.median(rim, 0); T, dark = KEEP.get(name.removesuffix("-b"), (30, .05 if m0.min() < .2 * m0.max() else .42)); full, name = name, name.removesuffix("-b")
    yy, xx = np.mgrid[0:h, 0:w]; X, Y = xx / w - .5, yy / h - .5; M = np.stack([np.ones_like(X), X, Y, X * X, X * Y, Y * Y, X ** 3, X * X * Y, X * Y * Y, Y ** 3], -1)

    def off(bg): k = (a * bg).sum(2) / np.maximum((bg * bg).sum(2), 1); return np.sqrt(((a - k[..., None] * bg) ** 2).sum(2)), k
    r, k = off(np.broadcast_to(m0, a.shape)); g = (r < 30) & (k > .8) & (k < 1.25)
    for _ in range(2):  # the ground as a smooth surface
        ys, xs = np.where(g); q = np.random.default_rng(1).choice(len(ys), min(len(ys), 30000), replace=False); C, *_ = np.linalg.lstsq(M[ys[q], xs[q]], a[ys[q], xs[q]], rcond=None); bg = np.clip(M @ C, 0, 255); r, k = off(bg); g = (r < 26) & (k > .86) & (k < 1.16)
    near = (r < T) & (r < 42 * k) & (k > dark) & (k < 1.3)
    if full in SHADE: x0, y0, x1, y1 = SHADE[full]; near[y0:y1, x0:x1] |= ((r < 34) & (k > .4) & (k < 1.3))[y0:y1, x0:x1]
    tint = a[..., 1] - np.maximum(a[..., 0], a[..., 2]); own_green = (m0[1] - max(m0[0], m0[2])) / m0[1]
    if own_green > .15 and name not in GREEN: near |= (tint > .5 * own_green * a[..., 1]) & (tint >= 8)  # however dark: a green tint is a shadow on the ground, not the figure
    lab, n = nd.label(near); edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    # holes between an arm and the body: the same tint, not too small
    size = nd.sum(near, lab, range(1, n + 1)); mean = nd.mean(r, lab, range(1, n + 1)); inside = {i + 1 for i in range(n) if size[i] > 130 and mean[i] < T * .55}
    out = np.isin(lab, list(edge | inside)); fig = ~out; fig = nd.binary_opening(fig, iterations=1) | nd.binary_erosion(fig, iterations=2)
    lb, m = nd.label(fig); s = nd.sum(fig, lb, range(1, m + 1)); fig = np.isin(lb, [i + 1 for i in range(m) if s[i] > max(120, .0006 * h * w) and (full not in ONE or s[i] == s.max())])
    core = nd.binary_erosion(fig, iterations=3); band = nd.binary_dilation(fig, iterations=2) & ~core; i = nd.distance_transform_edt(~core, return_distances=False, return_indices=True); inner = a[tuple(i)]  # the colour just inside the edge
    j = nd.distance_transform_edt(nd.binary_dilation(fig, iterations=3), return_distances=False, return_indices=True); outer = a[tuple(j)]  # the ground just outside it, with its shadow
    v = inner - outer; al = np.clip(((a - outer) * v).sum(2) / np.maximum((v * v).sum(2), 1), 0, 1); al = np.where(core, 1, np.where(band, al, 0)); al = np.clip((al - .14) / .78, 0, 1)
    f = np.where(band[..., None], np.where(al[..., None] > .97, a, inner), a); b0 = np.median(bg.reshape(-1, 3), 0)
    if b0[1] > b0[0] + 24 and b0[1] > b0[2] + 24:  # green light on the outermost pixels
        rim2 = nd.binary_dilation(~core, iterations=3) & (al > 0); o = np.maximum(f[..., 0], f[..., 2]); hue = f[..., 1] - o; own = nd.median_filter(np.where(core, hue, 0), 9)
        f[..., 1] = np.where(rim2 & (hue > np.maximum(own, 0) + 6), o + np.maximum(own, 0) + 3, f[..., 1])
        if name not in GREEN: f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 2)
        if name in CLAY: f[..., 1] = np.where(f.max(2) - f.min(2) > .13 * f.max(2), np.minimum(f[..., 1], f[..., 0] * CLAY[name]), f[..., 1])
        if name in ("f-dabba", "f-cartfish"): al = np.where(a[..., 1] - np.maximum(a[..., 0], a[..., 2]) > 8, 0, al)  # the ground seen between the spokes
    if full in SAT:
        m = nd.binary_opening((a[..., 0] - a[..., 2]) / np.maximum(a[..., 0], 1) < SAT[full], iterations=2); m = nd.gaussian_filter(nd.binary_fill_holes(m).astype(float), 11) > .5 if full == "f-dough" else m; q, c = nd.label(m); m = q == 1 + np.argmax(nd.sum(m, q, range(1, c + 1))); core = nd.binary_erosion(m, iterations=4); i = nd.distance_transform_edt(~core, return_distances=False, return_indices=True); f = np.where(core[..., None], a, a[tuple(i)]); al = np.clip(nd.gaussian_filter(m.astype(float), 1.1) * 1.6 - .5, 0, 1)
    if full == "f-b-limes": al = np.where(a[..., 2] > a[..., 0] + 12, 0, al)  # its blue shadow
    if full in CALM: m = f.mean(2, keepdims=True); f = m + (f - m) * CALM[full]
    return f, al


def save(name, f, al, w=None, q=92):
    h0, w0 = al.shape; ys, xs = np.where(al > .25); s = np.s_[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]; f, al = f[s], al[s]; i = nd.distance_transform_edt(al < .6, return_distances=False, return_indices=True); f = np.where((al < .6)[..., None], f[tuple(i)], f)
    im = Image.fromarray(np.dstack([f, al * 255]).round().clip(0, 255).astype("uint8"), "RGBA"); im.save(OUT / f"{name}.webp", quality=q, method=6); PLACE[name] = [int(s[1].start), int(s[0].start), *im.size, w0, h0]; print(f"{name:16s} {im.size}  from {s[1].start},{s[0].start}")


def one(n, src=None):
    im = Image.open(src or RAW / f"{n}.png")
    if n[:2] in ("p-", "e-", "h-") or n.startswith("still-"):
        im = im.convert("RGB"); im = im.resize((1920, round(1920 * im.height / im.width)), Image.LANCZOS) if im.width != 1920 else im; im.save(OUT / f"{n}.webp", quality=90, method=6); print(n, im.size); return
    f, al = key(im, n); k = PARTS.get(n, 1); name = n[2:] if n.startswith("f-") else n
    if k == 1: return save(name, f, al)
    lab, c = nd.label(nd.binary_dilation(al > .3, iterations=3)); big = np.argsort(nd.sum(al > .3, lab, range(1, c + 1)))[::-1][:k] + 1
    for j, i in enumerate(sorted(big, key=lambda i: nd.center_of_mass(lab == i)[1])): save(f"{name}-{j + 1}", f, al * (lab == i))


def sizes():
    d = {f"city/{p.stem}": [f"city/{p.name}", *Image.open(p).size] for p in sorted(OUT.glob("*.webp"))}; (OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d, separators=(",", ":")) + ");\n", encoding="utf-8")
    (H / "place.json").write_text(json.dumps(PLACE, indent=0), encoding="utf-8"); print(len(d), "pictures")


def job(n):
    PLACE.clear(); one(n, STILL / f"{n[6:]}.png" if n.startswith("still-") else None); return dict(PLACE)


if __name__ == "__main__":
    from multiprocessing import Pool
    L = [n for n in sys.argv[1:] if n != "sizes"]; before = {p.stem: p.stat().st_mtime for p in OUT.glob("*.webp")}
    if len(L) > 2:
        with Pool(min(8, len(L))) as po:
            for q in po.imap_unordered(job, L): PLACE.update(q)
    else:
        for n in L: one(n, STILL / f"{n[6:]}.png" if n.startswith("still-") else None)
    if L:
        done = {p.stem for p in OUT.glob("*.webp") if p.stat().st_mtime != before.get(p.stem)}; f = H / "placeholders.json"  # a grey card that is a real picture now is no placeholder any more
        if f.exists(): f.write_text(json.dumps(sorted(set(json.loads(f.read_text(encoding="utf-8"))) - done)), encoding="utf-8")
    sizes()
