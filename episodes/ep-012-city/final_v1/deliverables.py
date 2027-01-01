"""python -X utf8 final_v1/deliverables.py      the rows of cut v1 for DELIVERABLES.md: sizes from the files, links from Drive (drive_link.py), into the block between the two marks
drive_link.py knows the accounts by their old letters: H: is the channel's Drive for it, G: the personal one, whatever the letters are today."""
import json, pathlib, subprocess, sys
E = pathlib.Path(__file__).resolve().parents[1]; CH, PE = "H:/My Drive/Story of Everything/ep-012-city/", "G:/My Drive/Move to sscyoutube55/Story of Everything/ep-012-city-youtube/"; A = json.loads((E / "publish/artifacts.json").read_text(encoding="utf-8")) if (E / "publish/artifacts.json").exists() else {}; DAY = "2026-12-31"; N = "ep-012-city-"
R = [  # name | what | local | channel Drive | public | artifact
 ("**Full cut**", "v1, 13:38, 1080p", "final_v1/film_c/ep-012-city-v1.mp4", "ep-012-city-v1.mp4", N + "v1-full-quality.mp4", ""),
 ("Full cut, viewing copy", "v1; 1080p, smaller file", "final_v1/film_c/ep-012-city-v1-review.mp4", "ep-012-city-v1-review.mp4", N + "v1-viewing-copy.mp4", ""),
 ("**Review page: 122 clips with note boxes**", "v1 (notes in `notes-v1`)", "review/v1", "review-v1", None, "review"),
 ("Upload kit page: title, thumbnails, description, tags, subtitles, script", "v1", "publish/index.html", "upload-kit/page/index.html", None, "kit"),
 ("Upload kit text", "v1", "publish.md", "upload-kit/" + N + "upload-kit.md", N + "upload-kit.md", ""),
 ('**Thumbnail "From 14 to 33 million"** (the girl then and now; recommended)', "v1", "publish/thumbnail-split.jpg", "upload-kit/" + N + "thumbnail-split.jpg", N + "thumbnail-split.jpg", ""),
 ('Thumbnail "33 million in one city" (for Test & Compare)', "v1", "publish/thumbnail-palm.jpg", "upload-kit/" + N + "thumbnail-palm.jpg", N + "thumbnail-palm.jpg", ""),
 ('Thumbnail "How did we get here?" (for Test & Compare)', "v1", "publish/thumbnail-fire.jpg", "upload-kit/" + N + "thumbnail-fire.jpg", N + "thumbnail-fire.jpg", ""),
 ("Subtitles, English", "v1", "publish/captions-en.srt", "upload-kit/" + N + "captions-en.srt", N + "captions-en.srt", ""),
 ("Script, plain text", "v1", "publish/script-en.txt", "upload-kit/" + N + "script-en.txt", N + "script-en.txt", ""),
 ("Narration", "v1, one take for the whole film", "final_v1/film/audio/narration.wav", "audio-v1/ep-012-narration-v1.wav", None, ""),
 ("Voice take as recorded", "v1", "audio/onetake/take_1.wav", "audio-v1/onetake/take_1.wav", None, ""),
 ("Final sound mix", "v1: voice, the channel's own score, 1,064 effects", "final_v1/mix/mix.wav", "audio-v1/ep-012-mix-v1.wav", None, ""),
 ("All drawings of the film, also the ones that were not used and the thumbnail pictures without words", "v1", "build_r1/art/raw", "art-v1", None, ""),
 ("Cut-out pictures used in the film", "v1", "build_r1/shared/assets/city", "art-v1/cut-outs", None, ""),
 ("New sounds, 15: grain, water, clay, bricks (made here) and three small cries (public domain, credit in `assets/sfx/manifest.json`)", "v1", "../../assets/sfx", "audio-v1/new-sounds", None, ""),
]


def size(p):
    if p.name == "sfx": F = [p / x["file"] for k in ("grain_tick", "grain_pour", "water_pour", "clay_press", "brick", "baby_cry") for x in json.loads((p / "manifest.json").read_text(encoding="utf-8"))[k]]
    elif p.name == "raw": F = list(p.glob("*.png"))
    elif p.is_dir(): F = [f for f in p.rglob("*") if f.is_file()]
    else: F = [p]
    s = sum(f.stat().st_size for f in F); return (f"{len(F)} files, " if len(F) > 1 else "") + (f"{s / 1e6:,.0f} MB" if s >= 3e6 else f"{s / 1e6:.1f} MB" if s > 3e5 else f"{s / 1e3:.0f} KB")


def link(p):
    o = subprocess.run([sys.executable, "-I", "C:/Users/ash/.claude/tools/drive_link.py", p], capture_output=True, text=True, encoding="utf-8").stdout.strip().split("\t"); return o[1] if len(o) > 1 and o[1].startswith("https://") else None


out, missing = [], 0
for n, w, loc, ch, pub, art in R:
    a, b = link(CH + ch), link(PE + pub) if pub else None; missing += (a is None) + (pub is not None and b is None)
    d = (f"[open]({a})" if a else "NOT UPLOADED") + (f", [public copy]({b})" if b else ", public copy NOT UPLOADED" if pub else ""); f = (E / loc).resolve() if loc.startswith("..") else E / loc; shown = "assets/sfx/" if loc.startswith("..") else f"episodes/ep-012-city/{loc}"
    out.append(f"| {n} | {w} | {DAY} | `{shown}` | {size(f)} | {d} | channel Drive{', public copy in the personal Drive' if pub else ''} | {A.get(art, '-') if art else '-'} |")
D = E / "DELIVERABLES.md"; t = D.read_text(encoding="utf-8"); m = "| **Outline as a document to type in, with the pictures**"; old = t.index(m); s = t.index("|---|---|---|---|---|---|---|---|\n") + len("|---|---|---|---|---|---|---|---|\n"); assert s <= old
D.write_text(t[:s] + "\n".join(out) + "\n" + t[old:], encoding="utf-8"); print("\n".join(out)); print(len(out), "rows,", missing, "links missing")
