"""Cut the v4 paper art (raw/*.png) out of its flat green or magenta ground -> ../shared/assets/v4/*.webp.
The colour of the outer rim always comes from the paper further in: the generator's pictures carry the ground colour
2-3 px into every edge, which showed as a thin pink or green line around roofs, hills and masts at full size.
Usage: key.py [name ...]   sizes must not change (scenes place the art by sizes.js); the script stops if one does."""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
HERE = pathlib.Path(__file__).parent
OUT = HERE / "../shared/assets/v4"; OUT.mkdir(exist_ok=True)
K = 1.6


def nearest(mask, *arrays):
    d, i = nd.distance_transform_edt(~mask, return_indices=True)
    return (d, *(x[i[0], i[1]] for x in arrays))


def key(name, magenta=False):
    """-> colour, alpha, old alpha (only for the crop box, so that no picture changes its size)"""
    p = np.asarray(Image.open(HERE / f"raw/{name}.png").convert("RGB")).astype(float)
    r, g, b = p[..., 0], p[..., 1], p[..., 2]
    s = (np.minimum(r, b) - g) if magenta else (g - np.maximum(r, b))  # how much ground colour is in a pixel; paper is below 0
    old = np.clip(1.1 - 1.25 * np.clip(s, 0, None) / 235, 0, 1)
    ground = np.median(p[s > 190], axis=0); sk = np.median(s[s > 190])
    body = old > 0.6; depth = nd.distance_transform_edt(body); deep = depth > 7
    dd, sf = nearest(deep, np.clip(nd.gaussian_filter(s, 2), -60, 0)); near = dd <= 13; sf = np.where(near, sf, 0)
    alpha = np.clip((sk - s) / (sk - sf) * 1.03, 0, 1); alpha[deep] = 1
    f = np.clip((p - (1 - alpha[..., None]) * ground) / np.maximum(alpha, 0.05)[..., None], 0, 255)
    over = np.clip((np.minimum(f[..., 0], f[..., 2]) - f[..., 1]) if magenta else (f[..., 1] - np.maximum(f[..., 0], f[..., 2])), 0, None)
    for c in ((0, 2) if magenta else (1,)): f[..., c] -= over
    # hue of an edge pixel: from the nearest paper without ground colour; its light and dark stay its own
    pure = deep | (body & (alpha >= 1) & (s <= np.where(near, np.minimum(sf + 5, 0), -14)))
    if pure.sum() > 50:
        lum = f @ [.299, .587, .114]; d, own = nearest(alpha >= 0.8, lum); lum = np.where((alpha >= 0.8) | (d > 4), lum, own)
        dp, src, ls = nearest(pure, f, nd.median_filter(lum, 3))
        if magenta: lum = np.where((dp <= 8) & (lum > ls - 45), np.clip(lum, ls - 10, ls + 8), lum)  # the generator's light halo along solid edges
        t = np.where((lum <= ls)[..., None], src * (lum / np.maximum(ls, 1))[..., None], src + (lum - ls)[..., None]).clip(0, 255)
        t = np.where((dp > 14)[..., None], lum[..., None] + 0.35 * (f - (f @ [.299, .587, .114])[..., None]), t).clip(0, 255)  # no clean paper close by: nearly grey
        f = np.where(pure[..., None], f, t)
    out, f2 = nearest(alpha > 0.5, f); f = np.where((out > 0)[..., None], f2, f)  # the same colour goes on outside the edge
    return np.where((out > 14)[..., None], f[body].mean(0), f), alpha, old


def clean(alpha): return np.clip((nd.gaussian_filter(alpha, 1.2) - 0.5) * 2.6, 0, 1)


def save(a, alpha, old, name, crop=True, edge=0, k=K, out=OUT):
    keep = main_part(old) > 0; alpha = alpha * keep; box_a = main_part(old)
    if edge: alpha, box_a = clean(alpha), clean(box_a)
    rgb = Image.fromarray(a.round().clip(0, 255).astype("uint8"), "RGB"); al = Image.fromarray((alpha * 255).round().astype("uint8"), "L")
    if crop:
        ys, xs = np.where(box_a > 0.3); box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        rgb, al = rgb.crop(box), al.crop(box)
    size = (round(rgb.width * k), round(rgb.height * k))
    rgb = rgb.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
    x = np.asarray(al.resize(size, Image.BICUBIC)).astype(float) / 255
    x = np.clip((x - 0.5) * 1.35 + (0.44 if not edge else 0.5), 0, 1)
    was = json.loads((OUT / "sizes.js").read_text(encoding="utf-8").split("=", 1)[1].strip().rstrip(";")).get(name)
    assert not was or tuple(was[1:]) == size, f"{name}: {was[1:]} -> {size}"
    rgb.putalpha(Image.fromarray((x * 255).round().astype("uint8"), "L"))
    rgb.save(out / f"{name}.webp", quality=92, exact=True)
    print(name, size, (out / f"{name}.webp").stat().st_size // 1024, "KB")


def main_part(alpha):
    """drop stray specks: keep parts bigger than 0.05% of the picture"""
    lab, c = nd.label(alpha > 0.3); size = nd.sum(alpha > 0.3, lab, range(1, c + 1))
    keep = np.isin(lab, 1 + np.where(size > alpha.size * 0.0005)[0])
    return alpha * nd.binary_dilation(keep, iterations=3)


# thin rigging must survive: edge=0 for ships, 1-2 for solid shapes
G = {"lab-man": 1, "walk-man": 1, "glass-factory": 1}
for n, e in G.items(): save(*key(n), n, edge=e)
