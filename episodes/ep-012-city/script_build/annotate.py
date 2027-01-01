"""narration_2.md (the words) + PIC (one picture line per paragraph) -> script.md, script_annotated.md, sections.json, episode.json
python -X utf8 script_build/annotate.py"""
import json, pathlib, re
E = pathlib.Path(__file__).resolve().parents[1]; SRC = E / "script_build" / "narration_2.md"
HEAD = """# The City (ep-012): how did we get from fourteen people around a fire to cities with millions? Annotated script, version 1

Words: outline 3, which the owner answered with "proceed with the video" on 30 December 2026, with twelve small corrections after the last critic (35 of 40) and the last fact check. Facts: `facts.md`, C35 to C89.
Whole-film question (asked in 0a, answered in 6a): how did we get from her fire to this city?

**Kit grammar**: DATE top left. Five chapter squares top right, only from 0b on: BABY, SEED, LIST, BRICK, BREAD.
THE GIRL: the same child in every age, in the clothes of that time, always with the red band. In every age she goes to the highest place.
THE HAND: her open hand with one grain of wheat for every million people on the whole Earth: 3, 4, a pinch, a pinch, 500, 1,700, more than 8,000. It is always the same picture, so that the eye sees only the grains grow.
THE PEOPLE HERE: a number at the lower left that belongs to the place, the grains belong to the whole Earth.
Everything that can move moves: fire, smoke, water, boats, oxen, wheels, trains, people who walk.
For children: we only hear the birth; everybody is fully dressed; no war, no sick people, nothing disgusting in the street; Jo Anderson's name is as large as McCormick's.
"""
PIC = [
"On \"An evening by a lake\", a wide calm lake at dusk, 23,000 YEARS AGO top left, far away the small light of a fire. On \"A girl sits by the fire\", the camp: the girl, her family, six huts of branches. On \"grandmother\", \"father\", \"cousins\", each of them gets a small tag. On \"in the hut\", the warm entrance of the hut with a moving shadow. On \"Fourteen people\", the number 14. On \"On the whole Earth\", the dark globe turns; one tiny fire, no city.",
"On \"The same girl\", she turns like a paper figure and wears a school uniform; behind her the lake becomes Tokyo, TODAY. On \"she takes an elevator\", the tower in cross-section: the cabin rises, the feet are counted up to 1,476. On \"It isn't enough\", she stands at the window; the houses go on to the horizon. On \"Thirty-three million\", 33 MILLION PEOPLE.",
"Left the fire with 14, right the city with 33 MILLION, between them a long empty way.",
"Five cards lie on the table, covered. Each cover goes up on its word: THE BABY, THE SEED, THE LIST, THE BRICK, THE BREAD.",
"The highest places of all ages stand in one long row, each higher than the last: a stone by the fire, a hill, temple stairs, a brick terrace, a boulder, a tower, a taller tower. The girl climbs from one to the next and changes her clothes each time.",
"The card of chapter one: THE BABY.",
"Night. Two women go into the hut. The girl puts a branch on the fire, sparks fly up. On \"a cry\", small rings leave the hut and birds fly up from the reeds. On \"Now they are fifteen\", morning: the mother with the wrapped baby in front of the hut, everybody looks; the number 14 becomes 15.",
"On \"The camp is real\", a map: the Sea of Galilee, ISRAEL TODAY. On \"six huts\", the six huts stand by the shore. On \"the lake covered them\", the water rises over them, mud settles in layers. On \"still left\", diggers find a dark ring in the mud.",
"On \"somebody is there to help\", four round pictures from four parts of the world, a mother with her baby and somebody who helps. On \"A baby horse\", a foal stands up and runs beside its mother, A FEW HOURS. On \"A child\", a baby lies, sits, stands, takes its first step, ABOUT A YEAR. On \"cook dinner\", a father of today stirs a pot with a baby on his arm; the pot boils over. On \"every day\", the window goes light and dark, again and again.",
"On \"take turns\", the baby goes from arm to arm around the fire. On \"The BaYaka\", a forest in Congo, TODAY: around one small child fifteen people appear one by one, counted. On \"the Hadza\", a grandmother in Tanzania digs up a root. On \"nobody can raise a child alone\", the circle around the baby by the lake.",
"On \"too big\", the camp from above with a ring of berries, fish and nuts around it; the ring gets empty. On \"walk on\", the group walks in a row against the evening sky with everything they own. On \"more than a hundred\", many fires by the lake, people dance in a circle. On \"one tribe\", small fires on a map are joined by lines.",
"On \"the whole Earth\", the globe with a few small fires. On \"one grain of wheat\", THE HAND: one grain falls into it, ONE GRAIN = ONE MILLION PEOPLE. On \"three grains\", two more. On \"all of us\", the girl looks at her hand.",
"A long way seen from the side: 300,000 YEARS. Nearly all of it is footprints. The group walks along it. Near its very end the girl stops: beside the way stands an ear of wheat.",
"The card of chapter two: THE SEED.",
"On \"eleven thousand years later\", the same lake: the sun races across the sky, the huts of branches are gone, round stone houses rise beside a stream, 12,000 YEARS AGO. On \"gazelles\", \"fish\", \"wild grain\", each of them comes into the picture. On \"flat stone\", a woman grinds grain on it, 200 POUNDS. On \"carry a thing like that\", two men try to lift it. It stays.",
"On \"runs her hand along it\", an ear of wild wheat, very close: the grains fall off. On \"the grains stay on\", a second ear beside it keeps its grains in the same wind. On \"year after year\", a field with a counter of years: at first only one plant in it holds its grains, in the end nearly all. On \"needs us\", the wind blows and nothing falls; a hand takes a grain and puts it into the ground.",
"On \"clear away stones\", \"pull out weeds\", \"carry water\", three people do it, one after the other. On \"Did we tame the wheat\", a man leads a stalk of wheat on a rope; then the stalk leads the man. Small below: an idea from the book Sapiens by Yuval Noah Harari.",
"On \"carries her child\", a mother walks with a child on her back. On \"Two are too heavy\", a second one stretches out its arms. On \"every three or four years\", a line of years with children on it, above: walking, below: in a village, EVERY 2 YEARS. On \"More children\", the circle: more children, more bread, bigger fields. On \"far too many\", many people beside a small patch of wild plants.",
"On \"climbs the hill\", the girl on the hill between the wheat, below her the village, 200 PEOPLE. On \"Four grains\", THE HAND. On \"the villages grow\", house after house. On \"people you don't know\", two strangers meet, one with a bread, one with an empty bowl.",
"The card of chapter three: THE LIST.",
"On \"Uruk\", a map: the two rivers, URUK, IRAQ TODAY, 5,000 YEARS AGO. On \"Boats\", boats with raised ends glide through a canal between houses of mud brick, 40,000 PEOPLE. On \"a stranger\", people pass the girl, over each head a question mark.",
"On \"makes bowls\", her father presses clay into a mold, the pile of bowls grows. On \"the big storehouse\", a long line of people with bowls, the girl among them. On \"already had some\" and \"how much\", the man at the storehouse scratches his head, above him faces and question marks.",
"On \"go shopping\", a hand writes a shopping list of today on a note on a fridge. On \"clay\", the man takes a lump of clay from the river. On \"signs\", a reed presses the sign for barley and round marks for how much. On \"dries\", the sun crosses the sky, the tablet gets pale and hard. On \"gets her barley\", barley falls into her bowl.",
"On \"signed\", the old tablet, two signs light up, KUSHIM. On \"a king or a hero\", a king and a hero step aside; a man with a measuring basket is left. On \"eight hundred bathtubs\", bathtubs full of barley, row after row, until there are 800.",
"On \"more than a hundred jobs\", a tablet as high as the picture with row after row. On \"the city\", \"the plow\", \"the lambs\", three rows open into small pictures. On \"bakes\", \"builds\", \"bowls\", three people pass each other bread, bricks and bowls. On \"a few give the orders\", a few stand on top of the stairs and point, many carry baskets up.",
"On \"climbs its stairs\", the temple hill; the girl climbs, a guard raises his hand. On \"From here\", she looks over the city; people are dots. On \"A pinch of grain\", THE HAND. On \"drink, wash\", dirty puddles in a street, people hold their noses. On \"Where can it go\", the water stands still.",
"The card of chapter four: THE BRICK.",
"On \"a bathroom\", a house cut open, 4,500 YEARS AGO: the girl pours water over her hands. On \"runs over the brick floor\", the water runs across the floor, through the wall and down into the channel under its lids; the camera goes with it. On \"clay ox\", the toy slides along and falls in. On \"Almost every house\", a row of houses cut open, a bathroom lights up in each.",
"On \"Mohenjo-daro\", the street of bricks; the ox cart rolls, the water runs; a small map, PAKISTAN TODAY. On \"seven hundred wells\", a house and its well in cross-section: a jar with clear water comes up, dirty water runs away on the other side.",
"On \"Harappa\", a map with both cities, MORE THAN 300 MILES. From each a brick comes to the middle: they are the same. On \"building blocks\", a child of today puts blocks together; they turn into bricks and into a house. On \"more than a thousand\", a thousand dots appear on the map, PAKISTAN TODAY, INDIA TODAY.",
"On \"a palace\" and \"the grave of a king\", two empty outlines. On \"their writing\", a small stone seal with an animal and signs nobody can read. On \"in the drains\", diggers a hundred years ago lift a lid: there lies the clay ox. On \"toys\", a clay cart, a bird that whistles and a monkey stand beside it.",
"On \"the high part\", the girl on the terrace above the big bath; streets like lines, 40,000 PEOPLE. On \"Still only a pinch\", THE HAND. On \"rains less\", the clouds get small, the green fields turn pale. On \"move away\", ox carts leave along the road. On \"can't feed it\", an empty basket in front of a city that grows and grows.",
"The card of chapter five: THE BREAD.",
"On \"A traffic jam\", the market street full of oxen, the girl between two of them, 500 YEARS AGO. On \"probably the biggest city in India\", a small map, VIJAYANAGARA, 250,000 PEOPLE OR MORE. On \"oranges\", \"limes\", \"pearls\", \"rubies\", \"roses\", one basket after the other. On \"a visitor\", a page with his words and rose petals.",
"On \"climbs a hill\", the visitor from Portugal and the girl walk up between round rocks. On \"goes on behind the next hills\", the view moves on and on. On \"About five hundred grains\", THE HAND, then a spoon.",
"On \"carry grain\", a man and his ox walk along a road with milestones; the sack gets smaller. On \"inside the city walls\", green fields inside a wall, water runs into them. On \"cut by hand\", people with sickles in a row.",
"On \"a football field\", a football field from above, full of grain; one person cuts strip after strip while the sun crosses the sky; in the evening less than half is cut. On \"nine out of ten\", ten people: nine in the field, one in the town. AROUND 1800.",
"On \"Virginia, 1831\", the machine rolls through the grain behind its horses, its reel turns. On \"twelve people\", the same piece of field: here the machine, there twelve people. On \"Cyrus McCormick\" and \"Jo Anderson\", both at work on the machine, each with his name, the same size. On \"only he gets the credit\", a newspaper with one name; the second one is written in by hand.",
"On \"go to the city\", people with bundles and suitcases walk from the field to the city. On \"New York, 1908\", the street: the girl walks with her bread, laundry sways, a train crosses. On \"Italy\", \"Russia\", \"Ireland\", \"China\", four windows open in one house. On \"The flour\", a map: a train runs from Minneapolis to New York, A THOUSAND MILES.",
"On \"has grown\", the island fills with houses, 1810 to 1908, the number runs up. On \"the elevator\", the tallest building in cross-section, the cabin rises. On \"bread crumbs\", she looks down from the railing. On \"Seventeen hundred\", THE HAND is full.",
"On \"one machine\", a harvester of today, a clock counts nine seconds, seventy loaves pile up. On \"almost half\", a hundred small houses: 45 IN A CITY, 36 IN A TOWN, 19 IN THE COUNTRY. On \"New York\", \"London\", \"Mumbai\", \"Tokyo\", four cities at night with their numbers.",
"The girl walks past the five things; each one lands on its word.",
"THE HAND: the grains run over its edge. They become flour, dough and a small loaf of bread.",
"On \"a mother cooks\", a kitchen in Mumbai, she closes the round lunch box. On \"a bicycle\", a man in a white cap rides through the street with many boxes. On \"on the train\", from hand to hand, a line runs across the map of the city. On \"the right desk\", the son opens it, steam rises. On \"The girl by the fire\", the grandmother gives her food; on \"strangers\", a stranger hands over the box in the same way.",
"On \"Since this film began\", a counter on the globe, a small light for every baby. On \"on Mars\", the way from the Earth to Mars, three small round houses in the red dust.",
"Mars in the evening, a window with warm light. On \"by a lamp\", the girl beside the lamp, everybody around it, as by the first fire. On \"Fourteen\", 14. On \"behind a door\", light in the round window of the door; small rings; everybody turns. On \"Fifteen\", 15.",
"The world of the channel, the logo, the full name.",
]
PAUSE = {2: 5.0, 6: 1.8, 11: 1.6, 45: 2.6}  # seconds of silence after these paragraphs (2: the channel's short opening with music)
CHAPTER = {"0": "intro", "1": "ch1", "2": "ch2", "3": "ch3", "4": "ch4", "5": "ch5", "6": "end"}
TITLE = ["The fire", "The baby", "The seed", "The list", "The brick", "The bread", "The end"]
W = lambda f, s: (E / f).write_text(s, encoding="utf-8", newline="\n")
secs, ann, n = [], [HEAD], 0
for b in re.split(r"^## ", SRC.read_text(encoding="utf-8"), flags=re.M)[1:]:
    h, _, x = b.partition("\n"); sid, _, name = h.partition(" "); secs.append((sid, name.strip())); ann.append(f"## {h.strip()}\n")
    for p in [q.strip() for q in x.split("\n\n") if q.strip()]:
        ann.append(f"[VISUAL: {PIC[n]}]\n"); ann.append(p + "\n")
        for w in re.findall(r'"([^"]+)"', PIC[n]): assert re.sub(r"[^a-z0-9' ]", "", w.lower()) in re.sub(r"[^a-z0-9' ]", "", p.lower().replace("-", " ")) or w.lower().replace("-", " ") in p.lower().replace("-", " "), (n, w)
        if n in PAUSE: ann.append(f"[PAUSE {PAUSE[n]}s]\n")
        n += 1
assert n == len(PIC), (n, len(PIC))
W("script.md", SRC.read_text(encoding="utf-8")); W("script_annotated.md", "\n".join(ann))
W("sections.json", "[\n" + ",\n".join(" " + json.dumps(dict(id=i, title=t, wpm=148, pause=0.8, style="", chapter=CHAPTER[i[0]]), ensure_ascii=False) for i, t in secs) + "\n]\n")
ep = {"chapters": [{"id": f"c{k}", "title": TITLE[k], "sections": [i for i, _ in secs if i[0] == str(k)]} for k in range(7)], "tabs": {i: int(i[0]) - 1 if i[0] in "12345" else -1 for i, _ in secs}}
W("episode.json", json.dumps(ep, indent=1, ensure_ascii=False) + "\n"); print(n, "paragraphs,", len(secs), "sections")
