"""White Gold v9 review page: 43 shots, all cut from the v9 render (measured: every shot has a new picture, plays over another part of
the music, or starts at a new time, so no v8 clip is reused). Run from episodes/ep-003-guano:  python -X utf8 review/build_v9_page.py <Drive link of the full cut>"""
import difflib, json, pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
VIDEO, TOTAL, DRIVE = "out/ep-003-guano-v9.mp4", 638.53, sys.argv[1]
R = pathlib.Path("review"); V9 = R / "v9"
for d in ("clips", "posters"): (V9 / d).mkdir(parents=True, exist_ok=True)
SHOTS = """1a-1 0 The map zooms from England to Birmingham, 1795. A mob with torches and placards, the bakery on fire, bread prices climbing
1a-2 10.9 Malthus at his desk; his book opens on two pages, People and Food
1a-3 19.2 People double in a pyramid on the left; loaves add one at a time on the right
1a-4 35.4 The argument is crossed out; the globe turns from England to Peru's three white rocks; Default, 1876
1b-1 61.6 The three questions, then the five chapters
2a-1 85.27 Wheat pulls nitrogen (N) out of the soil and a cart takes it away
2a-2 93.3 Three fields: fallow, manure, clover
2b-1 104.5 Split screen: England and Wales in 1801 and in 1851, one figure per million, ×2
2b-2 115.6 Tired wheat; the newspaper story of the Waterloo bones; the bones go into a fertiliser sack
2b-3 127.27 Across the Atlantic to Peru's three white islands and the "snowy mountains" quote
3a-1 146.8 Peru's dry coast, the cold current and the anchoveta
3a-2 156.27 Cormorant, booby and pelican land and the heaps grow; anywhere else, rain washes them away
3a-3 172 On Peru's dry coast it piles up; the white peak fills with N for nitrogen; GUANO
3a-4 186.15 The heap beside a tall building; Andean farmers; guano against manure; nitrogen locked in the air
3a-5 207.43 A sample sails to Europe in 1802; thirty years pass with no buyer
3b-1 218.9 The 1840 lease and first cargo; the turnip trial; 200,000 tons in 1851
3b-2 240.3 More than 100 ships at anchor around the islands
3b-3 245.98 Peru's plan: state-owned guano, cash up front; the budget gauge climbs to ≈80%
3b-4 271.6 The agents' country house, Tyntesfield, and the rhyme
3b-5 282.3 Coins stream into Lima; a question mark over the pile
4a-1 289.37 Slavery ended, the tax on Indigenous people dropped, the slave owners paid off
4a-2 301.2 The state grows 8 to 10 times; imported luxuries; old claims; an oil emirate
4a-3 324 Pardo's sum: guano left ÷ shipped a year = 10–12 years; "This cannot be eternal"; something lasting
4b-1 341.4 Two London loans, over £30 million, pledged on the guano; the Andes railway stops partway
4b-2 357.7 The islands shrink; exports fall by more than a third
4c-1 365 Guano income goes on interest; President Pardo cuts spending and raises taxes; Default, 1876
4c-2 381 Centuries to pile up, about 30 years to dig out
4c-3 388.5 Buyers turn to nitrate from the Atacama; the war of 1879; Chile wins
5a-1 408.03 Crookes's warning in Bristol, 100 years after Malthus's book
5a-2 424.26 Wheat supply against demand until 1931; the nitrogen in the air
5b-1 444.2 Haber's machine, 1909: air in, ammonia out
5b-2 463.7 22 years to spare; Bosch's factory at Oppau, 1913
5b-3 476.4 Half of humanity fed by nitrogen from the air; people and food stay level
5b-4 489.2 Peru's heap beside an oil derrick, 60 years after Haber
6a-1 499.7 The North Sea, 1969: oil at Ekofisk
6a-2 509.36 Peru's heap and Norway's oil, side by side
6a-3 517.45 Norway spends the money as it comes in; the oil price collapses in 1986
6b-1 535.05 The 1990 law: oil money into a fund, invested only abroad
6b-2 541.75 Spend only the expected return, ≈3% a year; the fund at ≈$2.3 trillion
6b-3 559.35 Norway and Peru on the scales; one spends what it earns, the other mortgaged the rest
6c-1 581.3 The cost: an empty treasure chest and a heap scraped to bare stone
6c-2 589.57 1909: guards on the islands; the birds return; ≈8 cm a year
6c-3 609.07 Pardo's warning; the birds build the rocks back, a hand's width a year"""
rows = [l.split(" ", 2) for l in SHOTS.splitlines()]
# The narration line of a shot: every script sentence that starts inside it (word times from the v9 narration).
P, W = (json.loads(pathlib.Path(f"build_v9/audio/{f}.json").read_text(encoding="utf-8")) for f in ("timeline", "words"))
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
(R / "clips.v9.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")
def cut(c):
    s, d = c["start"], c["end"] - c["start"]; a, b = V9 / "clips" / f"{c['id']}.mp4", V9 / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(cut, clips))
notes = json.loads(pathlib.Path("final_v9/owner_notes_v8.json").read_text(encoding="utf-8")); ids = {c["id"] for c in clips}
assert all(n["status"] == "done" and n["reply"] and set(n["next"]) <= ids for n in notes)
data = {"title": "White Gold, cut v9", "drive": DRIVE, "total": TOTAL,
        "shots": [{"id": c["id"], "n": i + 1, "sec": c["beat"], "secTitle": "", "start": c["start"], "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["text"], "clip": f"v9/clips/{c['id']}.mp4", "poster": f"v9/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
        "collection": "notes-v9", "prev": "notes-v8", "prevNotes": notes}
h = (R / "index.html").read_text(encoding="utf-8")
line = next(l for l in h.splitlines() if l.startswith("const DATA = "))
h = h.replace(line, "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
h = re.sub(r"<title>.*?</title>", "<title>White Gold, cut v9 review</title>", h, count=1)
h, k = re.subn(r"review page for White Gold, cut v\d+\. Each of \d+ shots", f"review page for White Gold, cut v9. Each of {len(clips)} shots", h); assert k == 1, k
(R / "index.html").write_text(h, encoding="utf-8")
print(len(clips), "clips,", len(notes), "notes,", round(sum(f.stat().st_size for f in V9.rglob("*") if f.is_file()) / 1e6, 1), "MB")
