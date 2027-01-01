"""Builds episodes/ep-012-city/outline.html, one file with the pictures inside.
Words: words.py. Pictures: ../art/raw/*.png (made by ../art/gen.py), kept small in ../art/web/. The page around them: outline_template.html.
Links and what to find on them: sources.json. Afterwards: make_pdf.js (PDF) and make_docx.py (Word file).
python build_outline.py [--draft]    --draft shows a grey box where a picture is still missing, otherwise that is an error"""
import base64
import html
import json
import math
import pathlib
import random
import re
import subprocess
import sys

from words import AGES, ASK, CH, DECIDED, GROW, HEAD, HEAPS, LEDE, NEW, SPARES, TITLE, VIEWS

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "outline.html"
RAW, WEB = HERE.parent / "art/raw", HERE.parent / "art/web"
DRAFT = "--draft" in sys.argv

# what is on each picture, for people who can't see it
ALT = {
    "camp": "Evening at a lake. The girl with the red band sits by a campfire with her family. Behind them stand round huts made of branches.",
    "tokyo": "The girl stands at a tall window high above Tokyo. Houses and towers fill the land up to the horizon.",
    "baby": "Early morning in front of a hut. A mother holds her baby, wrapped in soft hide. The girl and the family look at it.",
    "village": "The girl stands on a hill between stalks of wild wheat. Below her lies a village of round stone houses by a lake.",
    "uruk": "The girl stands on the stairs of a temple. A man beside her writes on a clay tablet. Below lie the houses and canals of Uruk.",
    "mohenjo-street": "A street of brick houses in Mohenjo-daro. A water channel with brick lids runs along the houses, with a well and an ox cart. The girl holds a small clay cart.",
    "mohenjo-view": "The girl looks from a high terrace over straight streets and brick houses to the river. Right below her is a big bath.",
    "vijaya-market": "A crowded market in Vijayanagara. The girl squeezes between oxen with heavy sacks. Around her are fruit, cloth and baskets of roses.",
    "vijaya-view": "The girl stands on a boulder and points over a huge city between rocky hills. A visitor from Portugal beside her writes in a small book.",
    "ny-street": "A street in New York in 1908, full of people and pushcarts, with laundry overhead and a train on a bridge. The girl carries a loaf of bread.",
    "ny-view": "The girl looks down from the tallest building in New York. Below lie roofs with water tanks, the river with ships and the Brooklyn Bridge.",
    "heap": "Three grains of wheat, and beside them a big heap of 8,200 grains.",
    "mars": "Evening in a round house on Mars. The girl sits by a warm lamp with her family. Outside the big window are red hills.",
    "lineup": "The same girl eight times in a row, always with the red band in her hair, each time in the clothes of another age.",
}


def pic(name, wide=1344):
    if name == "heap":  # drawn here, grain by grain
        few, many = (f'<div>{grains(VIEWS[k])}<p><b>{b}</b><br>{when}</p></div>' for k, b, when in ((0, "3 grains", "by the fire"), (-1, "8,200 grains", "today")))
        return f'<div class="loaf" role="img" aria-label="{ALT[name]}">{few}{many}</div>'
    src, jpg = RAW / f"{name}.png", WEB / f"{name}-{wide}.jpg"
    if not src.exists():
        assert DRAFT, f"picture missing: {name}"
        return f'<div class="missing">{name}</div>'
    if not jpg.exists() or jpg.stat().st_mtime < src.stat().st_mtime:
        WEB.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", f"scale={wide}:-2:flags=lanczos", "-q:v", "3", str(jpg)], check=True)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(jpg.read_bytes()).decode()}" alt="{html.escape(ALT[name])}">'


# ---- the heaps: every grain is drawn, and every heap has the same scale
DX, DY = 4.0, 2.5


def heap(sure, maybe=0):
    """A heap of `sure` grains and, on top of them and paler, `maybe` more (books disagree)."""
    n = sure + maybe
    high = math.sqrt(n * DX * DY / (1.7 * 2 / 3))
    wide = 1.7 * high
    if n < 5:
        pts = [((k - (n - 1) / 2) * 6, 0) for k in range(n)]
        wide, high = n * 6, 3
    else:
        rows, cols = int(high / DY) + 4, int(wide / DX) + 4
        grid = [((k + (r % 2) / 2) * DX, r * DY) for r in range(rows) for k in range(-cols, cols + 1)]
        pts = sorted(grid, key=lambda p: (p[1] / high + (2 * p[0] / wide) ** 2, p))[:n]
    rnd, tone = random.Random(12), {}
    for i, (x, y) in enumerate(pts):
        c = "h" if i >= sure else rnd.choice("abc")
        tone.setdefault(c, []).append(f"M{x - .8 + rnd.uniform(-.3, .3):.1f} {-y + rnd.uniform(-.2, .2):.1f}l1.7 {rnd.uniform(-.5, .5):.1f}")
    w, h = wide + 12, high + 6
    return (f'<svg class="heap" viewBox="{-w / 2:.1f} {-h + 2.5:.1f} {w:.1f} {h:.1f}" style="--w:{w:.1f}" aria-hidden="true">'
            + "".join(f'<path class="g{c}" d="{"".join(d)}"/>' for c, d in sorted(tone.items())) + "</svg>")


grains = lambda v: heap(*((v["earth"][0], v["earth"][1] - v["earth"][0]) if isinstance(v["earth"], tuple) else (v["earth"],)))


def people(e):
    if isinstance(e, tuple):
        return f"{e[0]} to {e[1]} million people"
    return f"about {e} million people" if e < 1000 else f"about {e / 1000:.1f} billion people"


# ---- the times come from the number of words: 140 a minute, in steps of 5 seconds
t = 0
for c in CH:
    c["words"] = sum(len(p.split()) for p in c["text"])
    c["a"] = t
    t += 5 * round(c["words"] / 140 * 60 / 5)
    c["b"] = t
clock = lambda s: f"{s // 60}:{s % 60:02d}"

note = lambda i, about: f'<label class="own" for="n-{i}">Your note on {about}<textarea id="n-{i}" data-id="{i}" rows="3"></textarea><span class="said" role="status"></span></label>'
view = {v["id"]: (v, h) for v, h in zip(VIEWS, HEAPS, strict=True)}
CARD = {"baby": "camp", "seed": "village", "list": "uruk", "brick": "mohenjo-view", "bread": "vijaya-view", "bread-2": "ny-view"}


def card(key):
    v, (when, amount) = view[CARD[key]]
    return f'<div class="earth">{grains(v)}<p><b>The whole Earth: {amount}</b><br>{people(v["earth"])}</p></div>'


sheets = []
for nr, c in enumerate(CH):
    first = [p[2] for p in c["pics"]] + [len(c["text"])]
    rows = [(p, c["text"][first[k]:first[k + 1]]) for k, p in enumerate(c["pics"])]
    assert first[0] == 0 and sum(len(r[1]) for r in rows) == len(c["text"]), c["id"]
    for part in range(0, len(rows), 2):
        key = c["id"] + ("-2" if part else "")
        mine, one = rows[part:part + 2], len(rows) == 1
        body = ""
        for k, ((name, under, _), text) in enumerate(mine):
            extra = card(key) if key in CARD and k == len(mine) - 1 else ""
            body += (f'<div class="row{" one" if one else ""}"><figure>{pic(name)}<figcaption>{under}</figcaption>{extra if one else ""}</figure>'
                     f'<div class="say">{"".join(f"<p>{p}</p>" for p in text)}{"" if one else extra}</div></div>')
        n = f'<i class="n">{nr}</i>' if "q" in c and c["id"] != "end" else ""
        head = c["h"] + (", second half" if part else "")
        ask = f'<p class="q">{c["q"]}</p>' if "q" in c and not part else ""
        last = part + 2 >= len(rows)
        sheets.append(f'<section class="sheet ch" id="{key}"><div class="in"><header><h2>{n}{head}</h2>{ask}<p class="when">{c["when"]} · {clock(c["a"])} to {clock(c["b"])}</p></header>'
                      f'{body}{note(c["id"], "the opening" if c["id"] == "opening" else "the end" if c["id"] == "end" else "this chapter") if last else ""}</div></section>')

SRC = json.loads((HERE / "sources.json").read_text("utf-8"))
assert all(l["url"].startswith("https://") for g in SRC for l in g["links"])
group = lambda g: f'<div><h3>{g["part"]}</h3><ul>{"".join(f"<li><a href={chr(34)}{html.escape(l.get("show", l["url"]))}{chr(34)}>{html.escape(l["name"])}</a></li>" for l in g["links"])}</ul></div>'
found = sum(len(l["find"]) for g in SRC for l in g["links"])
page = (HERE / "outline_template.html").read_text("utf-8")
for k, v in {
    "HEAD": HEAD, "LEDE": LEDE, "TITLE": TITLE,
    "NEW": "".join(f'<li{"" if p else " class=plain"}>{pic(p, 640) if p else ""}<h3>{h}</h3><p>{x}</p></li>' for p, h, x in NEW),
    "GROW1": GROW[0], "GROW2": GROW[1],
    "VIEWS": "".join(f'<li>{pic(v["id"], 640)}<h3>{v["at"]}</h3><p>{v["when"]}. {v["stand"]}</p><p><b>{v["here"]}</b> people here</p></li>' for v in VIEWS),
    "HEAPS": "".join(f'<li>{grains(v)}<p><b>{amount}</b><span>{when}</span><span>{people(v["earth"])}</span></p></li>' for v, (when, amount) in view.values()),
    "LINEUP": pic("lineup"), "AGES": "".join(f"<li>{a}</li>" for a in AGES),
    "GLANCE": "".join(f'<li><b>{c["h"]}</b><span>{clock(c["a"])}</span><p>{c.get("q") or ("How did we get from her fire to this city?" if c["id"] == "opening" else "What comes next?")}</p></li>' for c in CH),
    "CHAPTERS": "\n".join(sheets),
    "ASK": "".join(f"<li><p>{a}</p></li>" for a in ASK),
    "SPARES": "".join(f'<div><h3>{h}</h3><p class="when">{w}</p><p>{x}</p></div>' for h, w, x in SPARES), "NOTE_SPARES": note("spares", "these chapters"),
    "DECIDED": "".join(f"<div><h3>{h}</h3><p>{x}</p></div>" for h, x in DECIDED),
    "SOURCES": "".join(map(group, SRC)),
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 30 December 2026. Two more are PDF files, and I looked those up by hand: the United Nations report with the size of today’s cities, and the text about Uruk. The grains and the bread, the bathtubs, the babies born during the film, the twelve people with sickles and half a football field are my own sums.",
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, page[page.index("{{"):][:60]
# a name with a hyphen stays on one line
head, body = page.split("<body>")
page = head + "<body>" + re.sub(r"(>[^<]*)", lambda m: m[0].replace("Mohenjo-daro", '<span class="nb">Mohenjo-daro</span>'), body)
OUT.write_text(page, encoding="utf-8", newline="\n")
print(OUT, f"{len(page) / 1e6:.1f} MB; words", sum(c["words"] for c in CH), "; length", clock(t), "; facts", found, "; pictures missing:", [n for n in ALT if n != "heap" and not (RAW / f"{n}.png").exists()])
