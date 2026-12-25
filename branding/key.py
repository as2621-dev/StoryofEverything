"""Cut the generated paper art out of its green background: art/<source>.png -> art/<name>.png.
A landscape keeps its full frame; an object sheet is split into one cropped file per object."""
import pathlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
ART = pathlib.Path(__file__).parent / "art"
LANDSCAPES = {"v4-03": "wing-left", "v5-01": "wing-right"}
# objects in reading order along the given axis
SHEETS = {"v5-04": ("x", [None, None, "satellite"]), "v5-05": ("y", ["container-ship", None, None]),
          "v6-02": ("x", ["ancient-ship"]), "v7-02": ("x", ["starship"]), "v7-04": ("x", ["igloo"])}  # None: an object on the sheet that the banner does not use
# cut out of a landscape: the musk ox on the tundra plateau, where the igloo now stands. Points in banner px (landscape 1048 wide); the lower edge is the snow line
ERASE = {"wing-left": [(186, 212), (197, 221), (205, 228), (230, 233), (265, 236), (300, 241), (316, 246), (330, 250), (350, 258), (356, 262), (356, 130), (186, 130)]}


def key(src):
    a = np.asarray(Image.open(ART / f"{src}.png").convert("RGB")).astype(float)
    other = np.maximum(a[..., 0], a[..., 2])
    green = np.clip(a[..., 1] - other, 0, None) / np.maximum(a[..., 1], 1)  # 0 on paper, near 1 on the background and its shadows
    alpha = np.clip(1.12 - 1.2 * green / np.median(green[:20]), 0, 1)  # the top rows are plain green
    a[..., 1] = np.where(green > 0, other, a[..., 1])  # despill
    return a, alpha


def save(rgb, alpha, name):
    Image.fromarray(np.dstack([rgb, alpha * 255]).round().astype("uint8"), "RGBA").save(ART / f"{name}.png")


for src, name in LANDSCAPES.items():
    rgb, alpha = key(src)
    if name in ERASE:
        hole, k = Image.new("L", alpha.shape[::-1], 0), alpha.shape[1] / 1048
        ImageDraw.Draw(hole).polygon([(x * k, y * k) for x, y in ERASE[name]], fill=255)
        alpha = alpha * (np.asarray(hole) == 0)
    save(rgb, alpha, name)
    solid = alpha > 0.5
    print(name, "top edge every 32 px:", [int(np.argmax(solid[:, x])) if solid[:, x].any() else -1 for x in range(0, solid.shape[1], 32)])
for src, (axis, names) in SHEETS.items():
    rgb, alpha = key(src)
    lab, count = nd.label(nd.binary_dilation(alpha > 0.3, iterations=3))
    sizes = nd.sum(alpha > 0.3, lab, range(1, count + 1))
    if len(names) == 1:  # one object, perhaps in separate parts (a rocket's stages): keep every part, drop specks
        lab, sizes = np.isin(lab, np.where(sizes > 200)[0] + 1).astype(int), [1]
    biggest = np.argsort(sizes)[::-1][:len(names)] + 1
    for name, i in zip(names, sorted(biggest, key=lambda i: nd.center_of_mass(lab == i)[axis == "x"])):
        if not name:
            continue
        ys, xs = np.where((lab == i) & (alpha > 0.3))
        box = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        save(rgb[box], (alpha * (lab == i))[box], name)
        print(name, xs.max() - xs.min() + 1, "x", ys.max() - ys.min() + 1)
