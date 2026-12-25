"""Write shared/assets/v4/sizes.js: the pixel size of every cut-out, so scenes can place them by width alone."""
import json, pathlib
from PIL import Image
A = pathlib.Path(__file__).parent / "../shared/assets"
d = {}
for f in sorted((A / "c1/flat").glob("*.webp")): d[f.stem] = ["c1/flat/" + f.name, *Image.open(f).size]
for f in sorted((A / "v4").glob("*.webp")): d[f.stem] = ["v4/" + f.name, *Image.open(f).size]
(A / "v4/sizes.js").write_text("window.V4_SIZES = " + json.dumps(d) + ";\n", encoding="utf-8")
print({k: v[1:] for k, v in d.items()})
