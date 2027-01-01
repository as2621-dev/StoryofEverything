"""git leaves build folders out, so this puts a text copy of the film's source into final_v1/src/ (no pictures, no sound, no video, nothing over 400 KB).
What the scenes load and the copy does not hold is listed in src/ELSEWHERE.txt (from final_v1/assets_used.json, made by used_assets.js).
From the episode folder: python -X utf8 final_v1/copy_src.py"""
import json, pathlib, shutil, subprocess
B = pathlib.Path("build_r1"); O = pathlib.Path("final_v1/src"); OK = {".js", ".py", ".sh", ".json", ".txt", ".css", ".md"}; SKIP = {"proj", "_snap", "_still", "__pycache__", "vendor", "node_modules", "out", "patch"}
if O.exists(): shutil.rmtree(O)
n = s = 0
for p in sorted(B.rglob("*")):
    r = p.relative_to(B)
    if p.is_dir() or SKIP & set(r.parts[:-1]) or p.suffix not in OK or p.stat().st_size > 400_000: continue
    q = O / r; q.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p, q); n += 1; s += p.stat().st_size
print(n, "files,", round(s / 1000), "KB ->", O)
# libraries and fonts lie in git already with the same content; the pictures are on the channel's Drive
U = json.loads(pathlib.Path("final_v1/assets_used.json").read_text(encoding="utf-8")); A = B / "shared/assets"; git, text, pics = {}, [], {}
for l in subprocess.run(["git", "ls-tree", "-r", "--full-tree", "HEAD"], capture_output=True, text=True, encoding="utf-8", check=True).stdout.splitlines():
    m, f = l.split("\t", 1); git.setdefault(m.split()[2], f)
for k in sorted(U):
    if (O / "shared/assets" / k).exists(): continue
    if k.endswith(".webp"): pics.setdefault(k.split("/")[0], []).append(k.split("/", 1)[1]); continue
    h = [subprocess.run(["git", "hash-object", *o, str(A / k)], capture_output=True, text=True, check=True).stdout.strip() for o in (["--no-filters"], [])]  # the second one: the same but for the line ends
    text.append(f"shared/assets/{k}  =  {next(git[x] for x in h if x in git)}")
L = ["This copy and the files below are the whole film. Put them into a folder build_r1 beside final_v1, then run in it: python -X utf8 build.py", "", "In git already, with the same content:", *text, "", "Pictures, on the channel's Drive in Story of Everything/ep-011-sleep/art-v1:"]
L += [f"shared/assets/{d}/  <-  {'cut-outs' if d == 's' else 'from-older-films/' + d}/  ({len(v)} used: {' '.join(v)})" for d, v in sorted(pics.items())]
(O / "ELSEWHERE.txt").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n"); print(len(text), "files elsewhere in git,", sum(map(len, pics.values())), "pictures on Drive -> src/ELSEWHERE.txt")
