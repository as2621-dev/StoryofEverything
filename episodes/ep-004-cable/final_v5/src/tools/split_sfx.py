"""One time: the v4 sound list of a part, sorted under the spans of plan5.py, without the fibre sound.  python -X utf8 split_sfx.py c0"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R)); from plan5 import P
ch = sys.argv[1]; hosts = [h for h in P[ch] if h["old"]]; lines = {h["id"]: [] for h in hosts}; lost = []
for ln in (R.parent / "build_r4" / ch / "sfx.txt").read_text(encoding="utf-8").splitlines():
    s = ln.split("#")[0].strip()
    if not s: continue
    w = s.split()
    if w[0] != "flaps" and w[1] == "light_run": lost.append(s); continue
    t = float(w[1]) if w[0] == "flaps" else float(w[0]); c = [h for h in hosts if h["old"][0] - .01 <= t <= h["old"][1] - .3]
    if not c: lost.append("OUTSIDE " + s); continue
    lines[c[-1]["id"]].append(s)
out = "# " + ch + ": times under '@id' are those of the v4 narration (they go through that scene's clock), under '@new' those of this part\n"
for h in hosts: out += f"\n@{h['id']}\n" + "\n".join(lines[h["id"]]) + "\n"
out += "\n@new\n"; (R / ch / "sfx.txt").write_text(out, encoding="utf-8"); print(out); print("LEFT OUT:"); print("\n".join(lost))
