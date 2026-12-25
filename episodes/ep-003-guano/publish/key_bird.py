"""Cut the thumbnail's bird out of its green ground and give it a thin cream paper edge, so that a dark bird stands out on the navy sky:
python key_bird.py <name> [height in the thumbnail]   thumb_art/<name>.png -> thumb_art/<name>-cut.png, already at its final size. Needs numpy, scipy, pillow."""
import pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
ART = pathlib.Path(__file__).resolve().parent / "thumb_art"
name, H = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 385
RIM, LIFT, CREAM = 7, 0.85, np.array([244, 236, 216.])  # rim in px of the source picture; LIFT < 1 lightens the dark feathers a little
g = nd.gaussian_filter
p = np.asarray(Image.open(ART / f"{name}.png").convert("RGB")).astype(float)
s = p[..., 1] - np.maximum(p[..., 0], p[..., 2]); sk = np.median(s[s > 120])      # how green a pixel is; paper is 0 or below
a = np.clip(1.08 - 1.16 * np.clip(s, 0, None) / sk, 0, 1)
lab, n = nd.label(a > 0.35); a = a * (lab == 1 + int(np.argmax(nd.sum(a > 0.35, lab, range(1, n + 1)))))  # the bird only, no specks
alpha = np.clip((g(a, 0.8) - 0.62) * 2.6 + 0.5, 0, 1)                              # smooth edge, drawn in by about half a pixel
# edge pixels are part paper, part green ground: work out how much paper from the greenness of the paper further in, then take the green out again
deep = nd.binary_erosion(a > 0.98, iterations=5); k = nd.distance_transform_edt(~deep, return_distances=False, return_indices=True)
sf = np.clip(g(s, 1.5), -90, 0)[k[0], k[1]]; mix = np.where(deep, 1, np.clip((sk - s) / (sk - sf) * 1.02, 0, 1))[..., None]
rgb = np.clip((p - (1 - mix) * np.median(p[s > 0.8 * sk], axis=0)) / np.maximum(mix, 0.35), 0, 255)
rgb[..., 1] = np.clip(rgb[..., 1], np.minimum(rgb[..., 0], rgb[..., 2]) - 3, np.maximum(rgb[..., 0], rgb[..., 2]))  # this bird has no green and no purple
rgb = 255 * (rgb / 255) ** LIFT
edge = np.clip((g((nd.distance_transform_edt(alpha < 0.5) <= RIM).astype(float), 2) - 0.5) * 3 + 0.5, 0, 1)
out = np.dstack([rgb * alpha[..., None] + CREAM * (1 - alpha[..., None]), edge * 255])
ys, xs = np.where(edge > 0.02); out = out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
im = Image.fromarray(out.round().clip(0, 255).astype("uint8"), "RGBA"); im = im.resize((round(im.width * H / im.height), H), Image.LANCZOS); im.save(ART / f"{name}-cut.png")
print(name, "->", im.size, "parts found", n)
