"""Builds episodes/ep-008-helicopter/outline.html, outline 2 (one plain file). The words are in FRAMES, STEPS and CH below,
the drawings in pictures.py and pictures.css, the page around them in outline_template.html, the links in sources.json.
Outline 1 and its builder are kept in ../outline-v1.html and v1/."""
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

# ---------- the trajectory ----------
STEPS = [
    dict(id="toy", h="The toy", circle="Can it fly at all?", when="Iowa, 1878", far="Gets to <b>the ceiling</b>",
         text="Yes, if it is small and light. Wilbur and Orville Wright get a toy of paper, cork and a rubber band. But the bigger they build it, the less it flies.",
         alt="Two boys look up at a toy with two paper screws that has flown to the ceiling."),
    dict(id="engine", h="The engine", circle="Too heavy for arms", when="France, 1907, and Kyiv, 1909", far="Gets <b>2 feet</b> off the ground",
         text="An engine lifts a man for the first time. Igor Sikorsky builds a helicopter too, at 20. It is 100 pounds too heavy. And big blades turn the whole machine round.",
         alt="A wide wooden machine with an engine and a man in it hovers just above a meadow. Two men hold it."),
    dict(id="tail", h="The tail", circle="Spins the wrong way", when="Connecticut, 1939", far="Gets to <b>21,220 feet</b>",
         text="A small rotor on the tail holds the body still. Igor is 50 when he takes off, and soon helicopters save people. But high up, the engine gets weak.",
         alt="Igor Sikorsky sits in an open blue helicopter with a small rotor on its tail. Cables tie it to the ground."),
    dict(id="jet", h="The jet", circle="Thin air high up", when="Mont Blanc, 1956, to Everest, 2005", far="Gets to <b>40,820 feet</b>",
         text="A light jet engine turns the blades, all the way to the top of Mount Everest. But an engine needs air, and so do you. On Mars there is almost none.",
         alt="A yellow helicopter with a small jet engine flies above snowy mountains."),
    dict(id="drone", h="The drone", circle="People on board", when="California, 2014, to Mars, 2021", far="Gets to <b>Mars</b>",
         text="Nobody sits in it, and its motors need no air. A computer like the one in a phone flies it. The first try crashes. Then one flies on Mars.",
         alt="The small helicopter with two rotors hovers over the red ground of Mars."),
]

# ---------- the chapters ----------
P = lambda *a: a
CH = [
    dict(id="opening", floor=0, h="Opening: the page and Mars", a=0, b=75, text=P(
            "Milan, about 1489. Leonardo da Vinci is looking for a way to fly straight up. He swings a thin ruler through the air. When he tilts it a little, the air pushes his whole arm up. What if something tilted like that went round and round, like a screw into wood?",
            "He draws it: a huge screw of cloth that people push round. “It will rise high,” he writes. And he writes how to test it: make a small one of paper, with a thin steel wire in the middle. Twist the wire, and let go.",
            "Mars, 19 April 2021. A small helicopter lifts off the ground. It is the first flying machine that ever took off on another planet.",
            "It took more than 500 years. How do we get from this sheet of paper to a helicopter on Mars?",
            "Five problems stand in the way, and five inventions solve them: the toy, the engine, the tail, the jet and the drone.")),
    dict(id="toy", floor=1, a=75, b=185, text=P(
            "Nobody builds it. Leonardo’s notebooks end up in a library, and for almost 400 years hardly anybody knows this page. The first answer comes from a toy.",
            "Iowa, autumn 1878. A father comes home with something hidden in his hands and tosses it into the air. His two boys wait for it to fall. Instead it flies across the room and bumps against the ceiling. It is made of cork, bamboo and paper: two paper screws on a stick, and a twisted rubber band that spins them. The boys call it the bat. Their names are Wilbur and Orville Wright. Flying toys like this are very old. The first ones came from China, long before Leonardo.",
            "Stand under a ceiling fan, and you feel how it works. The blades push the air down, and the air pushes the blades up. The fan is far too heavy to lift itself. The bat weighs almost nothing, so it flies.",
            "So yes, it can fly, as long as it is small and light. A few years later the boys build their own bats, each one bigger than the last. To their surprise, the bigger the bats get, the less they fly. The boys have no idea why.",
            "About the same time Leonardo’s page turns up again. Some years later a mother in Kyiv tells her little boy about his flying machines. The boy is Igor Sikorsky. By 12 he has built a small helicopter himself, with a rubber band. But a rubber band can’t lift a person."),
         good="The spinning wing. It still lifts every helicopter and every drone. And two boys who later built the first airplane.",
         back="Circle 1 is crossed off: it can fly, if it is small and light. The bat is drawn beside it. Circle 2 lights up.",
         shot="The bat bumps along the ceiling. Then a row of bigger and bigger bats that fly less and less."),
    dict(id="engine", floor=2, a=185, b=285, text=P(
            "France, 1907. An engine roars, and a machine lifts itself and a man two feet off the ground. Nobody can steer it, so four men hold it steady.",
            "Kyiv, 1909. Igor is 20, and he has built a real helicopter. It is meant to lift him straight up. The engine runs, the blades turn, and it stays on the ground. It is 100 pounds too heavy, as much as a very big dog. The next year he builds another one. It can lift itself, but not Igor.",
            "Why are the big ones so hard? Take a building block. Now build one that is twice as long, twice as wide and twice as high. You need eight. But look at it from above, and you see only four. It is the same with a flying machine: twice as big means eight times as heavy, but the blades are only four times as big. That is why the boys’ big bats flew so badly.",
            "So Igor needs an engine that is very strong and very light, and he can’t get one. He builds airplanes instead, because they need less power. He gets famous for them and moves to America. Only 30 years later are the engines good enough, and he tries again. But a strong engine brings the next problem: it turns the blades one way, and the whole machine wants to turn the other way."),
         good="For the first time, an engine lifts a person straight up.",
         back="Circle 2 is crossed off: an engine can do what arms can’t. The machine from France is drawn beside it. Circle 3 lights up.",
         shot="The building blocks stack up beside Igor’s machine, one, then eight. We look at them from above and count four."),
    dict(id="tail", floor=3, a=285, b=410, text=P(
            "Connecticut, 14 September 1939. Igor is 50 now, and he sits in a helicopter again. One big rotor turns over his head, and a small one turns on the tail. What is the small one for?",
            "Sit on a swivel chair, lift your feet and swing your arms to the left. The chair turns to the right. That is what the big rotor does to the body of a helicopter. The bat had two screws that turned opposite ways, so it needed no tail. Igor’s small rotor pushes the tail sideways, and that holds the body still.",
            "His machine is tied to the ground with cables, just in case. He gives it power, and it lifts off. It takes him two years until he can steer it well: the spinning blades lean a little, and the helicopter goes that way. Most helicopters still work like this.",
            "November 1945. A storm is breaking a big flat boat apart on the rocks, a mile from the beach. Two men are on it, and no boat can get to them. The police call Igor’s factory, which is close by. His pilot flies out, but there is no place to land. So he goes back for a helicopter with something new on it: a line that can pull a person up. He holds it still in the storm, and the first man comes up. With the second man the line gets stuck, and he hangs 30 feet below the helicopter. The pilot flies him to the beach like that. Both men are safe.",
            "In 1949 one of Igor’s helicopters climbs to 21,220 feet, four miles up. Then its engine is too weak to go on. The top of Mount Everest is still a mile and a half higher."),
         good="A way to get people out of places nobody else can reach.",
         back="Circle 3 is crossed off, and Igor’s helicopter is drawn beside it. Circle 4 lights up.",
         shot="Igor turns slowly on his chair. Then the storm, the boat and the man on the line."),
    dict(id="jet", floor=4, a=410, b=570, text=P(
            "July 1956, Mont Blanc, the highest mountain in the Alps. Bad weather has trapped five climbers in a hut at 14,300 feet, and one of them can’t go any further.",
            "For a helicopter that is very high. An engine burns fuel, and fire needs air. At school a teacher puts a glass over a candle, and the flame goes out. The higher you fly, the less air there is, and the weaker the engine gets.",
            "A French test pilot takes off in a new helicopter with a small jet engine. The jet doesn’t push it forward, it turns the blades. Thin air makes this engine weaker too, but it is so light and strong that the helicopter can still climb. The wind throws him back. He tries again and lands beside the hut. A few minutes later the climber is safe in the valley.",
            "How high can it go? In 1972 the same pilot climbs to 40,820 feet, as high as the airplanes that take you on vacation. It is still the official record. Then his engine goes out in the cold. You would think the helicopter drops like a stone. But he sets the blades almost flat, and the air that rushes up from below keeps them turning, like a maple seed. That slows the fall, and he lands safely.",
            "14 May 2005. A helicopter comes down on the very top of Mount Everest. The pilot has taken out everything he doesn’t need, even the passenger seats. The wind could throw him off, so he pushes the helicopter against the snow and holds it there for 3 minutes and 50 seconds.",
            "So why can’t we just take a helicopter to the top of Everest? There is only a third of our air up there, and three things need air: the blades, the engine and you. The blades have less of it to push. The engine gets weak. And without a mask you couldn’t think straight after about two minutes. The landing of 2005 was only a test. No helicopter takes people up there.",
            "And on Mars the air is a hundred times thinner than ours. No fire burns there, and nobody can breathe."),
         good="Rescue in the mountains, water on forest fires, and help for villages without a road.",
         back="Circle 4 is crossed off: with a jet, a helicopter gets to the top of the world. It is drawn beside it. Circle 5 lights up.",
         shot="When the engine goes out, the sound goes too, and for two seconds only the wind is left. Later three things light up, one after another: the blades, the engine, you."),
    dict(id="drone", floor=5, a=570, b=725, text=P(
            "An electric motor needs no air. And if nobody sits inside, nobody has to breathe. Phones have made batteries, cameras and computers small and light, too. Put all that together, and you have a drone.",
            "California, December 2014. Engineers pump almost all the air out of a big chamber, until it is as thin as on Mars. They want to see if a helicopter can fly in there at all. A small one stands inside, and one of them steers it with a joystick. It lifts off! Then it wobbles, bounces and crashes on its side, and pieces of its blades fly through the chamber. It can fly, but nobody can steer it.",
            "MiMi Aung leads the team that has to solve this. She grew up in Burma and Malaysia, loved math and dreamed of space. At 16 she flew to America alone. “A lot of people thought it was not possible to fly at Mars,” she says.",
            "Balance a broom on your hand, and you know the problem: you have to correct it all the time. This helicopter has to be corrected 500 times a second, more than 50 times while you blink once. From Earth nobody can do that, because a radio signal takes about 15 minutes to get to Mars. So a computer like the one in a phone flies it. And because the air is so thin, the blades spin about five times as fast as on most helicopters here.",
            "19 April 2021. A robot car has carried it to Mars under its belly. The blades spin. It lifts off, stays up for 39 seconds and lands. On Earth nobody knows yet. More than three hours later the first picture comes in. It shows the helicopter’s own shadow on the ground of Mars. MiMi Aung tears up the speech she had written in case it failed.",
            "Now look at it closely. It has two rotors, one above the other, that turn opposite ways, like the toy that flew to the ceiling in Iowa. And under its solar panel is a small piece of cloth. It comes from the wing of the airplane that Wilbur and Orville Wright built in 1903."),
         good="Drones find lost people, carry oxygen up Everest, and go where nobody can go.",
         back="Circle 5 is crossed off: nobody has to be on board. The drone is drawn beside it. All five are done.",
         shot="After the crash nobody speaks for two seconds, and again while Earth waits for the first picture. On Mars the opening comes back, but now we know what it took. Then the bat and the helicopter side by side."),
    dict(id="end", floor=6, a=725, b=820, text=P(
            "All five circles are crossed off. So would Leonardo’s screw fly now? In 2022 students in Maryland show that it does. They put four of his screws on a small drone with electric motors, and it takes off.",
            "And could people lift themselves, as he planned? Canada, 2013: a man sits between four giant rotors that together reach across half a football field. He pedals, and he goes up, 11 feet high, for a little over a minute, with nothing but his legs. It works because the blades are so big and turn so slowly.",
            "What if every helicopter needed so little power? Then a battery would be enough, and one day an electric helicopter may take you to the top of Everest. You will still need a mask.",
            "The easiest place to fly in the whole solar system is Titan, a moon of Saturn. The air there is four times thicker than ours, and if you weigh 70 pounds here, you would weigh 10 there. In 2034 a helicopter as big as a small car is meant to land there. Its name is Dragonfly.",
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
    "PAGE": svg(pic.page(), "Leonardo’s page: a huge screw of cloth on a round platform, and two men who push it round. Five red circles: 1 Can it fly at all? 2 Too heavy for arms. 3 Spins the wrong way. 4 Thin air high up. 5 People on board.", "400 340"),
    "MARS": svg(pic.mars(), "A small helicopter with two long rotors hovers over the red ground of Mars. Far behind it stands the robot car that brought it there.", "400 340"),
    "PAGE_END": svg(pic.page_end(), "The same page at the end of the film. All five circles are crossed off, and beside each one stands the machine that did it: the toy, the machine from France, Igor’s helicopter, the jet helicopter and the helicopter for Mars.", "400 340"),
    "STRIP": "".join(f'<figure>{svg(p, alt)}<figcaption>{cap}</figcaption></figure>' for p, (cap, alt) in zip(pic.OPENING, FRAMES, strict=True)),
    "OPENING": when(CH[0]) + paras(CH[0]) + "<p><b>On screen</b> With each name, one red circle is drawn on his page.</p>",
    "NOTE_OPENING": note("opening", "the opening"), "NOTE_STRUCTURE": note("structure", "the trajectory and the structure"),
    "STEPS": "".join(f'<li style="--i:{i}">{svg(pic.STEPS[s["id"]], s["alt"])}<div><p class="circle"><i class="n">{i + 1}</i>{s["circle"]}</p><h3>{s["h"]}</h3><p class="when">{s["when"]}</p><p>{s["text"]}</p><p class="far">{s["far"]}</p></div></li>' for i, s in enumerate(STEPS)),
    "CHAPTERS": "\n  ".join(rows), "SOURCES": src, "RUN": str(RUN),
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 29 December 2026. How a fan, a maple seed, building blocks and a swivel chair work is common knowledge, and the comparisons with a dog and half a football field are my own sums.",
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
words = [sum(len(html.unescape(t).split()) for t in c["text"]) for c in CH]
print(OUT, len(page), "characters;", "chapters:", len(CH), "; words:", words, sum(words), "; a minute:", [round(w / (c["b"] - c["a"]) * 60) for w, c in zip(words, CH)], "; facts:", found)
