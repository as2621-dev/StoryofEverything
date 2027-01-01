"""python -X utf8 cut_long.py [c2 ...]      the films of render_batch.sh (<part>.long.mp4) without the empty pages after their last frame -> <part>.mp4, by stream copy. That is exact at every frame, because the renderer
writes no B-frames (checked). The empty page starts with a key frame, at the part's end or one frame later (the end of the last scene is rounded)."""
import json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent
D = pathlib.Path("C:/Users/ash/_ep012_work/parts")
F = json.loads((R / "all/frames.json").read_text())


def packets(p):
    o = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time,flags", "-of", "json", str(p)], capture_output=True, text=True, check=True).stdout)["packets"]
    return len(o), sorted(round(float(q["pts_time"]) * 30) for q in o if "K" in q["flags"])


for c in sys.argv[1:] or F:
    a, b, n = D / f"{c}.long.mp4", D / f"{c}.mp4", F[c]
    if not a.exists():
        print(c, "is not there yet")
        continue
    m, keys = packets(a)
    t = D / f"{c}.cut.mp4"
    if m == n: subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(a), "-map", "0:v:0", "-c", "copy", "-movflags", "+faststart", str(t)], check=True)
    elif (n in keys or n + 1 in keys) and "has_b_frames=0" in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=has_b_frames", "-of", "default=nw=1", str(a)], capture_output=True, text=True).stdout: subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(a), "-map", "0:v:0", "-c", "copy", "-t", f"{(n - .5) / 30:.5f}", "-movflags", "+faststart", str(t)], check=True)
    else: sys.exit(f"{c}: no key frame at {n}; the nearest are {[k for k in keys if abs(k - n) < 300]}")
    k, _ = packets(t)
    e = subprocess.run(["ffmpeg", "-v", "error", "-i", str(t), "-f", "null", "-"], capture_output=True, text=True).stderr.strip()
    if k != n or e: sys.exit(f"{c}: {k} frames instead of {n}; {e[:300]}")
    t.replace(b)
    print(c, m, "->", k, "frames, no errors")
