"""The Sleep upload kit page (publish/index.html), built from publish.md, the final script and publish/links.json (public Drive links; the
channel Drive copies are in publish/links_drive.json).
Run from episodes/ep-011-sleep (after ep-007 publish/build_page.py):  python -X utf8 publish/build_page.py"""
import html, json, pathlib, re, tempfile
FILMS = pathlib.Path(tempfile.gettempdir()) / "slp/final"; MB = lambda f: f"{pathlib.Path(f).stat().st_size / 1e6:.0f} MB"; E = html.escape; R = pathlib.Path("publish"); t = pathlib.Path("publish/publish.md").read_text(encoding="utf-8"); L = json.loads((R / "links.json").read_text(encoding="utf-8"))
desc, tags, pinned = re.findall(r"```\n(.*?)\n```", t, re.S); title = re.search(r"## Title\n(.*)", t)[1]; alts = re.findall(r"(?m)^- (.*)$", t.split("## Description")[0])
settings = re.findall(r"(?m)^- (.*)$", t.split("## Settings")[1])
tl, sec = json.loads(pathlib.Path("final_v1/film/audio/timeline.json").read_text(encoding="utf-8")), {}
CH = {"0": "Opening", "1": "Chapter 1: The Temple", "2": "Chapter 2: The Drum", "3": "Chapter 3: The Cave", "4": "Chapter 4: The Tomato Fight", "5": "Chapter 5: The New Ending", "6": "The end"}
for p in tl: sec.setdefault(p["section"][0], []).append(p["text"])
script = "\n\n".join(CH[k] + "\n\n" + "\n\n".join(v) for k, v in sec.items()); words = sum(len(p["text"].split()) for p in tl)
def field(i, text, label="Copy"): return f'<div class="field"><button class="copy" data-for="{i}">{label}</button><pre id="{i}">{E(text)}</pre></div>'
T = {"sleeper": ("Sleeper", "8 − 6 = ? Ask him. He’s asleep.", "Use this one"), "scribe": ("Scribe", "From Bread to Brainwaves", "For Test &amp; Compare"), "whale": ("Whale", "Pick your dream.", "For Test &amp; Compare")}
thumbs = "".join(f'<figure><img src="thumbnail-{k}.jpg" alt="Thumbnail {n}: {E(w)}" width="1920" height="1080"><figcaption><b>{n}</b> {use}. <a href="{E(L[k])}" target="_blank" rel="noopener">File on Drive</a></figcaption></figure>' for k, (n, w, use) in T.items())
pick = "".join(f'<button class="pick" data-t="{k}" aria-pressed="{"true" if k == "sleeper" else "false"}">{n}</button>' for k, (n, w, u) in T.items())
files = "".join(f'<li><a href="{E(L[k])}" target="_blank" rel="noopener">{n}</a> {d}</li>' for k, n, d in (("full", "Download the video, full quality", f"1080p, 15:55, {MB(FILMS / 'ep-011-sleep-v1.mp4')}"), ("video", "The video, lighter copy", MB(FILMS / "ep-011-sleep-v1-review.mp4")), ("srt", "Download the subtitles", "with timing, .srt"), ("script", "Download the script", "plain text"), ("folder", "Everything in one folder", "video, thumbnails, subtitles and text"), ("review", "Review page", "watch clip by clip and leave notes")) if L.get(k))
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>The Sleep upload kit</title>
<meta name="claude:search" content="Upload kit for the video The Sleep, about dreams and how people learned what happens while we sleep, on the channel Story of Everything Interesting: title, three thumbnails, description with chapters and sources, tags, pinned comment, settings, subtitles and the full script. Each field has a copy button, in the order YouTube asks for them. Also called a publishing pack or YouTube metadata sheet.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,600;6..72,800&family=IBM+Plex+Sans:wght@400;600&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#111a21);--ink:light-dark(#1d242a,#ece7da);--soft:light-dark(#f3efe4,#1b2832);--line:light-dark(#d8d2c2,#33444f);--link:light-dark(#a8321c,#f2b63c);--sea:#192733;--chalk:#f4efe2;--gold:#f2b63c}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "IBM Plex Sans",system-ui,sans-serif;overflow-x:clip}}
header,main{{padding:clamp(24px,4vw,52px) max(5vw,16px)}}header{{background:var(--sea);color:var(--chalk)}}
.in{{max-width:1180px;margin:0 auto}}
.hero{{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);align-items:start}}
h1,h2,.yt{{font-family:Newsreader,Georgia,serif;line-height:1.08;margin:0;text-wrap:balance}}h1{{font-size:clamp(32px,4.4vw,50px);font-weight:800}}h2{{font-size:clamp(24px,2.6vw,32px);font-weight:800;margin-bottom:12px}}
img{{display:block;width:100%;height:auto;border-radius:10px}}.shot{{position:relative}}.shot span{{position:absolute;right:10px;bottom:10px;background:#000c;color:#fff;font-size:14px;font-weight:600;padding:2px 7px;border-radius:5px}}
.yt{{font-family:"IBM Plex Sans",system-ui,sans-serif;font-size:20px;font-weight:600;line-height:1.3;margin:12px 0 2px}}.by{{margin:0;opacity:.75}}
.picks{{display:flex;gap:8px;align-items:center;margin-top:14px}}
button{{font:600 15px "IBM Plex Sans",system-ui,sans-serif;min-height:44px;padding:8px 18px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer}}button:focus-visible,a:focus-visible{{outline:3px solid var(--gold);outline-offset:2px}}
.pick{{background:none;color:var(--chalk);border-color:#6d8292}}.pick[aria-pressed=true]{{background:var(--gold);color:#1d242a;border-color:var(--gold)}}
header p{{max-width:46ch}}header a{{color:var(--gold)}}main a{{color:var(--link)}}ul{{margin:0;padding-left:20px}}li{{margin:8px 0;overflow-wrap:anywhere}}
section{{padding-block:clamp(22px,3vw,36px);border-top:1px solid var(--line);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,3fr);gap:8px clamp(16px,3vw,40px)}}section:first-child{{border:0;padding-top:0}}section p{{margin:0 0 10px}}
.field{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:12px;align-items:start;background:var(--soft);border-radius:10px;padding:12px 12px 12px 16px;margin-bottom:10px}}.copy{{order:2;position:sticky;top:12px}}
pre{{margin:0;font:inherit;white-space:pre-wrap;overflow-wrap:anywhere;padding-block:9px}}.big pre{{font-size:20px;font-weight:600}}#script{{max-width:70ch}}
.three{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}}figure{{margin:0}}figcaption{{padding-top:8px}}
@media(max-width:760px){{.hero,section,.three{{grid-template-columns:minmax(0,1fr)}}.field{{grid-template-columns:minmax(0,1fr)}}.copy{{order:0;justify-self:end;position:static}}}}
</style></head><body>
<header><div class="in hero">
<div><div class="shot"><img id="main" src="thumbnail-sleeper.jpg" alt="Thumbnail Sleeper" width="1920" height="1080"><span>15:55</span></div>
<p class="yt">{E(title)}</p><p class="by">Story of Everything Interesting</p><div class="picks" role="group" aria-label="Preview a thumbnail">{pick}</div></div>
<div><h1>The Sleep upload kit</h1><p>Everything for the YouTube upload, in the order YouTube asks for it. Press Copy, then paste.</p><ul>{files}</ul>
<p>On your PC, everything lies in the channel’s Google Drive: the video in <b>Story of Everything, ep-011-sleep</b>, the thumbnails and subtitles in the folder <b>upload-kit</b> there.</p></div>
</div></header>
<main><div class="in">
<section><h2>Title</h2><div><div class="big">{field("t1", title)}</div><p>Two more to try in Test &amp; Compare:</p>{field("t2", alts[0])}{field("t3", alts[1])}</div></section>
<section><h2>Description</h2><div>{field("desc", desc)}</div></section>
<section><h2>Thumbnails</h2><div class="three">{thumbs}</div></section>
<section><h2>Tags</h2><div>{field("tags", tags)}</div></section>
<section><h2>Settings</h2><ul>{"".join("<li>" + E(s).replace("`", "") + "</li>" for s in settings if not s.startswith("Thumbnail"))}</ul></section>
<section><h2>Pinned comment</h2><div>{field("pin", pinned)}</div></section>
<section><h2>Script</h2><div><p>The final narration, word for word: {words:,} words.</p>{field("script", script)}</div></section>
</div></main>
<script>{{
const $=i=>document.getElementById(i);
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{{const p=$(b.dataset.for);try{{await navigator.clipboard.writeText(p.textContent);b.textContent='Copied'}}catch{{getSelection().selectAllChildren(p);b.textContent='Press Ctrl+C'}}setTimeout(()=>b.textContent='Copy',1800)}}));
document.querySelectorAll('.pick').forEach(b=>b.addEventListener('click',()=>{{$('main').src='thumbnail-'+b.dataset.t+'.jpg';$('main').alt='Thumbnail '+b.textContent;document.querySelectorAll('.pick').forEach(x=>x.setAttribute('aria-pressed',x===b))}}));
}}</script></body></html>
"""
(R / "index.html").write_text(page, encoding="utf-8", newline="\n"); print(len(page), "characters;", words, "words;", len(desc), "in the description")
