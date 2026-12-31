"""Render only the changed seconds of a finished part and put them into map_render/<part>.mp4 without touching the rest (ep-007's patch7.py with other folders).
  uv run --no-project --with numpy python -X utf8 final_v1/patch.py c1 100.5-103 [...]
Each span is widened to the key frames of the finished file, rendered with the same settings, and joined by stream copy. Build the part first.
--own: without HyperFrames (its single place on this PC can take an hour to come free): build_r1/look.js takes the full frames with the same browser and ffmpeg
encodes them with HyperFrames' own settings; good for a few hundred frames. --reuse: the pieces are rendered already, only join them. Checks: same frame count, same encoder settings, and the frame at each seam is the same picture
in the old and the new piece. The old file is kept as <part>.before.mp4."""
import json, os, pathlib, shutil, subprocess, sys, time
import numpy as np
H = pathlib.Path(__file__).resolve().parents[1] / "build_r1"; O = pathlib.Path("C:/Users/ash/AppData/Local/Temp/map_render"); REUSE = "--reuse" in sys.argv; OWN = "--own" in sys.argv; part, spans = sys.argv[1], [tuple(float(v) for v in a.split("-")) for a in sys.argv[2:] if a[0] != "-"]
D = H / part / "proj"; OLD = O / f"{part}.mp4"; W = O / f"patch_{part}"; FPS = 30; T0 = time.time()
def run(*a, **k): return subprocess.run([str(x) for x in a], check=True, capture_output=True, text=True, encoding="utf-8", errors="replace", **k).stdout
def probe(f):
    o = json.loads(run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_data_hash", "sha256", "-show_entries", "packet=pts_time,flags:stream=extradata_hash,time_base", "-of", "json", f))
    return len(o["packets"]), [round(float(p["pts_time"]) * FPS) for p in o["packets"] if "K" in p["flags"]], o["streams"][0]
def frame(f, n):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, (n - 0.25) / FPS):.5f}", "-i", str(f), "-frames:v", "1", "-vf", "scale=480:270", "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(b, np.uint8).astype(float)
ENC = ["-c:v", "libx264", "-preset", "medium", "-threads", "32", "-crf", "16", "-bf", "0", "-x264-params", "aq-mode=3:aq-strength=0.8:deblock=1,1:colorprim=bt709:transfer=bt709:colormatrix=bt709",
       "-colorspace:v", "bt709", "-color_primaries:v", "bt709", "-color_trc:v", "bt709", "-color_range", "tv", "-vf", "format=gbrp,scale=out_color_matrix=bt709:out_range=tv:flags=neighbor,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv,setsar=1", "-pix_fmt", "yuv420p"]  # as in HyperFrames 0.9.59 for "looks"
def own(a, b, p, N=3):
    d = W / "shots"; shutil.rmtree(d, ignore_errors=True); d.mkdir(); shell = next(pathlib.Path.home().glob(".cache/hyperframes/chrome/chrome-headless-shell/*/*/chrome-headless-shell.exe")); J = []
    for i in range(N):
        r = range(a + (b - a) * i // N, a + (b - a) * (i + 1) // N); J.append(subprocess.Popen(["node", "look.js", part, ",".join(f"{n / FPS:.5f}" for n in r), "x.png"], cwd=H, env={**os.environ, "SHOOT": str(d), "FIRST": str(r[0] - a), "GPU": "1", "CHROME": str(shell)}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=0x4000))  # below normal: other renders come first
    out = [j.communicate()[0].decode("utf-8", "replace") for j in J]; n = len(list(d.glob("*.png")))
    if n != b - a: sys.exit(f"{n} of {b - a} frames: " + " ".join(out)[-800:])
    run("ffmpeg", "-y", "-v", "error", "-framerate", FPS, "-i", d / "%05d.png", *ENC, p); shutil.rmtree(d); return subprocess.CompletedProcess([], 0, "", "")
n0, key, s0 = probe(OLD); key.append(n0); R = []
for a, b in sorted(spans):
    ks = max(k for k in key if k <= int(a * FPS)); ke = min(k for k in key if k >= min(n0, int(b * FPS + 1)))
    if R and ks <= R[-1][1]: R[-1][1] = max(ke, R[-1][1])
    else: R.append([ks, ke])
print(part, n0, "frames; to render:", ", ".join(f"{a / FPS:.2f}-{b / FPS:.2f}" for a, b in R), "=", sum(b - a for a, b in R), "frames", flush=True)
if not REUSE: shutil.rmtree(W, ignore_errors=True); W.mkdir()
ok = True; new = {}
for i, (a, b) in enumerate(R):
    p = W / f"new{i}.mp4"; q = subprocess.CompletedProcess([], 0, "", "") if REUSE else own(a, b, p) if OWN else subprocess.run(f'npx --yes hyperframes@0.9.59 render -q looks --start={a / FPS:.6f} --end={b / FPS:.6f} -o "{p.as_posix()}"', shell=True, cwd=D, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if not REUSE: (W / f"new{i}.log").write_text(q.stdout + q.stderr, encoding="utf-8")
    if q.returncode or not p.exists(): sys.exit(f"render {i} failed: " + (q.stdout + q.stderr)[-600:])
    r = W / f"new{i}.r.mp4"; run("ffmpeg", "-y", "-v", "error", "-i", p, "-map", "0:v:0", "-c", "copy", "-video_track_timescale", s0["time_base"].split("/")[1], r); p = r  # a short render comes with another clock (1/90000)
    n, k, s = probe(p); d0 = np.abs(frame(p, 0) - frame(OLD, a)).mean(); d1 = np.abs(frame(p, n - 1) - frame(OLD, b - 1)).mean(); good = n == b - a and s["extradata_hash"] == s0["extradata_hash"] and s["time_base"] == s0["time_base"]
    print(f"  {a / FPS:.2f}-{b / FPS:.2f}: {n} of {b - a} frames, settings {'same' if s['extradata_hash'] == s0['extradata_hash'] else 'DIFFERENT'}, seam differences {d0:.2f} and {d1:.2f} (of 255), {time.time() - T0:.0f} s", flush=True); ok &= good; new[a] = (p, b)
if not ok: sys.exit("not joined: a piece does not fit")
cuts = sorted({c for a, b in R for c in (a, b) if 0 < c < n0})
run("ffmpeg", "-y", "-v", "error", "-i", OLD, "-map", "0:v:0", "-c", "copy", "-f", "segment", "-segment_frames", ",".join(map(str, cuts)), "-reset_timestamps", "1", W / "old%03d.mp4")
L, edges = [], [0] + cuts + [n0]
for i, (a, b) in enumerate(zip(edges, edges[1:])):
    p = new[a][0] if a in new else W / f"old{i:03d}.mp4"; n = probe(p)[0]
    if n != b - a: sys.exit(f"piece {p.name}: {n} frames instead of {b - a}")
    L.append(f"file '{p.name}'")
(W / "list.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); run("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", W / "list.txt", "-c", "copy", "-movflags", "+faststart", W / "joined.mp4")
n1, k1, s1 = probe(W / "joined.mp4"); err = subprocess.run(["ffmpeg", "-v", "error", "-i", str(W / "joined.mp4"), "-f", "null", "-"], capture_output=True, text=True).stderr.strip()
if n1 != n0 or err: sys.exit(f"the joined file has {n1} frames, errors: {err[:400]}")
shutil.copy2(OLD, O / f"{part}.before.mp4"); shutil.move(W / "joined.mp4", OLD); print(f"{part} patched: {n1} frames, {len(k1)} key frames, {time.time() - T0:.0f} s", flush=True)
