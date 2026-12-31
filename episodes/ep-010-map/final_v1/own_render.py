"""Render finished parts without HyperFrames, beside the other films' renders and at low priority.
  uv run --no-project python -X utf8 final_v1/own_render.py c2 c3 ... [--jobs 6]      -> C:/Users/ash/AppData/Local/Temp/map_render/<part>.mp4
HyperFrames lets only one render run on this PC and its line was hours long on 2026-12-31. build_r1/shoot.js takes the same frames with the same browser (checked with
check_scenes.py); ffmpeg encodes them with HyperFrames' own settings, so the parts can be joined with the ones HyperFrames made. The part is cut into blocks of 420 frames;
a block that is there already is not made again. It uses no graphics card and runs below normal priority ("idle" gets no processor time at all on this PC while others work)."""
import json, pathlib, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
H = pathlib.Path(__file__).resolve().parents[1] / "build_r1"; O = pathlib.Path("C:/Users/ash/AppData/Local/Temp/map_render"); W = O / "own"; W.mkdir(parents=True, exist_ok=True); FPS, STEP, LOW = 30, 420, 0x4000
jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 6; parts = [a for a in sys.argv[1:] if a[0] == "c"]; sys.path.insert(0, str(H)); from lib10 import PLAN
ENC = ["-vf", "scale=in_color_matrix=bt601:in_range=pc:flags=neighbor+accurate_rnd,format=gbrp,scale=out_color_matrix=bt709:out_range=tv:flags=neighbor,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv,setsar=1",
       "-c:v", "libx264", "-preset", "medium", "-threads", "4", "-crf", "16", "-bf", "0", "-x264-params", "aq-mode=3:aq-strength=0.8:deblock=1,1:colorprim=bt709:transfer=bt709:colormatrix=bt709",
       "-colorspace:v", "bt709", "-color_primaries:v", "bt709", "-color_trc:v", "bt709", "-color_range", "tv", "-pix_fmt", "yuv420p"]
def probe(f):
    o = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_data_hash", "sha256", "-show_entries", "stream=nb_read_packets,extradata_hash,time_base", "-of", "json", str(f)], capture_output=True, text=True).stdout or "{}").get("streams") or [{}]
    return int(o[0].get("nb_read_packets", 0)), o[0].get("extradata_hash"), o[0].get("time_base")
T0 = time.time(); F = {c["id"]: c["frames"] for c in PLAN}; B = [(c, a, min(STEP, F[c] - a)) for c in parts for a in range(0, F[c], STEP)]; ref = probe(O / "c0.mp4"); done = [0]
def block(b, tries=3):
    c, a, n = b; f = W / f"{c}_{a:05d}.mp4"; tmp = f.with_suffix(".part.mp4")
    for k in range(tries):
        if f.exists() and probe(f) == (n, *ref[1:]): break
        with open(f.with_suffix(".log"), "w") as log:
            s = subprocess.Popen(["node", "shoot.js", c, str(a), str(n)], cwd=H, stdout=subprocess.PIPE, stderr=log, creationflags=LOW)
            e = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "mjpeg", "-framerate", str(FPS), "-i", "-", *ENC, str(tmp)], stdin=s.stdout, stderr=log, creationflags=LOW); s.stdout.close(); s.wait()
        t = f.with_suffix(".log").read_text(errors="replace")
        if s.returncode or e.returncode or probe(tmp) != (n, *ref[1:]) or "ERRORS" in t: print(f"  {c} {a}: try {k + 1} failed: {probe(tmp)} {t[-300:]}", flush=True); continue
        shutil.move(tmp, f)
    else: raise SystemExit(f"{c} {a} failed {tries} times")
    done[0] += n; print(f"  {time.strftime('%H:%M:%S')} {c} {a}-{a + n - 1} ok, {done[0]} of {sum(x[2] for x in B)} frames, {done[0] / (time.time() - T0):.1f} a second", flush=True)
with ThreadPoolExecutor(jobs) as ex: list(ex.map(block, B))
for c in parts:
    L = W / f"{c}.txt"; L.write_text("".join(f"file '{(W / f'{x}_{a:05d}.mp4').as_posix()}'\n" for x, a, n in B if x == c), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(L), "-c", "copy", "-movflags", "+faststart", str(O / f"{c}.mp4")], check=True); p = probe(O / f"{c}.mp4")
    if p != (F[c], *ref[1:]): raise SystemExit(f"{c}: {p} instead of {(F[c], *ref[1:])}")
    print(f"{c} exit 0, {p[0]} frames, {(O / f'{c}.mp4').stat().st_size / 1e6:.0f} MB", flush=True)
