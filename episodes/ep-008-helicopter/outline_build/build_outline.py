"""Builds episodes/ep-008-helicopter/outline.html, outline 3 (one plain file). The words are in FRAMES, STEPS, SPARES and CH below,
the drawings in pictures.py and pictures.css, the page around them in outline_template.html, the links in sources.json.
Outlines 1 and 2 and their builders are kept in ../outline-v1.html, ../outline-v2.html, v1/ and v2/."""
import html
import json
import pathlib

import pictures as pic

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "outline.html"
RUN = 820  # seconds

svg = lambda what, label, box="240 170": f'<svg viewBox="0 0 {box}" role="img" aria-label="{html.escape(label)}">{what}</svg>'

# ---------- the opening, shot by shot ----------
FRAMES = [
    ("He swings a thin ruler. When he tilts it, the air pushes his arm up.", "Leonardo da Vinci in his room in Milan. He swings a tilted ruler through the air, and his arm goes up."),
    ("He draws a huge screw of cloth that people push round.", "A hand with a quill draws the flying screw on a sheet of paper."),
    ("He writes how to try it small: twist the wire and let go.", "A hand holds a thin wire with a small paper screw on top. Arrows show how the wire is twisted."),
    ("Cut to Mars. The blades spin in the same spot, at the same size. For two seconds nobody speaks.", "The helicopter flies on Mars. Its blades are exactly where the paper screw was."),
]

# ---------- the five chapters side by side ----------
STEPS = [
    dict(id="toy", h="The toy", circle="Can it fly at all?", when="A living room in Iowa, 1878",
         text="Yes, if it is small and light. Two boys get a flying toy with a rubber band. But the bigger they build it, the less it flies.",
         alt="Two boys look up at a toy with two paper screws that has flown to the ceiling."),
    dict(id="builder", h="The builder", circle="Can it carry us?", when="Kyiv, 1901, to Connecticut, 1939",
         text="Yes, after 38 years. Igor Sikorsky builds a tiny one at 12, fails at 20, and takes off at 50. The engine, the tail and the jet are all in here now.",
         alt="Igor Sikorsky sits in an open blue helicopter with a small rotor on its tail. Cables tie it to the ground."),
    dict(id="rope", h="The rope", circle="Can it help us?", when="A storm at sea, 1945, to Africa today",
         text="Yes, because it can stand still in the air and let down a line. It saves two men from a storm and carries a sleeping rhino to a safer home.",
         alt="A helicopter stands still in a storm above a broken boat. A man hangs on a line below it, another waits on the boat."),
    dict(id="drone", h="The drone", circle="Can it fly without us?", when="Mount Everest, 2026",
         text="Yes, with electric motors and a small computer. It carries oxygen over the ice, where every step is dangerous for the guides.",
         alt="A drone with four rotors carries a bag over the broken blue ice of Mount Everest. A guide looks up at it."),
    dict(id="mars", h="Mars", circle="Can it fly on another planet?", when="California, 2014, to Mars, 2021",
         text="Yes, but the first try crashes. Then MiMi Aung and her team wait for a picture from another planet.",
         alt="The small helicopter with two rotors hovers over the red ground of Mars."),
]

# ---------- chapters the owner could swap in ----------
SPARES = [
    dict(id="taxi", h="The flying taxi", q="What if a helicopter needed very little power?", alt="A small electric aircraft with six rotors lands on a roof in a city in the evening.",
         text="A quiet electric one on every roof, the way you asked about it. Test flights with a pilot run in Dubai now. Most of it is still a plan, so there is less to tell. It could take the place of the drone."),
    dict(id="dragonfly", h="The dragonfly", q="Who could do it long before us?", alt="A dragonfly with four wings stands in the air above a pond with reeds.",
         text="Dragonflies and hummingbirds stood still in the air long before people did. NASA’s next one is even called Dragonfly. It could take the place of the rope, but then nobody gets rescued."),
    dict(id="sky", h="The night sky", q="What can thousands of them do together?", alt="Hundreds of points of light in the night sky make the shape of a whale. People watch from below.",
         text="In February 2026 one computer in China flew 22,580 drones at the same time, and they drew pictures of light. It is the most beautiful one, but it is a show, not a story. It could also be one scene in the drone chapter."),
    dict(id="pilot", h="The pilot", q="Why is it so hard to fly?", alt="A pilot seen from the side, with one hand on a stick, one hand on a lever and both feet on pedals.",
         text="The left hand, the right hand and the feet all do different things at the same moment, and children can try it on a chair. It could come between the builder and the rope, in the place of the drone."),
]

# ---------- the chapters ----------
P = lambda *a: a
CH = [
    dict(id="opening", floor=0, h="Opening: the page and Mars", a=0, b=75, text=P(
            "Milan, about 1489. Leonardo da Vinci is looking for a way to fly straight up. He swings a thin ruler through the air. When he tilts it a little, the air pushes his whole arm up. What if something tilted like that went round and round, like a screw into wood?",
            "He draws it: a huge screw of cloth that people push round. “It will rise high,” he writes. And he writes how to test it: make a small one of paper, with a thin steel wire in the middle. Twist the wire, and let go.",
            "Mars, 19 April 2021. A small helicopter lifts off the ground. It is the first flying machine that ever took off on another planet.",
            "It took more than 500 years. How do we get from this sheet of paper to a helicopter on Mars?",
            "There are five questions on the way, and each one has its own story: the toy, the builder, the rope, the drone, and Mars.")),
    dict(id="toy", floor=1, a=75, b=175, text=P(
            "Can it fly at all? Leonardo’s notebooks end up in a library, and for almost 400 years hardly anybody knows this page. The answer comes from a toy.",
            "Iowa, autumn 1878. A father comes home with something hidden in his hands and tosses it into the air. His two boys wait for it to fall. Instead it flies across the room and bumps against the ceiling. It is made of cork, bamboo and paper: two paper screws on a stick, and a twisted rubber band that spins them. The boys call it the bat. Their names are Wilbur and Orville Wright. Flying toys are much older than that. The first ones came from China, long before Leonardo.",
            "Stand under a ceiling fan, and you feel how it works. The blades push the air down, and the air pushes the blades up. The fan is far too heavy to lift itself. The bat weighs almost nothing, so it flies.",
            "A few years later the boys build their own bats, each one bigger than the last. They are surprised: the bigger the bat, the less it flies. They have no idea why, and they go back to their kites. So a toy can fly. But can one ever be big enough for a person?"),
         good="The spinning wing. It still lifts every helicopter and every drone.",
         back="Circle 1 is crossed off, and the bat is drawn beside it. Circle 2 lights up: can it carry us?",
         shot="The bat bumps along the ceiling. Then a row of bigger and bigger bats that fly less and less."),
    dict(id="builder", floor=2, a=175, b=350, text=P(
            "One boy tries for 38 years. In Kyiv a mother tells her son Igor about Leonardo da Vinci and his flying machines. By the time he is 12, in 1901, Igor Sikorsky has built a small helicopter with a rubber band. Now he wants one he can sit in.",
            "In 1907 a machine in France lifts a man two feet off the ground, with an engine. Four men have to hold it steady. Two years later Igor is 20, and his own helicopter is ready. The engine runs, the blades turn, and it stays on the ground. It is 100 pounds too heavy, as much as a very big dog. The next year he builds another one. It can lift itself, but not Igor.",
            "Why is big so hard? Take a building block. Now build one that is twice as long, twice as wide and twice as high. You need eight. But look at it from above, and you see only four. A flying machine that is twice as big gets eight times as heavy, but its blades get only four times as big. That is what went wrong with the boys’ bats.",
            "Igor needs an engine that is strong and light, and there is none yet. So he builds airplanes, gets famous and moves to America. He waits 30 years.",
            "Connecticut, 14 September 1939. Igor is 50, and he sits in a helicopter again. Now the engine is strong enough, but it brings a new problem. Sit on a swivel chair, lift your feet and swing your arms to the left. The chair turns to the right. The big blades do that to the whole machine. So Igor puts a small rotor on the tail. It pushes sideways and holds the body still. The helicopter is tied to the ground with cables, just in case. He gives it power, and it lifts off. The next spring he flies it without the cables. Most helicopters still work like this.",
            "Later they get a light jet engine that turns the blades. In 1972 one climbs to 40,820 feet, as high as the airplanes that take you on vacation, and Igor, who is 83 now, lives to see it. But the best thing about his machine is not how high it goes. It can stand still in the air. What is that good for?"),
         good="A machine that takes a person straight up and stands still in the air.",
         back="Circle 2 is crossed off, and Igor’s helicopter is drawn beside it. Circle 3 lights up: can it help us?",
         shot="Igor grows older in the same spot: 12, 20, 50, 83. The building blocks stack up, one, then eight. Two seconds of silence before he takes off."),
    dict(id="rope", floor=3, a=350, b=480, text=P(
            "November 1945, six years after Igor’s first flight. A storm is breaking a big flat boat apart on the rocks, a mile from the beach in Connecticut. Two men are on it, and no boat can get to them. The police call Igor’s factory, which is close by. His pilot flies out, but there is no place to land. So he goes back for a helicopter with something new on it: a line that can pull a person up.",
            "He holds it still in the storm, and the first man comes up and is set down on the beach. With the second man the line gets stuck, and he hangs 30 feet below the helicopter. The pilot flies him to the beach like that. Both men are safe.",
            "Why can’t an airplane do that? Think of a kite on a day without wind. It flies as long as you run. Stop, and it comes down. An airplane has to rush forward all the time, too. On a helicopter only the blades rush, round and round, and the rest can stand still.",
            "Today that line helps animals, too. In the south of Africa a rhino has to move, because people hunt it for its horn. But it weighs more than a ton, and where it lives there is no road. So it is put to sleep, gets a cloth over its eyes and hangs on the line by its feet. Animal doctors were worried and tested it: it breathes a little better like that than lying on its side. About ten minutes later it is at a truck, on the way to a safer home.",
            "But every time somebody has to sit in the helicopter, in the storm, too. What about the places that are too dangerous for a pilot?"),
         good="A way to get to people and animals that nothing else can reach.",
         back="Circle 3 is crossed off, and the helicopter with its line is drawn beside it. Circle 4 lights up: can it fly without us?",
         shot="One line runs down the screen through the whole chapter. First a man hangs on it, then the rhino, asleep and upside down."),
    dict(id="drone", floor=4, a=480, b=615, text=P(
            "Mount Everest, spring 2026. Right above the base camp lies a river of ice that moves and breaks. Guides carry everything through it on their backs, for six to seven hours. Lakpa Ringi Sherpa is one of them, he is 22. “Every time we carried loads through the icefall, we prayed,” he says.",
            "Can’t a helicopter do that? It can get very high. In 2005 one even stood on the top of Everest, for 3 minutes and 50 seconds. But that was a test. There is only a third of our air up there, and three things need air: the blades, the engine and you. The blades have less to push, the engine gets weak, and without a mask you couldn’t think straight after about two minutes.",
            "So take two of the three away. An electric motor needs no air, and if nobody sits inside, nobody has to breathe. That is a drone. Most small ones have four rotors, big ones have eight. Half of them turn one way and half the other, so it needs no tail. But it wants to tip over all the time. Balance a broom on your hand, and you know the problem. A small computer corrects it, many times a second.",
            "Now something hums over Lakpa’s head. The drone is across the ice in about ten minutes, with oxygen for the climbers, and it takes trash back down. In one spring the drones bring down more than 6,000 pounds.",
            "Without a pilot it can go where we can’t: over a dark forest, to a lost man who waves up at it, or through the breath of a whale, to see if the whale is healthy. But somebody is always close by, in case something goes wrong. What if there is nobody for millions of miles, and almost no air?"),
         good="Help from the air, while the pilot stays safe on the ground.",
         back="Circle 4 is crossed off, and the drone is drawn beside it. The last circle lights up: can it fly on another planet?",
         shot="Three things light up one after another: the blades, the engine, you. Then two of them go out. The guide climbs step by step, and the drone passes over him in one go."),
    dict(id="mars", floor=5, a=615, b=745, text=P(
            "The air on Mars is about a hundred times thinner than ours. The motor doesn’t mind, but the blades do. Can they push something that is almost not there?",
            "California, December 2014. Engineers pump almost all the air out of a big chamber, until it is as thin as on Mars. They want to see if a helicopter can fly in there at all. A small one stands inside, and one of them steers it with a joystick. It lifts off! Then it wobbles, bounces and crashes on its side, and pieces of its blades fly through the chamber. It can fly, but nobody can steer it.",
            "MiMi Aung leads the team that has to solve this. She grew up in Burma and Malaysia, loved math and dreamed of space. At 16 she flew to America alone. “A lot of people thought it was not possible to fly at Mars,” she says.",
            "The blades have to spin about five times as fast as on most helicopters here. And a radio signal from Earth takes about 15 minutes to get there, far too long to steer. So the helicopter has to balance itself, 500 times a second, with a computer like the one in a phone.",
            "19 April 2021. A robot car has carried it to Mars under its belly. The blades spin. It lifts off, stays up for 39 seconds and lands. On Earth nobody knows yet. More than three hours later the first picture comes in. It shows the helicopter’s own shadow on the ground of Mars. MiMi Aung tears up the speech she had written in case it failed.",
            "Now look at it closely. It has two rotors, one above the other, that turn opposite ways, like the toy that flew to the ceiling in Iowa. And under its solar panel is a small piece of cloth. It comes from the wing of the airplane that Wilbur and Orville Wright built in 1903."),
         good="A way to look at other planets from the air.",
         back="Circle 5 is crossed off, and the helicopter for Mars is drawn beside it. All five are done.",
         shot="After the crash nobody speaks for two seconds, and again while Earth waits for the first picture. Then the opening comes back, but now we know what it took. Last, the bat and the helicopter side by side."),
    dict(id="end", floor=6, a=745, b=820, text=P(
            "One thing on Leonardo’s page is still open. He wanted people to lift themselves. Canada, 2013: a man sits between four giant rotors that together reach across half a football field. He pedals, and he goes up, 11 feet high, with nothing but his legs. It works because the blades are so big and turn so slowly.",
            "What if every helicopter needed so little power? Then a battery would be enough. A quiet one could pick you up from your roof, and one day one may even take you up Everest. You will still need a mask.",
            "And the easiest place to fly in the whole solar system is still waiting: Titan, a moon of Saturn. The air there is four times thicker than ours, and everything weighs much less. In 2034 a helicopter as big as a small car is meant to land there.",
            "Nobody knows if Leonardo ever tried his little paper screw. Maybe one day a child on Titan twists the wire, just as he wrote it down, and lets go. It goes up, and up, and up."),
         shot="A child in a space suit makes the same hand movement as in the opening, in the same spot. Last, the logo card."),
]
by_id = {s["id"]: (i, s) for i, s in enumerate(STEPS, 1)}
assert CH[0]["a"] == 0 and CH[-1]["b"] == RUN and all(p["b"] == q["a"] for p, q in zip(CH, CH[1:]))

clock = lambda s: f"{s // 60}:{s % 60:02d}"
paras = lambda c: "".join(f"<p>{t}</p>" for t in c["text"])
when = lambda c: f'<p class="time">{clock(c["a"])} to {clock(c["b"])}</p><div class="track" style="--a:{c["a"]};--b:{c["b"]}"><i></i></div>'
note = lambda i, about: f'<label class="own" for="n-{i}">Your note on {about}<textarea id="n-{i}" data-id="{i}" rows="2"></textarea><span class="said" role="status"></span></label>'

rows = []
for c in CH[1:]:
    side = "".join(f'<div{k}><b>{t}</b><p>{c[f]}</p></div>' for f, t, k in (("good", "What it gave us", ' class="good"'), ("back", "Back to the page", ""), ("shot", "On screen", "")) if f in c)
    if c["id"] in by_id:
        i, s = by_id[c["id"]]
        fig = f'<div class="fig"><i class="n">{i}</i><b>{s["circle"]}</b><span>{s["when"]}</span></div>'
        head = s["h"]
    else:
        fig = f'<div class="fig last">{svg(pic.titan(), "Titan, orange sky. A child in a space suit has let go of a small paper screw, and it flies up.")}<span>The last picture, on a moon of Saturn</span></div>'
        head = "What comes next"
    rows.append(f'''<section class="floor f{c["floor"]}" id="{c["id"]}"><div class="in ch">
    {fig}
    <div class="txt"><h3>{head}</h3>{when(c)}{paras(c)}</div>
    <div class="side">{side}</div>
    {note(c["id"], "the " + c["id"])}
  </div></section>''')

SRC = json.loads((HERE / "sources.json").read_text("utf-8"))
assert all(l["url"].startswith("https://") for g in SRC for l in g["links"])
src = "".join(f'<div><h3>{g["part"]}</h3><ul>{"".join(f"<li><a href={chr(34)}{html.escape(l["url"])}{chr(34)}>{html.escape(l["name"])}</a></li>" for l in g["links"])}</ul></div>' for g in SRC)
found = sum(len(l["find"]) for g in SRC for l in g["links"])
page = (HERE / "outline_template.html").read_text("utf-8")
for k, v in {
    "PICTURES": (HERE / "pictures.css").read_text("utf-8").strip(),
    "PAGE": svg(pic.page(), "Leonardo’s page: a huge screw of cloth on a round platform, and two men who push it round. Five red circles with questions: 1 Can it fly at all? 2 Can it carry us? 3 Can it help us? 4 Can it fly without us? 5 Can it fly on another planet?", "400 340"),
    "MARS": svg(pic.mars(), "A small helicopter with two long rotors hovers over the red ground of Mars. Far behind it stands the robot car that brought it there.", "400 340"),
    "PAGE_END": svg(pic.page_end(), "The same page at the end of the film. All five circles are crossed off, and beside each one stands the machine that did it: the toy, Igor’s helicopter, the helicopter with its line, the drone and the helicopter for Mars.", "400 340"),
    "STRIP": "".join(f'<figure>{svg(p, alt)}<figcaption>{cap}</figcaption></figure>' for p, (cap, alt) in zip(pic.OPENING, FRAMES, strict=True)),
    "OPENING": when(CH[0]) + paras(CH[0]) + "<p><b>On screen</b> With each name, one red circle with its question is drawn on his page.</p>",
    "NOTE_OPENING": note("opening", "the opening"), "NOTE_STRUCTURE": note("structure", "the structure"),
    "STEPS": "".join(f'<li style="--i:{i}">{svg(pic.STEPS[s["id"]], s["alt"])}<div><p class="circle"><i class="n">{i + 1}</i>{s["circle"]}</p><h3>{s["h"]}</h3><p class="when">{s["when"]}</p><p>{s["text"]}</p></div></li>' for i, s in enumerate(STEPS)),
    "SPARES": "".join(f'<li>{svg(pic.SPARES[s["id"]], s["alt"])}<h3>{s["h"]}</h3><p class="when">{s["q"]}</p><p>{s["text"]}</p></li>' for s in SPARES), "NOTE_CHOICE": note("choice", "the choice of chapters"),
    "CHAPTERS": "\n  ".join(rows), "SOURCES": src, "RUN": str(RUN),
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 29 December 2026. How a fan, building blocks, a swivel chair, a kite and a broom work is common knowledge, and the comparisons with a dog and half a football field are my own sums.",
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
words = [sum(len(html.unescape(t).split()) for t in c["text"]) for c in CH]
print(OUT, len(page), "characters;", "chapters:", len(CH), "; words:", words, sum(words), "; a minute:", [round(w / (c["b"] - c["a"]) * 60) for w, c in zip(words, CH)], "; facts:", found)
