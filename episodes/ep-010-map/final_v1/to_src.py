"""python -X utf8 final_v1/to_src.py      Git ignores build_r1/. This puts a text copy of the film's live source into final_v1/src/ (scenes, drawing code, picture jobs, sounds, time plan).
A file that is already in git with the same content somewhere else (map data, GSAP, d3) is not copied: src/ELSEWHERE.txt says where it lies. The pictures are on Drive (art-v1)."""
import hashlib, pathlib, shutil, subprocess
H = pathlib.Path(__file__).resolve().parent; B = H.parent / "build_r1"; S = H / "src"; ROOT = H.parents[2]; KEEP = {".js", ".py", ".json", ".txt", ".css", ".sh"}
git = {}
for l in subprocess.run(["git", "ls-tree", "-r", "HEAD"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout.splitlines(): a, f = l.split("\t"); git.setdefault(a.split()[2], f)
blob = lambda d: hashlib.sha1(b"blob %d\0" % len(d) + d).hexdigest()
if S.exists(): shutil.rmtree(S)
n = size = 0; other = []
for p in sorted(B.rglob("*")):
    r = p.relative_to(B); t = r.as_posix()
    if not p.is_file() or p.suffix not in KEEP or "proj" in r.parts or "__pycache__" in r.parts or t.startswith(("_look/page", "_look/fonts_local")): continue
    d = p.read_bytes(); at = git.get(blob(d)) or git.get(blob(d.replace(b"\r\n", b"\n")))
    if at and "/final_v1/src/" not in at.replace("ep-010-map/final_v1/src/", "") or at and t.startswith("shared/"): other.append(f"{t}  =  {at}"); continue
    q = S / r; q.parent.mkdir(parents=True, exist_ok=True); q.write_bytes(d); n += 1; size += len(d)
(S / "ELSEWHERE.txt").write_text("Files of build_r1 that lie in git already, with the same content:\n" + "\n".join(other) + "\n", encoding="utf-8", newline="\n"); print(n, "files,", round(size / 1e6, 2), "MB in final_v1/src;", len(other), "lie elsewhere in git")
