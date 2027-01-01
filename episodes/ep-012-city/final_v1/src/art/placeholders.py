"""Grey cards with a name for pictures that are not drawn yet, so that scenes can be tried: uv run --no-project --with pillow python -X utf8 placeholders.py
Never overwrites a real picture; placeholders.json lists what is still missing (build.py warns). cut.py replaces them."""
import json, pathlib
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared/assets/city"; F = H / "placeholders.json"; old = set(json.loads(F.read_text())) if F.exists() else set()
J = json.loads((H / "jobs_all.json").read_text(encoding="utf-8")); extra = {"still-camp": (1920, 1080), "still-tokyo": (1920, 1080), "hand": (1200, 760), "hut1": (832, 700), **{k: (500, 1000) for k in ("kid3-1", "kid3-2", "kid3-3", "kid-a", "kid-b", "kid-c")}, "p-tokyo-out": (1920, 1080), "e-huts6": (1920, 1080), **{f"icon-{i}": (160, 160) for i in range(1, 6)}}
L = {(j["name"][2:] if j["name"].startswith("f-") else j["name"]): (j["w"], j["h"]) for j in J if j["name"][:2] not in ("b-", "h-", "e-")}; L.update(extra); left = []
for n, (w, h) in L.items():
    p = OUT / f"{n}.webp"
    if p.exists() and n not in old: continue
    left.append(n)
    if p.exists(): continue
    full = n[:2] in ("p-", "e-") or n.startswith("still-"); w, h = (1920, 1080) if full else (round(w * .62), round(h * .86)); im = Image.new("RGBA", (w, h), (168, 178, 170, 255) if full else (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if not full: d.rounded_rectangle([2, 2, w - 3, h - 3], 40, fill=(196, 150, 110, 235), outline=(90, 60, 40, 255), width=5)
    d.text((w / 2, h / 2), n, fill=(40, 40, 40), font=ImageFont.truetype("arial.ttf", 90 if full else 60), anchor="mm"); im.save(p, quality=60)
F.write_text(json.dumps(sorted(left)), encoding="utf-8"); print(len(left), "placeholders")
