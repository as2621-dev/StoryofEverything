"""uv run --no-project --with pillow python -X utf8 sizes.py: writes ../shared/assets/city/sizes.js again from the pictures that are there"""
import json, pathlib
from PIL import Image
O = pathlib.Path(__file__).resolve().parent.parent / "shared/assets/city"; d = {f"city/{p.stem}": [f"city/{p.name}", *Image.open(p).size] for p in sorted(O.glob("*.webp"))}
(O / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(d, separators=(",", ":")) + ");\n", encoding="utf-8"); print(len(d), "pictures")
