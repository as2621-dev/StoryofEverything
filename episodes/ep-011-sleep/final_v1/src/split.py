"""Takes a render of merge.py apart without encoding again:  python -X utf8 split.py m2 c34=0-7819 c6=8000-11260
%TEMP%/slp/parts/m2.mp4 -> c34.mp4 c6.mp4. The renders have no frames that lean on later ones, so a piece may END anywhere, but it must BEGIN on a key frame (at the latest every 250 frames, and at hard cuts).
Every piece is counted and decoded."""
import json, pathlib, subprocess, sys, tempfile
T = pathlib.Path(tempfile.gettempdir()) / "slp/parts"; g = sys.argv[1]
run = lambda *a: subprocess.run([str(x) for x in a], check=True, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
pk = lambda f: json.loads(run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time,flags", "-of", "json", f))["packets"]
P = pk(T / f"{g}.mp4"); keys = {round(float(p["pts_time"]) * 30) for p in P if "K" in p["flags"]}; print(g, len(P), "frames,", len(keys), "key frames")
for q in sys.argv[2:]:
    name, (a, b) = q.split("=")[0], map(int, q.split("=")[1].split("-")); assert a in keys and a < b <= len(P), (q, len(P)); f = T / f"{name}.mp4"
    run("ffmpeg", "-y", "-v", "error", "-ss", f"{a / 30:.6f}", "-i", T / f"{g}.mp4", "-map", "0:v:0", "-c", "copy", "-frames:v", b - a, "-avoid_negative_ts", "make_zero", "-video_track_timescale", "15360", f)
    n = pk(f); e = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "null", "-"], capture_output=True, text=True).stderr.strip(); assert len(n) == b - a and "K" in n[0]["flags"] and not e, (name, len(n), b - a, e[:300]); print("  ", name, len(n), "frames, clean")
