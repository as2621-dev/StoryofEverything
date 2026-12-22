"""Key the green out of the two generated paper landscapes: art/wing-NN.png -> art/wing-<side>.png."""
import pathlib
import numpy as np
from PIL import Image
ART = pathlib.Path(__file__).parent / "art"
for src, side in (("wing-01", "left"), ("wing-06", "right")):
    a = np.asarray(Image.open(ART / f"{src}.png").convert("RGB")).astype(float)
    other = np.maximum(a[..., 0], a[..., 2])
    green = a[..., 1] - other
    bg = np.median(green[:20])  # the top rows are plain green
    alpha = np.clip(1.12 - 1.2 * np.clip(green, 0, None) / bg, 0, 1)
    rgb = a.copy()
    rgb[..., 1] = np.where(green > 0, other, a[..., 1])  # despill
    Image.fromarray(np.dstack([rgb, alpha * 255]).round().astype("uint8"), "RGBA").save(ART / f"wing-{side}.png")
    top = [int(np.argmax(alpha[:, x] > 0.5)) if (alpha[:, x] > 0.5).any() else -1 for x in range(0, a.shape[1], 48)]
    print(side, "top edge every 48 px:", top)
    for x, y in ((40, 700), (500, 700), (1300, 700), (700, 560), (900, 560), (1200, 560)):
        print("  colour at", x, y, "#%02X%02X%02X" % tuple(int(v) for v in rgb[y, x]), "alpha %.2f" % alpha[y, x])
