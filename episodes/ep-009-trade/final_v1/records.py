r"""python -X utf8 final_v1/records.py [link of the review page] [link of the upload kit]     writes episodes/ep-009-trade/DELIVERABLES.md for cut v1
The words at the top are in records_top.md; sizes come from the files, links from C:\Users\ash\.claude\tools\drive_link.py (it wants H: for the channel's Drive and G: for the personal
one, whatever the letters are at the moment). A file that Drive has not synced yet gets a row NOT UPLOADED. The rows of the outlines are kept as they are."""
import importlib.util, pathlib, re, sys
E = pathlib.Path(__file__).resolve().parents[1]; F, B, C = E / "final_v1", E / "build_r1", pathlib.Path("C:/Users/ash/ep-009-trade-render"); N = "ep-009-trade-v1"; A = [a for a in sys.argv[1:] if a[0] != "-"] + ["NOT PUBLISHED yet"] * 2; PAGE, KITPAGE = A[:2]; K = E / "publish"
s = importlib.util.spec_from_file_location("dl", "C:/Users/ash/.claude/tools/drive_link.py"); dl = importlib.util.module_from_spec(s); s.loader.exec_module(dl); DB = {}


def link(drive, path):
    if drive not in DB: DB[drive] = dl.open_db(drive)[0]
    return dl.link(DB[drive], path.split("/"))[0]


ch = lambda p, w="open": (lambda u: f"[{w}]({u})" if u else "NOT UPLOADED: not synced yet")(link("H:", "Story of Everything/ep-009-trade/" + p))
pu = lambda p, w="public copy": (lambda u: f"[{w}]({u})" if u else "public copy NOT UPLOADED: not synced yet")(link("G:", "Move to sscyoutube55/Story of Everything/ep-009-trade/" + p))
size = lambda *fs: (lambda b: f"{b / 1e6:.0f} MB" if b > 3e6 else f"{b / 1e3:.0f} KB")(sum(f.stat().st_size for f in fs)); D = "2026-12-31"; BOTH = "channel Drive, public copy in the personal Drive"
raw = [p for p in sorted((B / "art/raw").glob("*.png")) if not p.name.startswith("_")]; cut = sorted((B / "shared/assets/v20").glob("*.webp")); clips = sorted((E / "review/v1/clips").glob("*.mp4")); post = sorted((E / "review/v1/posters").glob("*.jpg"))
own = [p for n in ("bell", "bow_drill", "ship_horn", "crane_motor", "wood_block", "grains", "bead", "stone_scratch", "screen_dark", "printer_3d") for p in sorted((E.parents[1] / "assets/sfx").glob(f"{n}_[0-9].wav"))]
R = [("**Review page: every shot as a clip, with note boxes**", "v1 (notes in `notes-v1`)", "`episodes/ep-009-trade/review/index.html`, `review/v1/`, `review/clips.v1.json`", f"{len(clips)} clips, {size(*clips, *post)}", ch("review-v1", "folder"), "channel Drive", PAGE),
     ("**Full cut**", "v1, 15:28, 1080p", f"`{C.as_posix()}/{N}.mp4` (E: is nearly full)", size(C / f"{N}.mp4"), ch(f"{N}.mp4") + ", " + pu("The Trade, cut 1, full quality.mp4"), BOTH, "-"),
     ("**Full cut, viewing copy**", "v1; 1080p, smaller file", f"`{C.as_posix()}/{N}-review.mp4`", size(C / f"{N}-review.mp4"), ch(f"{N}-review.mp4") + ", " + pu("The Trade, cut 1, viewing copy.mp4"), BOTH, "-"),
     ("**Upload kit for YouTube**, page with copy buttons", "v1", "`episodes/ep-009-trade/publish/index.html`, text in `publish.md`", size(K / "index.html"), ch("publish-v1", "folder"), "channel Drive", KITPAGE),
     ("**Thumbnail \"From Stone to Moon\"** (first choice)", "v1", "`episodes/ep-009-trade/publish/thumbnail-stone.jpg`", size(K / "thumbnail-stone.jpg"), ch("publish-v1/thumbnail-stone.jpg") + ", " + pu("The Trade thumbnail, From Stone to Moon.jpg"), BOTH, "-"),
     ("Thumbnail \"Deal?\" (for Test & Compare)", "v1", "`episodes/ep-009-trade/publish/thumbnail-swap.jpg`", size(K / "thumbnail-swap.jpg"), ch("publish-v1/thumbnail-swap.jpg") + ", " + pu("The Trade thumbnail, Deal.jpg"), BOTH, "-"),
     ("Subtitles, English, and the script as plain text", "v1", "`publish/captions-en.srt`, `publish/script-en.txt`", size(K / "captions-en.srt", K / "script-en.txt"), ch("publish-v1/captions-en.srt", "subtitles") + ", " + pu("The Trade subtitles, English.srt", "public") + ", " + ch("publish-v1/script-en.txt", "script") + ", " + pu("The Trade script.txt", "public"), BOTH, "-"),
     ("**Script 1**, as a document to type in", 'v1, tab "Script 1"', "`episodes/ep-009-trade/script.md`", size(E / "script.md"), ch("script-v1", "folder"), "channel Drive", "https://claude.ai/artifact/WLyE3uaHEJYkNaaZBs9qDK"),
     ("Script with the picture for every line, facts with sources, our own critique", "v1", "`script_annotated.md`, `facts.md`, `critique.md`", size(E / "script_annotated.md", E / "facts.md", E / "critique.md"), ch("script-v1", "folder"), "channel Drive", "-"),
     ("Narration, one take, and the finished sound", "v1", f"`final_v1/film/audio/narration.wav`, `audio/onetake/take_1.wav`, `{C.as_posix()}/mix/mix.wav`", size(F / "film/audio/narration.wav", E / "audio/onetake/take_1.wav", C / "mix/mix.wav"), ch("audio-v1", "folder"), "channel Drive", "-"),
     (f"Pictures: {len(raw)} made on this PC, and the cut-outs used in the film", "v1", "`build_r1/art/raw/`, `build_r1/shared/assets/v20/`", size(*raw, *cut), ch("art-v1", "folder"), "channel Drive", "-"),
     (f"Ten new sounds, made in code ({len(own)} files)", "v1", "`assets/sfx/`", size(*own), ch("sounds-v1", "folder"), "channel Drive", "-")]
old = (E / "DELIVERABLES.md").read_text(encoding="utf-8"); keep = [l for l in old.splitlines() if l.startswith("|") and "utline" in l]; tail = old[old.index("Made by `outline_build/build_outline.py`"):].strip(); assert len(keep) == 8, len(keep)
T = (F / "records_top.md").read_text(encoding="utf-8").strip().replace("{PAGE}", PAGE).replace("{KIT}", KITPAGE)
o = T + "\n\n| Deliverable | Version | Date | Local path | Size | Drive | Account | Artifact |\n|---|---|---|---|---|---|---|---|\n" + "\n".join("| " + " | ".join([r[0], r[1], D, *r[2:]]) + " |" for r in R) + "\n" + "\n".join(l.replace("| **Outline", "| Outline").replace("**", "") for l in keep) + "\n\n" + tail + "\n"
if "--look" in sys.argv: print(o)
else: (E / "DELIVERABLES.md").write_text(o, encoding="utf-8", newline="\n"); print(len(R), "new rows,", len(keep), "kept;", o.count("NOT UPLOADED"), "not uploaded")
