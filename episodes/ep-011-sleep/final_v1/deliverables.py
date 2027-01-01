"""The table of DELIVERABLES.md for cut v1: sizes from the disk, links from Google Drive for desktop (C:\\Users\\ash\\.claude\\tools\\drive_link.py). A file without a link yet is marked NOT UPLOADED.
From the episode folder:  python -X utf8 final_v1/deliverables.py            prints the rows and what is still missing
                          python -X utf8 final_v1/deliverables.py --write    writes them into DELIVERABLES.md between the two marks, and publish/links.json"""
import json, pathlib, re, subprocess, sys, tempfile
N = "ep-011-sleep-"; E = "episodes/ep-011-sleep/"; T = pathlib.Path(tempfile.gettempdir()) / "slp"; DAY = "2026-12-31"
ART = json.loads(pathlib.Path("publish/artifacts.json").read_text(encoding="utf-8")) if pathlib.Path("publish/artifacts.json").exists() else {}
NOT = "NOT PUBLISHED: the desktop session may open the folder only after the owner's yes"
OLD = [pathlib.Path("build_r1/shared/assets") / k for k in json.loads(pathlib.Path("final_v1/assets_used.json").read_text(encoding="utf-8")) if k.endswith(".webp") and not k.startswith("s/")]
# name, version, local path (from the episode folder, or absolute), path in the channel's Drive, path in the public folder ("" = none), artifact
ROWS = [
    ("**Full cut**", "v1, 15:55, 1080p", str(T / f"final/{N}v1.mp4"), f"{N}v1.mp4", N + "v1-full-quality.mp4", ""),
    ("Full cut, viewing copy", "v1; 1080p, smaller file", str(T / f"final/{N}v1-review.mp4"), f"{N}v1-review.mp4", N + "v1-viewing-copy.mp4", ""),
    ("**Review page of the whole film: one clip per shot, a note box beside each**", "cut v1 (notes in `notes-cut-v1`)", "review/index.cut-v1.html", "review-cut-v1", "", ART.get("review") or NOT),
    ("Upload kit page: title, thumbnails, description, tags, subtitles, script", "v1", "publish/index.html", "upload-kit/page", "", ART.get("kit") or NOT),
    ("Upload kit text", "v1", "publish/publish.md", f"upload-kit/{N}upload-kit.md", N + "upload-kit.md", ""),
    ('**Thumbnail "8 − 6 = ? Ask him. He’s asleep."** (recommended)', "v1", "publish/thumbnail-sleeper.jpg", f"upload-kit/{N}thumbnail-sleeper.jpg", N + "thumbnail-sleeper.jpg", ""),
    ('Thumbnail "From Bread to Brainwaves" (for Test & Compare)', "v1", "publish/thumbnail-scribe.jpg", f"upload-kit/{N}thumbnail-scribe.jpg", N + "thumbnail-scribe.jpg", ""),
    ('Thumbnail "Pick your dream." (for Test & Compare)', "v1", "publish/thumbnail-whale.jpg", f"upload-kit/{N}thumbnail-whale.jpg", N + "thumbnail-whale.jpg", ""),
    ("The three thumbnail pictures without words", "v1", "publish/thumb_art", "upload-kit/pictures-without-words", "", ""),
    ("Subtitles, English", "v1", "publish/captions-en.srt", f"upload-kit/{N}captions-en.srt", N + "captions-en.srt", ""),
    ("Script, plain text", "v1", "publish/script-en.txt", f"upload-kit/{N}script-en.txt", N + "script-en.txt", ""),
    ("Narration, one take for the whole film", "v1", "final_v1/film/audio/narration.wav", "audio-v1/ep-011-narration-v1.wav", "", ""),
    ("Voice take as recorded", "v1", "final_v1/ep/audio/onetake/take_1.wav", "audio-v1/onetake/take_1.wav", "", ""),
    ("Final sound mix", "v1, voice, our own score (library 0.1-draft), {fx} effects", str(T / "mix/mix.wav"), "audio-v1/ep-011-mix-v1.wav", "", ""),
    ("New pictures, as they came from the picture models", "v1", "art/raw", "art-v1", "", ""),
    ("Cut-out pictures used in the film", "v1", "build_r1/shared/assets/s", "art-v1/cut-outs", "", ""),
    (f"Pictures from older films that this film uses again, {len(OLD)} files", "as they were", "build_r1/shared/assets", "art-v1/from-older-films", "", "", f"{sum(f.stat().st_size for f in OLD) / 1e6:.0f} MB"),
    ("New sounds, 18 files (`sleep_breath`, `crickets`, `dog_bark`, `alarm_ring`, `lamp_click`, `bowling`, `thunder`, `whale_call`, `pens_calm`, `pens_wild`, `pens_slow`, `piano_chord`, `glow`, `splat`)", "v1", "", "sounds-v1", "", ""),
]


def link(p):
    r = subprocess.run([sys.executable, "-I", r"C:\Users\ash\.claude\tools\drive_link.py", str(pathlib.PureWindowsPath(p))], capture_output=True, text=True, encoding="utf-8").stdout.strip().split("\t")
    return r[1] if len(r) > 1 and r[1].startswith("https://") else ""


def size(p):
    q = pathlib.Path(p)
    if not p or not q.exists(): return "-"
    b = q.stat().st_size if q.is_file() else sum(f.stat().st_size for f in q.rglob("*") if f.is_file() and f.suffix not in (".js", ".json"))
    return f"{b / 1e6:.0f} MB" if b > 1.5e6 else f"{b / 1e3:.0f} KB"


# the link tool has its own fixed letters (they need not be the ones of today): the personal account is the one with this folder
PE = [c for c in "GH" if link(f"{c}:/My Drive/Move to sscyoutube55/Story of Everything")]; assert len(PE) == 1, PE
H = f"{'GH'.replace(PE[0], '')}:/My Drive/Story of Everything/ep-011-sleep"; G = f"{PE[0]}:/My Drive/Move to sscyoutube55/Story of Everything/ep-011-sleep-youtube"
out, miss, L = [], [], {}; fx = json.loads(pathlib.Path("final_v1/cues.json").read_text(encoding="utf-8"))["effects"]
for name, ver, loc, h, g, art, *sz in ROWS:
    a = link(f"{H}/{h}"); b = link(f"{G}/{g}") if g else ""; L[h] = a; L[g] = b
    if not a: miss.append(h)
    if g and not b: miss.append("public: " + g)
    d = (f"[open]({a})" if a else "NOT UPLOADED (Drive has no id for it yet)") + (f", [public copy]({b})" if b else ", public copy NOT UPLOADED" if g else "")
    p = f"`{E}{loc}`" if loc and ":" not in loc else f"`{loc}`" if loc else "`assets/sfx/`"
    out.append(f"| {name} | {ver.replace('{fx}', str(fx))} | {DAY} | {p} | {sz[0] if sz else size(loc)} | {d} | channel Drive{', public copy in the personal Drive' if g else ''} | {art or '-'} |")
print("\n".join(x[:170] for x in out)); print("still missing:", miss or "nothing")
if "--write" in sys.argv:
    D = pathlib.Path("DELIVERABLES.md"); s = D.read_text(encoding="utf-8"); a, b = "<!-- cut v1: rows -->\n", "<!-- cut v1: end -->"; i, j = s.index(a) + len(a), s.index(b)
    D.write_text(s[:i] + "\n".join(out) + "\n" + s[j:], encoding="utf-8", newline="\n")
    dl = lambda u: re.sub(r"https://drive\.google\.com/file/d/([^/]+)/view", r"https://drive.usercontent.google.com/download?id=\1&export=download&confirm=t", u); P = lambda k: L.get(N + k, "")
    K = {"sleeper": P("thumbnail-sleeper.jpg"), "scribe": P("thumbnail-scribe.jpg"), "whale": P("thumbnail-whale.jpg"), "full": dl(P("v1-full-quality.mp4")), "video": P("v1-viewing-copy.mp4"), "srt": dl(P("captions-en.srt")), "script": dl(P("script-en.txt")), "text": P("upload-kit.md"), "folder": link(G), "review": ART.get("review", "")}
    pathlib.Path("publish/links.json").write_text(json.dumps(K, indent=1), encoding="utf-8", newline="\n"); print("written; empty links:", [k for k, v in K.items() if not v])
