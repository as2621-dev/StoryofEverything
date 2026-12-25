"""Frames of the v4 film at old scene times: python v4f.py c1 0,2,4.5 name [cols] [width]"""
import json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import io
EP = pathlib.Path(__file__).resolve().parents[2]; ch, at, name = sys.argv[1:4]; cols = int(sys.argv[4]) if len(sys.argv) > 4 else 5; w = int(sys.argv[5]) if len(sys.argv) > 5 else 480; h = round(w * 9 / 16)
m = json.loads((EP / "final_v4" / "map.json").read_text()); plan = json.loads((EP / "build_r4" / "plan.json").read_text(encoding="utf-8")); plan = plan["chapters"] if isinstance(plan, dict) else plan; o = next(c["start"] for c in plan if c["id"] == ch)
def f(t):
    for a, b, c, d in zip(m["old"], m["old"][1:], m["new"], m["new"][1:]):
        if t <= b: return c + (d - c) * ((t - a) / (b - a) if b > a else 0)
    return m["new"][-1]
ts = [float(x) for x in at.split(",")]; sh = Image.new("RGB", (cols * w, -(-len(ts) // cols) * h)); font = ImageFont.truetype("arial.ttf", 18)
for i, t in enumerate(ts):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{f(o + t):.3f}", "-i", str(EP / "final_v4" / "ep-004-cable-v4.mp4"), "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
    im = Image.open(io.BytesIO(p)); d = ImageDraw.Draw(im); d.rectangle([0, h - 22, 60, h], fill="black"); d.text((4, h - 21), at.split(",")[i], fill="yellow", font=font); sh.paste(im, ((i % cols) * w, (i // cols) * h))
out = pathlib.Path(r"C:/Users/ash/AppData/Local/Temp/claude/e0171a24f9983d86/09bf6b3b-6b50-51d9-8ce4-911d5d7a1027/scratchpad/v5") / f"v4_{ch}_{name}.png"; sh.save(out); print(out, sh.size)
