"""The script with its pictures beside the words -> ../pictures_v1.html (one file, pictures inside) and ../pictures_v1.pdf.
python page.py [version]     Words: ../script_annotated.md, unchanged. A picture that is missing shows as a grey field and is counted at the end.
Dates and strips over the pictures are written here, in the film's type; the pictures themselves have no text."""
import base64, html, json, os, pathlib, re, subprocess, sys, tempfile
import importlib.util
H = pathlib.Path(__file__).resolve().parent; EP = H.parent; V = sys.argv[1] if len(sys.argv) > 1 else "1"
spec = importlib.util.spec_from_file_location("gen", H / "gen.py"); gen = importlib.util.module_from_spec(spec); spec.loader.exec_module(gen)
FONT = (H.parents[1] / "ep-007-freezer/build_r2/shared/assets/fonts/Newsreader.woff2").read_bytes()
CODE = {"0b-1": ["five-questions"], "0b-2": ["five-chapters"], "1a-4": ["toy-parts"], "2b-1": ["blocks"], "2b-2": ["eight-four"], "2c-2": ["tail-rotor"], "4b-2": ["three-things"], "4c-1": ["nobody-inside"], "5a-2": ["mars-air"], "5b-2": ["signal"], "5b-3": ["blink"]}
TAG = {  # date top left, strip bottom left
"leonardo": ("Milan, around 1489", "Leonardo da Vinci"), "paper-screw": ("", "paper and a thin steel wire"), "mars-flight": ("April 19, 2021", "Mars"), "everest-climber": ("", "Mount Everest"),
"library": ("", "almost 400 years"), "iowa-bat": ("Autumn 1878", "Iowa"), "china": ("Long before Leonardo", "China"), "ceiling-fan": ("", "air down, blades up"), "bigger-bats": ("", "the bigger, the less it flew"), "kites": ("", ""),
"kyiv-mother": ("Kyiv", "Igor Sikorsky and his mother"), "igor-twelve": ("1901", "Igor, 12"), "breguet-1907": ("France, 1907", "2 feet"), "igor-1909": ("1909", "100 pounds too heavy"), "igor-ship": ("1919", "New York"),
"liftoff-1939": ("September 14, 1939", "Igor, 50"), "swivel-chair": ("", ""), "igor-spring": ("Spring 1940", "it stands still in the air"), "record-1972": ("1972", "almost 41,000 feet"),
"barge": ("November 1945", ""), "first-man": ("November 1945", "a line"), "stuck": ("November 1945", "30 feet"), "kite-child": ("", ""), "rhino-scale": ("", "as heavy as a small car"), "flying-rhino": ("Today", "about 10 minutes"),
"icefall": ("Spring 2026", "6 to 7 hours"), "lakpa": ("Spring 2026", "Lakpa Ringi Sherpa, 22"), "everest-2005": ("2005", "3 minutes 50 seconds"), "drone-ice": ("Spring 2026", "about 10 minutes"), "broom": ("", ""),
"chamber": ("December 2014", "California"), "crash": ("December 2014", ""), "mimi-sixteen": ("", "MiMi Aung, 16"), "rover-leaves": ("April 19, 2021", "Mars"), "waiting": ("April 19, 2021", "more than 3 hours"), "first-picture": ("April 19, 2021", "MiMi Aung and the team"), "flyer-1903": ("1903", "Wilbur and Orville Wright"),
"atlas-2013": ("Canada, 2013", "11 feet"), "roof-taxi": ("", "HOPED FOR"), "everest-mask": ("", "MAYBE ONE DAY"), "dragonfly": ("Titan, 2034", "PLANNED"), "child-titan": ("Titan", "MAYBE ONE DAY"), "above-haze": ("", "")}
COME = {  # what a picture will show, for the page as long as it is not made
"everest-climber": "Mount Everest, huge, and one climber on it, very small.", "library": "One forgotten notebook on a library shelf, with dust on it.", "china": "A child in old China lets a stick toy fly.",
"ceiling-fan": "A ceiling fan blows the cat's fur flat and the paper off the table.", "bigger-bats": "Four flying toys, each one bigger than the last. The biggest one stays on the grass.", "kites": "The brothers run with a kite. The big toy lies forgotten in the grass.",
"kyiv-mother": "Igor's mother reads to him, and Leonardo's machines float above them.", "igor-twelve": "Igor, twelve, winds up the small helicopter that he built.", "breguet-1907": "A machine with four big rotors, two feet above a meadow. Four men hold it steady.",
"igor-1909": "Igor's first helicopter blows up dust and stays on the ground.", "igor-ship": "Igor comes to New York by ship, with one suitcase.", "swivel-chair": "A girl on a swivel chair swings her arms one way, and the chair turns the other way.",
"igor-spring": "Igor's helicopter hangs still above a meadow with apple trees in blossom.", "record-1972": "One small red helicopter, very high above the Earth.", "barge": "A flat boat breaks apart on the rocks in a storm. Two men are on it.",
"first-man": "The helicopter stands still in the storm, and the first man comes up on the line.", "kite-child": "A child runs with a kite. High above, an airliner flies past.", "rhino-scale": "A scale: a rhino on one side, a small car on the other.",
"icefall": "Tents at the foot of Mount Everest, and above them the river of ice.", "lakpa": "Lakpa Ringi Sherpa stops for a prayer at the edge of the ice.", "everest-2005": "One small helicopter on the very top of Mount Everest.",
"broom": "A boy balances a broom on his hand.", "chamber": "The big steel chamber, cut open, with the small helicopter inside. The engineers stand outside.", "crash": "The small helicopter lies on its side in the chamber. Nobody is inside.",
"mimi-sixteen": "MiMi Aung, sixteen, in front of the airplane, alone, with one suitcase.", "rover-leaves": "The robot car drives away. The small helicopter stands on Mars, alone.", "waiting": "The team waits in the night, in front of an empty screen.",
"flyer-1903": "The first airplane of the two brothers, above the beach.", "atlas-2013": "A giant machine in a sports hall. One man pedals, and it goes up.", "roof-taxi": "A quiet electric helicopter lands on a flat roof.",
"everest-mask": "A child with a mask on the top of Mount Everest, beside a small helicopter.", "dragonfly": "The space helicopter comes down on the dunes of Titan.", "child-titan": "A child on Titan twists the small paper screw and lets go.", "above-haze": "The paper screw comes up out of the haze, and there is Saturn."}
pics = {}
for n, v in gen.P.items(): pics.setdefault(v[0], []).append(n)
for k, v in CODE.items(): pics[k] = pics.get(k, []) + v if k == "2c-2" else v + pics.get(k, [])
assert set(TAG) == set(gen.P), set(TAG) ^ set(gen.P)

src = (EP / "script_annotated.md").read_text("utf-8"); rows, chap = [], {}
for c in json.loads((EP / "episode.json").read_text("utf-8"))["chapters"]:
    for s in c["sections"]: chap[s] = c["title"]
t = 0.0
for chunk in re.split(r"^## ", src[src.index("\n## ") + 1:], flags=re.M)[1:]:
    head, _, rest = chunk.partition("\n"); sid, title = head.strip().split(" ", 1); i = 0
    for part in (p.strip() for p in re.split(r"\n\s*\n", rest)):
        if part.startswith("[PAUSE"): t += float(re.search(r"([\d.]+)", part).group(1))
        elif part and part[0] not in "[#":
            i += 1; rows.append((f"{sid}-{i}", sid, title, part, t)); t += len(part.split()) / 165 * 60 + .8
ids = {r[0] for r in rows}; assert set(pics) <= ids, set(pics) - ids

def jpg(n, w=1120):
    f = H / "raw" / f"{n}.png"
    if not f.exists(): return None
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vf", f"scale={w}:-2:flags=lanczos", "-frames:v", "1", "-q:v", "4", "-f", "mjpeg", "-"], check=True, capture_output=True).stdout
    return "data:image/jpeg;base64," + base64.b64encode(b).decode()
missing, used, body, last = [], 0, [], None
for pid, sid, title, words, at in rows:
    if chap[sid] != last: last = chap[sid]; body.append(f"<h2>{html.escape(last)}</h2>")
    figs = []
    for n in pics.get(pid, []):
        d, s = TAG.get(n, ("", "")); u = jpg(n)
        if u is None: missing.append(n); figs.append(f'<p class="none"><b>Picture to come:</b> {html.escape(COME[n])}</p>'); continue
        used += 1; figs.append(f'<figure><img src="{u}" alt="{html.escape(n)}">' + (f'<b class="date">{html.escape(d)}</b>' if d else "") + (f'<b class="strip{" red" if s.isupper() else ""}">{html.escape(s)}</b>' if s else "") + "</figure>")
    body.append(f'<div class="row{"" if figs else " words"}"><div class="pics">{"".join(figs)}</div><div class="say"><span class="tc">{pid} · {int(at // 60)}:{int(at % 60):02d}</span><p>{html.escape(words)}</p></div></div>')
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>The Helicopter, script 1 with pictures</title><style>
@font-face{{font-family:Newsreader;src:url(data:font/woff2;base64,{base64.b64encode(FONT).decode()});font-weight:400 800}}
*{{box-sizing:border-box}}body{{margin:0;background:#EFE7D2;color:#242018;font-family:Newsreader,Georgia,serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
main{{max-width:1060px;margin:0 auto;padding:28px 22px 60px}}h1{{font-size:44px;line-height:1.05;margin:0 0 8px}}.eye{{font-size:15px;color:#7a6a4a;margin-bottom:8px}}.note{{font-size:17px;line-height:1.5;max-width:46em;margin:0 0 6px}}
h2{{font-size:30px;margin:34px 0 14px;padding-top:12px;border-top:4px solid #C03F27}}.row{{display:grid;grid-template-columns:61% 1fr;gap:22px;align-items:start;margin:0 0 18px;break-inside:avoid}}
.pics{{display:grid;gap:10px}}figure{{margin:0;position:relative;line-height:0}}img{{width:100%;border-radius:4px;box-shadow:0 1px 5px rgba(50,35,15,.35)}}.say p{{margin:4px 0 0;font-size:18.5px;line-height:1.48}}.tc{{font-size:13px;color:#8a7a58}}
.date,.strip{{position:absolute;left:2.6%;line-height:1;font-weight:700}}.date{{top:4%;font-size:17px;color:#242018;background:rgba(251,246,232,.82);padding:5px 9px 4px;border-radius:2px}}.strip{{bottom:5%;font-size:21px;background:#FBF6E8;padding:7px 12px 6px;box-shadow:0 2px 5px rgba(50,35,15,.35)}}.red{{color:#C03F27;letter-spacing:.04em}}
.none{{margin:0;border:2px dashed #b9a77c;border-radius:4px;padding:13px 16px 12px;font-size:16.5px;line-height:1.4;color:#5d5036}}.words{{grid-template-columns:1fr}}.words .pics{{display:none}}.words .say{{margin-left:61%;padding-left:22px}}
@media(max-width:700px){{.row{{grid-template-columns:1fr;gap:8px}}.words .say{{margin-left:0;padding-left:0}}h1{{font-size:34px}}.date{{font-size:13px}}.strip{{font-size:15px}}}}@media print{{h2{{break-after:avoid}}}}</style></head><body><main>
<div class="eye">Story of Everything Interesting · ep-008 · script 1 with pictures</div><h1>The Helicopter</h1>
<p class="note">The words are script 1, unchanged. The pictures show what we see at that moment and the look of the film. In the film people walk, blades turn, waves roll, and the pictures with numbers build up step by step.</p>
{f'<p class="note"><b>{used} of {used + len(missing)} pictures are here.</b> Where one is still missing, a line says what we will see.</p>' if missing else ""}
{"".join(body)}</main></body></html>"""
out = EP / f"pictures_v{V}.html"; out.write_text(page, encoding="utf-8")
js = pathlib.Path(tempfile.gettempdir()) / "hel_pdf.js"
js.write_text("""const {chromium}=require('playwright');const [,,src,pdf,shots]=process.argv;(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1060,height:1500}}),e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto('file:///'+src);await p.evaluate(()=>document.fonts.ready);const o=async()=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);const a=await o();
await p.pdf({path:pdf,width:'1060px',height:'1500px',printBackground:true,margin:{top:'26px',bottom:'26px',left:'0',right:'0'}});await p.screenshot({path:shots,fullPage:true});
await p.setViewportSize({width:390,height:800});console.log('overflow at 1060:',a,'at 390:',await o(),'script errors:',e.length);await b.close()})()""", encoding="utf-8")
root = subprocess.run("npm root -g", shell=True, capture_output=True, text=True, check=True).stdout.strip()
subprocess.run(["node", str(js), out.as_posix(), (EP / f"pictures_v{V}.pdf").as_posix(), (H / "_page.png").as_posix()], check=True, env={**os.environ, "NODE_PATH": root})
print(f"{len(rows)} paragraphs, {sum(len(r[3].split()) for r in rows)} words, {used} pictures in, {len(missing)} missing: {' '.join(missing)}")
print("paragraphs without a picture of their own:", " ".join(r[0] for r in rows if r[0] not in pics)); print(out.stat().st_size // 1024, "KB html,", (EP / f"pictures_v{V}.pdf").stat().st_size // 1024, "KB pdf")
