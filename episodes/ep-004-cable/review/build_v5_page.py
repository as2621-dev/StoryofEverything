"""The Cable v5 review page: the final version after the owner's 13 notes on v4, one clip per shot, chapter by chapter.
The whole narration is a new take, so every clip is cut again; none of v4's clips can be reused.
Run from episodes/ep-004-cable after the final mix:  uv run --no-project --with numpy python -X utf8 review/build_v5_page.py <video> <drive link> [--page-only]"""
import json, pathlib, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, DRIVE = sys.argv[1:3]; TAG = "v5"
R = pathlib.Path("review"); OUT = R / TAG
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
PLAN = {c["id"]: c["start_frame"] / 30 for c in json.loads(pathlib.Path("build_r5/plan.json").read_text())}
TOTAL = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout)
TITLES = {"0": "Intro: from a bird to a satellite", "1": "Chapter 1: The Pigeon", "2": "Chapter 2: The Telegraph", "3": "Chapter 3: The Cable, laying it",
          "4": "Chapter 3: The Cable, why it died", "5": "Chapter 4: The Glass", "6": "Chapter 5: The Satellite", "7": "The end"}
# part, start inside it (s), what is on screen, narration
S = """
0|0|A pigeon flies over Brussels and races a steam train to Aachen|In 1850, the fastest way to get news from Brussels to the German city of Aachen was a pigeon. The train took about eight hours. The bird took about two.
0|12.3|Time slows down: one wingbeat, and a message is already in Auckland|Today, a message can reach the other side of the planet in the time it takes that bird to beat its wings once.
0|20.1|Poles, wires and the first sea cable come up under the same bird|In between, we strung wires across the land, laid cables under the sea,
0|25.0|The bird climbs into space and its wings turn into solar panels|and filled the sky with satellites. So it is easy to think that everything we send now goes up.
0|31.1|The beams go out and the camera falls to the sea floor: more than 99%|It does not. More than ninety-nine percent of the data that crosses between continents runs along the bottom of the sea,
0|38.7|The cut cable next to a garden hose|in cables about as thick as a garden hose.
0|42.1|1850 and today, side by side|So how did we get from a bird to that?
0|46.1|The Earth in its shell of satellites, then the question|And with more than eleven thousand Starlink satellites over our heads, why do we still need a wire under the sea?
0|53.3|Five covered cards; each one opens on its word|The story has five chapters. The pigeon. The telegraph. The cable. The glass. And the satellite.
1|0|Card 1 opens to the full picture|Chapter one, the pigeon.
1|3.9|Reuter in Aachen, first with the news|In 1850, Julius Reuter sold news in Aachen, and he wanted to be first with it.
1|10.2|The map: Brussels and Aachen, 75 miles apart, and no wire yet|The stock prices he needed were in Brussels, about seventy-five miles away.
1|14.4|45 birds come out of the pigeon house|So he hired forty-five pigeons.
1|16.7|The whole trip from the side; the basket goes back by train|A homing pigeon flies only one way: home. So the birds lived in Aachen. Each day, they rode the train to Brussels in a basket.
1|26.6|The note is tied on and the bird flies home|There, someone tied a note with the stock prices to a bird and let it go, and the bird flew home.
1|32.7|One bird, and the world changes behind it: note, night, one way, ocean|It worked. But a pigeon could carry only a small note. It flew only by day, and only in one direction. And no pigeon could cross an ocean.
1|42.4|Only now the telegraph: two lines and the gap between them|Meanwhile, the telegraph was getting closer. One wire already ran from Paris to Brussels, and another one ran from Aachen to Berlin. Only the stretch between Brussels and Aachen was missing.
1|53.9|The poles close the gap and the pigeons sit down on the wire|By the spring of 1851, the wire had closed the gap, and the pigeons were out of work. How does a wire beat a bird?
2|0|Card 2 opens to the full picture|Chapter two, the telegraph.
2|4.0|A real message first: Morse, Washington to Baltimore, against a pigeon|Six years before Reuter's pigeons, in May 1844, Samuel Morse sent four words from Washington to Baltimore, about forty miles away: What hath God wrought. A pigeon would have needed about an hour. The words arrived as fast as he could tap them.
2|20.6|Now how it works: battery, switch and a long wire|So how do you send a word down a wire? You need a battery, a switch and a very long wire. Press the switch, and electricity runs down the wire. Let go, and it stops.
2|35.1|The far end: coil, iron, arm, paper strip, spring|At the far end, the wire is wound around a piece of iron. When the electricity arrives, the iron turns into a magnet. It pulls down a metal arm, and the arm presses a mark into a moving strip of paper. When the electricity stops, a spring pulls the arm back up.
2|53.75|A dot, a dash, then the letters|A short press makes a dot. A long press makes a dash. Every letter has its own pattern.
2|61.7|The current fades along the poles; a relay hut|But the longer the wire, the weaker the electricity gets. So every so often along the line, there was a relay:
2|69.5|Inside the hut: the weak current closes the switch for a strong one|another magnet, another switch and a fresh battery. The weak current only had to work the magnet. The magnet closed the switch, and a strong new current ran on down the next wire.
2|81.9|Hut after hut across the country|Relay after relay, a message could cross a whole country.
2|86.4|The bare wire goes into the sea and leaks|Until it came to the sea. Salt water carries electricity, so a bare wire in the sea leaks.
2|93.7|Ten days by steamer, and the question|News still crossed the Atlantic by ship, and that took about ten days. So how do you take a wire across an ocean?
3|0|Card 3 opens to the full picture|Chapter three, the cable.
3|4.0|The leaking wire needs a coat; the map flies to Southeast Asia|The wire needed a coat. The answer came from a tree in Southeast Asia.
3|9.3|Sap runs down the tree and dries into gum|Its sap dries into a gum called gutta-percha.
3|12.9|Soft in hot water, hard again when cold|In hot water, it goes as soft as clay. When it cools, it sets hard again,
3|18.6|It does not rot in the sea; the forest comes down for it|and sea water does not rot it. Tens of thousands of trees were cut down for it.
3|24.3|The press puts the gum around the wire: one smooth, even coat|In 1847, in Berlin, a machine pressed the warm gum around a copper wire in one smooth coat.
3|31.6|The finished cable, the English Channel, and Reuter in London|Four years later, a cable made that way, wrapped in iron, was laid under the English Channel, and it worked. Reuter moved to London, and his stock prices went under the sea.
3|42.8|The problem: 20 miles worked, but the Atlantic is 2,000|That worked for the Channel, which is only about twenty miles wide. But the Atlantic is about two thousand.
3|49.3|The problem, drawn: 2,000 miles of cable on one drum, and one ship|How do you lay a cable that long?
3|52.75|The plan of 1858 on the map|In 1858, two warships sailed out, each one carrying half of a cable. The plan was to meet in the middle of the ocean, join the two halves, and sail apart, letting the cable down behind them.
3|67.5|The storm, then the cable breaks three times|First they ran into a storm. Then the cable broke, three times.
3|73.2|Joined once more, and it holds from shore to shore|At the end of July, they joined it once more, and this time it held, all the way from Ireland to Newfoundland.
3|81.4|The Queen's 98 words, 16 hours|On the sixteenth of August, Queen Victoria sent a message to the American president. It was ninety-eight words long, and it took sixteen hours to get across. That is about ten minutes a word. But by ship, it would have taken ten days.
3|98.7|So excited that they almost burn down City Hall|In New York, people were so excited that they almost burned down City Hall. Their fireworks set the roof on fire, and the wooden statue of Justice fell through into the hall below.
3|110.7|The parade above, the dying signal below|On the first of September, the city held a big parade for the cable. Those same days, its signals were fading. Within weeks, the line was dead.
4|0|The 1858 cable cut open: every layer round the same centre|To see what went wrong, cut the cable open. In the middle is copper, to carry the current. Around the copper is the gum, to keep the current in. Around the gum is tarred hemp, and around that, iron wire, to keep the cable from snapping.
4|18.1|The gum went soft in the sun|The first problem was the gum. The cable had waited for months before it was laid, some of it out in the summer sun. In places, the gum had gone soft.
4|28.8|2,000 miles with no relay|The second problem was the distance. On land, a relay makes the signal strong again. Under the sea, there was no relay.
4|37.9|A long hose fills slowly: a sharp tap comes out as a slow swell|And a very long cable fills up with electricity slowly, like a long hose fills with water. So a sharp tap in Ireland came out in Newfoundland as a slow, weak swell.
4|50.0|Whitehouse pushes harder|Wildman Whitehouse, the cable company's electrician, had an answer: push harder, with up to about two thousand volts.
4|58.8|And it breaks: the current bursts through the soft gum|But he was pushing on gum that was already weak. Somewhere on the sea floor, it gave way, and the current leaked into the sea.
4|68.1|Seven empty years, and the news of Lincoln by ship|It was seven years before anyone tried the Atlantic again. When Abraham Lincoln was shot, in April 1865, the news still took twelve days to reach London.
4|79.2|The Great Eastern sets out, and the cable snaps|That summer, the biggest ship in the world set out, the Great Eastern. She could carry the whole cable by herself. Two days short of Newfoundland, the cable snapped, and the end sank in water two miles deep.
4|94.6|1866: a new cable, then a hook on a two-mile rope|In 1866, she came back and laid another one, and this one worked. But the crew was not done. They went back for the cable they had lost. They let down a hook on a rope two miles long, dragged it across the sea floor, and caught it.
4|113.3|Two cables across the Atlantic|They joined it to new cable and took it the rest of the way. Now there were two cables across the Atlantic.
4|120.6|Nobody pushes; Thomson listens better, with a tiny mirror|And this time, nobody pushed harder. A scientist named William Thomson had a way to listen better. He hung a tiny mirror on a thread, with a magnet on its back. Even a very weak current could turn it, and a spot of light swung across a scale.
4|139.2|The Queen's message in 12 minutes|Now the Queen's message would have taken about twelve minutes.
4|142.5|One message at a time, and a crowd of messages behind it|But it was still one message at a time. How do you send a million at once?
5|0|Card 4 opens to the full picture|Chapter four, the glass.
5|4.6|Dots, then voices, on the electric cable|For more than a hundred years, the cables carried electricity: first dots and dashes, then voices.
5|13.4|Charles Kao tries light and glass|Then, in the 1960s, an engineer named Charles Kao was experimenting with light and glass.
5|21.6|The light fades in dirty glass; he takes the dirt out|In the glass they had then, light faded out after about sixty-five feet. But Kao found that the glass was not to blame. The dirt in it was.
5|32.4|In very clear glass, the light just keeps going|Shine a light into very clear glass, and it just keeps going, for sixty miles.
5|38.6|Inside the thread: the light bounces along|Take a long, thin thread of that glass. Light goes in at one end. It hits the side at such a low angle that it bounces back in, again and again, all the way to the far end.
5|51.7|The old cable against the thread: a slow swell, and a flash|In the old cable, a sharp tap became a slow swell. A flash of light stays a flash, and it crosses the ocean at the speed of light.
5|61.8|Kao goes from one glass factory to the next|Kao was so excited that he went from one glass factory to the next to tell people about it. In 1970, the first thread that clear was made.
5|71.5|How it is made: a rod of glass is pulled into a thread|To make the thread, a rod of very pure glass is heated until it goes soft, and pulled out as thin as a hair. One rod makes many miles of it.
5|82.7|The thread becomes a cable; 40,000 calls at once|With that, they could build a cable. In 1988, the first glass cable crossed the Atlantic. It could carry about forty thousand phone calls at once.
5|94.7|Morse's dots, then flashes too fast to see|The message is still on and off, like Morse's dots and dashes. But now it flashes billions of times a second.
5|103.2|The relays are on the sea floor now|The relays are on the sea floor now. About every forty or fifty miles, an amplifier makes the light bright again.
5|110.9|1858 and today, end to end: the same three jobs|Cut a modern cable open, and it is the same idea as in 1858: a thread to carry the signal, a coat to keep the sea out, and steel to keep it from snapping.
5|123.4|The world's 600 cables draw themselves|There are about six hundred cables on the sea floor today.
5|128.1|Tonga hangs on one cable|Cables still break. The islands of Tonga, in the Pacific, had one cable to the rest of the world.
5|135.4|The volcano tears it apart and the islands go dark|In January 2022, a volcano blew up under the sea and tore it apart. About a hundred thousand people were cut off.
5|144.6|The same hook as in 1866|A ship had to sail out, let down a hook and pull up the broken ends, just like in 1866. The crew put in about fifty-seven miles of new cable. It took thirty-eight days.
5|157.8|A dish, and the only way out|Until then, there was only one way to get a message out: up.
6|0|Card 5 opens to the full picture|Chapter five, the satellite.
6|4.2|The relay hut goes up into the sky and becomes a satellite|A satellite is a relay in the sky. It catches a radio signal from the ground and sends it down again somewhere else.
6|12.4|Straight to the low satellites: Starlink, 300 miles up|SpaceX's Starlink satellites fly low, about three hundred miles up.
6|17.6|One after another across the sky|Each one crosses your sky in a few minutes, so there has to be another one right behind it.
6|23.0|2019: the first launch, by night|The first ones went up in 2019.
6|25.4|More than 11,000 of them, one dot each|Now there are more than eleven thousand.
6|28.3|Up by radio, and straight down to a station|A dish on your roof sends your message up by radio. If there is a station on the ground nearby, the satellite sends it straight back down.
6|37.3|No station: along by laser, from one satellite to the next|If there is not, it passes the message to the next satellite with a laser. That one passes it to the next, and the next, until there is a station below.
6|47.0|The station plugs into the glass cable, and the chapter stops there|And that station is plugged into a glass cable.
7|0|All the satellites together: 450|So why do we still need a wire under the sea? In 2025, SpaceX said all its satellites together could carry about four hundred and fifty trillion bits a second.
7|12.0|One new cable: 480. And about 600 cables|One new cable, from America to Spain, is built to carry four hundred and eighty. SpaceX keeps adding more. But there are about six hundred cables.
7|23.2|A ship, a plane, an island; the rest goes through the glass|Satellites reach the places a cable cannot: a ship, a plane, an island whose cable has just snapped. Between continents, almost everything else goes through the glass.
7|35.8|The Queen's message four times: ship, 1858, 1866, today|By ship, the Queen's message would have taken ten days. The first cable took sixteen hours. The next one took twelve minutes. Now it takes a thirtieth of a second.
7|48.1|The bird again, with the satellites above it, and the film ends|In 1850, the fastest thing we had was a bird. The birds are still up there, and now the satellites are up there with them.
"""
# the lines above, one after another, are the whole narration, word for word
said = " ".join(l.split("|")[3] for l in S.strip().splitlines()); want = " ".join(p["text"] for p in json.loads(pathlib.Path("final_v5/ep/audio/timeline.json").read_text(encoding="utf-8")))
assert said.split() == want.split(), next((a, b, i) for i, (a, b) in enumerate(zip(said.split() + [""], want.split() + [""])) if a != b)
# a clip never starts inside a word: its start moves to the quietest moment close by
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "final_v5/ep/audio/narration.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
lv = 10 * np.log10(np.convolve((pcm[:len(pcm) // 160 * 160].reshape(-1, 160) ** 2).mean(1), np.ones(8) / 8, "same") + 1e-9)  # 10 ms steps, 80 ms wide


def gap(t):
    k = np.arange(max(0, int(t * 100) - 45), min(len(lv), int(t * 100) + 36)); return float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > 0 else 0.0


clips, n = [], {}
for ln in S.strip().splitlines():
    ch, t, kind, line = ln.split("|"); n[ch] = n.get(ch, 0) + 1; f = PLAN["c" + ch] + float(t)
    clips.append(dict(id=f"v5-{ch}-{n[ch]}", ch=ch, start=round(f if float(t) == 0 else gap(f), 3), kind=kind, line=line))
for a, b in zip(clips, clips[1:] + [None]): a["end"] = b["start"] if b else TOTAL
assert all(c["end"] - c["start"] > 1.5 for c in clips), [c["id"] for c in clips if c["end"] - c["start"] <= 1.5]
(R / "clips.v5.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")


def cut(c):
    s, d = c["start"], c["end"] - c["start"]
    a, b = OUT / "clips" / f"{c['id']}.mp4", OUT / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)


if __name__ == "__main__":
    if "--page-only" not in sys.argv:
        with ThreadPoolExecutor(6) as ex: list(ex.map(cut, clips))
    data = {"title": "The Cable, final version (v5)", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v5", "prev": "notes-v4"}
    h = (R / "index.v4.html").read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>The Cable, cut v4 review</title>", "<title>The Cable, final version (v5) review</title>")
    rep("The Cable, cut v4. Each of the 83 shots", f"The Cable, final version (v5). Each of the {len(clips)} shots")
    (R / "index.html").write_text(h, encoding="utf-8")
    print(len(clips), "clips,", round(sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6, 1), "MB")
