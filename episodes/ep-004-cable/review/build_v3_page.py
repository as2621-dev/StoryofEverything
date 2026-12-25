"""The Cable v3 draft 2 review page: the 43 v2 shots, moved by the pause trims in final_v3/edits.json.
Run from episodes/ep-004-cable:  python -X utf8 review/build_v3_page.py"""
import json, pathlib, re, subprocess
from concurrent.futures import ThreadPoolExecutor
VIDEO, TOTAL, TAG = "final_v3/ep-004-cable-v3-draft2.mp4", 590.7, "v3d2"
DRIVE = "https://drive.google.com/file/d/1QjU0yXszUDsmzMLSZ6Z-oMhgAzaqQFT_/view"  # public viewing copy
R = pathlib.Path("review"); OUT = R / TAG
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
E = json.loads(pathlib.Path("final_v3/edits.json").read_text(encoding="utf-8"))["edits"]


def sh(t):
    """v2 time -> v3 time: every trim before t pulls it earlier; a t inside a trimmed span lands on the cut."""
    f = t * 30
    return round((f + sum(max(e["n"], e["frame"] - f) for e in E if e["frame"] < f)) / 30, 3)


clips = json.loads((R / "clips.json").read_text(encoding="utf-8"))
for c in clips: c["start"], c["end"] = sh(c["start"]), min(sh(c["end"]), TOTAL)
assert all(abs(a["end"] - b["start"]) < 0.05 for a, b in zip(clips, clips[1:])), "gap between shots"
(R / "clips.v3.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")


def cut(c):
    s, d = c["start"], c["end"] - c["start"]
    a, b = OUT / "clips" / f"{c['id']}.mp4", OUT / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)


with ThreadPoolExecutor(4) as ex: list(ex.map(cut, clips))
data = {"title": "The Cable, cut v3 draft 2", "drive": DRIVE, "total": TOTAL,
        "shots": [{"id": c["id"], "n": i + 1, "sec": c["beat"], "secTitle": "", "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["text"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
        "collection": "notes-v3", "prev": "notes-v2"}
h = (R / "index.v2.html").read_text(encoding="utf-8")


def rep(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)


rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
rep("<title>The Cable, cut v2 review</title>", "<title>The Cable, cut v3 draft 2 review</title>")
rep("The Cable, cut v2.", "The Cable, cut v3 draft 2.")
rep("Full-quality cut on Google Drive", "Full video on Google Drive")
(R / "index.html").write_text(h, encoding="utf-8")
print(len(clips), "clips,", round(sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6, 1), "MB")
