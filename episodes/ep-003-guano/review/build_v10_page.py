"""White Gold v10 review page: 43 shots, all cut from the v10 render (new narration, so every shot is new; no v9 clip is reused).
Run from episodes/ep-003-guano:  python -X utf8 review/build_v10_page.py <Drive link of the full cut>"""
import difflib, json, pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
VIDEO, TOTAL, DRIVE = "out/ep-003-guano-v10.mp4", 648.13, sys.argv[1]
R = pathlib.Path("review"); V10 = R / "v10"
for d in ("clips", "posters"): (V10 / d).mkdir(parents=True, exist_ok=True)
SHOTS = """1a-1 0 The map zooms from England to Birmingham, 1795. A mob with torches and placards, the bakery on fire, bread prices climbing
1a-2 12.19 Malthus at his desk; his book opens on two pages, People and Food
1a-3 20.49 People double in a pyramid on the left; loaves add one at a time on the right
1a-4 37.08 The argument is crossed out; the globe turns from England to Peru's three white rocks; Default, 1876
1b-1 63.36 The three questions, then the five chapters
2a-1 88.77 Wheat pulls nitrogen (N) out of the soil and a cart takes it away
2a-2 96.82 Three fields: fallow, manure, clover
2b-1 107.48 Split screen: England and Wales in 1801 and in 1851, one figure per million, ×2
2b-2 119.74 Tired wheat; the newspaper story of the Waterloo bones; the bones go into a fertiliser sack
2b-3 130.89 Across the Atlantic to Peru's three white islands and the "snowy mountains" quote
3a-1 151.37 Peru's dry coast, the cold current and the anchoveta
3a-2 161.5 Cormorant, booby and pelican land and the heaps grow; anywhere else, rain washes them away
3a-3 178.33 On Peru's dry coast it piles up; the white peak fills with N for nitrogen; GUANO
3a-4 192.87 The heap beside a tall building; Andean farmers; guano against manure
3a-5 209.65 A sample sails to Europe in 1802; thirty years pass with no buyer
3b-1 221.62 The 1840 lease and first cargo; the turnip trial; 200,000 tons in 1851
3b-2 244.42 More than 100 ships at anchor around the islands
3b-3 250.49 Peru's plan: state-owned guano, cash up front; the budget gauge climbs to ≈80%
3b-4 277.93 The agents' country house, Tyntesfield, and the rhyme
3b-5 289.89 Coins stream into Lima; a question mark over the pile
4a-1 297.6 Slavery ended, the tax on Indigenous people dropped, the slave owners paid off
4a-2 310.11 The state grows 8 to 10 times; imported luxuries; old claims; an oil emirate
4a-3 332.03 Pardo's sum: guano left ÷ shipped a year = 10–12 years; "This cannot be eternal"; something lasting
4b-1 348.9 Two London loans, over £30 million, pledged on the guano; the Andes railway stops partway
4b-2 364.46 The islands shrink; exports fall by more than a third
4c-1 371.46 Guano income goes on interest; President Pardo cuts spending and raises taxes; Default, 1876
4c-2 386.75 Centuries to pile up, about 30 years to dig out
4c-3 393.12 Buyers turn to nitrate from the Atacama; the war of 1879; Chile wins
5a-1 412.33 Crookes's warning in Bristol, 100 years after Malthus's book
5a-2 427.4 Wheat supply against demand until 1931; the air is almost four fifths nitrogen, but most crops cannot use it
5b-1 451.37 Haber's machine, 1909: air in, ammonia out
5b-2 469.78 22 years to spare; Bosch's factory at Oppau, 1913
5b-3 482.85 Half of humanity fed by nitrogen from the air; people and food stay level
5b-4 496.42 Peru's heap beside an oil derrick, 60 years after Haber
6a-1 506.53 The North Sea, 1969: oil at Ekofisk
6a-2 517.05 Peru's heap and Norway's oil, side by side
6a-3 525.33 Norway spends the money as it comes in; the oil price collapses in 1986
6b-1 543.31 The 1990 law: oil money into a fund, invested only abroad
6b-2 550.47 Spend only the expected return, ≈3% a year; the fund at ≈$2.3 trillion
6b-3 569.5 Norway and Peru on the scales; one spends what it earns, the other mortgaged the rest
6c-1 592.57 The cost: an empty treasure chest and a heap scraped to bare stone
6c-2 600.83 1909: guards on the islands; the birds return; ≈8 cm a year
6c-3 618.3 Pardo's warning; the birds build the rocks back, a hand's width a year"""
rows = [l.split(" ", 2) for l in SHOTS.splitlines()]
# The narration line of a shot: every script sentence that starts inside it (word times from the v10 narration).
P, W = (json.loads(pathlib.Path(f"build_v10/audio/{f}.json").read_text(encoding="utf-8")) for f in ("timeline", "words"))
N = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
sent = []
for p in P:
    tk, ws, s0 = p["text"].split(), [w for w in W if p["start"] - .15 <= w["s"] < p["end"] + .1], 0
    at = {a + k: ws[b + k]["s"] for a, b, n in difflib.SequenceMatcher(None, [N(t) for t in tk], [N(w["w"]) for w in ws], autojunk=False).get_matching_blocks() for k in range(n)}
    for i, t in enumerate(tk):
        if re.search(r'[.!?]["”’\']?$', t) or i == len(tk) - 1:
            sent.append((p["start"] if s0 == 0 else next(at[j] for j in range(s0, i + 1) if j in at), " ".join(tk[s0:i + 1]))); s0 = i + 1
clips = []
for (i, s, kind), nxt in zip(rows, [float(r[1]) for r in rows[1:]] + [TOTAL]):
    clips.append({"id": i, "start": float(s), "end": nxt, "text": " ".join(t for a, t in sent if float(s) <= a < nxt), "beat": i[:2], "kind": kind})
assert " ".join(c["text"] for c in clips) == " ".join(p["text"] for p in P) and all(c["text"] for c in clips), "a script line is missing or out of order"
(R / "clips.v10.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")
def cut(c):
    s, d = c["start"], c["end"] - c["start"]; a, b = V10 / "clips" / f"{c['id']}.mp4", V10 / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(cut, clips))
notes = json.loads(pathlib.Path("final_v10/owner_notes_v9.json").read_text(encoding="utf-8")); ids = {c["id"] for c in clips}
assert all(n["status"] == "done" and n["reply"] and set(n["next"]) <= ids for n in notes)
data = {"title": "White Gold, cut v10", "drive": DRIVE, "total": TOTAL,
        "shots": [{"id": c["id"], "n": i + 1, "sec": c["beat"], "secTitle": "", "start": c["start"], "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["text"], "clip": f"v10/clips/{c['id']}.mp4", "poster": f"v10/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
        "collection": "notes-v10", "prev": "notes-v9", "prevNotes": notes}
h = (R / "index.html").read_text(encoding="utf-8")
line = next(l for l in h.splitlines() if l.startswith("const DATA = "))
h = h.replace(line, "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
h = re.sub(r"<title>.*?</title>", "<title>White Gold, cut v10 review</title>", h, count=1)
h, k = re.subn(r"review page for White Gold, cut v\d+\. Each of \d+ shots", f"review page for White Gold, cut v10. Each of {len(clips)} shots", h); assert k == 1, k
(R / "index.html").write_text(h, encoding="utf-8")
print(len(clips), "clips,", len(notes), "notes,", round(sum(f.stat().st_size for f in V10.rglob("*") if f.is_file()) / 1e6, 1), "MB")
