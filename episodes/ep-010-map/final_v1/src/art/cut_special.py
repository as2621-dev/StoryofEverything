"""Two pictures that cut.py does not get clean by itself: the rider sits on a green box, the wet man stands in painted rain (the rain of the scene is drawn by the scene)."""
import numpy as np
from PIL import Image
from scipy import ndimage as N
import cut
print("surv-sad-b", cut.cut(cut.H / "raw/f-surv-sad-b.png", cut.H / "cut/surv-sad-b.png", small=20000))
f = cut.H / "raw/f-rider.png"; im = np.asarray(Image.open(f).convert("RGB")).astype(int); green = (im[..., 1] - np.maximum(im[..., 0], im[..., 2])) > 18; green = N.binary_opening(green, iterations=1); g2 = im.copy(); g2[N.binary_dilation(green, iterations=2)] = np.median(im[:14].reshape(-1, 3), 0)
t = cut.H / "raw/old/_rider.png"; Image.fromarray(g2.astype(np.uint8)).save(t); print("rider", cut.cut(t, cut.H / "cut/rider.png", small=3000)); t.unlink()
