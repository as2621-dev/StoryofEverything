r"""python -X utf8 final_v1/to_drive.py [--go | --links] [group ...]      groups: video audio review art public (none named = all)
Copies cut v1 of ep-008 to the channel's Google Drive, My Drive\Story of Everything\ep-008-helicopter, and checks every copy by checksum. It never
overwrites a file that is different. Without --go it only says what it would do; --links prints the Drive link of every file and folder that people open.
The two Drives are found by the name of their account, not by their letter: after the restart of 31 December 2026 the letters G: and H: were swapped.
"public" puts what the owner watches into the folder of the personal Drive that anyone with the link can open."""
import hashlib, os, pathlib, shutil, string, subprocess, sys, tempfile
E = pathlib.Path(__file__).resolve().parents[1]; F, B = E / "final_v1", E / "build_r1"; BIG = pathlib.Path(os.environ.get("EP8_BIG") or pathlib.Path(tempfile.gettempdir()) / "ep8w/final")


def drive(own):
    """own: the channel's Drive; else the other one, the personal Drive"""
    for l in string.ascii_uppercase:
        if pathlib.Path(f"{l}:/My Drive").exists() and ("is sscyoutube55@" in subprocess.run(f"vol {l}:", shell=True, capture_output=True, text=True).stdout) == own: return pathlib.Path(f"{l}:/My Drive")
    sys.exit("the channel's Drive is not there" if own else "the personal Drive is not there")


D = drive(True) / "Story of Everything/ep-008-helicopter"; P = drive(False) / "Move to sscyoutube55/Story of Everything/ep-008-helicopter"
try: (D / "review-v1/index.html").read_bytes(); assert P.is_dir()
except (OSError, AssertionError) as e: sys.exit(f"Google Drive cannot read its files: {e}")
G = {}; N = "ep-008-helicopter-v1"
G["video"] = [(BIG / f"{N}{x}.mp4", D / f"{N}{x}.mp4") for x in ("", "-review")]
G["audio"] = [(F / "film/audio/narration.wav", D / "audio-v1/ep-008-narration-v1.wav"), (F / "mix/mix.wav", D / "audio-v1/ep-008-mix-v1.wav"), (E / "audio/onetake/take_1.wav", D / "audio-v1/onetake/take_1.wav")] + [(p, D / "audio-v1/new-sounds" / p.name) for p in sorted((B / "sfx8").glob("*.wav"))]
C = E / "review/cut"; G["review"] = [(p, D / "review-v2" / p.relative_to(C)) for p in sorted(C.rglob("*")) if p.is_file() and not p.name.startswith("_")]
G["art"] = [(p, D / "pictures-v2" / p.name) for p in sorted((E / "art/raw").glob("*.png"))] + [(p, D / "pictures-v2/cut-outs" / d / p.name) for d in ("h8", "c1", "c2", "c3", "c4", "c5", "c6") for p in sorted((B / "shared/assets" / d).glob("*.webp"))] + [(E / f"art/local/raw/beach-stand-{k}.png", D / f"pictures-v2/drawn-on-this-pc/beach-stand-{k}.png") for k in (2, 3)]
G["public"] = [(BIG / f"{N}-review.mp4", P / f"{N}-review.mp4")]
names = [a for a in sys.argv[1:] if a in G] or list(G); J = [j for g in names for j in G[g]]
if "--links" in sys.argv:  # drive_link.py names the accounts by the letters they had when it was written: H = channel, G = personal
    old = lambda p: (("H:" if p.is_relative_to(D) else "G:") + str(p)[2:]); W = [b for g in names if g != "review" for _, b in G[g] if g != "art"] + [D / x for x in ("audio-v1", "review-v2", "pictures-v2", "pictures-v2/cut-outs") if (D / x).exists()] + [P]
    sys.exit(subprocess.run([sys.executable, "-I", "C:/Users/ash/.claude/tools/drive_link.py", *map(old, W)]).returncode)
gone = [str(a) for a, _ in J if not a.exists()]
if gone: sys.exit(f"{len(gone)} files are not there yet, nothing copied: " + "; ".join(gone[:12]))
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
print(f"{' '.join(names)} -> {D.drive}: {len(J)} files, {sum(a.stat().st_size for a, _ in J) / 1e6:.0f} MB: {done} copied and checked, {same} were there already, {len(J) - done - same} still to copy")
