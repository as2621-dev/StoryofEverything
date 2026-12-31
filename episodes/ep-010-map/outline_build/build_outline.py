"""Builds episodes/ep-010-map/outline.html, outline 1 (one plain file). The words are here, the drawings in pictures.py and
pictures.css, the page around them in outline_template.html, the links in sources.json."""
import html
import json
import pathlib

import pictures as pic

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "outline.html"
RUN = 800  # seconds
svg = lambda what, label, box="240 170": f'<svg viewBox="0 0 {box}" role="img" aria-label="{html.escape(label)}">{what}</svg>'

FRAMES = [
    ("A reed goes into wet clay. The tablet fits in one hand.", "A hand presses a reed into a small clay tablet with a circle on it."),
    ("Babylon near the middle, and around it a ring of salt sea.", "The clay map: a ring of sea, a river, a city, and triangles outside the ring."),
    ("Past the sea is a land “where the sun is not seen”.", "A dark triangle beyond the sea on the clay map."),
    ("Cut to the stars. The ring is still there for a moment, in the same place. For two seconds nobody speaks.", "A map of the stars. A thin ring stands where the ring of sea was."),
]
STEPS = [
    dict(id="shadow", h="The shadow", circle="How big is the world?", when="Egypt, about 240 BC", home="a ball and two toothpicks",
         text="A librarian measures the whole Earth with the shadow of a stick. But on his map most of that ball is still empty.",
         alt="A man in a white robe looks at the shadow of a stick. Beside him the sun shines straight down into a well."),
    dict(id="orange", h="The orange", circle="How does a ball go flat?", when="Duisburg, 1569", home="the peel of an orange",
         text="Mercator makes a flat map that sailors can follow. But Greenland gets far too big, and the North Pole is a guess.",
         alt="The peel of an orange lies flat in torn strips with green land on them. The orange lies beside it."),
    dict(id="triangle", h="The triangle", circle="How far is it, exactly?", when="France, from 1747", home="two lines that cross",
         text="A family measures a whole country from its church towers. But at the coast the towers end.",
         alt="Green hills with three church towers. Red lines between them make a triangle."),
    dict(id="echo", h="The echo", circle="What is under the sea?", when="Near New York, 1952", home="a shout and a wall",
         text="Marie Tharp draws the bottom of the Atlantic, finds a valley, and nobody believes her. But out in space there is no echo.",
         alt="A ship sends sound down into the sea. At the bottom is a mountain range with a deep valley in the middle."),
    dict(id="blink", h="The blink", circle="How far are the stars?", when="1838 to December 2026", home="your finger and your two eyes",
         text="Look at a star from two sides of the Sun, and it jumps a tiny bit. That tells you how far away it is.",
         alt="The Earth on two sides of the Sun. Two lines go up from it and meet at one star."),
]
P = lambda *a: a
CH = [
    dict(id="opening", floor=0, a=0, b=75, text=P(
        "Babylonia, about 2,600 years ago. Somebody takes a piece of wet clay that fits in one hand, and presses the whole world into it. A river. The city of Babylon, near the middle. Around it all runs a ring of salt sea.",
        "Past the sea there are triangles. Those are lands far away. About one of them the clay says: “where the sun is not seen”. And there the map ends.",
        "And this is a map from today. Every speck is a star. There are about two billion of them.",
        "How do we get from this piece of clay to a map of two billion stars?",
        "Nobody could go to all those places. So people needed tricks. Five of them will take us there: the shadow, the orange, the triangle, the echo and the blink.")),
    dict(id="shadow", floor=1, a=75, b=200, text=P(
        "Egypt, about 240 BC. Eratosthenes runs the great library of Alexandria. People are said to have called him Beta, number two, because he is good at everything and the best at nothing. He wants to draw a map of the world. But how big is the world?",
        "People who study the sky already know that it is round. Nobody has ever been around it.",
        "He knows about a well in Syene, a town far in the south. At noon on the longest day of the year, people say, the sun shines straight down to the bottom of that well, and a stick there has no shadow. In Alexandria, on the same day at noon, a stick does have one. Why?",
        "Take a ball and put two toothpicks in it. Hold it under a lamp so that one of them points straight at the light. It has no shadow. The other one leans away, and it does. The farther apart they are, the longer the shadow gets.",
        "So he measures the shadow. It shows him how far his stick leans away from the one in Syene: one fiftieth of a full circle. Then the way between the two towns must be one fiftieth of the way around the Earth, like one slice of a pie that is cut into fifty. And how long is that slice? About 500 miles. That way has been measured already. Fifty times 500 is 25,000 miles, and that is about right.",
        "He has measured the whole Earth with a shadow. Now he can draw his map. But the world that people know is only a small part of the ball. The rest is empty, and whoever wants to fill it has to sail there. With a map that lies flat on a table."),
         good="The size of the Earth. And the word geography, which he made up.",
         back="The first triangle fills with yellow and a sun. The second one lights up.",
         shot="The sun climbs over both towns at once, side by side. One shadow shrinks to nothing, the other one stays."),
    dict(id="orange", floor=2, a=200, b=325, text=P(
        "Eighteen hundred years later, a ship has sailed all the way around the Earth, and the empty part is filling up. But how do you get a ball flat?",
        "Peel an orange and press the peel flat on the table. It tears. You can only close the gaps if you stretch it. It’s the same with the Earth. That’s why every flat map of the world is wrong somewhere.",
        "For a captain that is dangerous. He draws a straight line on his map, follows his compass, and still misses the port, because the map bends his way.",
        "Gerard Mercator is a shoemaker’s son who makes globes and maps. He doesn’t travel much. The world comes to him, in books and in letters. In 1569 his map is ready, more than six feet wide, and he has stretched it on purpose. The closer you get to the top or the bottom, the more he pulls every piece, just as much up as sideways. So the directions stay right. Now a captain can draw a straight line from one port to another, keep his compass on it, and he gets there.",
        "The price is size. On this map Greenland looks as big as Africa. Lift it off, carry it down to Africa, and it shrinks. Africa is 14 times bigger. And many maps on your phone still use his trick.",
        "But Mercator had to guess a lot. In a corner he draws the North Pole, with four big islands around a black rock. Nobody had been there. None of them exist. If you want to know what is really there, you have to measure it."),
         good="A map that ships could follow. It took about thirty years until somebody explained it so well that others could make such maps too.",
         back="The second triangle fills with an orange. The third one lights up.",
         shot="Greenland is cut out with scissors and slides down the map. It gets smaller with every inch, and nobody speaks. Then one ship follows one line, day by day."),
    dict(id="triangle", floor=3, a=325, b=450, text=P(
        "July 1747. The king of France is in the field with his army, and a man shows him a map of the land around them. The king wants one like that of his whole kingdom. “I put you in charge of it,” he says.",
        "The man is César-François Cassini. His grandfather was one of the astronomers who measured France before him. When they put the coast in the right place, France turned out smaller than on the old maps. The king of that time is said to have joked that his astronomers had cost him more land than his enemies.",
        "But how do you measure a whole country? You can’t lay a ruler over mountains and rivers.",
        "Cassini measures one line on the ground, very carefully, and draws it small on paper. Then he stands at one end, looks at a church tower far away, and draws a line in that direction. He does the same from the other end. On the paper the two lines cross in just one place. That’s the tower. Now he can measure on the paper how far away it is, and nobody had to walk there. From that tower he makes the next triangle, and then the next, all over France.",
        "He tells the king that it will take 20 years. Less than ten years later there is a war, and the king stops paying. Cassini finds others who pay. When he dies, the map still isn’t finished, and his son goes on. In the end it takes more than 60 years. But lay its roads over a picture from space today, and they fit very well.",
        "Then they stand on the beach. Out there is no church tower."),
         good="You can know how far away something is without going there. We will need that again, for the stars.",
         back="The third triangle fills with a church tower. The fourth one lights up.",
         shot="Triangle after triangle runs over the hills, from tower to tower. The man on the tower gets old, and his son takes his place."),
    dict(id="echo", floor=4, a=450, b=600, text=P(
        "Near New York, 1952. The sea covers more than two thirds of the Earth, and on most maps it’s just blue. Many scientists think the bottom is flat and boring.",
        "Marie Tharp grew up on the road with a father who made maps of the soil. Now she draws maps too, in a laboratory that studies the sea. Women are not allowed to work on its ship. So Bruce Heezen, who works with her, goes out to sea, and Marie stays at her desk.",
        "How do you measure something that you can’t see? Shout at a wall far away and wait for the echo. The longer it takes, the farther away the wall is. The ship sends a ping down to the bottom, and when the echo comes back, a needle marks the depth on a strip of paper.",
        "Marie turns the numbers into a drawing. Mountains rise in the middle of the Atlantic. And in the middle of the mountains, again and again, she finds the same deep valley. As if the bottom of the sea were splitting open.",
        "Bruce groans. “It cannot be,” he says. If she is right, then the continents are moving, and hardly any scientist around them believes that. He calls it “girl talk”.",
        "At the table next to hers sits a man who marks every earthquake under the sea, tens of thousands of them, by hand. They put his map and hers on top of each other and switch on a light below. The earthquakes run right down Marie’s valley. Now Bruce believes her too.",
        "A famous diver doesn’t. He pulls a camera across the ocean, close to the bottom, to see for himself, and films the valley. It’s real. The continents do move, about as fast as your fingernails grow.",
        "In the 1960s Marie finally goes to sea herself. In 1977 the map of the whole ocean floor is printed. Now land and sea are both on the map, but the stars are not. And space has no air, so nothing comes back when you shout. For the stars we need the triangle again."),
         good="We know that the continents move, and where the sea floor splits open.",
         back="The fourth triangle fills with the mountains under the sea. The last one lights up.",
         shot="The water drains out of the Atlantic, and the mountains stand there. Later one sheet of paper slides over the other, a light goes on, and for two seconds nobody speaks."),
    dict(id="blink", floor=5, a=600, b=722, text=P(
        "That’s why we go back once more, to 1838 and a town on the Baltic Sea. Friedrich Bessel looks at the same faint point of light again and again. He wants to know something that people have tried to find out for a very long time. How far away is a star?",
        "Hold up a finger and close one eye. Now the other one. The finger jumps. The closer it is, the more it jumps. Your two eyes and your finger make a triangle, just like the church towers.",
        "For a star, your eyes are much too close together. So Bessel lets the Earth carry him. He looks at the star, waits half a year until we are on the other side of the Sun, 186 million miles away, and looks again. And the star has jumped. Only a tiny bit, as wide as a small coin that is almost four miles away. It’s a triangle again, a very long and thin one, and now he can work out how far away the star is. Its light takes more than ten years to get to us.",
        "That was one star. In December 2013 a space telescope takes off. Its name is Gaia. It does what Bessel did, for the whole sky, for more than ten years. It looks so closely that from here it could measure a cookie on the Moon.",
        "On 2 December 2026 the new map comes out, made from its first five and a half years. If you counted one star every second, day and night, you would need more than 60 years. And before Gaia, nobody knew exactly how far away almost any of them were. Now we can fly between them. It’s the map from the beginning."),
         good="A map of the stars you can fly through. It also shows that our galaxy swallowed another one, about ten billion years ago.",
         back="The last triangle fills with stars. All five are full.",
         shot="The finger jumps from side to side. Then the same jump again, with a star instead of the finger. At the end the flat star map opens, for two seconds nobody speaks, and we fly into it."),
    dict(id="end", floor=6, a=722, b=800, text=P(
        "So is everything on the map now? No. On Mars, the first people will need a map of the places where the ice is so close under the ground that you can dig it up with a shovel. NASA has started on it.",
        "And our own galaxy? Two billion stars are only about one percent of it. Nobody has ever seen it from outside. Every picture of the whole galaxy was drawn from the inside, as if you drew your house without ever going out of the door.",
        "The largest map goes even farther. More than 47 million dots, and nearly every one is a whole galaxy. And look who is in the middle. We are. Not because we are special, but because we look out from here. Just like the person with the clay.",
        "One day somebody on Mars will draw a map too. Their own town will be near the middle. And at the edge there will be a triangle with nothing in it yet."),
         shot="The camera pulls back from the galaxy until every dot is a galaxy. The largest map stops in the same place and at the same size as the ring of clay. The clay map fades in over it, and they fit. Outside the ring a new, empty triangle appears, for everything that nobody has mapped yet. Last, the logo card."),
]
SPARES = [
    ("sticks", "The sticks", "Marshall Islands, in the Pacific", "Sailors tie sticks and shells into a map of the waves. They learn it by heart and leave it at home. At sea they lie down in the canoe and feel the waves with their whole body. It would fit before the orange. It is the most beautiful of the four, but it doesn’t lead to the stars.", "Thin sticks tied into a net, with small shells on them."),
    ("tube", "The map that is wrong on purpose", "London, 1931", "Harry Beck has just lost his job. He draws the underground trains with straight lines, and the distances are all wrong. At first they turn it down. In 1933 it is printed, and people love it. It would fit before the echo. It shows that a good map leaves things out.", "Colored straight lines with round stations, like an underground map."),
    ("island", "The island that was not there", "The Pacific, 2012", "Sandy Island is on maps for more than a hundred years. Then a research ship goes there, and there is only water. It would fit after the orange. Children will tell their friends, but there is nobody to follow.", "A ship sails right through an island that is only a dotted line."),
    ("plaque", "The map we sent away", "Voyager 1, 1977 to 2026", "Voyager carries a map that shows where our Sun is, for anybody who might find it one day. Since November 2026 it is so far away that its radio signal needs a whole day to get to us. It would fit in the ending, for about 20 seconds.", "A golden plate with lines that meet in one point floats in front of the stars."),
]
by_id = {s["id"]: (i, s) for i, s in enumerate(STEPS, 1)}
assert CH[0]["a"] == 0 and CH[-1]["b"] == RUN and all(p["b"] == q["a"] for p, q in zip(CH, CH[1:]))
clock = lambda s: f"{s // 60}:{s % 60:02d}"
paras = lambda c: "".join(f"<p>{t}</p>" for t in c["text"])
when = lambda c: f'<p class="time">{clock(c["a"])} to {clock(c["b"])}</p><div class="track" style="--a:{c["a"]};--b:{c["b"]}"><i></i></div>'
note = lambda i, about: f'<label class="own" for="n-{i}">Your note on {about}<textarea id="n-{i}" data-id="{i}" rows="2"></textarea><span class="said" role="status"></span></label>'

rows = []
for c in CH[1:]:
    side = "".join(f'<div{k}><b>{t}</b><p>{c[f]}</p></div>' for f, t, k in (("good", "What it gave us", ' class="good"'), ("back", "Back to the clay", ""), ("shot", "What we see", "")) if f in c)
    if c["id"] in by_id:
        i, s = by_id[c["id"]]
        fig = f'<div class="fig"><i class="n">{i}</i><b>{s["circle"]}</b><span>{s["when"]}</span></div>'
        head = s["h"]
    else:
        fig = f'<div class="fig last">{svg(pic.universe(), "The largest map: dots in two wide fans inside a ring. We are the red point in the middle.")}<span>The last picture: every dot is a galaxy</span></div>'
        head = "What comes next"
    rows.append(f'''<section class="floor f{c["floor"]}" id="{c["id"]}"><div class="in ch">
    {fig}
    <div class="txt"><h3>{head}</h3>{when(c)}{paras(c)}</div>
    <div class="side">{side}</div>
    {note(c["id"], "the ending" if c["id"] == "end" else "the " + c["id"])}
  </div></section>''')

SRC = json.loads((HERE / "sources.json").read_text("utf-8"))
assert all(l["url"].startswith("https://") for g in SRC for l in g["links"])
src = "".join(f'<div><h3>{g["part"]}</h3><ul>{"".join(f"<li><a href={chr(34)}{html.escape(l["url"])}{chr(34)}>{html.escape(l["name"])}</a></li>" for l in g["links"])}</ul></div>' for g in SRC)
found = sum(len(l["find"]) for g in SRC for l in g["links"])
page = (HERE / "outline_template.html").read_text("utf-8")
for k, v in {
    "PICTURES": (HERE / "pictures.css").read_text("utf-8").strip(),
    "CLAY": svg(pic.clay(), "The clay map: a ring of sea around Babylon. Outside the ring are five triangles with questions: 1 How big is it? 2 How do you flatten it? 3 How far exactly? 4 Under the sea? 5 How far are the stars?", "400 340"),
    "STARS": svg(pic.stars(400, 340, 1500), "A map of the stars: a bright band of thousands of specks on dark blue.", "400 340"),
    "CLAY_END": svg(pic.clay(5, ask=False), "The clay map at the end of the film. The five triangles are filled with a sun, an orange, a church tower, mountains under the sea and a star.", "400 340"),
    "STRIP": "".join(f'<figure>{svg(p, alt)}<figcaption>{cap}</figcaption></figure>' for p, (cap, alt) in zip(pic.OPENING, FRAMES, strict=True)),
    "OPENING": when(CH[0]) + paras(CH[0]) + "<p><b>What we see</b> With each name, one triangle on the clay lights up.</p>",
    "NOTE_OPENING": note("opening", "the opening"), "NOTE_STRUCTURE": note("structure", "the five chapters and the structure"), "NOTE_SPARES": note("spares", "these four"),
    "STEPS": "".join(f'<li>{svg(pic.STEPS[s["id"]], s["alt"])}<div><p class="circle"><i class="n">{i}</i>{s["circle"]}</p><h3>{s["h"]}</h3><p class="when">{s["when"]}</p><p>{s["text"]}</p><p class="far">At home: <b>{s["home"]}</b></p></div></li>' for i, s in enumerate(STEPS, 1)),
    "SPARES": "".join(f'<figure>{svg(pic.SPARE[k], alt)}<h3>{h}</h3><p class="when">{w}</p><p>{t}</p></figure>' for k, h, w, t, alt in SPARES),
    "CHAPTERS": "\n  ".join(rows), "SOURCES": src, "RUN": str(RUN),
    "CHECKED": f"A script looked for {found} facts and quotes on these pages and found every one, on 29 December 2026. How a shadow, an orange peel, an echo and a finger work is common knowledge. The pie, the cookie, the coin almost four miles away, the counting of the stars and the miles between the two towns are my own comparisons and sums.",
}.items():
    assert "{{" + k + "}}" in page, k
    page = page.replace("{{" + k + "}}", v)
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
words = [sum(len(html.unescape(t).split()) for t in c["text"]) for c in CH]
print(OUT, len(page), "characters; words:", words, sum(words), "; a minute:", [round(w / (c["b"] - c["a"]) * 60) for w, c in zip(words, CH)], "; facts:", found)
