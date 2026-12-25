"""White Gold v8 review page: 7 clips identical to v7 are copied, the rest are cut from the v8 render.
Run from episodes/ep-003-guano:  python -X utf8 review/build_v8_page.py"""
import json, pathlib, re, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
VIDEO, TOTAL = "out/ep-003-guano-v8.mp4", 781.97
SAME = {"3a-4", "3b-2", "3c-3", "4b-2", "4b-3", "6a-1", "6a-2"}  # measured: same picture and sound as v7
R = pathlib.Path("review"); V7, V8 = R / "v7", R / "v8"
for d in ("clips", "posters"): (V8 / d).mkdir(parents=True, exist_ok=True)
sh = lambda t: round(t + (0.5 if t >= 77.75 else 0), 2)  # v8 adds 0.5 s after "Start with the soil."
clips = json.loads((R / "clips.json").read_text(encoding="utf-8"))
for c in clips: c["start"], c["end"] = sh(c["start"]), min(sh(c["end"]), TOTAL)
(R / "clips.v8.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")
def cut(c):
    s, d = c["start"], c["end"] - c["start"]; a, b = V8 / "clips" / f"{c['id']}.mp4", V8 / "posters" / f"{c['id']}.jpg"
    if c["id"] in SAME:
        shutil.copy2(V7 / "clips" / a.name, a); shutil.copy2(V7 / "posters" / b.name, b); return
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(cut, clips))
notes = [{k: n[k] for k in ("shot", "n", "status", "text", "reply")} for n in json.loads(pathlib.Path("final_v8/owner_notes_v7.json").read_text(encoding="utf-8")) if n["text"].strip()]
data = {"title": "White Gold, cut v8", "drive": "https://drive.google.com/file/d/1SeLxn_UYrxZlsjUfklD0d8BzClXbU5CX/view", "total": TOTAL,
        "shots": [{"id": c["id"], "n": i + 1, "sec": c["beat"], "secTitle": "", "start": c["start"], "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["text"], "clip": f"v8/clips/{c['id']}.mp4", "poster": f"v8/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
        "collection": "notes-v8", "prev": "notes-v7", "prevNotes": notes}
h = (R / "index.html").read_text(encoding="utf-8")
def rep(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)
line = next(l for l in h.splitlines() if l.startswith("const DATA = "))
rep(line, "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\/") + ";")
h = re.sub(r"<title>.*?</title>", "<title>White Gold, cut v8 review</title>", h, count=1)
rep("review page for White Gold, cut v7.", "review page for White Gold, cut v8.")
rep("if (DATA.prev) db.collection(DATA.prev).onSnapshot(snap => {", "const paintPrev = notes => {")
rep("snap.docs.map(d => d.data()).filter(", "notes.filter(")
rep("  }, () => {});\n  try {\n    const user", "  };\n  if (DATA.prevNotes) paintPrev(DATA.prevNotes);\n  else if (DATA.prev) db.collection(DATA.prev).onSnapshot(snap => paintPrev(snap.docs.map(d => d.data())), () => {});\n  try {\n    const user")
(R / "index.html").write_text(h, encoding="utf-8")
print(len(clips), "clips,", len(notes), "notes,", sum(f.stat().st_size for f in V8.rglob("*") if f.is_file()) / 1e6, "MB")
