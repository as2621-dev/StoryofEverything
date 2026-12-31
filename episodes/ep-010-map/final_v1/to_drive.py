r"""python -X utf8 final_v1/to_drive.py [--go] [group ...]      groups: video audio review art kit public kitpage (none named = all)
Copies cut v1 of ep-010 to <channel's Drive>\My Drive\Story of Everything\ep-010-map and checks every copy by checksum. It never overwrites a file that is
different. Without --go it only says what it would do. The drives are found by the account in their volume name: G: and H: can swap when the PC restarts.
"public" puts the film and the YouTube kit into the folder of the personal Drive that anyone with the link can open.
Links: C:\Users\ash\.claude\tools\drive_link.py knows the accounts by letter only: ask it with H:\ for the channel's Drive and with G:\ for the personal one."""
import hashlib, pathlib, shutil, subprocess, sys
E = pathlib.Path("E:/Youtube/Story of Everything/episodes/ep-010-map"); F, K, B = E / "final_v1", E / "publish", E / "build_r1"


def drive(yes, what):
    for x in "GH":
        if yes(x): return x
    sys.exit(f"no drive letter belongs to {what}")


C = drive(lambda x: "is sscyoutube55@" in subprocess.run(f"vol {x}:", shell=True, capture_output=True, text=True).stdout, "the channel's Drive"); D = pathlib.Path(f"{C}:/My Drive/Story of Everything/ep-010-map")
O = drive(lambda x: x != C and pathlib.Path(f"{x}:/My Drive/Move to sscyoutube55").is_dir(), "the personal Drive")
P = pathlib.Path(f"{O}:/My Drive/Move to sscyoutube55/Story of Everything/ep-010-map-youtube")
try: next(p for p in D.rglob("*") if p.is_file()).read_bytes()
except (OSError, StopIteration) as e: sys.exit(f"Google Drive cannot read its files: {e}")
G = {}; N = "ep-010-map-"; TH = [p for p in sorted(K.glob("thumbnail-*.jpg"))]
G["video"] = [(F / f"ep-010-map-v1{x}.mp4", D / f"ep-010-map-v1{x}.mp4") for x in ("", "-review")]
G["audio"] = [(F / "film/audio/narration.wav", D / "audio-v1/ep-010-narration-v1.wav"), (F / "mix/mix.wav", D / "audio-v1/ep-010-mix-v1.wav")] + [(p, D / "audio-v1/onetake" / p.name) for p in sorted((E / "audio/onetake").glob("take_*.wav"))]
G["review"] = [(E / "review/index.html", D / "review-v1/index.html"), (E / "review/clips.v1.json", D / "review-v1/clips.json")] + [(p, D / "review-v1" / p.relative_to(E / "review")) for p in sorted((E / "review").glob("*.url"))] + [(p, D / "review-v1" / p.relative_to(E / "review")) for p in sorted((E / "review/v1").rglob("*")) if p.is_file()]
G["art"] = [(p, D / "art-v1/raw" / p.relative_to(B / "art/raw")) for p in sorted((B / "art/raw").rglob("*.png")) if not p.name.startswith("_")] + [(p, D / "art-v1/cut-outs" / p.name) for p in sorted((B / "shared/assets/v14").glob("*.webp"))]
KIT = [(p, N + p.name) for p in TH] + [(K / "captions-en.srt", N + "captions-en.srt"), (K / "script-en.txt", N + "script-en.txt"), (E / "publish.md", N + "upload-kit.md")]
G["kit"] = [(a, D / "upload-kit" / b) for a, b in KIT] + [(p, D / "upload-kit/pictures-without-words" / p.name) for p in sorted((K / "thumb_art").glob("*.png"))]
G["public"] = [(a, P / b) for a, b in KIT] + [(F / "ep-010-map-v1.mp4", P / (N + "v1-full-quality.mp4")), (F / "ep-010-map-v1-review.mp4", P / (N + "v1-viewing-copy.mp4"))]
G["kitpage"] = [(p, D / "upload-kit" / p.name) for p in [K / "index.html", *sorted(K.glob("*.url"))]]  # last: the page holds the links of "public"
names = [a for a in sys.argv[1:] if a in G] or list(G); J = [j for g in names for j in G[g]]; gone = [str(a) for a, _ in J if not a.exists()]
if gone: sys.exit(f"{len(gone)} files are not there yet, nothing copied: " + "; ".join(gone[:12]))
J.sort(key=lambda j: j[0].stat().st_size)  # a small file goes first, as the test that Drive can write


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 22): h.update(b)
    return h.hexdigest()


print(f"channel's Drive is {C}: -> {D}")
done = same = 0
for a, b in J:
    if b.exists():
        if sha(a) != sha(b): sys.exit(f"STOP, a different file is already there: {b}")
        same += 1; continue
    if "--go" not in sys.argv: continue
    b.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(a, b)
    if sha(a) != sha(b): sys.exit(f"STOP, the copy is not equal: {b}")
    done += 1
print(f"{' '.join(names)}: {len(J)} files, {sum(a.stat().st_size for a, _ in J) / 1e6:.0f} MB: {done} copied and checked, {same} were there already, {len(J) - done - same} still to copy")
