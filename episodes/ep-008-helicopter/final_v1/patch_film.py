r"""Small late corrections in the finished film, without rendering or encoding all of it again: single pictures (build_r1/snap.sh makes them, one per frame) take the place of some frames, and the sound is laid in anew.
  uv run --no-project --with numpy python -X utf8 final_v1/patch_film.py cN <first frame of the part> <folder with frame-*.png> [skip at the start] [skip at the end]      without arguments: only the sound
Only the groups of pictures around the change are encoded again (same settings as assemble.py); everything else is copied. The old film is kept as <name>.before.mp4."""
import glob, json, os, pathlib, subprocess, sys
import numpy as np
from assemble import FPS, FULL, H, PLAN, TOTAL, count, grab
run = lambda *a: subprocess.run([str(x) for x in a], check=True, capture_output=True, text=True).stdout; W = FULL.parent / "patch"; W.mkdir(exist_ok=True); [p.unlink() for p in W.glob("*")]; film = FULL
START = {}; at = 0
for c in PLAN: START[c["id"]] = at; at += c["frames"]
meta = ["-metadata", "title=A Helicopter Flew on Mars. Why Can't One Take You Up Everest?"]
if len(sys.argv) > 3:
    part, f0, folder = sys.argv[1], int(sys.argv[2]), sys.argv[3]; s0, s1 = (int(x) for x in (sys.argv[4:] + ["0", "0"])[:2]); S = sorted(glob.glob(f"{folder}/frame-*.png")); S = S[s0:len(S) - s1]; a = START[part] + f0 + s0; b = a + len(S)
    P = json.loads(run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time,flags", "-of", "json", FULL))["packets"]; key = sorted(round(float(p["pts_time"]) * FPS) for p in P if "K" in p["flags"]) + [TOTAL]; ks, ke = max(k for k in key if k <= a), min(k for k in key if k >= b)
    print(f"{len(S)} pictures for the frames {a} to {b - 1} ({a / FPS:.2f} s); encoded again: {ks} to {ke - 1}"); (W / "l.txt").write_text("".join(f"file '{pathlib.Path(p).as_posix()}'\nduration {1 / FPS:.6f}\n" for p in S), encoding="utf-8")
    src = lambda n, k: ["-ss", f"{max(0, (n - .25) / FPS):.5f}", "-t", f"{(k + 6) / FPS:.5f}", "-i", str(FULL)]; I, F, n = [], [], 0
    if a > ks: I += src(ks, a - ks); F.append(f"[{n}:v]trim=end_frame={a - ks},setpts=N/{FPS}/TB[v{n}]"); n += 1
    I += ["-f", "concat", "-safe", "0", "-i", str(W / "l.txt")]; F.append(f"[{n}:v]trim=end_frame={len(S)},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,setpts=N/{FPS}/TB[v{n}]"); n += 1
    if ke > b: I += src(b, ke - b); F.append(f"[{n}:v]trim=end_frame={ke - b},setpts=N/{FPS}/TB[v{n}]"); n += 1
    run("ffmpeg", "-y", "-v", "error", *I, "-filter_complex", ";".join(F) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,fps={FPS}[v]", "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-g", "60", "-video_track_timescale", "15360", W / "new.mp4")
    assert count(W / "new.mp4") == ke - ks, (count(W / "new.mp4"), ke - ks); h = lambda f: run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_data_hash", "sha256", "-show_entries", "stream=extradata_hash,time_base", "-of", "csv=p=0", f).strip(); print("settings:", "same" if h(W / "new.mp4") == h(FULL) else (h(W / "new.mp4"), h(FULL)))
    d = [np.abs(grab(W / "new.mp4", i) - grab(FULL, ks + i)).mean() for i in (0, ke - ks - 1)]; print(f"first and last picture of the new piece differ from the film by {d[0]:.2f} and {d[1]:.2f}")
    cuts = [k for k in (ks, ke) if 0 < k < TOTAL]; run("ffmpeg", "-y", "-v", "error", "-i", FULL, "-map", "0:v:0", "-c", "copy", "-f", "segment", "-segment_frames", ",".join(map(str, cuts)), "-reset_timestamps", "1", W / "old%d.mp4"); edges = [0] + cuts + [TOTAL]
    L = [(W / "new.mp4") if x == ks else W / f"old{i}.mp4" for i, x in enumerate(edges[:-1])]; assert [count(p) for p in L] == [q - p for p, q in zip(edges, edges[1:])]; (W / "j.txt").write_text("".join(f"file '{p.as_posix()}'\n" for p in L), encoding="utf-8"); film = W / "joined.mp4"; run("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", W / "j.txt", "-c", "copy", film)
out = W / "out.mp4"; run("ffmpeg", "-y", "-v", "error", "-i", film, "-i", H / "mix/mix.wav", "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", *meta, out)
n = count(out); e = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(max(0, (START[sys.argv[1]] + int(sys.argv[2])) / FPS - 5)) if len(sys.argv) > 3 else "0", "-t", "12", "-i", str(out), "-f", "null", "-"], capture_output=True, text=True).stderr.strip(); assert n == TOTAL and not e, (n, e[:300])
os.replace(FULL, FULL.with_suffix(".before.mp4")); os.replace(out, FULL); [p.unlink() for p in W.glob("*")]; print(f"{FULL.name}: {n} frames, {FULL.stat().st_size / 1e6:.0f} MB, duration {run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', FULL).strip()} s")
