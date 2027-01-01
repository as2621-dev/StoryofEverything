"""cut/ (and raw/b-*.png) -> shared/assets/v20/*.webp + v20/sizes.js, names "tr-<name>" (figures and things lose their "f-"/"o-", backgrounds keep "b-").
  uv run --no-project --with pillow python -X utf8 pack.py [--stand-in]      --stand-in: a flat paper shape with its name for every picture that is not there yet"""
import json, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).resolve().parent; OUT = H.parent / "shared" / "assets" / "v20"; Z = {}
J = json.loads((H / "stage1.json").read_text(encoding="utf-8")) + json.loads((H / "stage2.json").read_text(encoding="utf-8"))
key = lambda n: "tr-" + (n if n.startswith("b-") else n[2:]); MAXH = 1100
OWN = json.loads((H / "own.json").read_text(encoding="utf-8")) if (H / "own.json").exists() else []   # pieces made by legs.py: names in cut/
def save(im, k):
    f = OUT / (k[3:] + ".webp"); im.save(f, "WEBP", quality=90, method=5); Z[k] = [f"v20/{f.name}", im.width, im.height]
miss = []; LAST = H / "pack.json"; OLD = json.loads(LAST.read_text(encoding="utf-8")) if LAST.exists() else {}
for n in [j["name"] for j in J] + OWN:
    bg = n.startswith("b-"); f = H / "raw" / f"{n}.png" if bg else H / "cut" / f"{n[2:]}.png"; k = key(n)
    if k in Z: continue  # named in both lists
    if f.exists():
        w = OUT / (k[3:] + ".webp")
        if w.exists() and w.stat().st_mtime > f.stat().st_mtime and k not in OLD.get("miss", [k]): Z[k] = [f"v20/{w.name}", *Image.open(w).size]; continue  # not changed since the last time; the size comes from the file itself
        im = Image.open(f).convert("RGB" if bg else "RGBA")
        if not bg and im.height > MAXH: im = im.resize((round(im.width * MAXH / im.height), MAXH), Image.LANCZOS)
        save(im, k); continue
    miss.append(n)
    if "--stand-in" not in sys.argv: continue
    j = next(j for j in J if j["name"] == n); w, h = j["w"], j["h"]
    if bg: w, h = 1920, 1088
    else: w, h = (round(w * .5), round(h * .92)) if (w, h) == (832, 1216) else (round(w * .84), round(h * .76))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = sum(map(ord, n)); c = [(176, 148, 110), (120, 146, 150), (190, 120, 90), (140, 150, 110), (150, 130, 150)][s % 5]
    if bg: d.rectangle([0, 0, w, h], fill=tuple(min(255, v + 60) for v in c)); d.rectangle([0, 700, w, h], fill=c)
    else: d.rounded_rectangle([2, 2, w - 3, h - 3], min(w, h) // 5, fill=c + (255,), outline=(60, 50, 40, 255), width=5)
    d.text((w / 2, h / 2 if not bg else 300), n[2:], fill=(40, 30, 20), font=ImageFont.truetype("arial.ttf", 90 if bg else max(26, w // 9)), anchor="mm"); save(im.convert("RGB") if bg else im, k)
(OUT / "sizes.js").write_text("Object.assign(window.V4_SIZES, " + json.dumps(Z, separators=(", ", ": ")) + ");\n", encoding="utf-8"); LAST.write_text(json.dumps({"Z": Z, "miss": [key(n) for n in miss]}), encoding="utf-8"); print(len(Z), "pictures,", len(miss), "missing" + (" (stand-ins)" if "--stand-in" in sys.argv else ""))
