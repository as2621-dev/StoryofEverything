"""Proof that git and Drive hold the whole film: puts build_r1 together again in %TEMP% from final_v1/src, git (src/ELSEWHERE.txt, the sound list) and the channel's Drive,
builds all parts there and compares every project file and every picture with the originals. Run it in the repository after the commit:  python -X utf8 episodes/ep-011-sleep/final_v1/prove_src.py
On 2026-12-31 it found a sound that another film had made and not committed yet; the list of sounds therefore comes from the last commit, not from the working copy."""
import hashlib, json, pathlib, re, shutil, subprocess, sys, tempfile
T = pathlib.Path(tempfile.gettempdir()) / "ep011_rebuild"; E = pathlib.Path("episodes/ep-011-sleep"); DR = next(d for d in (pathlib.Path(f"{c}:/My Drive/Story of Everything/ep-011-sleep/art-v1") for c in "GH") if d.is_dir())
git = lambda f: subprocess.run(["git", "show", "HEAD:" + f], capture_output=True, check=True).stdout
def put(p, b): p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b)
if T.exists(): shutil.rmtree(T)
R = T / E; B = R / "build_r1"; put(T / "assets/sfx/manifest.json", git("assets/sfx/manifest.json"))
for f in subprocess.run(["git", "ls-tree", "-r", "--name-only", "HEAD", f"{E.as_posix()}/final_v1/src/", f"{E.as_posix()}/final_v1/film/audio/"], capture_output=True, text=True, check=True).stdout.splitlines():
    r = pathlib.PurePosixPath(f).relative_to(E.as_posix()); put(B / r.relative_to("final_v1/src") if r.parts[1] == "src" else R / r, git(f))
t = (B / "ELSEWHERE.txt").read_text(encoding="utf-8")
for a, g in re.findall(r"^(shared/assets/\S+)  =  (\S.*)$", t, re.M): put(B / a, git(g))
for d, src, names in re.findall(r"^(shared/assets/\w+/)  <-  (\S+)/  \(\d+ used: (.*)\)$", t, re.M):
    for n in names.split(" "): put(B / d / n, (DR / src / n).read_bytes())
r = subprocess.run([sys.executable, "-X", "utf8", "build.py"], cwd=B, capture_output=True, text=True, encoding="utf-8"); assert r.returncode == 0, r.stderr[-1500:]
H = lambda p: hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n") if p.suffix in (".js", ".html", ".json", ".css") else p.read_bytes()).hexdigest() if p.exists() else str(p)
parts = sorted(p.parent for p in (E / "build_r1").glob("c?/proj")); F = {c.name: {p.relative_to(q) for q in (c / "proj", B / c.name / "proj") for p in [q / "index.html", q / "sfx.json", *(q / "compositions").glob("*.html")] if p.exists()} for c in parts}
bad = [f"{c.name}/{f}" for c in parts for f in F[c.name] if H(c / "proj" / f) != H(B / c.name / "proj" / f)]; U = json.loads((E / "final_v1/assets_used.json").read_text(encoding="utf-8")); miss = [k for k in U if H(E / "build_r1/shared/assets" / k) != H(B / "shared/assets" / k)]
n = sum(map(len, F.values())); print(f"{len(parts)} parts: {n - len(bad)} of {n} project files the same, {len(U) - len(miss)} of {len(U)} files that the scenes load the same", bad[:5], miss[:5]); shutil.rmtree(T)
