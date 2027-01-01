"""uv run --no-project --with pillow,numpy,scipy python -X utf8 art/smooth.py <name> [radius]: takes the small steps out of a cut-out's edge (shared/assets/city/<name>.webp), same size, same place"""
import sys, pathlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
p = pathlib.Path(__file__).resolve().parents[1] / "shared/assets/city" / (sys.argv[1] + ".webp"); R = float(sys.argv[2]) if len(sys.argv) > 2 else 2.2
a = np.asarray(Image.open(p).convert("RGBA")).astype(float); A = a[..., 3] / 255; pad = 12
A = np.pad(A, pad, mode="edge"); C = np.pad(a[..., :3], ((pad, pad), (pad, pad), (0, 0)), mode="edge")
core = nd.binary_erosion(A > 0.9, iterations=3); i = nd.distance_transform_edt(~core, return_distances=False, return_indices=True); near = C[i[0], i[1]]; near = np.stack([nd.gaussian_filter(near[..., k], 1.5) for k in range(3)], -1)
ed = nd.gaussian_filter((~core).astype(float), 1.0)[..., None]; C = C * (1 - ed) + near * ed; B = nd.gaussian_filter((A > 0.5).astype(float), R); B = np.clip((B - 0.5) * R * 1.9 + 0.5, 0, 1); B = B * B * (3 - 2 * B)
o = np.dstack([C, B * 255])[pad:-pad, pad:-pad]; Image.fromarray(np.clip(o, 0, 255).astype("uint8"), "RGBA").save(p, quality=92, method=6); print(p.name, o.shape)
