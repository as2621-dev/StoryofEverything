"""The review page for script 1: the words and what we see on the left, a big note box on the right.

    python review/build_page.py        -> review/v1/index.html

Words, times, pauses, picture lines and drawings come from script_v1.html (script_build/build_page.py). The note code,
notes.js, is the one of the live Helicopter page, unchanged. Publish the page as an artifact with the features
{"assets": {}, "comments": {}, "db": {}, "dictation": {}, "user": {}}. Notes go to the db collection script-v1, one
document per paragraph (0a-1 ...) and one called general.
"""
import html
import pathlib
import re

EP = pathlib.Path(__file__).resolve().parent.parent
OUT = EP / "review/v1/index.html"
COL = "script-v1"
NAMES = ["Opening: the bread and the voice", "Chapter 1: the temple", "Chapter 2: the drum", "Chapter 3: the cave",
         "Chapter 4: the tomato fight", "Chapter 5: the new ending", "What comes next"]
NAV = ["Opening", "1 Temple", "2 Drum", "3 Cave", "4 Tomato fight", "5 New ending", "What comes next"]
TOKEN = re.compile(
    r'<h2 class="chapter">(?P<ch>.*?)</h2>'
    r'|<span class="sid">(?P<sid>\w+)</span><h3>(?P<title>.*?)</h3>'
    r'|(?P<pics><div class="pics n\d">.*?</svg></div>)'
    r'|<div class="para"><span class="ptc">(?P<at>[\d:]+)</span><p class="narr">(?P<words>.*?)</p><ul class="cues"><li>(?P<see>.*?)</li></ul></div>'
    r'|<p class="pause">pause (?P<pause>[\d.]+) s</p>'
    r'|<ul class="cues tail"><li>(?P<tail>.*?)</li></ul>', re.S)


def text(s, mark=False):
    """Curly quotes; in the picture lines the spoken words are bold."""
    s = html.escape(re.sub(r'"([^"]*)"', "“\\1”", html.unescape(s)).replace("'", "’"), quote=False)
    return re.sub(r"“([^”]*)”", r"<b>“\1”</b>", s) if mark else s


def box(i, label):
    return (f'<div class="own"><label for="n-{i}">{label}</label><textarea id="n-{i}" data-id="{i}"></textarea>'
            '<span class="said" role="status"></span></div>')


def row(i, at, words, see, pics=""):
    said = f'<p class="words">{text(words)}</p>' if words else ""
    return (f'<div class="row"><div>{pics}<p class="tc">{i} · {at}</p>{said}<p class="see"><b>What we see:</b> {text(see, True)}</p></div>'
            + box(i, f"Your note on {i}") + "</div>")


body, nav, sid, n, pics, at, chapter = [], [], "", 0, "", "0:00", -1
for m in TOKEN.finditer((EP / "script_v1.html").read_text("utf-8")):
    if m["ch"]:
        chapter += 1
        nav.append(f'<a href="#c{chapter}">{NAV[chapter]}</a>')
        body.append(f'<h2 id="c{chapter}" class="f{chapter}">{NAMES[chapter]}</h2>')
    elif m["sid"]:
        sid, n = m["sid"], 0
        if text(m["title"]).lower() not in NAMES[chapter].lower():
            body.append(f'<h3>{text(m["title"])}</h3>')
    elif m["pics"]:
        pics = m["pics"]
    elif m["words"]:
        n, at = n + 1, m["at"]
        body.append(row(f"{sid}-{n}", at, m["words"], m["see"], pics))
        pics = ""
    elif m["pause"]:
        body.append(f'<p class="pause">{float(m["pause"]):g} seconds without a word</p>')
    elif m["tail"]:
        body.append(row(f"{sid}-intro", "the channel’s opening", "", m["tail"]))

script = (EP / "review/notes.js").read_text("utf-8")
assert script.count("{{COL}}") == 1
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Story of Everything, Episode 11: The Sleep, script 1</title>
<meta name="claude:search" content="Script review page for a video on sleep and dreams, from a dream book in Egypt about 3,200 years ago to help against nightmares today: the whole narration, paragraph by paragraph, with the picture planned for each one and a note box beside it. Also known as the script for approval.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700&family=Nunito:wght@400;600;800&display=swap">
<style>
/* The colours of the outline: one night from lamp light to morning. */
:root{{--bg:#fbf8ff;--ink:#221f45;--soft:#565279;--link:#4338a8;--paper:#fffdf7;--line:#a9a3cf;--night:#262a5e;--pale:#f7f3ff;
  --f0:#f6d7a4;--f1:#f8c3a0;--f2:#6d2f3c;--f3:#211b2b;--f4:#f9c3d0;--f5:#fbe3a6;--f6:#6b2f45}}
@media(prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#14152f;--ink:#eeebff;--soft:#b7b2dc;--link:#b9b0ff;--paper:#23254c;--line:#5d5a8c;--night:#2b2f6b;
  --f0:#4a3618;--f1:#5a3024;--f2:#4f202b;--f3:#0d0a14;--f4:#592c40;--f5:#4c3c12;--f6:#4b2031;color-scheme:dark}}}}
:root[data-theme=dark]{{--bg:#14152f;--ink:#eeebff;--soft:#b7b2dc;--link:#b9b0ff;--paper:#23254c;--line:#5d5a8c;--night:#2b2f6b;
  --f0:#4a3618;--f1:#5a3024;--f2:#4f202b;--f3:#0d0a14;--f4:#592c40;--f5:#4c3c12;--f6:#4b2031;color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.55 Nunito,"Segoe UI",system-ui,sans-serif}}
.in{{max-width:1200px;margin:auto;padding:0 max(3vw,16px)}}
h1,h2,h3{{font-family:"Baloo 2","Segoe UI",system-ui,sans-serif;font-weight:700;line-height:1.12;margin:0;text-wrap:balance}}
h1{{font-size:clamp(34px,4.6vw,54px)}}h3{{font-size:25px;margin:0 0 16px}}
p{{margin:0 0 10px;max-width:68ch}}a{{color:var(--link)}}
.hero{{background:var(--night);color:var(--pale);padding:34px 0 30px}}.eye{{font-size:17px;font-weight:600;margin:0 0 6px}}
.hero p{{margin:12px 0 0}}.how{{font-weight:800}}
.ask{{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:22px 24px;margin:26px 0 24px}}
.ask ol{{margin:0;padding-left:1.2em}}.ask li{{margin-bottom:9px}}
.told{{display:grid;gap:18px 40px;margin:0 0 26px}}.told ul{{margin:0;padding-left:1.1em}}.told li{{margin-bottom:7px}}.told h3{{font-size:22px;margin-bottom:8px}}
nav{{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line);font-weight:800;font-size:17px}}
nav .in{{display:flex;flex-wrap:wrap;gap:4px 22px;padding-block:10px}}nav a{{text-decoration:none}}nav a:hover{{text-decoration:underline}}
h2{{font-size:clamp(26px,3vw,34px);margin:44px 0 24px;padding:15px 20px 11px;border-radius:12px;scroll-margin-top:60px}}
.f0{{background:var(--f0)}}.f1{{background:var(--f1)}}.f2{{background:var(--f2)}}.f3{{background:var(--f3)}}.f4{{background:var(--f4)}}.f5{{background:var(--f5)}}.f6{{background:var(--f6)}}
.f2,.f3,.f6{{color:var(--pale)}}
.ask,.row{{display:grid;gap:14px 34px;align-items:start}}.row{{margin:0 0 38px}}
@media(min-width:860px){{.ask,.row{{grid-template-columns:minmax(0,1.6fr) minmax(290px,1fr)}}.told{{grid-template-columns:1fr 1fr}}}}
.pics{{display:grid;gap:12px;max-width:380px;margin-bottom:12px}}.pics.n2{{grid-template-columns:1fr 1fr;max-width:none}}
.pics svg{{display:block;width:100%;height:auto;border-radius:12px}}
.tc{{font-size:15px;color:var(--soft);margin:0 0 2px;font-variant-numeric:tabular-nums}}
.words{{font-size:21px;line-height:1.5;margin:0 0 10px}}
.see{{font-size:16px;line-height:1.5;color:var(--soft);border-left:3px solid var(--line);padding-left:13px;margin:0}}.see b{{color:var(--ink);font-weight:600}}
.pause{{font-size:15px;color:var(--soft);margin:-20px 0 26px}}
.own label{{display:block;font-size:16px;font-weight:800;margin-bottom:5px}}
.own textarea{{display:block;width:100%;min-height:8.5em;font:inherit;line-height:1.45;color:var(--ink);background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:11px 13px;resize:vertical}}
.ask .own textarea{{min-height:12em;background:var(--bg)}}
.said{{display:block;min-height:1.5em;font-size:16px}}.acts{{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}}
.own button{{font:inherit;font-size:16px;color:inherit;background:none;border:1px solid var(--line);border-radius:9px;padding:8px 13px 7px;cursor:pointer}}
.own .send{{background:var(--night);color:var(--pale);border-color:transparent;font-weight:800}}.own button:disabled{{opacity:.5;cursor:default}}
.guess,.answer{{margin:8px 0 0;font-size:17px}}.guess{{font-style:italic}}.guess:empty,.files:empty{{display:none}}
.files{{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:8px;font-size:16px}}.files li{{display:flex;align-items:center;gap:12px}}.files a{{color:inherit;overflow-wrap:anywhere}}
.files img{{height:48px;border-radius:4px;vertical-align:middle;margin-right:10px}}.own .files button{{padding:4px 10px}}
[hidden]{{display:none!important}}:focus-visible{{outline:3px solid var(--link);outline-offset:2px}}
@media(max-width:700px){{.words{{font-size:19px}}nav .in{{flex-wrap:nowrap;overflow-x:auto;white-space:nowrap}}nav a{{flex:none}}}}
</style></head><body>
<header class="hero"><div class="in"><p class="eye">Story of Everything Interesting · Episode 11</p>
<h1>The Sleep: script 1</h1>
<p>These are all the words the narrator says, about 15 minutes. Under the words stands what we see at that moment. The small drawings are from the outline; the film pictures come after you approve the words. Beside every part there is a box: write there what should change, in the words or in the picture.</p>
<p class="how" id="how" role="status"></p></div></header>
<div class="in">
<div class="ask"><div><h3>What I need from you</h3><ol>
<li><b>Is anything wrong, boring or missing?</b></li>
<li><b>Do you like this title?</b> “You Can Talk to Someone Inside Their Dream”</li>
<li><b>Is the length all right?</b> About 15 minutes. The outline said 13.</li>
<li><b>The voice:</b> write “go for the voice” when the words are right. One recording costs about 20 cents until December 31 and about 40 cents from January 1.</li></ol></div>
{box("general", "Your answers, and anything about the whole film")}</div>
<div class="told"><div><h3>What changed since the outline</h3><ul>
<li>The woman’s signal only meant “I know that I am dreaming”. She used it to call for help.</li>
<li>The young man with the video game is no longer called a student. The study does not say that he was one.</li>
<li>In Geneva, everybody heard the chord at night. Only half of them had learned what it means.</li>
<li>Sleeping all the way to Mars, like bears in winter, is out. It broke the ending.</li></ul></div>
<div><h3>What is not certain</h3><ul>
<li>The chord: only 36 people, and I found nobody who has repeated the study. The film says that others have to try it again.</li>
<li>The call for help: one woman, told in November 2026. The film says that others still have to check it.</li></ul></div></div>
</div>
<nav aria-label="Chapters"><div class="in">{"".join(nav)}</div></nav>
<main class="in">
{"".join(body)}
</main><script>
{script.replace("{{COL}}", COL)}
</script></body></html>"""
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page, "utf-8", newline="\n")

# every word and every picture line has to be the one of the script
plain = lambda s: re.sub(r"<[^>]+>", "", html.unescape(s)).replace("“", '"').replace("”", '"').replace("’", "'").strip()
want = [p.strip() for p in (EP / "script.md").read_text("utf-8").split("\n\n") if p.strip() and not p.lstrip().startswith("#")]
got = [plain(w) for w in re.findall(r'<p class="words">(.*?)</p>', page, re.S)]
assert got == want, "the words differ from script.md"
print(f"{len(got)} paragraphs, same words as script.md; {page.count('data-id=')} note boxes, {page.count('<svg')} drawings, {len(page.encode()) // 1024} KB")
