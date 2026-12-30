"""The script page of version 5: the whole narration, the eight new test scenes at their places (clip left, note box right, Revised / Original), and the answer to every note on cut v1, folded under the scene or part it belongs to.
python -X utf8 review/build_script_v5_page.py   (from the episode folder; run cut_script_v5_media.py and make_answers_v5.py first)
Reads script_annotated.md, script.v4.md, review/notes-v1.answers.json, review/script-v5/clips.json; writes review/script-v5/index.html. Notes are saved in the artifact's db, collection notes-v5."""
import difflib, html, json, pathlib, re

R = pathlib.Path(__file__).resolve().parent; E = R.parent; O = R / "script-v5"
rd = lambda p: p.read_text(encoding="utf-8"); e = lambda s: html.escape(s, quote=True); fmt = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
WPM, GAP, NOTES = 165, .8, "notes-v5"; DRIVE = "https://drive.google.com/drive/folders/1o6TsVsMlcEUY9SR2bcnBxVp1PtplVJnR"  # this sum gave 17:01 for v4, and the film came out at 17:01
CHAPTER = {s: c["title"] for c in json.loads(rd(E / "episode.json"))["chapters"] for s in c["sections"]}
answers = json.loads(rd(R / "notes-v1.answers.json")); clips = json.loads(rd(O / "clips.json"))
# clip number -> title, the paragraph it stands under
CLIP = {1: ("The channel intro, and what atoms do", "intro"), 2: ("The staircase", "0b-3"), 3: ("Men and horses on the pond", "1a-3"), 4: ("The ice house", "1a-4"), 5: ("The ice shrinks on the voyage", "1a-7"),
        6: ("The horse and the ice cutter", "1b-1"), 7: ("Waiting for the winter", "1b-6"), 8: ("The closing card", "6c-1")}
STATE = {"done": "Changed", "voice": "Words changed, picture comes with the voice", "kept": "Left as it is"}

def paragraphs(f):
    """[(section id, title, [(kind, text)])]"""
    s = rd(f); out = []
    for chunk in re.split(r"^## ", s[s.index("## 0a"):], flags=re.M)[1:]:
        head, _, rest = chunk.partition("\n"); sid, title = head.strip().split(" ", 1); items = []
        for b in (b.strip() for b in re.split(r"\n\s*\n", rest)):
            if b.startswith("[VISUAL: "): items.append(("visual", b[9:-1]))
            elif b.startswith("[PAUSE "): items.append(("pause", float(b[7:-2])))
            elif b: items.append(("narr", b))
        out.append((sid, title, items))
    return out

V4 = [t for _, _, it in paragraphs(E / "script.v4.md") for k, t in it if k == "narr"]
def tag(p):
    if p in V4: return ""
    return "changed" if max(difflib.SequenceMatcher(None, p.split(), q.split()).ratio() for q in V4) >= .5 else "new"

def fold(notes):
    """last round's notes, closed by default: you said / what changed"""
    if not notes: return ""
    n = {k: sum(a["state"] == k for a in notes) for k in STATE}; N = len(notes)
    if n["done"] == N: tail = "changed" if N == 1 else "all changed"
    else: tail = ", ".join(x for x in (f"{n['done']} changed" if n["done"] else "", (f"{n['voice']} wait{'s' if n['voice'] == 1 else ''} for the new voice") if n["voice"] else "", f"{n['kept']} left as it is" if n["kept"] else "") if x)
    rows = "".join(f'<li><span class="at">{fmt(a["at"])}</span><div><p class="said-by"><b>You said</b> {e(" ".join(a["said"].split()))}</p><p class="did"><b>What changed</b> {e(a["reply"])} <span class="chip {a["state"]}">{STATE[a["state"]]}</span></p></div></li>' for a in notes)
    return f'<details class="last"><summary>Last round: {N} note{"s" if N > 1 else ""} · {tail}</summary><ul>{rows}</ul></details>'

def box(i, label, rows=4): return f'<label class="own" for="n-{i}"><span>{e(label)}</span><textarea id="n-{i}" data-id="{i}" rows="{rows}"></textarea><span class="saved" role="status"></span></label>'

def clip(n):
    c, (title, _) = clips[n - 1], CLIP[n]; f = c["name"]
    return (f'<article class="clip" id="clip-{n}"><header><h4><span class="no">Clip {n}</span> {e(title)}</h4><span class="tc">{fmt(c["seconds"] + .5)}</span>'
            f'<div class="sw" role="group" aria-label="Version of clip {n}"><button type="button" data-v="new" aria-pressed="true">Revised</button><button type="button" data-v="old" aria-pressed="false">Original</button></div></header>'
            f'<div class="film"><video controls playsinline preload="none" poster="posters/{f}.webp" src="clips/{f}.mp4" data-new="clips/{f}.mp4" data-old="clips/{f}-original.mp4" aria-label="Clip {n}: {e(title)}"></video><p class="line" aria-hidden="true"></p></div>'
            f'{box(f"clip-{n}", f"Your note on clip {n}", 7)}{fold([a for a in answers if a["clip"] == n])}</article>')

secs, body, t, words, last, count = paragraphs(E / "script_annotated.md"), [], 0.0, 0, None, {"": 0, "new": 0, "changed": 0}
at = {place: n for n, (_, place) in CLIP.items()}
for sid, title, items in secs:
    if CHAPTER[sid] != last: last = CHAPTER[sid]; body.append(f'<h2 class="chapter">{e(last)}</h2>')
    body.append(f'<section class="sec" id="part-{sid}"><header class="sec-head"><span class="sid">{sid}</span><h3>{e(title)}</h3><span class="tc">{fmt(t)}</span></header>'); k = 0; cue = None
    for kind, x in items:
        if kind == "visual": cue = x
        elif kind == "pause":
            if cue: body.append(f'<div class="para"><span class="ptc">{fmt(t)}<b class="tag new">new</b></span><p class="silent">The channel intro. Nobody speaks.</p><ul class="cues"><li>{e(cue)}</li></ul></div>' + clip(at["intro"])); cue = None
            else: body.append(f'<p class="pause">pause {x:g} s</p>')
            t += x
        else:
            k += 1; g = tag(x); count[g] += 1; words += len(x.split())
            body.append(f'<div class="para"><span class="ptc">{fmt(t)}{f"<b class=tag>{g}</b>".replace("class=tag", chr(34).join(("class=", f"tag {g}", ""))) if g else ""}</span><p class="narr">{e(x)}</p><ul class="cues"><li>{e(cue)}</li></ul></div>'); cue = None
            t += len(x.split()) / WPM * 60 + GAP
            if f"{sid}-{k}" in at: body.append(clip(at[f"{sid}-{k}"]))
    body.append(fold([a for a in answers if a["sec"] == sid and a["clip"] is None]) + box(sid, f"Your note on {sid}") + "</section>")
total = sum(c["seconds"] for c in clips)
gallery = "".join(f'<li><a href="#clip-{n}"><img src="posters/{clips[n - 1]["name"]}.webp" alt="" width="1000" height="562"><span><b>{n}</b> {e(CLIP[n][0])}</span></a></li>' for n in CLIP)

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Nothing in the Known Universe Is Colder Than This Box Script</title>
<meta name="claude:search" content="Version 5 of the script of the film “Nothing in the Known Universe Is Colder Than This Box” for review: the whole narration by chapter, eight new animated scenes to watch with Revised and Original buttons, the answer to every note of the last round, and a note box beside each scene and under each part. One reading column in a book typeface.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&family=Libre+Franklin:wght@400;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: one reading column; the scenes break out of it, film on the left, note box on the right. */
:root {{
  --bg: #f3f4ef; --paper: #fbfbf8; --ink: #17233a; --muted: #5d6676; --rule: #d9dccf; --gold: #8a670f; --sea: #20385e; --good: #2c6a4b; --film: #15222e;
  --f-read: "Libre Caslon Text", Georgia, serif; --f-ui: "Libre Franklin", system-ui, sans-serif;
  --f-mono: "IBM Plex Mono", ui-monospace, monospace;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #0f1726; --paper: #152036; --ink: #e9ecf2; --muted: #9aa5b8; --rule: #2a3955; --gold: #d8b45a; --sea: #8fb0e0; --good: #7cc7a0; --film: #0a111c; color-scheme: dark }} }}
:root[data-theme="dark"] {{ --bg: #0f1726; --paper: #152036; --ink: #e9ecf2; --muted: #9aa5b8; --rule: #2a3955; --gold: #d8b45a; --sea: #8fb0e0; --good: #7cc7a0; --film: #0a111c; color-scheme: dark }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--ink); font-family: var(--f-ui); line-height: 1.5; padding: 32px 16px 64px; }}
main, .sec {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 44rem) minmax(0, 1fr); }}
main {{ row-gap: 1.5rem; }}
main > * {{ grid-column: 2; }}
main > .sec, main > .scenes {{ grid-column: 1 / -1; }}
.sec {{ row-gap: .9rem; }}
.sec > * {{ grid-column: 2; }}
.sec > .clip {{ grid-column: 1 / -1; }}
.top {{ display: grid; gap: .6rem; }}
.eyebrow {{ font-family: var(--f-mono); font-size: .75rem; letter-spacing: .08em; text-transform: uppercase; color: var(--gold); }}
h1 {{ font-family: var(--f-read); font-size: clamp(1.8rem, 4.5vw, 2.5rem); margin: 0; text-wrap: balance; line-height: 1.1; }}
.lede {{ font-family: var(--f-read); font-style: italic; font-size: 1.15rem; color: var(--muted); margin: 0; }}
.stats {{ display: flex; flex-wrap: wrap; gap: .5rem 1.25rem; font-family: var(--f-mono); font-size: .8rem; color: var(--muted); font-variant-numeric: tabular-nums; }}
.stats b {{ color: var(--ink); font-weight: 500; }}
.ask {{ background: var(--paper); border: 1px solid var(--rule); border-radius: 6px; padding: 1rem 1.1rem; display: grid; gap: .7rem; }}
.ask h2, .scenes h2 {{ font-family: var(--f-read); font-size: 1.35rem; margin: 0; }}
.ask ol {{ margin: 0; padding-left: 1.3rem; display: grid; gap: .5rem; font-size: .95rem; line-height: 1.55; }}
.scenes {{ width: 100%; max-width: 72rem; justify-self: center; display: grid; gap: .8rem; }}
.scenes .row {{ display: flex; flex-wrap: wrap; align-items: center; gap: .6rem 1rem; }}
.scenes p {{ margin: 0; font-size: .92rem; color: var(--muted); max-width: 44rem; }}
.scenes ul {{ list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: .8rem; }}
.scenes p a {{ color: var(--sea); }}
.scenes li a {{ display: grid; gap: .35rem; color: inherit; text-decoration: none; font-size: .88rem; line-height: 1.35; }}
.scenes li a:hover span {{ text-decoration: underline; }}
.scenes img {{ width: 100%; height: auto; border-radius: 4px; display: block; }}
.scenes li b, .no {{ font-family: var(--f-mono); font-weight: 500; color: var(--gold); }}
button {{ font: inherit; cursor: pointer; }}
.all {{ background: var(--sea); color: var(--bg); border: 0; border-radius: 6px; padding: .55rem 1rem; font-weight: 600; font-size: .92rem; }}
.toggle {{ display: flex; align-items: center; gap: .5rem; font-size: .9rem; color: var(--muted); }}
h2.chapter {{ font-family: var(--f-mono); font-weight: 500; font-size: .85rem; letter-spacing: .14em; text-transform: uppercase;
  color: var(--sea); border-top: 2px solid var(--sea); padding-top: .6rem; margin: 1.5rem 0 0; }}
.sec-head {{ display: flex; align-items: baseline; gap: .7rem; }}
.sec-head h3 {{ font-family: var(--f-read); font-size: 1.35rem; margin: 0; flex: 1; min-width: 0; text-wrap: balance; }}
.sid, .tc, .ptc, .at {{ font-family: var(--f-mono); font-size: .75rem; color: var(--muted); font-variant-numeric: tabular-nums; }}
.para {{ display: grid; grid-template-columns: 4.2rem minmax(0, 1fr); column-gap: .6rem; }}
.ptc {{ padding-top: .35rem; display: flex; flex-direction: column; align-items: flex-start; gap: .25rem; }}
.tag {{ font-weight: 500; font-size: .7rem; color: var(--gold); border: 1px solid currentColor; border-radius: 3px; padding: 0 .3rem; line-height: 1.35; }}
.tag.changed {{ color: var(--muted); }}
.narr {{ font-family: var(--f-read); font-size: 1.12rem; line-height: 1.7; margin: 0; }}
.silent {{ font-family: var(--f-read); font-style: italic; font-size: 1.05rem; line-height: 1.7; margin: 0; color: var(--muted); }}
.cues {{ grid-column: 2; list-style: none; margin: .5rem 0 0; padding: .55rem .8rem; border-left: 2px solid var(--rule);
  background: var(--paper); font-size: .82rem; line-height: 1.5; color: var(--muted); }}
body.hide-cues .cues {{ display: none; }}
.pause {{ font-family: var(--f-mono); font-size: .72rem; letter-spacing: .1em; text-transform: uppercase; color: var(--gold); margin: 0; padding-left: 4.8rem; }}
.clip {{ width: 100%; max-width: 72rem; justify-self: center; scroll-margin-top: 16px; margin-block: .6rem; background: var(--paper); border: 1px solid var(--rule); border-radius: 8px;
  padding: .9rem; display: grid; grid-template-columns: minmax(0, 2fr) minmax(15rem, 1fr); gap: .7rem 1.1rem; }}
.clip header {{ grid-column: 1 / -1; display: flex; flex-wrap: wrap; align-items: center; gap: .4rem .9rem; }}
.clip h4 {{ margin: 0; font-family: var(--f-read); font-size: 1.1rem; }}
.no {{ font-size: .8rem; margin-right: .35rem; }}
.sw {{ margin-left: auto; display: flex; border: 1px solid var(--rule); border-radius: 6px; overflow: hidden; }}
.sw button {{ border: 0; background: transparent; color: var(--muted); padding: .35rem .8rem; font-size: .85rem; }}
.sw button[aria-pressed="true"] {{ background: var(--sea); color: var(--bg); font-weight: 600; }}
.film {{ min-width: 0; }}
.film video {{ display: block; width: 100%; aspect-ratio: 1280 / 784; object-fit: contain; object-position: top; background: var(--film); border-radius: 4px; }}
.line {{ display: none; }}  /* the line inside the picture is too small on a phone, so it stands here too */
.own {{ display: grid; gap: .35rem; font-size: .85rem; color: var(--muted); }}
.clip .own {{ grid-template-rows: auto minmax(8rem, 1fr) auto; }}
textarea {{ font: inherit; font-size: 1rem; line-height: 1.5; color: var(--ink); background: var(--paper); border: 1px solid var(--rule); border-radius: 6px; padding: .6rem .75rem; resize: vertical; width: 100%; }}
.clip textarea, .ask textarea {{ background: var(--bg); }}
.saved {{ min-height: 1.3em; }}
.last {{ font-size: .88rem; border-top: 1px solid var(--rule); padding-top: .55rem; }}
.clip .last {{ grid-column: 1 / -1; }}
.last summary {{ cursor: pointer; color: var(--muted); font-weight: 600; }}
.last ul {{ list-style: none; margin: .7rem 0 0; padding: 0; display: grid; gap: .9rem; }}
.last li {{ display: grid; grid-template-columns: 3rem minmax(0, 1fr); gap: .5rem; }}
.last p {{ margin: 0; max-width: 60rem; }}
.last .said-by {{ color: var(--muted); }}
.last .did {{ margin-top: .3rem; }}
.last b {{ font-weight: 600; color: var(--ink); margin-right: .25rem; }}
.at {{ padding-top: .15rem; }}
.chip {{ display: inline-block; font-size: .74rem; line-height: 1.4; border: 1px solid currentColor; border-radius: 99px; padding: 0 .55rem; white-space: nowrap; color: var(--good); }}
.chip.voice {{ color: var(--gold); }} .chip.kept {{ color: var(--muted); }}
:is(button, a, summary, textarea, input):focus-visible {{ outline: 2px solid var(--gold); outline-offset: 2px; }}
@media (max-width: 56rem) {{ .clip {{ grid-template-columns: minmax(0, 1fr); }} .scenes ul {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
@media (max-width: 42rem) {{ .line {{ display: block; margin: .5rem 0 0; min-height: 4.4em; font-family: var(--f-read); font-size: 1rem; line-height: 1.45; }} .line.new {{ color: var(--gold); }} .line.new::before {{ content: "NEW"; font: 500 .68rem var(--f-mono); border: 1px solid currentColor; border-radius: 3px; padding: 0 .3rem; margin-right: .45rem; vertical-align: .12em; }} }}
@media (max-width: 30rem) {{ .para {{ grid-template-columns: minmax(0, 1fr); }} .ptc {{ flex-direction: row; padding: 0; }} .cues {{ grid-column: 1; }} .pause {{ padding: 0; }} .clip {{ padding: .7rem; }} .sw {{ margin-left: 0; }} .chip {{ white-space: normal; }} }}
</style>
</head>
<body>
<main>
  <div class="top">
    <span class="eyebrow">Story of Everything Interesting · ep-007 The Freezer · script version 5</span>
    <h1>Nothing in the Known Universe Is Colder Than This Box</h1>
    <p class="lede">How did we get from a block of pond ice to the coldest thing ever measured? And what is all that cold good for?</p>
    <div class="stats"><span><b>{len(answers)}</b> notes answered</span><span><b>{len(clips)}</b> new scenes to watch</span><span><b>{words:,}</b> words</span><span>about <b>{round(t / 60)} minutes</b></span></div>
  </div>
  <div class="ask">
    <h2>What I need from you</h2>
    <ol>
      <li><b>The words.</b> When you say yes, I record the new voice in one take and build the other new scenes to it.</li>
      <li><b>The channel intro</b> (clip 1). It lasts 4.4 seconds and comes right after the opening question. Do you want it in every film? Each film would drop its own object on the compass. Here it is the block of ice.</li>
      <li><b>The length.</b> The film gets about three minutes longer than the first cut, because of the explanations you asked for. I would keep them. If it is too long for you, the vaccines (17 seconds, part 2b) and the people who let their ice melt (23 seconds, part 1a) can go without leaving a gap.</li>
    </ol>
    {box("all", "Your answer, or anything about the whole film", 4)}
  </div>
  <section class="scenes">
    <div class="row"><h2>Eight new scenes</h2><button type="button" class="all" id="all">Play all eight ({fmt(total)})</button></div>
    <p>They are test scenes. Lines in white have the old voice. Lines in gold are new and not recorded yet, so you read them. “Original” shows the same moment in the first cut. <a href="{DRIVE}">All eight in full quality on Google Drive</a></p>
    <ul>{gallery}</ul>
    <p>All other new pictures are described under their lines. I build them once the new voice is there, because every movement has to meet its word.</p>
  </section>
  <label class="toggle"><input type="checkbox" id="showcues" checked> Show the planned pictures under each line</label>
  {"".join(body)}
</main>
<script>
const cb = document.getElementById("showcues");
try {{ if (localStorage.getItem("cues") === "0") cb.checked = false; }} catch (e) {{}}
const apply = () => {{ document.body.classList.toggle("hide-cues", !cb.checked); try {{ localStorage.setItem("cues", cb.checked ? "1" : "0"); }} catch (e) {{}} }};
cb.addEventListener("change", apply); apply();

// the scenes: Revised / Original, one plays at a time, "play all" runs through them until somebody pauses
const cards = [...document.querySelectorAll(".clip")], films = cards.map(c => c.querySelector("video"));
const LINES = {json.dumps([c["lines"] for c in clips], ensure_ascii=False).replace("<", chr(92) + "u003c")};  // [from, to, text, kind] for every clip
function line(i) {{
  const v = films[i], p = cards[i].querySelector(".line"), now = v.getAttribute("src") === v.dataset.new && LINES[i].find(([a, b]) => v.currentTime >= a && v.currentTime < b);
  p.textContent = now ? now[2] : ""; p.classList.toggle("new", !!now && now[3] === "new");
}}
let chain = false;
function pick(i, which) {{
  const v = films[i];
  cards[i].querySelectorAll(".sw button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.v === which)));
  if (v.getAttribute("src") !== v.dataset[which]) {{ v.src = v.dataset[which]; v.load(); }} else if (v.readyState) v.currentTime = 0;
}}
const start = i => {{ const p = films[i].play(); if (p) p.catch(() => {{ chain = false; }}); }};
const show = i => cards[i].scrollIntoView({{ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }});
films.forEach((v, i) => {{
  v.addEventListener("timeupdate", () => line(i));
  v.addEventListener("play", () => films.forEach(o => {{ if (o !== v) o.pause(); }}));
  v.addEventListener("pause", () => {{ if (!v.ended && films.every(o => o.paused)) chain = false; }});
  v.addEventListener("ended", () => {{ if (chain && i + 1 < films.length) {{ pick(i + 1, "new"); show(i + 1); start(i + 1); }} else chain = false; }});
  cards[i].querySelectorAll(".sw button").forEach(b => b.addEventListener("click", () => {{ chain = false; pick(i, b.dataset.v); start(i); }}));
}});
document.getElementById("all").addEventListener("click", () => {{ pick(0, "new"); show(0); chain = true; start(0); }});
document.querySelectorAll(".scenes li a").forEach((a, i) => a.addEventListener("click", ev => {{ ev.preventDefault(); show(i); }}));

// notes: one document per box in the artifact's db
const boxes = [...document.querySelectorAll("textarea[data-id]")], timer = {{}}, touched = {{}}, busy = {{}};
const say = (b, text) => b.parentElement.querySelector(".saved").textContent = text;
const OFF = "Not saved here. Please paste your note in the chat.";
let db = null, state = "waiting";
async function save(b) {{
  clearTimeout(timer[b.id]);
  if (state !== "ready") return say(b, state === "off" ? OFF : "Waiting to save…");
  if (busy[b.id]) return;  // the running save looks again when it is done
  const note = b.value.trim();
  busy[b.id] = true; say(b, "Saving…");
  try {{ await db.collection("{NOTES}").doc(b.dataset.id).set({{ note, at: new Date().toISOString() }}); }}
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
  db.collection("{NOTES}").onSnapshot(snap => {{
    clearTimeout(t);
    for (const d of snap.docs) {{ const b = boxes.find(x => x.dataset.id === d.id); if (b && !touched[b.id] && document.activeElement !== b) b.value = d.data().note || ""; }}
    if (state !== "ready" && !snap.metadata?.fromCache) {{ state = "ready"; boxes.filter(b => touched[b.id]).forEach(save); }}
  }}, () => {{ clearTimeout(t); off(); }});
}})();
</script>
</body>
</html>
"""
(O / "index.html").write_text(page, encoding="utf-8", newline="\n")
shown = re.findall(r'<p class="narr">(.*?)</p>', page, re.S); want = [x for _, _, it in secs for k, x in it if k == "narr"]
assert [html.unescape(x) for x in shown] == want and len(re.findall('class="said-by"', page)) == len(answers) and len(re.findall("<video ", page)) == len(clips)
print(f"{len(want)} paragraphs ({count['new']} new, {count['changed']} changed, {count['']} as before), {words} words, {fmt(t)}, {len(answers)} answers, {len(clips)} clips {fmt(total)}, {len(page) / 1e3:.0f} KB")
