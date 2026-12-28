"""White Gold v12 review page: v11's page and clips. Only 3a-2 (the three birds) is cut again: nothing else in the picture, sound or timing changed from v11 to v12.
Run from anywhere:  python -X utf8 build_v12_page.py [episode folder that holds out/ and review/v11, when run in a git worktree]   (safe to rerun)"""
import json, pathlib, re, shutil, subprocess, sys
R = pathlib.Path(__file__).resolve().parent; E = R.parent; M = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else E      # M: where the git-ignored media are
V11, V12, VIDEO, CHANGED = M / "review/v11", R / "v12", M / "out/ep-003-guano-v12.mp4", {"3a-2"}
J = lambda f: json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
clips, notes = J(R / "clips.v11.json"), J(E / "final_v12/owner_notes_v11.json"); ids = {c["id"] for c in clips}
assert CHANGED <= ids and all(n["status"] == "done" and n["reply"] and set(n["next"]) <= ids for n in notes)
for d in ("clips", "posters"): (V12 / d).mkdir(parents=True, exist_ok=True)
for c in clips:
    a, b = V12 / "clips" / f"{c['id']}.mp4", V12 / "posters" / f"{c['id']}.jpg"
    if c["id"] not in CHANGED:
        shutil.copy2(V11 / "clips" / a.name, a); shutil.copy2(V11 / "posters" / b.name, b); continue
    s, d = c["start"], c["end"] - c["start"]      # same cut and encode settings as build_v11_page.py
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", str(VIDEO), "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", str(VIDEO), "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)
(R / "clips.v12.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")
h = (R / "index.html").read_text(encoding="utf-8")
line = next(l for l in h.splitlines() if l.startswith("const DATA = ")); data = json.loads(line[len("const DATA = "):-1])
data.update(title="White Gold, final cut v12", collection="notes-v12", prev="notes-v11", prevNotes=notes)
for s in data["shots"]: s["clip"], s["poster"] = f"v12/clips/{s['id']}.mp4", f"v12/posters/{s['id']}.jpg"
h = h.replace(line, "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", r"<\/") + ";")
h = re.sub(r"<title>.*?</title>", "<title>White Gold, final cut v12 review</title>", h, count=1)
h, k = re.subn(r"review page for White Gold, [^.]*\.", "review page for White Gold, final cut v12.", h); assert k == 1, k
(R / "index.html").write_text(h, encoding="utf-8")
print(len(clips), "clips,", len(CHANGED), "cut again,", len(notes), "note,", round(sum(f.stat().st_size for f in V12.rglob("*") if f.is_file()) / 1e6, 1), "MB")
