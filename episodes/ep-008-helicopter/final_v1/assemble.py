r"""The whole film from the rendered parts: c0 ... c6, with the corrected seconds of the extra part cx (build_r1/build_x.py, cx/map.json) in their places, and the mix.
  uv run --no-project --with numpy python -X utf8 final_v1/assemble.py [--check] [--view]
--check: only compare the first and the last picture of every corrected piece with the same frame of the old part (they must be the same picture, so that no jump can be seen) and stop.
--view: make only the lighter viewing copy of the finished file. Output: <temp>/ep8w/final/ep-008-helicopter-v1.mp4 and -v1-review.mp4 (drive C, because E is nearly full).
Everything is decoded once and encoded once (x264, crf 15), so a piece may begin at any frame."""
import json, pathlib, subprocess, sys, tempfile
import numpy as np
H = pathlib.Path(__file__).resolve().parent; R = H.parent / "build_r1"; T = pathlib.Path(tempfile.gettempdir()) / "ep8w"; OUT = T / "final"; OUT.mkdir(exist_ok=True); FULL, VIEW = OUT / "ep-008-helicopter-v1.mp4", OUT / "ep-008-helicopter-v1-review.mp4"; FPS = 30
PLAN = json.loads((R / "plan.json").read_text(encoding="utf-8")); FR = {c["id"]: c["frames"] for c in PLAN}; TOTAL = sum(FR.values()); film = lambda p: T / "parts" / p / "chapter.mp4"
MAP = json.loads((R / "cx/map.json").read_text(encoding="utf-8")) if film("cx").exists() else []
for m in MAP:  # the paper wipe at 31.5 s of c0 still shows a strip of the scene that was changed: the two spare frames behind the piece are used as well
    if (m["part"], m["frame"]) == ("c0", 831): m["n"] = 116


def grab(f, n):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, (n - .25) / FPS):.5f}", "-i", str(f), "-frames:v", "1", "-vf", "scale=480:270", "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout; return np.frombuffer(b, np.uint8).astype(float)


def count(f): return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(f)], check=True, capture_output=True, text=True).stdout.strip().strip(","))


L = []  # (file, first frame, frames)
for c in PLAN:
    p, n = c["id"], c["frames"]; new = sorted((m for m in MAP if m["part"] == p), key=lambda m: m["frame"]); at = 0
    for m in new:
        if m["frame"] > at: L.append((film(p), at, m["frame"] - at))
        L.append((film("cx"), m["at"], m["n"])); at = m["frame"] + m["n"]
    if at < n: L.append((film(p), at, n - at))
assert sum(x[2] for x in L) == TOTAL, (sum(x[2] for x in L), TOTAL)
if __name__ == "__main__":
    if "--check" in sys.argv:
        for m in MAP:
            if m["n"] == FR[m["part"]]: print(f"{m['part']} whole, {m['n']} frames"); continue
            f = film(m["part"]); a, z = m["frame"], m["frame"] + m["n"] - 1; d = [np.abs(grab(film("cx"), m["at"] + k - a) - grab(f, k)) for k in (a, z)]; print(f"{m['part']} {a / FPS:7.2f} - {(z + 1) / FPS:7.2f}: first picture differs by {d[0].mean():.2f} (most {d[0].max():.0f}), last by {d[1].mean():.2f} (most {d[1].max():.0f})", flush=True)
        sys.exit()
    if "--view" not in sys.argv:
        for f in {x[0] for x in L}: print(f.parent.name, count(f), "frames")
        cmd = ["ffmpeg", "-y", "-v", "error", "-stats"]
        for f, a, n in L: cmd += ["-threads", "2", "-ss", f"{max(0, (a - .25) / FPS):.5f}", "-t", f"{(n + 6) / FPS:.5f}", "-i", str(f)]
        cmd += ["-i", str(H / "mix/mix.wav"), "-filter_complex", ";".join(f"[{i}:v]trim=end_frame={n},setpts=N/{FPS}/TB[v{i}]" for i, (_, _, n) in enumerate(L)) + ";" + "".join(f"[v{i}]" for i in range(len(L))) + f"concat=n={len(L)}:v=1:a=0,fps={FPS}[v]", "-map", "[v]", "-map", f"{len(L)}:a:0", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-g", "60", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-metadata", "title=A Helicopter Flew on Mars. Why Can't One Take You Up Everest?", str(FULL)]
        subprocess.run(cmd, check=True); n = count(FULL); print(f"{FULL.name}: {n} frames of {TOTAL}, {len(L)} pieces, {FULL.stat().st_size / 1e6:.0f} MB"); assert n == TOTAL
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(FULL), "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "7M", "-bufsize", "14M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(VIEW)], check=True); print(f"{VIEW.name}: {count(VIEW)} frames, {VIEW.stat().st_size / 1e6:.0f} MB")
