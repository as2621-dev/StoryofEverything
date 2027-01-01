"""Prints the text for the Claude document, from the same words as the page:
python document_text.py [table opening baby seed roof clay bread end spares decided title]"""
import html, re, sys
from words import CH, DECIDED, SPARES, STEPS, TITLE
sys.stdout.reconfigure(encoding="utf-8")
def md(s):
    s = re.sub(r"</?(i|em)>", "*", s); s = re.sub(r"</?b>", "**", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s)).replace(" ", " ")
    return re.sub(r"^(\d+)\. ", r"\1\. ", s)
clock = lambda s: f"{s // 60}:{s % 60:02d}"
NOTES = "**Your notes:**"
t = 0
for c in CH:
    n = sum(len(p.split()) for p in c["text"]); c["a"] = t; t += 5 * round(n / 140 * 60 / 5); c["b"] = t
part = {}
part["table"] = "## The five chapters, side by side\n\nEach one is a reason why more people could live together. And each one brings the next problem.\n\n| Chapter | Where and when | The question | What happens | The girl counts for |\n| --- | --- | --- | --- | --- |\n" + "\n".join(
    f"| {i} {md(s['h'])} | {md(s['when'])} | {md(s['q'])} | {md(s['text'])} | {md(re.sub('^She counts for ', '', re.sub('<[^>]+>', '', s['far'])))} |" for i, s in enumerate(STEPS, 1))
by = {s["id"]: (i, s) for i, s in enumerate(STEPS, 1)}
for c in CH:
    if c["id"] in by:
        i, s = by[c["id"]]; head = f"{i} {md(s['h'])} ({clock(c['a'])} to {clock(c['b'])})"
    else:
        head = {"opening": "The opening", "end": "The end: tonight, and Mars"}[c["id"]] + f" ({clock(c['a'])} to {clock(c['b'])})"
    part[c["id"]] = f"## {head}\n\n" + "\n\n".join(md(p) for p in c["text"]) + ("\n\n**What it gave us:** " + md(c["good"]) if "good" in c else "") + ("\n\n**On screen:** " + md(c["shot"]) if "shot" in c else "") + "\n\n" + NOTES
part["spares"] = "## Other chapters you could swap in\n\n" + "\n".join(f"- **{md(s['h'])}** ({md(s['when'])}). {md(s['text'])} {md(s['swap'])}" for s in SPARES) + "\n\n" + NOTES
part["decided"] = "## What I decided, and why\n\n" + "\n".join(f"- **{md(h)}.** {md(p)}" for h, p in DECIDED)
part["title"] = md(TITLE)
for k in sys.argv[1:] or part:
    print(f"<<<{k}>>>\n{part[k]}\n")
