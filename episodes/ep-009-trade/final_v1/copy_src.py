"""python -X utf8 final_v1/copy_src.py     a text copy of the build (build_r1 is ignored by git) -> final_v1/src: scenes, tools, picture prompts, joints. No pictures, no sound, no logs.
shared/assets/vendor is left out: the same files lie in kit/assets/vendor (land-channel.js: episodes/ep-007-freezer/final_v1/src/shared/assets/vendor)."""
import pathlib, shutil
E = pathlib.Path(__file__).resolve().parents[1]; B, O = E / "build_r1", E / "final_v1/src"; n = b = 0; seen = set()
skip = ("_snap", "_old_cut", "__pycache__", "raw", "raw_old", "cut", "proj", "ref", "patch", "node_modules", "vendor")
for f in sorted(B.rglob("*")):
    r = f.relative_to(B)
    if not f.is_file() or any(p in skip for p in r.parts[:-1]) or r.parts[0] == "t1" or f.suffix not in (".py", ".js", ".json", ".sh", ".txt", ".html", ".css", ".md"): continue
    if any(p.is_symlink() or (p.exists() and p.resolve() != p) for p in (B / r.parts[0],)): continue
    t = f.read_bytes(); g = O / r; seen.add(g); g.parent.mkdir(parents=True, exist_ok=True); n += 1; b += len(t)
    if not g.exists() or g.read_bytes() != t: g.write_bytes(t)
gone = [g for g in O.rglob("*") if g.is_file() and g not in seen]
for g in gone: g.unlink()
print(n, "files,", round(b / 1e6, 2), "MB;", len(gone), "old ones removed")
