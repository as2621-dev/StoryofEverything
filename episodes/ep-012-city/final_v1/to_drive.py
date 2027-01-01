r"""python -X utf8 final_v1/to_drive.py [--go] [group ...]      groups: video audio review art kit public (none named = all)
Copies cut v1 of ep-012 to <channel Drive>\My Drive\Story of Everything\ep-012-city and checks every copy by checksum. It never overwrites a file that is
different. Without --go it only says what it would do. The drive letters can swap after a restart, so the
accounts are found by a folder that only one of them has. It stops at once if the channel's Drive is not there or cannot be read.
"public" puts what the owner uploads to YouTube into the folder of the personal Drive that anyone with the link can open.
The links come from C:\Users\ash\.claude\tools\drive_link.py once Drive has synced. Same script as ep-007's."""
import hashlib, pathlib, shutil, subprocess, sys
R = pathlib.Path("E:/Youtube/Story of Everything"); E = R / "episodes/ep-012-city"; F, K, B = E / "final_v1", E / "publish", E / "build_r1"
def drive(folder): return next((l for l in "GHIJKLMN" if pathlib.Path(f"{l}:/My Drive/{folder}").is_dir()), None)
C, O = drive("Story of Everything/ep-012-city"), drive("Move to sscyoutube55/Story of Everything")
if not C or not O or C == O: sys.exit(f"Drive letters: channel {C}, personal {O}: one is missing")
D = pathlib.Path(f"{C}:/My Drive/Story of Everything/ep-012-city"); P = pathlib.Path(f"{O}:/My Drive/Move to sscyoutube55/Story of Everything/ep-012-city-youtube"); print(f"channel Drive {C}:, personal Drive {O}:")
try: next(D.rglob("*.html")).read_bytes()
except (OSError, StopIteration) as e: sys.exit(f"Google Drive cannot read its files: {e!r}")
G = {k: [] for k in ("video", "audio", "review", "art", "kit", "public")}
V = F / "film_c" if (F / "film_c").exists() else F  # the films lie on C: while E: is full
G["video"] = [(V / f"ep-012-city-v1{x}.mp4", D / f"ep-012-city-v1{x}.mp4") for x in ("", "-review")]
G["audio"] = [(F / "film/audio/narration.wav", D / "audio-v1/ep-012-narration-v1.wav"), (F / "mix/mix.wav", D / "audio-v1/ep-012-mix-v1.wav")] + [(p, D / "audio-v1/onetake" / p.name) for p in sorted((E / "audio/onetake").glob("take_*.wav"))]
G["audio"] += [(p, D / "audio-v1/new-sounds" / p.name) for k in ("grain_tick", "grain_pour", "water_pour", "clay_press", "brick", "baby_cry") for p in sorted((R / "assets/sfx").glob(k + "_*.wav"))]
MAN = __import__("json").loads((R / "assets/sfx/manifest.json").read_text(encoding="utf-8"))  # sounds that other films of these days made and this one uses too
G["audio"] += [(R / "assets/sfx" / x["file"], D / "audio-v1/sounds-of-other-films" / x["file"]) for k in ("bead", "bell", "boot", "crane_motor", "crickets", "glow", "grains", "lamp_click", "stone_scratch", "wood_block") for x in MAN[k]]
G["review"] = [(E / "review" / a, D / "review-v1" / b) for a, b in (("index.html", "index.html"), ("clips.v1.json", "clips.json"), ("ep-012-city-v1-review.url", "ep-012-city-v1-review.url"))] + [(p, D / "review-v1" / p.relative_to(E / "review")) for p in sorted((E / "review/v1").rglob("*")) if p.is_file()]
G["art"] = [(p, D / "art-v1" / p.name) for p in sorted((B / "art/raw").glob("*.png")) if not p.name.startswith("_")] + [(p, D / "art-v1/cut-outs" / p.name) for p in sorted((B / "shared/assets/city").glob("*.webp"))]
TH = ("split", "palm", "fire"); N = "ep-012-city-"
KIT = [(K / f"thumbnail-{t}.jpg", f"{N}thumbnail-{t}.jpg") for t in TH] + [(K / "captions-en.srt", N + "captions-en.srt"), (K / "script-en.txt", N + "script-en.txt"), (E / "publish.md", N + "upload-kit.md")]
G["kit"] = [(a, D / "upload-kit" / b) for a, b in KIT] + [(K / a, D / "upload-kit/page" / a) for a in ("index.html", *(f"thumbnail-{t}.jpg" for t in TH), "The City upload kit.url")]
G["kit"] += [(p, D / "upload-kit/thumbnail-pictures" / p.name) for p in sorted((K / "thumb_art").glob("*.png"))]
G["public"] = [(a, P / b) for a, b in KIT] + [(V / "ep-012-city-v1.mp4", P / (N + "v1-full-quality.mp4")), (V / "ep-012-city-v1-review.mp4", P / (N + "v1-viewing-copy.mp4"))]
names = [a for a in sys.argv[1:] if a in G] or list(G); J = [j for g in names for j in G[g]]; gone = [str(a) for a, _ in J if not a.exists()]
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
print(f"{' '.join(names)}: {len(J)} files, {sum(a.stat().st_size for a, _ in J) / 1e6:.0f} MB: {done} copied and checked, {same} were there already, {len(J) - done - same} still to copy")
