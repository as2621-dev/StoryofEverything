"""Media of the script page v5: the new test clips (build_r2, with sound and caption strip), the same passage of cut v1 ("Original"), one poster each.
python -X utf8 review/cut_script_v5_media.py   (from the episode folder)"""
import json, pathlib, shutil, subprocess
E = pathlib.Path(__file__).resolve().parents[1]; B = E / "build_r2"; O = E / "review/script-v5"; FILM = E / "final_v1/ep-007-freezer-v1.mp4"
# name, part in build_r2, cut v1 from - to (film seconds), poster at (seconds of the new clip)
CLIPS = [("1-intro", "t0", 36.75, 67.4, 8.95), ("2-staircase", "t8", 67.5, 78.8, 20.6), ("3-pond", "s1", 88.533, 110.463, 20.4), ("4-ice-house", "t4", 121.3, 126.05, 5.2),
         ("5-voyage", "t5", 134.95, 147.35, 10.5), ("6-cutter", "s2", 203.133, 207.713, 2.6), ("7-waiting", "t7", 243.9, 249.3, 5.4), ("8-closing", "t9", 1004.1, 1020.86, 10.4)]
run = lambda *a: subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], check=True)
if __name__ == "__main__":
    out = []
    for name, part, a, b, p in CLIPS:
        c = json.loads((B / part / "clip.json").read_text(encoding="utf-8")); new, old = O / f"clips/{name}.mp4", O / f"clips/{name}-original.mp4"; shutil.copy2(B / part / f"{part}-720.mp4", new); d = b - a
        run("-ss", a, "-i", FILM, "-t", d, "-vf", "scale=1280:720:flags=lanczos", "-af", f"afade=t=in:d=0.08,afade=t=out:st={d - .25:.3f}:d=0.25", "-c:v", "libx264", "-preset", "slow", "-crf", 25, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "112k", "-movflags", "+faststart", old)
        run("-ss", p, "-i", B / part / f"{part}.mp4", "-frames:v", 1, "-vf", "crop=1920:1080:0:0,scale=1000:-2:flags=lanczos", "-c:v", "libwebp", "-quality", 82, O / f"posters/{name}.webp")
        out.append({"name": name, "part": part, "seconds": round(c["frames"] / 30, 2), "original": [a, b], "lines": [[max(0, a), b, t, k] for a, b, t, k in c["captions"]]}); print(name, out[-1]["seconds"], "s", *(f"{x.stat().st_size / 1e6:.2f} MB" for x in (new, old, O / f"posters/{name}.webp")))
    (O / "clips.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
