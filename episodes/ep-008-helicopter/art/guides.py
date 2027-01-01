"""My own simple shape drawings of machines that have no free photo -> guides/<name>.png (given to the picture generator, never shown).
VS-300 of 14 September 1939 (open tube frame, Sikorsky archives), Igor's machine of 1909 (archives, drawing H-1), the Wrights' toy (their own words, facts H42)."""
import pathlib, subprocess, textwrap
H = pathlib.Path(__file__).resolve().parent / "guides"
T = lambda pts, w=7, c="#7d868c": "".join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for a, b in pts)
wheel = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2f3336"/><circle cx="{x}" cy="{y}" r="{r*.42}" fill="#9aa3a8"/>'
vs = ('<path d="M60 262L760 246L760 256L60 268ZM790 246L1380 214L1380 224L790 256Z" fill="#5b6469"/><path d="M770 244L560 120L548 128L752 252Z" fill="#8a9398"/>'          # three blades
 + T([((776, 200), (776, 330)), ((776, 190), (735, 246)), ((776, 190), (830, 244))], 12)
 + '<path d="M700 330H850V380H700Z" fill="#8a9398"/><path d="M850 370L1030 398L1030 436L850 420Z" fill="#6d767b"/><path d="M1030 400L1148 424L1150 470L1112 552L1040 548Z" fill="#a4acb0"/><path d="M1148 428H1204V452H1148Z" fill="#6d767b"/>'  # box, tail box, fin, tail tube
 + '<path d="M1212 396Q1224 418 1212 440Q1200 418 1212 396ZM1212 440Q1224 462 1212 484Q1200 462 1212 440Z" fill="#5b6469"/>'                                              # tail rotor
 + '<path d="M760 420H880V560H760Z" fill="#50585d"/><circle cx="792" cy="402" r="24" fill="#d9d3c2"/>'                                                              # engine, tank
 + T([((412, 520), (700, 528)), ((412, 520), (470, 584)), ((470, 584), (860, 590)), ((470, 584), (540, 524)), ((540, 524), (610, 588)), ((610, 588), (690, 528)), ((690, 528), (760, 590)), ((735, 330), (735, 580)), ((850, 380), (760, 590)), ((850, 380), (880, 590)), ((850, 380), (1030, 660)), ((1020, 436), (880, 590)), ((1030, 436), (1040, 640)), ((880, 590), (1030, 660)), ((700, 590), (540, 668)), ((580, 588), (530, 660)), ((412, 520), (402, 590)), ((424, 512), (460, 380))])
 + wheel(402, 610, 26) + wheel(516, 672, 34) + wheel(1040, 668, 40)
 + '<path d="M640 440Q650 340 690 352Q712 366 706 470L600 500L560 576H530L556 476Z" fill="#2b2d30"/><circle cx="640" cy="342" r="19" fill="#e2b493"/><path d="M606 330H664V324H652Q650 300 632 302Q616 304 616 324H606Z" fill="#3a3d40"/>')   # Igor
blade = lambda y, s: f'<path d="M700 {y-8}H470Q300 {y-44} 180 {y-20}Q130 {y} 180 {y+20}Q300 {y+30} 470 {y+8}H700ZM700 {y-8}H930Q1100 {y-44} 1220 {y-20}Q1270 {y} 1220 {y+20}Q1100 {y+30} 930 {y+8}H700Z" fill="#d8c8a0"/>' + T([((700, y - 70 * s), (430, y)), ((700, y - 70 * s), (970, y))], 3)
h1 = (blade(130, 1) + blade(290, -1) + '<path d="M690 50H710V700H690Z" fill="#8a9398"/>' + T([((560, 420), (840, 420)), ((560, 420), (560, 730)), ((840, 420), (840, 730)), ((560, 575), (840, 575)), ((560, 720), (840, 720))], 18, "#a9794a")
 + T([((560, 420), (840, 575)), ((840, 420), (560, 575)), ((560, 575), (840, 720)), ((840, 575), (560, 720))], 3) + '<path d="M620 620H760V712H620Z" fill="#50585d"/><circle cx="650" cy="640" r="16" fill="#9aa3a8"/>')
wing = lambda y, c: f'<path d="M700 {y}Q600 {y-70} 430 {y-46}Q400 {y-6} 440 {y+20}Q600 {y+34} 700 {y}ZM700 {y}Q800 {y+70} 970 {y+46}Q1000 {y+6} 960 {y-20}Q800 {y-34} 700 {y}Z" fill="{c}"/>'
toy = (T([((684, 190), (684, 600)), ((716, 190), (716, 600))], 9, "#b98f4e") + '<path d="M700 200' + "".join(f'q{9 if i%2 else -9} 12 0 24' for i in range(16)) + '" stroke="#8b4a32" stroke-width="7"/><path d="M672 170H728V206H672ZM672 590H728V626H672Z" fill="#c49a6c"/><path d="M696 120H704V170H696ZM696 626H704V690H696Z" fill="#7d868c"/>' + wing(128, "#efe3c4") + wing(676, "#e6d5ae"))
for n, b in {"vs300": vs, "h1": h1, "toy": toy}.items():
    (H / f"{n}.html").write_text(f'<body style="margin:0;background:#f3ead6"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 788" width="1344" height="756" fill="none">{b}</svg>', encoding="utf-8")
js = H / "_shot.js"
js.write_text(textwrap.dedent("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1344,height:756}});
for(const n of process.argv.slice(3)){await p.goto('file:///'+process.argv[2]+'/'+n+'.html');await p.screenshot({path:process.argv[2]+'/'+n+'.png'})}await b.close()})()"""), encoding="utf-8")
root = subprocess.run("npm root -g", shell=True, capture_output=True, text=True, check=True).stdout.strip()
import os
subprocess.run(["node", str(js), H.as_posix(), "vs300", "h1", "toy"], check=True, env={**os.environ, "NODE_PATH": root})
print(*sorted(p.name for p in H.glob("*.png")))
