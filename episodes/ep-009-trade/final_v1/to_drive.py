r"""python -X utf8 final_v1/to_drive.py [--go] [group ...]      groups: script video audio review art sound kit public publickit (none named = all)
Copies cut v1 of ep-009 to My Drive\Story of Everything\ep-009-trade of the channel's account and checks every copy by checksum. It never
overwrites a file that is different. Without --go it only says what it would do. The two Drives can swap their letters (they did on 31 December
2026), so each is found by the name of its account; if one is missing or cannot be read, it stops at once.
"public" and "publickit" put the film and the upload kit into the folder of the personal Drive that anyone with the link can open.
The links come from C:\Users\ash\.claude\tools\drive_link.py once Drive has synced. That tool wants H: for the channel's account and G: for the
personal one, whatever the letters are at the moment."""
import hashlib, pathlib, shutil, subprocess, sys
R = pathlib.Path("E:/Youtube/Story of Everything"); E = R / "episodes/ep-009-trade"; F, B, C = E / "final_v1", E / "build_r1", pathlib.Path("C:/Users/ash/ep-009-trade-render")  # C: the heavy files, because E: is nearly full
VOL = {l: subprocess.run(f"vol {l}:", shell=True, capture_output=True, text=True).stdout for l in "GHIJKL"}


def drive(what, test):
    l = [k for k, v in VOL.items() if v.strip() and test(k, v)]
    if len(l) != 1: sys.exit(f"{what} is not there: {l}")
    return pathlib.Path(f"{l[0]}:/My Drive")


D = drive("the channel's Drive", lambda k, v: f" {k} is sscyoutube55@" in v) / "Story of Everything/ep-009-trade"
P = drive("the personal Drive", lambda k, v: "sscyoutube55@" not in v and pathlib.Path(f"{k}:/My Drive/Move to sscyoutube55").exists()) / "Move to sscyoutube55/Story of Everything/ep-009-trade"
try: next(p for p in (D / "outline-v3").iterdir() if p.is_file()).read_bytes()
except (OSError, StopIteration) as e: sys.exit(f"Google Drive cannot read its files: {e!r}")
N = "ep-009-trade-v1"; G = {}
G["script"] = [(E / a, D / "script-v1" / a) for a in ("script.md", "script_annotated.md", "facts.md", "critique.md", "sections.json")]
G["video"] = [(C / f"{N}{x}.mp4", D / f"{N}{x}.mp4") for x in ("", "-review")]
G["audio"] = [(F / "film/audio/narration.wav", D / "audio-v1/ep-009-narration-v1.wav"), (C / "mix/mix.wav", D / "audio-v1/ep-009-mix-v1.wav"), (E / "audio/onetake/take_1.wav", D / "audio-v1/onetake/take_1.wav")]
G["review"] = [(E / "review/index.html", D / "review-v1/index.html"), (E / "review/clips.v1.json", D / "review-v1/clips.json")] + ([(E / "review/ep-009-trade-v1-review.url", D / "review-v1/ep-009-trade-v1-review.url")] if (E / "review/ep-009-trade-v1-review.url").exists() else []) + [(p, D / "review-v1" / p.relative_to(E / "review")) for p in sorted((E / "review/v1").rglob("*")) if p.is_file()]
G["art"] = [(p, D / "art-v1" / p.name) for p in sorted((B / "art/raw").glob("*.png")) if not p.name.startswith("_")] + [(p, D / "art-v1/cut-outs" / p.name) for p in sorted((B / "shared/assets/v20").glob("*.webp"))]
G["sound"] = [(p, D / "sounds-v1" / p.name) for n in ("bell", "bow_drill", "ship_horn", "crane_motor", "wood_block", "grains", "bead", "stone_scratch", "screen_dark", "printer_3d") for p in sorted((R / "assets/sfx").glob(f"{n}_[0-9].wav"))]
G["public"] = [(C / f"{N}-review.mp4", P / "The Trade, cut 1, viewing copy.mp4"), (C / f"{N}.mp4", P / "The Trade, cut 1, full quality.mp4")]
K = E / "publish"; KIT = [("thumbnail-stone.jpg", "The Trade thumbnail, From Stone to Moon.jpg"), ("thumbnail-swap.jpg", "The Trade thumbnail, Deal.jpg"), ("captions-en.srt", "The Trade subtitles, English.srt"), ("script-en.txt", "The Trade script.txt")]
G["kit"] = [(K / a, D / "publish-v1" / a) for a in ("index.html", *[k for k, _ in KIT])] + [(E / "publish.md", D / "publish-v1/publish.md")] + [(K / "thumb_art" / a, D / "publish-v1/thumb_art" / a) for a in ("stone.png", "swapb-4.png")]
G["publickit"] = [(K / a, P / b) for a, b in KIT] + [(E / "publish.md", P / "The Trade upload text.md")]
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
