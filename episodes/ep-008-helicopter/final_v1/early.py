"""Look at a part while it is still being rendered: one captured frame a second as contact sheets.   uv run --no-project --with pillow python -X utf8 final_v1/early.py c3 [from s] [to s]
The renderer keeps its frames in <temp>/hf-render-*/capture-attempt-*/worker-N (frame n lies with worker n mod 6); the folder of our part is found by the process number in owner.json. Only reads."""
import glob, json, pathlib, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
T = pathlib.Path(tempfile.gettempdir()); c = sys.argv[1]; a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = int(sys.argv[3]) if len(sys.argv) > 3 else 9999
pid = json.loads(next((T / f"ep8w/parts/{c}").glob(".chapter.hf-transaction-*/owner.json")).read_text())["pid"]
D = next(p.parent for p in T.glob("hf-render-*/owner.json") if json.loads(p.read_text())["pid"] == pid); F = {int(p.stem.split("_")[1]): p for p in D.glob("capture-attempt-*/worker-*/frame_*.jpg")}
L = [s for s in range(a, min(b, max(F) // 30) + 1) if s * 30 in F]; f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22); print(len(F), "frames; sheets for", L[0], "to", L[-1], "s")
for k in range(0, len(L), 64):
    o = Image.new("RGB", (8 * 480, 8 * 270)); d = ImageDraw.Draw(o)
    for i, s in enumerate(L[k:k + 64]):
        x, y = i % 8 * 480, i // 8 * 270; o.paste(Image.open(F[s * 30]).convert("RGB").resize((480, 270)), (x, y)); d.rectangle([x, y, x + 60, y + 26], fill="black"); d.text((x + 4, y + 1), str(s), font=f, fill="yellow")
    o.save(T / f"ep8w/chk/early_{c}_{L[k]:03d}.png"); print(f"early_{c}_{L[k]:03d}.png")
