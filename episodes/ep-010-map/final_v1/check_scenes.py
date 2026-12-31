"""uv run --no-project --with numpy python -X utf8 final_v1/check_scenes.py <project> <video> [share .6]
Does every scene of a finished render look as it should? HyperFrames divides the frames among its workers, and a scene that depends on what it showed before (a globe that is
only turned at the beginning) could come out wrong. One frame of every scene of build_r1/<project> is made again by build_r1/look.js, which plays the scene from its start,
and compared with the video."""
import os, pathlib, re, subprocess, sys, tempfile
import numpy as np
B = pathlib.Path(__file__).resolve().parents[1] / "build_r1"; c, v = sys.argv[1:3]; q = float(sys.argv[3]) if len(sys.argv) > 3 else .6
t = (B / c / "proj/index.html").read_text(encoding="utf-8"); H = [(i, float(a), float(d)) for i, a, d in re.findall(r'<div id="([^"]+)" data-composition-id="[^"]+" data-composition-src="[^"]+"\s+data-start="([^"]+)" data-duration="([^"]+)"', t)]
F = [round((a + d * q) * 30) for _, a, d in H]; shell = next(pathlib.Path.home().glob(".cache/hyperframes/chrome/chrome-headless-shell/*/*/chrome-headless-shell.exe"))
with tempfile.TemporaryDirectory() as d:
    r = subprocess.run(["node", "look.js", c, ",".join(f"{n / 30:.5f}" for n in F), "x.png"], cwd=B, env={**os.environ, "SHOOT": d, "GPU": "1", "CHROME": str(shell)}, capture_output=True, text=True, encoding="utf-8", errors="replace"); bad = []
    for i, ((s, *_), n) in enumerate(zip(H, F)):
        g = lambda *k, f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *k, "-frames:v", "1", "-vf", f, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(270, 480, 3).astype(float)
        a = g("-i", str(pathlib.Path(d, f"{i:05d}.png")), f="format=gbrp,scale=480:270:flags=area"); b = g("-ss", f"{max(0, n - .25) / 30:.5f}", "-i", v, f="scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=accurate_rnd+full_chroma_int,format=gbrp,scale=480:270:flags=area")
        x = np.abs(a - b).max(2); m, k = x.mean(), (x > 25).mean() * 100
        if m > 2.2 or k > .1: bad.append((s, round(n / 30, 2), round(m, 2), round(k, 2)))
print(c, len(H), "scenes compared,", len(bad), "differ:", bad)
