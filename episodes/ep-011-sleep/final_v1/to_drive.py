r"""python -X utf8 final_v1/to_drive.py [--go] [group ...]      groups: video audio review art sounds kit public (none named = all)
Copies cut v1 of ep-011 The Sleep to the channel's Drive (My Drive\Story of Everything\ep-011-sleep) and checks every copy by checksum (after ep-007 final_v2/to_drive.py). It never
overwrites a file that is different. Without --go it only says what it would do. The drive letters can swap after a restart (they did on 2026-12-31), so it goes by the account name of the volume, never by the letter.
"public" puts what the owner uploads to YouTube into the folder of the personal Drive that anyone with the link can open.
The links come from C:\Users\ash\.claude\tools\drive_link.py once Drive has synced."""
import hashlib, json, pathlib, shutil, subprocess, sys, tempfile
R = pathlib.Path("E:/Youtube/Story of Everything"); E = R / "episodes/ep-011-sleep"; F, K, B, A, MIX = E / "final_v1", E / "publish", E / "build_r1", E / "art", pathlib.Path(tempfile.gettempdir()) / "slp/mix"
CH = [c for c in "GH" if f" {c} is sscyoutube55" in subprocess.run(f"vol {c}:", shell=True, capture_output=True, text=True).stdout]; PE = [c for c in "GH" if c not in CH and pathlib.Path(f"{c}:/My Drive/Move to sscyoutube55/Story of Everything").is_dir()]
if len(CH) != 1 or len(PE) != 1: sys.exit(f"cannot tell the two Drives apart: channel {CH}, personal {PE}")
print(f"channel Drive = {CH[0]}:, public folder on {PE[0]}:"); D = pathlib.Path(f"{CH[0]}:/My Drive/Story of Everything/ep-011-sleep"); P = pathlib.Path(f"{PE[0]}:/My Drive/Move to sscyoutube55/Story of Everything/ep-011-sleep-youtube")
G = {k: [] for k in ("video", "audio", "review", "art", "sounds", "kit", "public")}; N = "ep-011-sleep-"
G["video"] = [(MIX.parent / f"final/{N}v1{x}.mp4", D / f"{N}v1{x}.mp4") for x in ("", "-review")]
G["audio"] = [(F / "film/audio/narration.wav", D / "audio-v1/ep-011-narration-v1.wav"), (MIX / "mix.wav", D / "audio-v1/ep-011-mix-v1.wav")] + [(p, D / "audio-v1/onetake" / p.name) for p in sorted((F / "ep/audio/onetake").glob("take_*.wav"))]
G["review"] = [(E / "review" / a, D / "review-cut-v1" / b) for a, b in (("index.cut-v1.html", "index.html"), ("clips.cut-v1.json", "clips.json"), (N + "cut-v1-review.url", N + "cut-v1-review.url"))] + [(p, D / "review-cut-v1" / p.relative_to(E / "review")) for p in sorted((E / "review/cut-v1").rglob("*")) if p.is_file()]
G["art"] = [(p, D / "art-v1" / p.name) for p in sorted((A / "raw").glob("*.png"))] + [(p, D / "art-v1/local-model" / p.name) for p in sorted((A / "raw/k").glob("*.png"))] + [(p, D / "art-v1/cut-outs" / p.name) for p in sorted((B / "shared/assets/s").glob("*.webp"))] + [(B / "shared/assets" / k, D / "art-v1/from-older-films" / k) for k in json.loads((F / "assets_used.json").read_text(encoding="utf-8")) if k.endswith(".webp") and not k.startswith("s/")]
G["sounds"] = [(p, D / "sounds-v1" / p.name) for n in "sleep_breath crickets dog_bark alarm_ring lamp_click bowling thunder whale_call pens_calm pens_wild pens_slow piano_chord glow splat screen_dark".split() for p in sorted((R / "assets/sfx").glob(n + "_*.wav"))]
TH = ("sleeper", "scribe", "whale")
KIT = [(K / f"thumbnail-{t}.jpg", f"{N}thumbnail-{t}.jpg") for t in TH] + [(K / "captions-en.srt", N + "captions-en.srt"), (K / "script-en.txt", N + "script-en.txt"), (K / "publish.md", N + "upload-kit.md")]
G["kit"] = [(a, D / "upload-kit" / b) for a, b in KIT] + [(K / a, D / "upload-kit/page" / a) for a in ("index.html", *(f"thumbnail-{t}.jpg" for t in TH), "The Sleep upload kit.url")] + [(p, D / "upload-kit/pictures-without-words" / p.name) for p in sorted((K / "thumb_art").glob("*.png"))]
G["public"] = [(a, P / b) for a, b in KIT] + [(MIX.parent / f"final/{N}v1.mp4", P / (N + "v1-full-quality.mp4")), (MIX.parent / f"final/{N}v1-review.mp4", P / (N + "v1-viewing-copy.mp4"))]
names = [a for a in sys.argv[1:] if a in G] or list(G); J = [j for g in names for j in G[g]]; late = [str(a.name) for a, _ in J if a.suffix == ".url" and not a.exists()]; J = [j for j in J if j[0].name not in late]; print("no shortcut yet (the page is not online):", late) if late else None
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
print(f"{' '.join(names)}: {len(J)} files, {sum(a.stat().st_size for a, _ in J) / 1e6:.0f} MB: {done} copied and checked, {same} were there already, {len(J) - done - same} still to copy")
