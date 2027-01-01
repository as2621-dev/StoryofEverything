"""The review page for script 1 with its pictures: picture and words on the left, a big note box on the right.
python review/build_v1_page.py      -> review/v1/index.html and review/v1/img/*.jpg, ready to be published as an artifact with the features
{"assets": {}, "comments": {}, "db": {}, "dictation": {}, "user": {}}. Notes go to the db collection script-v1, one document per paragraph (0a-1 ...) and one called general.
Words, pictures, dates and strips come from art/page.py; the note code is the one of the outline page (outline_template.html, branch claude/epic-swanson-59bb9b), unchanged."""
import base64, html, pathlib, re, shutil, subprocess
EP = pathlib.Path(__file__).resolve().parents[1]; OUT = EP / "review/v1"; IMG = OUT / "img"; COL = "script-v1"
src = (EP / "art/page.py").read_text("utf-8").split("missing, used, body, last = ")[0]
g = {"__file__": str(EP / "art/page.py"), "__name__": "page"}; exec(compile(src, "page.py", "exec"), g)
rows, pics, TAG, COME, chap, FONT = (g[k] for k in ("rows", "pics", "TAG", "COME", "chap", "FONT"))
SHORT = {"The sheet of paper": "The opening", "What comes next": "The end"}
e = lambda s: html.escape(re.sub(r'"([^"]*)"', "“\\1”", s).replace("'", "’"), quote=False)
box = lambda i, label: f'<div class="own"><label for="n-{i}">{label}</label><textarea id="n-{i}" data-id="{i}"></textarea><span class="said" role="status"></span></div>'

if IMG.exists(): shutil.rmtree(IMG)
IMG.mkdir(parents=True); body, nav, last, made, missing = [], [], None, 0, 0
for pid, sid, title, words, at in rows:
    if chap[sid] != last:
        last = chap[sid]; name = SHORT.get(last, last); nav.append(f'<a href="#{sid}">{e(name)}</a>'); body.append(f'<h2 id="{sid}">{e(name)}</h2>')
    figs = []
    for n in pics.get(pid, []):
        f = EP / "art/raw" / f"{n}.png"
        if not f.exists(): missing += 1; figs.append(f'<p class="none"><b>Picture to come:</b> {e(COME[n])}</p>'); continue
        made += 1; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-frames:v", "1", "-q:v", "3", str(IMG / f"{pid}-{n}.jpg")], check=True)
        d, s = TAG.get(n, ("", ""))
        figs.append(f'<figure><img src="img/{pid}-{n}.jpg" width="1344" height="756" loading="lazy" alt="{html.escape(COME.get(n) or n.replace("-", " "))}">' + (f'<b class="date">{e(d)}</b>' if d else "") + (f'<b class="strip{" red" if s.isupper() else ""}">{e(s)}</b>' if s else "") + "</figure>")
    clock = f"{int(at // 60)}:{int(at % 60):02d}"
    body.append(f'<div class="row{" big" if any("<img" in x for x in figs) else ""}"><div class="see">{"".join(figs)}<p class="tc">{pid} · {clock}</p><p class="words">{e(words)}</p></div>{box(pid, f"Your note on {pid}")}</div>')
assert made + missing == sum(map(len, pics.values()))

SCRIPT = (EP / "review/notes.js").read_text("utf-8"); assert SCRIPT.count("{{COL}}") == 1
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Story of Everything, Episode 8: The Helicopter, script 1 with pictures</title>
<meta name="claude:search" content="Review page for a video on the helicopter, from Leonardo da Vinci's screw of about 1489 to the helicopter on Mars in 2021: the whole script, paragraph by paragraph, with its pictures and a note box beside each one. Also known as a storyboard.">
<style>
@font-face{{font-family:Newsreader;src:url(data:font/woff2;base64,{base64.b64encode(FONT).decode()});font-weight:400 800}}
:root{{color-scheme:light;--bg:#EFE7D2;--ink:#242018;--soft:#6b5d40;--paper:#FBF6E8;--red:#B23A24;--rule:#c9bb94}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 Newsreader,Georgia,serif}}
main{{max-width:1240px;margin:auto;padding:30px max(3vw,16px) 70px}}h1{{font-size:clamp(34px,4.4vw,52px);line-height:1.05;margin:4px 0 12px}}h2{{font-size:32px;margin:46px 0 18px;padding-top:14px;border-top:4px solid var(--red);scroll-margin-top:50px}}h3{{font-size:23px;margin:0 0 8px}}
p{{margin:0 0 10px;max-width:68ch}}a{{color:var(--red)}}.eye{{color:var(--soft);font-size:17px;margin:0}}.how{{font-weight:700}}
nav{{position:sticky;top:0;z-index:2;background:var(--bg);display:flex;flex-wrap:wrap;gap:4px 20px;padding:10px 0;border-bottom:1px solid var(--rule);font-weight:700}}nav a{{text-decoration:none}}nav a:hover{{text-decoration:underline}}
.ask,.row{{display:grid;gap:14px 28px;align-items:start}}.ask{{background:var(--paper);border-radius:8px;padding:20px 24px;margin:20px 0 14px}}.ask ol{{margin:0;padding-left:1.2em}}.ask li{{margin-bottom:9px}}.row{{margin:0 0 34px}}
@media(min-width:860px){{.ask,.row{{grid-template-columns:minmax(0,1.6fr) minmax(280px,1fr)}}}}
figure{{margin:0 0 10px;position:relative;line-height:0}}img{{width:100%;height:auto;border-radius:5px;box-shadow:0 1px 6px rgba(50,35,15,.35)}}
.date,.strip{{position:absolute;left:2.6%;line-height:1;font-weight:700}}.date{{top:4%;font-size:18px;background:rgba(251,246,232,.86);padding:6px 10px 5px;border-radius:2px}}.strip{{bottom:5%;font-size:23px;background:var(--paper);padding:8px 13px 7px;box-shadow:0 2px 5px rgba(50,35,15,.35)}}.red{{color:var(--red);letter-spacing:.04em}}
.none{{border:2px dashed #b9a77c;border-radius:5px;padding:12px 15px 11px;color:#5d5036;max-width:none}}.tc{{font-size:15px;color:var(--soft);margin:0;font-variant-numeric:tabular-nums}}.words{{font-size:20px;line-height:1.45;margin:0}}
.own label{{display:block;font-size:16px;font-weight:700;margin-bottom:5px}}.own textarea{{display:block;width:100%;min-height:6.5em;font:inherit;line-height:1.45;color:var(--ink);background:var(--paper);border:1px solid #a8976b;border-radius:7px;padding:11px 13px;resize:vertical}}.big .own textarea,.ask .own textarea{{min-height:13em}}.ask .own textarea{{background:#fff}}
.said{{display:block;min-height:1.5em;font-size:16px}}.acts{{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}}.own button{{font:inherit;font-size:16px;color:inherit;background:none;border:1px solid #a8976b;border-radius:7px;padding:8px 13px 7px;cursor:pointer}}.own .send{{background:var(--ink);color:var(--paper);border-color:transparent;font-weight:700}}.own button:disabled{{opacity:.5;cursor:default}}
.guess,.answer{{margin:8px 0 0;font-size:17px}}.guess{{font-style:italic}}.guess:empty,.files:empty{{display:none}}.files{{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:8px;font-size:16px}}.files li{{display:flex;align-items:center;gap:12px}}.files a{{color:inherit;overflow-wrap:anywhere}}.files img{{width:auto;height:48px;border-radius:4px;vertical-align:middle;margin-right:10px;box-shadow:none}}.own .files button{{padding:4px 10px}}[hidden]{{display:none!important}}
:focus-visible{{outline:3px solid var(--red);outline-offset:2px}}@media(max-width:600px){{.date{{font-size:13px}}.strip{{font-size:15px}}.words{{font-size:19px}}}}
</style></head><body><main>
<p class="eye">Story of Everything Interesting · Episode 8</p>
<h1>The Helicopter: script 1 with its pictures</h1>
<p>The words are script 1, unchanged. The pictures show what we see at that moment and the look of the film. In the film people walk, blades turn and waves roll. Beside every part there is a box: write there what should change, in the picture or in the words.</p>
<p class="how" id="how" role="status"></p>
<div class="ask"><div><h3>What I need from you</h3><ol>
<li><b>Is this the look you want?</b></li>
{f"<li><b>{missing} of {made + missing} pictures are still missing.</b> I stopped at my limit for the weekly Google quota. Shall I make them now, or after January 4, when it starts again? Until then a line says what each one will show.</li>" if missing else ""}
<li><b>Is the length all right?</b> The script runs about 15 and a half minutes. The outline said 13:40.</li>
<li><b>Do you like this title?</b> “A Helicopter Flew on Mars. Why Can’t One Take You Up Everest?”</li></ol></div>{box("general", "Your answers, and anything about the whole film")}</div>
<nav aria-label="Chapters">{"".join(nav)}</nav>
{"".join(body)}
</main><script>
{SCRIPT.replace("{{COL}}", COL)}
</script></body></html>"""
(OUT / "index.html").write_text(page, encoding="utf-8", newline="\n")
size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
print(f"{len(rows)} paragraphs, {sum(len(r[3].split()) for r in rows)} words, {made} pictures, {missing} to come, {page.count('data-id=')} note boxes, {len(list(IMG.iterdir()))} picture files, {size // 1024} KB")
