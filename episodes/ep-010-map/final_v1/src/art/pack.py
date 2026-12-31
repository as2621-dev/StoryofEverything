"""cut/<name>.png and raw/b-<name>.png -> shared/assets/v14/<name>.webp + v14/sizes.js. Variants (-2, -3) are left out: the chosen one carries the plain name.
  uv run --no-project --with pillow python -X utf8 pack.py          prints which names the scenes ask for and which are still missing"""
import json, pathlib, re
from PIL import Image
H = pathlib.Path(__file__).resolve().parent; R = H.parent; OUT = R / "shared" / "assets" / "v14"; MAXH = 1100; Z = {}
fs = [f for f in sorted((H / "cut").glob("*.png")) + sorted((H / "raw").glob("b-*.png")) if not (re.search(r"-[23]$", f.stem) and f.with_name(f.stem[:-2] + ".png").exists())]
for f in fs:
    bg = f.stem.startswith("b-"); im = Image.open(f).convert("RGB" if bg else "RGBA"); out = OUT / (f.stem + ".webp")
    if not bg and im.height > MAXH: im = im.resize((round(im.width * MAXH / im.height), MAXH), Image.LANCZOS)
    if not out.exists() or out.stat().st_mtime < f.stat().st_mtime: im.save(out, "WEBP", quality=90, method=5)
    Z[f.stem] = [f"v14/{out.name}", im.width, im.height]
(OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(Z, separators=(", ", ": ")) + ");\n" + ("window.MAPS_LONG = " + (H / "long.json").read_text(encoding="utf-8") + ";\n" if (H / "long.json").exists() else ""), encoding="utf-8")
js = "\n".join(f.read_text(encoding="utf-8") for f in R.glob("c?/*.js")); names = set(re.findall(r'M\.(?:who|bg)\([^,()]+, "([a-z0-9-]+)"', js)) | {n for n in re.findall(r'"([a-z]+(?:-[a-z0-9]+)+)"', js) if (H / "raw" / f"f-{n}.png").exists() or (H / "raw" / "old" / f"f-{n}.png").exists()}
print(len(Z), "pictures packed,", round(sum((OUT / (k + ".webp")).stat().st_size for k in Z) / 1e6, 1), "MB"); print("asked for, not there:", ", ".join(sorted(n for n in names if n not in Z)) or "none"); print("there, not asked for:", ", ".join(sorted(k for k in Z if k not in names)) or "none")
