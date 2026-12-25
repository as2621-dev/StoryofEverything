"""White Gold v11 review page: v10's 43 shots moved to the v11 timeline, plus the five chapter cards. The music is new throughout, so every clip is cut again.
Run from episodes/ep-003-guano:  python -X utf8 review/build_v11_page.py <Drive link of the full cut>"""
import difflib, json, pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
VIDEO, TOTAL, DRIVE = "out/ep-003-guano-v11.mp4", 661.63, sys.argv[1]
R = pathlib.Path("review"); V11 = R / "v11"; J = lambda f: json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
for d in ("clips", "posters"): (V11 / d).mkdir(parents=True, exist_ok=True)
old, cards = J(R / "clips.v10.json"), J("build_v11/cards.json"); p10, p11 = ({s: c for c in J(f"build_v{n}/plan.json") for s in c["sections"]} for n in (10, 11))
KIND = {"1a-1": "The map zooms from England to Birmingham, 1795, with no chapter squares yet. A mob with torches and placards, the bakery on fire, bread prices climbing",
        "1b-1": "The three questions, then the five chapters; each square at the top appears as its chapter is named"}
NAME = {"c2": "The Hungry Soil", "c3": "The Mountain", "c4": "The Warning", "c5": "The Air", "c6": "The Other Treasure"}
rows, seen = [], set()
for c in old:
    a, b = p10[c["beat"]], p11[c["beat"]]; k = cards.get(b["id"]); s = c["start"] - a["start"] + b["start"] + (k["D"] / 30 if k else 0)
    if k and b["id"] not in seen:      # the card, then the chapter's first shot from the moment the card fades
        seen.add(b["id"]); rows.append([c["beat"] + "-0", round(b["start"], 2), f"Chapter card: Chapter {k['n']}, {NAME[b['id']]}"]); s = b["start"] + k["out"]
    rows.append([c["id"], round(s, 2), KIND.get(c["id"], c["kind"])])
# The narration line of a shot: every script sentence that starts inside it (word times from the v11 narration).
P, W = J("build_v11/audio/timeline.json"), J("build_v11/audio/words.json"); N = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); sent = []
for p in P:
    tk, ws, s0 = p["text"].split(), [w for w in W if p["start"] - .15 <= w["s"] < p["end"] + .1], 0
    at = {a + k: ws[b + k]["s"] for a, b, n in difflib.SequenceMatcher(None, [N(t) for t in tk], [N(w["w"]) for w in ws], autojunk=False).get_matching_blocks() for k in range(n)}
    for i, t in enumerate(tk):
        if re.search(r'[.!?]["”’\']?$', t) or i == len(tk) - 1:
            sent.append((p["start"] if s0 == 0 else next(at[j] for j in range(s0, i + 1) if j in at), " ".join(tk[s0:i + 1]))); s0 = i + 1
clips = [{"id": i, "start": s, "end": e, "text": " ".join(t for a, t in sent if s <= a < e), "beat": i[:2], "kind": kind} for (i, s, kind), e in zip(rows, [r[1] for r in rows[1:]] + [TOTAL])]
assert " ".join(c["text"] for c in clips) == " ".join(p["text"] for p in P) and all(c["text"] for c in clips), "a script line is missing or out of order"
for c in old:      # each old shot keeps its line
    n = next(x for x in clips if x["id"] == c["id"]); assert c["text"].replace("Start with the soil. ", "").replace("Some of it did", "Some of the money did") == n["text"], (c["id"], c["text"], n["text"])
(R / "clips.v11.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")
def cut(c):
    s, d = c["start"], c["end"] - c["start"]; a, b = V11 / "clips" / f"{c['id']}.mp4", V11 / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * (.85 if c['id'].endswith('-0') else .6), d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(cut, clips))
notes = J("final_v11/owner_notes_v10.json"); ids = {c["id"] for c in clips}
assert all(n["status"] == "done" and n["reply"] and set(n["next"]) <= ids for n in notes)
data = {"title": "White Gold, cut v11", "drive": DRIVE, "total": TOTAL,
        "shots": [{"id": c["id"], "n": i + 1, "sec": c["beat"], "secTitle": "", "start": c["start"], "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["text"], "clip": f"v11/clips/{c['id']}.mp4", "poster": f"v11/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
        "collection": "notes-v11", "prev": "notes-v10", "prevNotes": notes}
h = (R / "index.html").read_text(encoding="utf-8")
line = next(l for l in h.splitlines() if l.startswith("const DATA = "))
h = h.replace(line, "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", r"<\/") + ";")
h = re.sub(r"<title>.*?</title>", "<title>White Gold, cut v11 review</title>", h, count=1)
h, k = re.subn(r"review page for White Gold, cut v\d+\. Each of \d+ shots", f"review page for White Gold, cut v11. Each of {len(clips)} shots", h); assert k == 1, k
(R / "index.html").write_text(h, encoding="utf-8")
print(len(clips), "clips,", len(notes), "notes,", round(sum(f.stat().st_size for f in V11.rglob("*") if f.is_file()) / 1e6, 1), "MB")
