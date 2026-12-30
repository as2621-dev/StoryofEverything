#!/usr/bin/env python3
"""Render an episode's script_annotated.md as a reading page for the owner's script review.

  python tools/build_script_page.py episodes/ep-003-guano "White Gold" out.html --lede "The film's question" [--note "..."] [--collection notes-v1]

Narration is the main text; [VISUAL] cues sit under each paragraph (toggle); [PAUSE] lines show as marks.
Under each section is a note box; notes are saved in the artifact's db (declare the capability {db: {}} after publishing).
Timecodes are estimates: 165 words a minute, marked pauses and 0.8 s paragraph gaps (within 3% of ep-004 and ep-006).
"""
import html
import json
import pathlib
import re
import sys

ep = pathlib.Path(sys.argv[1]); title = sys.argv[2]; out = pathlib.Path(sys.argv[3])
def option(name, default=""):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default

note, lede, collection = option("--note"), option("--lede"), option("--collection", "notes-v1")
src = (ep / "script_annotated.md").read_text(encoding="utf-8")
chapters = {}
cfg = ep / "episode.json"
if cfg.exists():
    for c in json.loads(cfg.read_text(encoding="utf-8"))["chapters"]:
        for s in c["sections"]:
            chapters[s] = c.get("title", c["id"])

WPM = 165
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
    body.append(f'<label class="own" for="n-{s["id"]}">Your note on {s["id"]}<textarea id="n-{s["id"]}" data-id="{s["id"]}" rows="3"></textarea>'
                f'<span class="said" role="status"></span></label></section>')

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(title)} Script</title>
<meta name="claude:search" content="Script of the film “{html.escape(title)}” for review: the whole narration by chapter, with the pictures planned for each line and a note box under every section. One reading column in a book typeface.">
<meta name="viewport" content="width=device-width, initial-scale=1">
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
.own {{ display: grid; gap: .35rem; margin-left: 3.6rem; font-size: .82rem; color: var(--muted); }}
.own textarea {{ font: inherit; font-size: 1rem; line-height: 1.5; color: var(--ink); background: var(--paper); border: 1px solid var(--rule);
  border-radius: 6px; padding: .6rem .75rem; resize: vertical; width: 100%; box-sizing: border-box; }}
.own textarea:focus-visible {{ outline: 2px solid var(--gold); outline-offset: 1px; }}
.said {{ min-height: 1.2em; }}
@media (max-width: 480px) {{ .para {{ grid-template-columns: minmax(0, 1fr); }} .ptc {{ padding: 0; }} .cues, .cues.tail, .pause {{ grid-column: 1; margin-left: 0; }} .own {{ margin-left: 0; }} }}
</style>
</head>
<body>
<main>
  <div class="top">
    <span class="eyebrow">Story of Everything · {html.escape(ep.name)} · script for review</span>
    <h1>{html.escape(title)}</h1>
    {f'<p class="lede">{html.escape(lede)}</p>' if lede else ''}
    <div class="stats"><span><b>{total_words:,}</b> words</span><span>about <b>{fmt(t)}</b></span><span>length is an estimate</span></div>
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

// notes: one document per section in the artifact's db
const boxes = [...document.querySelectorAll("textarea[data-id]")], timer = {{}}, touched = {{}}, busy = {{}};
const say = (b, text) => b.parentElement.querySelector(".said").textContent = text;
const OFF = "Not saved here. Please paste your note in the chat.";
let db = null, state = "waiting";
async function save(b) {{
  clearTimeout(timer[b.id]);
  if (state !== "ready") return say(b, state === "off" ? OFF : "Waiting to save…");
  if (busy[b.id]) return;  // the running save looks again when it is done
  const note = b.value.trim();
  busy[b.id] = true; say(b, "Saving…");
  try {{ await db.collection("{collection}").doc(b.dataset.id).set({{ note, at: new Date().toISOString() }}); }}
  catch {{ busy[b.id] = false; return say(b, OFF); }}
  busy[b.id] = false;
  if (b.value.trim() !== note) return save(b);
  touched[b.id] = false; say(b, "Saved");
}}
for (const b of boxes) b.addEventListener("input", () => {{ touched[b.id] = true; clearTimeout(timer[b.id]); timer[b.id] = setTimeout(() => save(b), 900); }});
const off = () => {{ if (state === "ready") return; state = "off"; boxes.filter(b => touched[b.id]).forEach(b => say(b, OFF)); }};
(async () => {{
  try {{ db = window.claude ? await window.claude.use("db") : null; }} catch {{ db = null; }}
  if (!db) return off();
  const t = setTimeout(off, 15000);
  db.collection("{collection}").onSnapshot(snap => {{
    clearTimeout(t);
    for (const d of snap.docs) {{ const b = boxes.find(x => x.dataset.id === d.id); if (b && !touched[b.id] && document.activeElement !== b) b.value = d.data().note || ""; }}
    if (state !== "ready" && !snap.metadata?.fromCache) {{ state = "ready"; boxes.filter(b => touched[b.id]).forEach(save); }}
  }}, () => {{ clearTimeout(t); off(); }});
}})();
</script>
</body>
</html>
"""
out.write_text(page, encoding="utf-8")
print(f"{out}: {len(sections)} sections, {total_words} words, ~{fmt(t)}")
