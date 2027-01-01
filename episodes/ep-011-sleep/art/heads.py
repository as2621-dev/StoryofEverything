"""The three lying heads (raw/heads.png, 316 to 344 pixels wide) are shown up to three times as large in the film, and a small cut-out gets steps along its edge.
So each head is enlarged four times first and cut out after that, with a smooth edge. sizes.js keeps the small numbers, because the scenes measure in them.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/heads.py     (in the episode folder)"""
import json, pathlib
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
A = pathlib.Path("art/raw/heads.png"); O = pathlib.Path("build_r1/shared/assets/s"); K = 4; src = Image.open(A).convert("RGB"); f = np.asarray(src).astype(float)
green = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); m = nd.binary_dilation(green < 90, iterations=4); lab, n = nd.label(m); size = nd.sum(m, lab, range(1, n + 1)); big = sorted([i + 1 for i in range(n) if size[i] > 20000], key=lambda i: nd.center_of_mass(lab == i)[1]); assert len(big) == 3, size
gp = np.clip(green, 0, None); ref = np.median(np.concatenate([gp[:12].ravel(), gp[-12:].ravel()]))      # as in cut.py
old = json.loads((O / "sizes.js").read_text(encoding="utf-8").split("V4_SIZES, ", 1)[1].rsplit(")", 1)[0])
for name, i in zip(("head-man", "head-woman", "head-old"), big):
    w0, h0 = old["s/" + name][1:]; w0, h0 = (w0, h0) if w0 < 700 else (w0 // K, h0 // K)
    # the same frame as the small cut-out: its alpha is above .3 from 3 pixels inside each side
    al = np.minimum(np.clip(1.15 - 1.25 * gp / ref, 0, 1), np.clip(1.3 - 1.5 * gp / np.maximum(f[..., 1], 1), 0, 1)) * (lab == i); ys, xs = np.where(al > .3); x0, y0 = xs.min() - 3, ys.min() - 3; assert abs(xs.max() + 4 - x0 - w0) <= 2 and abs(ys.max() + 4 - y0 - h0) <= 2, (name, xs.max() + 4 - x0, w0, ys.max() + 4 - y0, h0)
    c = src.crop((x0, y0, x0 + w0, y0 + h0)).resize((w0 * K, h0 * K), Image.BICUBIC); g = np.asarray(c).astype(float); s = np.clip(g[..., 1] - np.maximum(g[..., 0], g[..., 2]), 0, None); own = np.asarray(Image.fromarray((nd.binary_dilation(lab[y0:y0 + h0, x0:x0 + w0] == i, iterations=2) * 255).astype("uint8")).resize(c.size)) > 90
    a = nd.gaussian_filter((s < 70) * own.astype(float), 5.2); a = np.clip((a - .56) / .2 + .5, 0, 1)                      # smooth edge, a little inside the old one
    e = g[..., 1] - np.maximum(g[..., 0], g[..., 2]); core = (nd.distance_transform_edt(a > .5) > 6) & (e < 3); d, ix = nd.distance_transform_edt(~core, return_indices=True); rgb = np.where((d > 0)[..., None], g[tuple(ix)], g)      # no green in the rim: it takes the colour a little further in
    rim = nd.gaussian_filter(rgb, (2.2, 2.2, 0)); t = np.clip((7 - nd.distance_transform_edt(a > .5)) / 5, 0, 1)[..., None]; rgb = rgb * (1 - t) + rim * t; z = nd.distance_transform_edt(a > .5) < 22; rgb[..., 1] = np.where(z, np.minimum(rgb[..., 1], (rgb[..., 0] + rgb[..., 2]) / 2 + 1), rgb[..., 1])
    p = Image.fromarray(np.dstack([rgb, a * 255]).round().clip(0, 255).astype("uint8"), "RGBA"); r = p.convert("RGB").filter(ImageFilter.UnsharpMask(5, 70, 2)); r.putalpha(p.getchannel("A")); r.save(O / f"{name}.webp", quality=93, method=6); old["s/" + name] = [f"s/{name}.webp", w0, h0]; print(name, r.size, "shown as", w0, h0)
(O / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(old) + ");\n", encoding="utf-8", newline="\n")
