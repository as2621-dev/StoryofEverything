"""The Cable v4 review page: the restructured film (bird to satellite), one clip per shot, chapter by chapter.
Run from episodes/ep-004-cable after the final mix:  uv run --no-project --with numpy python -X utf8 review/build_v4_page.py <video> <map.json from retime.py> <drive link>"""
import json, pathlib, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
VIDEO, MAP, DRIVE = sys.argv[1:4]; TAG = "v4"
R = pathlib.Path("review"); OUT = R / TAG
for d in ("clips", "posters"): (OUT / d).mkdir(parents=True, exist_ok=True)
PLAN = {c["id"]: c["start_frame"] / 30 for c in json.loads(pathlib.Path("build_r4/plan.json").read_text())}
TOTAL = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VIDEO], capture_output=True, text=True).stdout)
M = json.loads(pathlib.Path(MAP).read_text(encoding="utf-8"))


def sh(t):
    """time in the first take of the narration -> time in this cut, whose long pauses are shorter"""
    return round(float(np.interp(t, M["old"], M["new"])), 3)


TITLES = {"0": "Intro: from a bird to a satellite", "1": "Chapter 1: The Pigeon", "2": "Chapter 2: The Telegraph", "3": "Chapter 3: The Cable, laying it",
          "4": "Chapter 3: The Cable, why it died", "5": "Chapter 4: The Glass", "6": "Chapter 5: The Satellite", "7": "The end"}
# chapter file, start inside it (s), what is on screen, narration
S = """
0|0|A pigeon flies over Brussels and races a steam train to Aachen|In 1850, the fastest way to get news from Brussels to the German city of Aachen was a pigeon. The train took about eight hours. The bird took about two.
0|14.1|Time slows down: one wingbeat against a message from London to Auckland|Today, a message can reach the other side of the planet in the time it takes that bird to beat its wings once.
0|22.6|Poles, wires and the first sea cable come up under the same bird|In between, we strung wires across the land, laid cables under the sea,
0|30.1|The bird climbs into space and its wings turn into solar panels|and filled the sky with satellites. So it is easy to think that everything we send now goes up.
0|39.2|The beams go out and the camera falls to the sea floor: more than 99%|It does not. More than ninety-nine percent of the data that crosses between continents runs along the bottom of the sea,
0|47.95|The cut cable next to a garden hose|in cables about as thick as a garden hose.
0|52.78|1850 and today, side by side|So how did we get from a bird to that?
0|56.62|The Earth in its shell of satellites, then the question|And with more than eleven thousand Starlink satellites over our heads, why do we still need a wire under the sea?
0|65.2|Five covered cards; each one opens on its word|The story has five chapters. The pigeon. The telegraph. The cable. The glass. And the satellite.
1|0|Card 1 opens to the full picture|Chapter one, the pigeon.
1|3.6|The map: two telegraph lines and the 75-mile gap|In 1850, a telegraph wire ran from Paris to Brussels, and another one ran from Aachen to Berlin. Between Brussels and Aachen, there was nothing. The gap was about seventy-five miles.
1|19.4|Reuter, his news, and 45 birds out of the pigeon house|Julius Reuter sold news, and he wanted to be first with it. So he hired forty-five pigeons to fly across the gap.
1|28.0|The whole trip from the side; the basket goes back by train|A homing pigeon flies only one way: home. So the birds lived in Aachen. Each day, they rode the train to Brussels in a basket.
1|38.06|The note is tied on and the bird flies home|There, someone tied a note with the stock prices to a bird and let it go, and the bird flew home.
1|45.4|One bird, and the world changes behind it: note, night, one way, ocean|It worked. But a pigeon could carry only a small note. It flew only by day, and only in one direction. And no pigeon could cross an ocean.
1|57.22|The poles close the gap and the pigeons sit down on the wire|By the spring of 1851, the wire had closed the gap, and the pigeons were out of work. How does a wire beat a bird?
2|0|Card 2 opens to the full picture|Chapter two, the telegraph.
2|3.65|Battery, switch and a long wire; the finger presses and lets go|How do you send a word down a wire? You need a battery, a switch and a very long wire. Press the switch, and electricity runs down the wire. Let go, and it stops.
2|18.5|The far end: coil, iron, arm, paper strip, spring|At the far end, the wire is wound around a piece of iron. When the electricity arrives, the iron turns into a magnet. It pulls down a metal arm, and the arm presses a mark into a moving strip of paper. When the electricity stops, a spring pulls the arm back up.
2|37.8|A dot, a dash, then the letters|A short press makes a dot. A long press makes a dash. Every letter has its own pattern.
2|45.6|Washington to Baltimore: four words against a pigeon|In May 1844, Samuel Morse sent four words from Washington to Baltimore, about forty miles away: What hath God wrought. A pigeon would have needed about an hour. The words arrived as fast as he could tap them.
2|63.5|The current fades along the poles; a relay hut|But the longer the wire, the weaker the electricity gets. So every so often along the line, there was a relay:
2|71.2|Inside the hut: the weak current closes the switch for a strong one|another magnet, another switch and a fresh battery. The weak current only had to work the magnet. The magnet closed the switch, and a strong new current ran on down the next wire.
2|84.15|Hut after hut across the country|Relay after relay, a message could cross a whole country.
2|89.3|The bare wire goes into the sea and leaks|Until it came to the sea. Salt water carries electricity, so a bare wire in the sea leaks.
2|97.32|Ten days by steamer, and the question|News still crossed the Atlantic by ship, and that took about ten days. So how do you take a wire across an ocean?
3|0|Card 3 opens to the full picture|Chapter three, the cable.
3|3.95|The leaking wire needs a coat; the map flies to Southeast Asia|The wire needed a coat. The answer came from a tree in Southeast Asia.
3|9.6|Sap runs down the tree and dries into gum|Its sap dries into a gum called gutta-percha.
3|13.9|Soft in hot water, hard again when cold|In hot water, it goes as soft as clay. When it cools, it sets hard again,
3|19.5|It does not rot in the sea; the forest comes down for it|and sea water does not rot it. Tens of thousands of trees were cut down for it.
3|25.8|The press puts the gum around the wire: one smooth, even coat, same centre as the copper|In 1847, in Berlin, a machine pressed the warm gum around a copper wire in one smooth coat.
3|33.5|The finished cable, the English Channel, and Reuter in London|Four years later, a cable made that way, wrapped in iron, was laid under the English Channel, and it worked. Reuter moved to London, and his stock prices went under the sea.
3|46.0|20 miles against 2,000 miles, at one scale|The Channel is about twenty miles wide. The Atlantic is about two thousand.
3|52.3|The plan of 1858 on the map|In 1858, two warships sailed out, each one carrying half of a cable. The plan was to meet in the middle of the ocean, join the two halves, and sail apart, letting the cable down behind them.
3|65.25|The storm, then the cable breaks three times|First they ran into a storm. Then the cable broke, three times.
3|71.08|Joined once more, and it holds from shore to shore|At the end of July, they joined it once more, and this time it held, all the way from Ireland to Newfoundland.
3|80.0|The Queen's 98 words, 16 hours|On the sixteenth of August, Queen Victoria sent a message to the American president. It was ninety-eight words long, and it took sixteen hours to get across. That is about ten minutes a word. But by ship, it would have taken ten days.
3|97.3|Fireworks set City Hall on fire|In New York, people set off fireworks over City Hall, and the fireworks set City Hall on fire. The roof burned, and the wooden statue of Justice fell through into the hall below.
3|109.75|The parade above, the dying signal below|On the first of September, the city held a big parade for the cable. Those same days, its signals were fading. Within weeks, the line was dead.
4|0|The 1858 cable cut open: every layer round the same centre|To see what went wrong, cut the cable open. In the middle is copper, to carry the current. Around the copper is the gum, to keep the current in. Around the gum is tarred hemp, and around that, iron wire, to keep the cable from snapping.
4|18.3|The gum went soft in the sun|The first problem was the gum. The cable had waited for months before it was laid, some of it out in the summer sun. In places, the gum had gone soft.
4|29.1|2,000 miles with no relay|The second problem was the distance. On land, a relay makes the signal strong again. Under the sea, there was no relay.
4|39.1|A long hose fills slowly: a sharp tap comes out as a slow swell|And a very long cable fills up with electricity slowly, like a long hose fills with water. So a sharp tap in Ireland came out in Newfoundland as a slow, weak swell.
4|50.95|Whitehouse pushes harder|Two men had two answers. Wildman Whitehouse, the company's electrician, pushed harder, with up to about two thousand volts.
4|59.3|Thomson's tiny mirror and its spot of light|William Thomson listened better. He hung a tiny mirror on a thread, with a magnet on its back. Even a very weak current could turn it, and a spot of light swung across a scale.
4|73.05|The current breaks through the thin gum|But Whitehouse's high voltage was pushing on gum that was already weak. Somewhere on the sea floor, it gave way, and the current leaked into the sea.
4|83.95|Seven empty years, and the news of Lincoln by ship|It was seven years before anyone tried the Atlantic again. When Abraham Lincoln was shot, in April 1865, the news still took twelve days to reach London.
4|94.75|The Great Eastern sets out, and the cable snaps|That summer, the biggest ship in the world set out, the Great Eastern. She could carry the whole cable by herself. Two days short of Newfoundland, the cable snapped, and the end sank in water two miles deep.
4|110.4|1866: a new cable, then a hook on a two-mile rope|In 1866, she came back and laid another one, and this one worked. But the crew was not done. They went back for the cable they had lost. They let down a hook on a rope two miles long, dragged it across the sea floor, and caught it.
4|129.0|Two cables; the Queen's message in 12 minutes|They joined it to new cable and took it the rest of the way. Now there were two cables across the Atlantic, and the Queen's message would have taken about twelve minutes.
4|139.5|One message at a time, and a crowd of messages behind it|But it was still one message at a time. How do you send a million at once?
5|0|Card 4 opens to the full picture|Chapter four, the glass.
5|4.3|Dots, voices, and Charles Kao's thread of glass|For more than a hundred years, the cables carried electricity: first dots and dashes, then voices. In 1966, an engineer named Charles Kao worked out that a thread of glass could carry light instead.
5|18.95|Cloudy glass against clear glass|The trouble was the glass. It was so impure that light faded out after about sixty-five feet. If the glass was pure enough, Kao said, light could go sixty miles.
5|31.75|A rod of glass is pulled into a thread|To make the thread, a rod of very pure glass is heated until it goes soft, and pulled out as thin as a hair. One rod makes many miles of it.
5|42.25|Inside the thread: the light bounces along|Light goes in at one end. It hits the side at such a low angle that it bounces back in, again and again, all the way to the far end.
5|52.35|Morse's dots, then flashes too fast to see|The message is still on and off, like Morse's dots and dashes. But now it flashes billions of times a second.
5|60.1|1988: 40,000 calls at once, and relays on the sea floor|In 1988, the first glass cable crossed the Atlantic. It could carry about forty thousand phone calls at once. And the relays are on the sea floor now. About every forty or fifty miles, an amplifier makes the light bright again.
5|74.6|1858 and today, end to end: the same three jobs, round one centre|Cut a modern cable open, and it is the same idea as in 1858: a thread to carry the signal, a coat to keep the sea out, and steel to keep it from snapping.
5|86.05|The world's 600 cables draw themselves|There are about six hundred cables on the sea floor today.
5|91.5|Tonga hangs on one cable|Cables still break. The islands of Tonga, in the Pacific, had one cable to the rest of the world.
5|99.0|The volcano tears it apart and the islands go dark|In January 2022, a volcano blew up under the sea and tore it apart. About a hundred thousand people were cut off.
5|108.75|The same hook as in 1866|A ship had to sail out, let down a hook and pull up the broken ends, just like in 1866. The crew put in about fifty-seven miles of new cable. It took thirty-eight days.
5|122.15|A dish, and the only way out|Until then, there was only one way to get a message out: up.
6|0|Card 5 opens to the full picture|Chapter five, the satellite.
6|3.85|The relay hut goes up into the sky and becomes a satellite|A satellite is a relay in the sky. It catches a radio signal from the ground and sends it down again somewhere else.
6|11.45|Telstar: live television for twenty minutes at a time|In 1962, a satellite called Telstar carried live television across the Atlantic for the first time. But it was moving, and each time it came around, it could link the two sides for only about twenty minutes.
6|24.7|22,000 miles up, it turns with the Earth|So the next ones went much higher. Twenty-two thousand miles up, a satellite takes one day to go around the Earth, so it seems to stand still in the sky.
6|35.2|To scale: a question, an answer, half a second|But that is a long way for a message to go. Ask a question, and you wait half a second for the answer.
6|43.2|SpaceX flies low|SpaceX went the other way. Its satellites fly low, about three hundred miles up, so the wait almost disappears.
6|49.95|One after another across the sky|But down there, each one crosses your sky in a few minutes. So you need another one right behind it, and another one behind that.
6|57.95|2019: the first launch, by night|The first ones went up in 2019.
6|60.5|More than 11,000 of them, one dot each|Now there are more than eleven thousand, and the network is called Starlink.
6|64.55|Inside the dish: hundreds of antennas aim one beam|How does a dish on a roof keep up with them? It does not turn. Inside it are hundreds of tiny antennas, and together they aim a radio beam at one satellite, follow it, and jump to the next.
6|77.85|Down to the ground, or along by laser|The satellite sends your message back down to a station on the ground. If there is no station nearby, the satellites pass it along to each other with lasers.
6|86.6|The station plugs into the glass; 5G does the same|And the station on the ground is plugged into a glass cable. 5G is the same story. It is radio, but only from your phone to the nearest tower, usually a few miles at most. Soon after that, your message is in a cable in the ground.
7|0|All the satellites together: 450|So why do we still need a wire under the sea? In 2025, SpaceX said all its satellites together could carry about four hundred and fifty trillion bits a second.
7|12.72|One new cable: 480. And about 600 cables|One new cable, from America to Spain, is built to carry four hundred and eighty. SpaceX keeps adding more. But there are about six hundred cables.
7|23.95|A ship, a plane, an island; the rest goes through the glass|Satellites reach the places a cable cannot: a ship, a plane, an island whose cable has just snapped. Between continents, almost everything else goes through the glass.
7|36.85|The Queen's message four times: ship, 1858, 1866, today|By ship, the Queen's message would have taken ten days. The first cable took sixteen hours. The next one took twelve minutes. Now it takes a thirtieth of a second.
7|49.45|The bird again, with the satellites above it|In 1850, the fastest thing we had was a bird. The birds are still up there, and now the satellites are up there with them.
7|57.9|The message falls from a phone to the sea floor, into the glass|But the message goes the other way. It goes down to the beach, into the water, and along the bottom of the sea, in the dark, through a thread of glass.
"""
# a clip never starts inside a word: its start moves to the quietest moment close by
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "audio/narration.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
lv = 10 * np.log10(np.convolve((pcm[:len(pcm) // 160 * 160].reshape(-1, 160) ** 2).mean(1), np.ones(8) / 8, "same") + 1e-9)  # 10 ms steps, 80 ms wide


def gap(t):
    k = np.arange(max(0, int(t * 100) - 70), min(len(lv), int(t * 100) + 36)); return float(k[np.argmin(lv[k] + 14 * np.abs(k / 100 - t))]) / 100 if t > 0 else 0.0


clips, n = [], {}
for ln in S.strip().splitlines():
    ch, t, kind, line = ln.split("|"); n[ch] = n.get(ch, 0) + 1
    clips.append(dict(id=f"v4-{ch}-{n[ch]}", ch=ch, start=sh(gap(PLAN["c" + ch] + float(t))), kind=kind, line=line))
for a, b in zip(clips, clips[1:] + [None]): a["end"] = b["start"] if b else TOTAL
assert all(c["end"] - c["start"] > 1.5 for c in clips), [c["id"] for c in clips if c["end"] - c["start"] <= 1.5]
(R / "clips.v4.json").write_text(json.dumps(clips, indent=1, ensure_ascii=False), encoding="utf-8")


def cut(c):
    s, d = c["start"], c["end"] - c["start"]
    a, b = OUT / "clips" / f"{c['id']}.mp4", OUT / "posters" / f"{c['id']}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", VIDEO, "-t", f"{d:.3f}", "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(a)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s + min(d * .6, d - .1):.3f}", "-i", VIDEO, "-frames:v", "1", "-vf", "scale=640:360", "-q:v", "5", str(b)], check=True)


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex: list(ex.map(cut, clips))
    data = {"title": "The Cable, cut v4", "drive": DRIVE, "total": round(TOTAL, 1),
            "shots": [{"id": c["id"], "n": i + 1, "sec": c["ch"], "secTitle": TITLES[c["ch"]], "start": round(c["start"], 2), "dur": round(c["end"] - c["start"], 2), "kind": c["kind"], "line": c["line"], "clip": f"{TAG}/clips/{c['id']}.mp4", "poster": f"{TAG}/posters/{c['id']}.jpg"} for i, c in enumerate(clips)],
            "collection": "notes-v4", "prev": "notes-v3"}
    h = (R / "index.v3.html").read_text(encoding="utf-8")

    def rep(a, b):
        global h
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)

    rep(next(l for l in h.splitlines() if l.startswith("const DATA = ")), "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";")
    rep("<title>The Cable, cut v3 draft 2 review</title>", "<title>The Cable, cut v4 review</title>")
    rep("The Cable, cut v3 draft 2. Each of the 43 shots", f"The Cable, cut v4. Each of the {len(clips)} shots")
    rep('Object.assign(document.createElement("span"), { textContent: "Section " + s.sec }), s.secTitle', 's.secTitle')
    rep('"You said (old shot " + d.n + "): "', '"You said" + (d.n ? " (old shot " + d.n + ")" : "") + ": "')  # a note about the whole film has no shot number
    (R / "index.html").write_text(h, encoding="utf-8")
    print(len(clips), "clips,", round(sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6, 1), "MB")
