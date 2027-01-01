"""python -X utf8 final_v1/collect_src.py        a text copy of the film's scenes and tools for git: build_r1 -> final_v1/src (git ignores every build folder)
The pictures are not in it: src/pictures.json names every picture with its size and checksum; they lie on Drive (final_v1/to_drive.py art). To build the film again: put src back as build_r1, the
cut-out pictures into build_r1/shared/assets/city, the drawings into build_r1/art/raw, shared/assets/vendor and fonts come from kit/assets of this repository (vendor/land-channel.js from ep-007, final_v1/src), and the pictures in ban, c1, v4, v6, v7, v8 from the earlier films (the banner of ep-007, the kit of ep-004)."""
import hashlib, json, pathlib, shutil
E = pathlib.Path(__file__).resolve().parents[1]; B, S = E / "build_r1", E / "final_v1/src"; OK = {".js", ".py", ".sh", ".json", ".txt", ".css"}; SKIP = {"proj", "_snap", "node_modules", "__pycache__", "raw", "masks", "base", "inp", "patch"}
new = {}
for p in sorted(B.rglob("*")):
    r = p.relative_to(B)
    if not p.is_file() or p.suffix not in OK or SKIP & set(r.parts[:-1]) or r.parts[:3] == ("shared", "assets", "vendor"): continue
    if p.stat().st_size > 2_000_000: print("too big for git, left out:", r); continue
    new[r.as_posix()] = p
for p in sorted(S.rglob("*")) if S.exists() else []:
    if p.is_file() and p.name != "pictures.json" and p.relative_to(S).as_posix() not in new: p.unlink(); print("gone from the build, taken out of src:", p.relative_to(S))
n = 0
for r, p in new.items():
    q = S / r; q.parent.mkdir(parents=True, exist_ok=True)
    if not q.exists() or q.read_bytes() != p.read_bytes(): shutil.copyfile(p, q); n += 1
pic = {f.relative_to(B).as_posix(): [f.stat().st_size, hashlib.sha256(f.read_bytes()).hexdigest()[:16]] for d, k in ((B / "shared/assets/city", "*.webp"), (B / "art/raw", "*.png")) for f in sorted(d.glob(k))}
(S / "pictures.json").write_text(json.dumps(pic, indent=0), encoding="utf-8"); print(len(new), "text files,", n, "copied;", f"{sum(p.stat().st_size for p in new.values()) / 1e6:.1f} MB;", len(pic), "pictures listed")
