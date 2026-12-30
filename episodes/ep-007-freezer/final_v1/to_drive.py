r"""python -X utf8 final_v1/to_drive.py [--go]
Copies what is still missing of ep-007 to H:\My Drive\Story of Everything and checks every copy by checksum. It never
overwrites a file that is different. Without --go it only says what it would do. It stops at once if H: is not the
channel's account or cannot be read. The links come from C:\Users\ash\.claude\tools\drive_link.py once Drive has synced."""
import hashlib, pathlib, shutil, subprocess, sys
R = pathlib.Path("E:/Youtube/Story of Everything"); E = R / "episodes/ep-007-freezer"; H = pathlib.Path("H:/My Drive/Story of Everything"); D = H / "ep-007-freezer"
if " H is sscyoutube55@gmail.com" not in subprocess.run("vol H:", shell=True, capture_output=True, text=True).stdout: sys.exit("H: is not the channel's Drive")
try: (D / "outline-v1/index.html").read_bytes()
except OSError as e: sys.exit(f"Google Drive cannot read its files: {e}")

J = [(E / f"final_v1/ep-007-freezer-v1{x}.mp4", D / f"ep-007-freezer-v1{x}.mp4") for x in ("", "-review")]
J += [(E / "final_v1/ep/audio/narration.wav", D / "audio-v1/ep-007-narration-v1.wav"), (E / "final_v1/mix/mix.wav", D / "audio-v1/ep-007-mix-v1.wav")]
J += [(E / "review" / a, D / "review-v1" / b) for a, b in (("index.html", "index.html"), ("clips.v1.json", "clips.json"), ("ep-007-freezer-v1-review.url", "ep-007-freezer-v1-review.url"))]
J += [(p, D / "review-v1" / p.relative_to(E / "review")) for p in sorted((E / "review/v1").rglob("*")) if p.is_file()]
J += [(p, D / "art-v1" / p.name) for p in sorted((E / "build_r1/art/raw").iterdir())]
J += [(p, D / "art-v1/cut-outs" / p.name) for p in sorted((E / "build_r1/shared/assets/v7").glob("*.webp"))]
J += [(p, H / "Sound effects" / p.name) for n in ("drip_", "hoofs_", "ice_saw_", "mri_") for p in sorted((R / "assets/sfx").glob(n + "*"))]
J += [(R / f"docs/artifacts/ep-007-freezer-script-v{n}.html", D / f"script-v{n}/index.html") for n in (3, 4)]
J += [(D / "script-v2/ep-007-the-freezer-script-v2.url", D / f"script-v{n}/ep-007-the-freezer-script-v{n}.url") for n in (3, 4)]  # the same link for every version
J.sort(key=lambda j: j[0].stat().st_size)  # a small file goes first, as the test that Drive can write


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 22): h.update(b)
    return h.hexdigest()


done = same = 0
for a, b in J:
    if b.exists():
        if sha(a) != sha(b): sys.exit(f"STOP, a different file is already there: {b}")
        same += 1; continue
    if "--go" not in sys.argv: continue
    b.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(a, b)
    if sha(a) != sha(b): sys.exit(f"STOP, the copy is not equal: {b}")
    done += 1
print(f"{len(J)} files, {sum(a.stat().st_size for a, _ in J) / 1e6:.0f} MB: {done} copied and checked, {same} were there already, {len(J) - done - same} still to copy")
