"""joinall.py: the 78 clips that answer a note, in order, joined without a new encoding into files of at most 6.3 MB for Drive -> review/v3/joined2/. Prints name, size, sha256, length and the shots."""
import hashlib, json, pathlib, subprocess
V = pathlib.Path("../review/v3"); J = V / "joined2"; J.mkdir(exist_ok=True)
for f in J.glob("*"): f.unlink()
L = [(n, c["id"]) for n, c in enumerate(json.loads(pathlib.Path("../review/clips.v2.json").read_text(encoding="utf-8")), 1) if (V / f"{c['id']}.mp4").exists() and c["id"] != "v2-2-10"]
groups, size = [], 0
for n, s in L:
    b = (V / f"{s}.mp4").stat().st_size
    if not groups or size + b > 6_300_000: groups.append([]); size = 0
    groups[-1].append((n, s)); size += b
print(len(L), "clips in", len(groups), "files")
for g in groups:
    name = f"shots-{g[0][0]:02d}-{g[-1][0]:02d}"; (J / "list.txt").write_text("".join(f"file '../{s}.mp4'\n" for _, s in g), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(J / "list.txt"), "-c", "copy", str(J / f"{name}.mp4")], check=True)
    f = J / f"{name}.mp4"; d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
    print(name, f.stat().st_size, hashlib.sha256(f.read_bytes()).hexdigest(), f"{d:.1f} s", " ".join(str(n) for n, _ in g))
(J / "list.txt").unlink()
