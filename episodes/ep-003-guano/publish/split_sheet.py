"""Cut the eight small birds out of thumb_art/sheet-poses.png: python split_sheet.py -> thumb_art/pose-1..8-cut.png, all at one scale (a standing bird is about 200 px tall).
Needs numpy, scipy, pillow; key_bird.py does the cutting."""
import pathlib, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
H = pathlib.Path(__file__).resolve().parent; A = H / "thumb_art"; im = Image.open(A / "sheet-poses.png").convert("RGB"); p = np.asarray(im).astype(float)
s = p[..., 1] - np.maximum(p[..., 0], p[..., 2]); lab, n = nd.label(s < 0.5 * np.median(s[s > 120])); box = [b for b in nd.find_objects(lab) if (b[0].stop - b[0].start) > 100]
box.sort(key=lambda b: (b[0].start > 400, b[1].start)); assert len(box) == 8, len(box)
for i, (y, x) in enumerate(box, 1):
    im.crop((max(0, x.start - 14), max(0, y.start - 14), min(im.width, x.stop + 14), min(im.height, y.stop + 14))).save(A / f"pose-{i}.png")
    subprocess.run([sys.executable, str(H / "key_bird.py"), f"pose-{i}", str(round((y.stop - y.start + 14) * 0.6))], check=True); (A / f"pose-{i}.png").unlink()
