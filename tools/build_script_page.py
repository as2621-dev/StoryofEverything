#!/usr/bin/env python3
"""Render an episode's script_annotated.md as a reading page for the owner's script review.

  python tools/build_script_page.py episodes/ep-003-guano "White Gold" out.html [--note "..."]

Narration is the main text; [VISUAL] cues sit under each paragraph (toggle); [PAUSE] lines show as marks.
Timecodes are estimates at the section wpm (148) plus marked pauses and 0.8 s paragraph gaps.
"""
import html
import json
import pathlib
import re
import sys

ep = pathlib.Path(sys.argv[1]); title = sys.argv[2]; out = pathlib.Path(sys.argv[3])
note = sys.argv[sys.argv.index("--note") + 1] if "--note" in sys.argv else ""
src = (ep / "script_annotated.md").read_text(encoding="utf-8")
chapters = {}
cfg = ep / "episode.json"
if cfg.exists():
    for c in json.loads(cfg.read_text(encoding="utf-8"))["chapters"]:
        for s in c["sections"]:
            chapters[s] = c.get("title", c["id"])

WPM = 148
sections = []
for chunk in re.split(r"^## ", src[src.index("\n## ") + 1:], flags=re.M):
    if not chunk.strip():
        continue
    head, _, rest = chunk.partition("\n")
    sid, stitle = head.strip().split(" ", 1)
    cur = {"id": sid, "title": stitle, "items": []}
    sections.append(cur)
    for part in (p.strip() for p in re.split(r"\n\s*\n", rest)):
        part = part.strip()
        if part.startswith("[VISUAL"):
            cur["items"].append(("visual", part[1:-1].split(":", 1)[1].strip() if ":" in part else part))
        elif part.startswith("[PAUSE"):
            cur["items"].append(("pause", float(re.search(r"([\d.]+)", part).group(1))))
        elif part and not part.startswith("#"):
            cur["items"].append(("narr", part))

def fmt(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"

t, total_words, body = 0.0, 0, []
last_ch = None
for s in sections:
    ch = chapters.get(s["id"])
    if ch and ch != last_ch:
        body.append(f'<h2 class="chapter">{html.escape(ch)}</h2>')
        last_ch = ch
    body.append(f'<section class="sec"><header class="sec-head"><span class="sid">{s["id"]}</span>'
                f'<h3>{html.escape(s["title"])}</h3><span class="tc">{fmt(t)}</span></header>')
    pending = []
    for kind, val in s["items"]:
        if kind == "visual":
            pending.append(val)
        elif kind == "pause":
            body.append(f'<p class="pause">pause {val:g} s</p>')
            t += val
        else:
            words = len(val.split()); total_words += words
            cues = "".join(f'<li>{html.escape(v)}</li>' for v in pending); pending = []
            body.append(f'<div class="para"><span class="ptc">{fmt(t)}</span><p class="narr">{html.escape(val)}</p>'
                        + (f'<ul class="cues">{cues}</ul>' if cues else "") + "</div>")
            t += words / WPM * 60 + 0.8
    if pending:
        body.append('<ul class="cues tail">' + "".join(f'<li>{html.escape(v)}</li>' for v in pending) + "</ul>")
    body.append("</section>")

page = f"""<title>{html.escape(title)} Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&family=Libre+Franklin:wght@400;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: one reading column; narration in a book serif, visual cues as small ledger notes beneath each line. */
:root {{
  --bg: #f3f4ef; --paper: #fbfbf8; --ink: #17233a; --muted: #5d6676; --rule: #d9dccf; --gold: #9a7414; --sea: #20385e;
  --f-read: "Libre Caslon Text", Georgia, serif; --f-ui: "Libre Franklin", system-ui, sans-serif;
  --f-mono: "IBM Plex Mono", ui-monospace, monospace;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #0f1726; --paper: #152036; --ink: #e9ecf2; --muted: #9aa5b8; --rule: #2a3955; --gold: #d8b45a; --sea: #8fb0e0; color-scheme: dark }} }}
:root[data-theme="dark"] {{ --bg: #0f1726; --paper: #152036; --ink: #e9ecf2; --muted: #9aa5b8; --rule: #2a3955; --gold: #d8b45a; --sea: #8fb0e0; color-scheme: dark }}
body {{ background: var(--bg); color: var(--ink); font-family: var(--f-ui);
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 32px 64px; }}
main {{ max-width: 44rem; margin: 0 auto; display: grid; gap: 1.5rem; }}
.top {{ display: grid; gap: .6rem; }}
.eyebrow {{ font-family: var(--f-mono); font-size: .75rem; letter-spacing: .08em; text-transform: uppercase; color: var(--gold); }}
h1 {{ font-family: var(--f-read); font-size: clamp(2rem, 6vw, 3rem); margin: 0; text-wrap: balance; line-height: 1.1; }}
.lede {{ font-family: var(--f-read); font-style: italic; font-size: 1.15rem; color: var(--muted); margin: 0; }}
.stats {{ display: flex; flex-wrap: wrap; gap: .5rem 1.25rem; font-family: var(--f-mono); font-size: .8rem; color: var(--muted); font-variant-numeric: tabular-nums; }}
.stats b {{ color: var(--ink); font-weight: 500; }}
.note {{ background: var(--paper); border: 1px solid var(--rule); border-radius: 6px; padding: .9rem 1rem; font-size: .92rem; line-height: 1.55; }}
.toggle {{ display: flex; align-items: center; gap: .5rem; font-size: .9rem; color: var(--muted); }}
.toggle input:focus-visible {{ outline: 2px solid var(--gold); outline-offset: 2px; }}
h2.chapter {{ font-family: var(--f-mono); font-weight: 500; font-size: .85rem; letter-spacing: .14em; text-transform: uppercase;
  color: var(--sea); border-top: 2px solid var(--sea); padding-top: .6rem; margin: 1.5rem 0 0; }}
.sec {{ display: grid; gap: .9rem; }}
.sec-head {{ display: flex; align-items: baseline; gap: .7rem; }}
.sec-head h3 {{ font-family: var(--f-read); font-size: 1.35rem; margin: 0; flex: 1; min-width: 0; text-wrap: balance; }}
.sid, .tc, .ptc {{ font-family: var(--f-mono); font-size: .75rem; color: var(--muted); font-variant-numeric: tabular-nums; }}
.para {{ display: grid; grid-template-columns: 3rem minmax(0, 1fr); column-gap: .6rem; }}
.ptc {{ padding-top: .35rem; }}
.narr {{ font-family: var(--f-read); font-size: 1.12rem; line-height: 1.7; margin: 0; }}
.cues {{ grid-column: 2; margin: .5rem 0 0; padding: .55rem .8rem .55rem 1.6rem; border-left: 2px solid var(--gold);
  background: var(--paper); font-size: .82rem; line-height: 1.5; color: var(--muted); display: grid; gap: .35rem; }}
.cues.tail {{ margin-left: 3.6rem; }}
.pause {{ font-family: var(--f-mono); font-size: .72rem; letter-spacing: .1em; text-transform: uppercase; color: var(--gold);
  margin: 0 0 0 3.6rem; }}
body.hide-cues .cues {{ display: none; }}
@media (max-width: 480px) {{ .para {{ grid-template-columns: minmax(0, 1fr); }} .ptc {{ padding: 0; }} .cues, .cues.tail, .pause {{ grid-column: 1; margin-left: 0; }} }}
</style>
<main>
  <div class="top">
    <span class="eyebrow">Story of Everything · {html.escape(ep.name)} · script for review</span>
    <h1>{html.escape(title)}</h1>
    <p class="lede">What was piled on three pale rocks off Peru, and how did the treasure that helped the world's farms bankrupt the country that owned it?</p>
    <div class="stats"><span><b>{total_words:,}</b> words</span><span>about <b>{fmt(t)}</b></span><span>estimate at {WPM} wpm with pauses</span></div>
  </div>
  {f'<div class="note">{note}</div>' if note else ''}
  <label class="toggle"><input type="checkbox" id="showcues" checked> Show visual cues</label>
  {''.join(body)}
</main>
<script>
const cb = document.getElementById("showcues");
try {{ if (localStorage.getItem("cues") === "0") cb.checked = false; }} catch (e) {{}}
const apply = () => {{ document.body.classList.toggle("hide-cues", !cb.checked); try {{ localStorage.setItem("cues", cb.checked ? "1" : "0"); }} catch (e) {{}} }};
cb.addEventListener("change", apply); apply();
</script>
"""
out.write_text(page, encoding="utf-8")
print(f"{out}: {len(sections)} sections, {total_words} words, ~{fmt(t)}")
