"""The figures of The Sleep for the picture model on this PC (FLUX.2 klein 4B, Apache 2.0; nothing leaves the PC, no quota): ONE figure per picture, on flat green, in the look of ep-007.
  uv run --no-project --with pillow python -X utf8 klein_jobs.py      -> ref/*.png (style examples from our own cut-outs), jobs1.json (first pictures), jobs2.json (the same people again: their first picture is the example)
Then:  uv run --script klein2.py jobs1.json [name ...]                -> raw/k/<name>.png"""
import json, pathlib
from PIL import Image
H = pathlib.Path(__file__).resolve().parent; A = H.parent / "build_r1/shared/assets"; R = H / "ref"; R.mkdir(exist_ok=True); GREEN = (0, 255, 0)


def sheet(out, names, w, h, hh):
    im = Image.new("RGB", (w, h), GREEN); q = [Image.open(A / f"{n}.webp").convert("RGBA") for n in names]; q = [i.resize((round(i.width * hh / i.height), hh), Image.LANCZOS) for i in q]; k = min(1, (w - 60) / sum(i.width for i in q)); q = [i.resize((round(i.width * k), round(i.height * k)), Image.LANCZOS) for i in q]; gap = (w - sum(i.width for i in q)) // (len(q) + 1); x = gap
    for i in q: a = i.split()[3].point(lambda v: 255 if v > 150 else 0); im.paste(i.convert("RGB"), (x, (h - i.height) // 2), a); x += i.width + gap
    im.save(R / out)


sheet("people.png", ["v7/linde", "v7/island-woman", "v8/doctor-1930"], 1024, 1024, 880); sheet("kids.png", ["v7/child-look", "v8/girl-1905", "v7/child-ice"], 1024, 1024, 820); sheet("bed.png", ["v7/patient"], 1024, 592, 480); sheet("sit.png", ["v7/child-table"], 1024, 1024, 860); sheet("desk.png", ["v7/jones"], 1024, 832, 740); sheet("close.png", ["v7/wall-child"], 832, 1024, 900); sheet("dog.png", ["v7/cat-sleep"], 1024, 592, 440); sheet("group.png", ["v6/canteen"], 1344, 624, 500); sheet("walk-1.png", ["v7/walk-a"], 832, 1216, 1000); sheet("walk-2.png", ["v7/walk-b"], 832, 1216, 1000); sheet("hand.png", ["v6/quill-hand"], 832, 832, 420); sheet("walk-man.png", ["v4/walk-man"], 832, 1216, 1060); sheet("throw-1.png", ["v13/throw-a"], 1024, 1024, 820); sheet("throw-2.png", ["v13/throw-b"], 1024, 1024, 820)
b = Image.open(A / "v8/beds-1930.webp").convert("RGBA").crop((0, 0, 712, 749)); b = b.resize((round(b.width * .98), round(b.height * .98)), Image.LANCZOS); c = Image.new("RGB", (1024, 768), GREEN); c.paste(b.convert("RGB"), ((1024 - b.width) // 2, 20), b.split()[3].point(lambda v: 255 if v > 150 else 0)); c.save(R / "bed30.png")


def bedplan(out, low):
    """a plain bed from the side, drawn in code: it only shows the picture model where everything goes"""
    from PIL import ImageDraw
    k = 2; im = Image.new("RGB", (1344 * k, 768 * k), GREEN); d = ImageDraw.Draw(im); L = (60, 48, 40); wood, side = ((176, 128, 82), (196, 148, 98))
    r = lambda x0, y0, x1, y1, c, q=10: d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], q * k, fill=c, outline=L, width=3 * k)
    poly = lambda pts, c: (d.polygon([(x * k, y * k) for x, y in pts], fill=c), d.line([(x * k, y * k) for x, y in pts + pts[:1]], fill=L, width=3 * k, joint="curve"))
    for x in (112, 1206): r(x, 590, x + 26, 668, wood, 5)
    r(100, 520, 1244, 598, side); r(118, 438, 1226, 528, (246, 241, 228), 22)
    import math; top = [(400 + 8 * i, 372 - 34 * math.sin(min(1, i / 16) * math.pi / 2) + 26 * math.sin(max(0, min(1, (i - 22) / 40)) * math.pi) - 34 * math.exp(-((i - 92) / 6) ** 2) + 70 * max(0, (i - 97) / 5) ** 2) for i in range(103)]
    poly(top + [(1222, 548), (404, 548)], (214, 170, 92)); poly([(398, 372), (470, 344), (474, 548), (398, 548)], (240, 226, 196))
    d.ellipse([132 * k, 348 * k, 392 * k, 462 * k], fill=(252, 249, 240), outline=L, width=3 * k)
    r(84, 330 if low else 168, 124, 606, wood, 16); r(1222, 420 if low else 330, 1258, 606, wood, 14); im.resize((1344, 768), Image.LANCZOS).save(R / out)


bedplan("bedplan.png", False); bedplan("couchplan.png", True)
e = Image.open(A / "s/eyes-young.webp").convert("RGB"); e.resize((1232, 208), Image.LANCZOS).save(R / "eyes.png")

ST = "An illustration in exactly the same flat 2D paper-cutout style as the first reference picture, with the same clear warm colours, the same thin dark outlines and the same kind of natural friendly face, but with a different person and different things. No text, no letters. "
SAME = "The same person as in the first reference picture, with the same face, the same hair and the same clothes, in exactly the same flat 2D paper-cutout style with the same colours. No text. "
GR = "On a plain flat bright green background with empty space on all sides. No ground, no floor, no shadow. "
FIG = "One single full-body figure, whole from the top of the head to the soles of the feet, centred, natural human proportions. "
TWO = "Two figures as one group, both whole from the top of the head to the soles of the feet, centred, natural human proportions. "
HALF = "Only the upper body, large, cut off straight at the bottom, centred. "
BED = "One bed seen exactly from the side, straight on. The bed, the pillow, the blanket and the body under it have exactly the same place, size and simple shape as in the second reference picture, which is only a plain model: the pillow and the head at the LEFT, the feet at the RIGHT. "
LIE = "lies flat on the back in the bed, the head deep on the pillow at the LEFT, the face pointing up to the ceiling and seen in profile; "
ZZZ = "eyes closed, mouth closed, relaxed, fast asleep. "
WALK1 = "Exact side view, walking to the RIGHT with a long step: the legs and the feet exactly as in the second reference picture, the front leg stretched forward with the heel on the ground, the back leg stretched back on its toes. "
WALK2 = "Exact side view, walking to the RIGHT: the legs and the feet exactly as in the second reference picture, close together, one leg straight under the body, the other knee bent beside it with the foot lifted a little. "
SIDE = "Exact side view facing RIGHT, standing upright, both feet flat on the ground. "

NORA = "Nora, a nine-year-old girl with warm light-brown skin, a round friendly face and dark-brown shoulder-long hair with a straight fringe, in dull-red pajamas with a cream collar and cream buttons"
YOUNG = "a young man of twenty-five with short black hair and light-brown skin in a plain grey T-shirt"
WOMAN = "a woman of thirty with dark-brown skin and black curly hair tied back, in a plain cream T-shirt"
EUPH = "a boy of ten in ancient Greece with short curly dark-brown hair and olive skin in a short cream tunic with a rope belt, barefoot"
HENRY = "a sixteen-year-old boy of the 1930s with light skin and short ruffled dark-blond hair, in pale-blue striped pajamas"
LOOMIS = "a slim man of forty-seven in the 1930s with light skin, neatly combed dark hair, clean-shaven, in a dark-grey three-piece suit with a dark-red tie and black shoes"
KLEIT = "a slim man of forty-three in 1938 with light skin, a high forehead and dark hair combed back, clean-shaven"
STUD = "a slim young man of twenty in 1938 with light skin and short sand-coloured hair, clean-shaven"
EUGENE = "a slim man of thirty in 1951 with light skin, thick dark hair combed back and a small dark moustache, in a white shirt with rolled-up sleeves, a dark narrow tie, dark-grey trousers and black shoes"
ARMOND = "an eight-year-old boy in 1951 with light skin and short brown hair with a side parting"
PADS = "a few small round flat cream-coloured pads stick on the forehead and beside the eye, and from each one a thin soft red or blue wire runs to one loose bundle behind the headboard; "
GREEK = "a long simple wool robe that reaches down to the ankles, sandals"

J1, J2, W, Q = [], [], (1344, 768), (832, 1216)
def one(name, ref, size, text, to=J1, seed=11, n=2): to.append({"name": name, "refs": [ref] if isinstance(ref, str) else list(ref), "w": size[0], "h": size[1], "seed": seed, "n": n, "prompt": text})
def fig(name, text, ref="ref/people.png", size=Q, what=FIG, **k): one(name, ref, size, ST + GR + what + text, **k)
def bed(name, text, ref="ref/people.png", plan="ref/bedplan.png", **k): one(name, [ref, plan], W, ST + GR + BED + text, **k)
def again(name, of, text, size=Q, pose=None, **k): one(name, [f"raw/k/{of}.png"] + ([f"ref/{pose}.png"] if pose else []), size, SAME + GR + text, to=J2, **k)

KID = "ref/kids.png"; SIT = "ref/sit.png"
# ---------------------------------------------------------------- Nora
NBED = "It is a simple light-wood child's bed with a rounded headboard and a thick mustard-yellow blanket with a few small cream stars. "
bed("bed-sleep", NBED + NORA + ", " + LIE.replace("the face pointing up to the ceiling and seen in profile", "her face turned a little to the viewer") + ZZZ + "The blanket covers her up to the chest, one arm lies relaxed on top of it.", ref=KID)
again("bed-awake", "bed-sleep", "The same bed in exactly the same place, seen from the side. The girl is now awake: she sits upright in the bed near the pillow at the left, her legs under the yellow blanket, her eyes wide open, looking up to the right, a little worried. With both arms she hugs a small blue plush toy whale with a cream belly and a black button eye.", W)
again("nora-draw", "bed-sleep", "No bed now. The girl sits on a wooden chair at a small plain light-wood table, exact side view facing RIGHT as in the second reference picture, and draws with a dark pencil on a white sheet of paper that lies flat on the table; she looks down at the paper and smiles a little. She wears her red pajamas.", (1024, 1024), pose="sit")
again("nora-walk-1", "bed-sleep", FIG + WALK1 + "No bed. The girl is barefoot in her red pajamas and smiles; under her arm she carries a small blue plush toy whale with a cream belly. No lantern.", pose="walk-1")
again("nora-ride", "bed-sleep", FIG + "No bed. The girl sits as on the back of a horse, but the horse is NOT drawn: exact side view facing RIGHT, her back upright, her legs hanging down in front, both hands flat in front of her, her hair blown back by the wind; she laughs with joy. Barefoot, in her red pajamas. No animal, no chair.")
fig("parents", "A mother and a father side by side, both with warm light-brown skin and dark-brown hair, she in an ochre pullover, he in a dark-blue shirt; seen from the front, they lean a little forward, listen and smile warmly.", what="Only the upper bodies of two people, large, cut off straight at the bottom, centred. ", size=(1024, 832))
one("nora-hand", ["ref/hand.png"], (832, 832), ST.replace("a different person and different things", "a different hand") + GR + "The same hand position as in the reference picture, but larger, and it is the hand of a child with warm light-brown skin and a dull-red pajama sleeve; instead of the feather it holds a dark wooden pencil, the tip of the pencil points to the lower LEFT. No feather, no buttons, no person.")

# ---------------------------------------------------------------- Egypt
fig("scribe", "A scribe in ancient Egypt, a man of forty with warm brown skin, a short black wig, a bare chest and a long white linen kilt, sits cross-legged on the ground, seen from the front and turned a little to the right; with both hands he holds a long open papyrus scroll across his knees and reads in it, looking down. The papyrus is plain light tan and empty.", size=(1024, 1024))
fig("breadman", "Seen straight from the front: a man of thirty in ancient Egypt with warm brown skin, short black hair and a simple white linen shirt. His eyes are closed, he looks sleepy and content; with each hand he presses a round flat piece of brown bread against his cheek, one on the left cheek and one on the right cheek.", what=HALF, size=(1024, 1024))
fig("caller", "Exact side view facing RIGHT: a woman in ancient Egypt with warm brown skin, straight black shoulder-long hair and a white linen dress. She leans forward to the right and calls loudly, her mouth open, one hand beside her mouth.", what=HALF, size=(1024, 1024))
fig("hearer", "Exact side view facing RIGHT. A man in ancient Egypt with warm brown skin, short black hair, a bare chest and a white knee-long linen kilt, sandals, stands still; he looks UP to the right and listens with one hand behind his ear.")
fig("waver", "Seen from the front: a scientist of today, a woman of about forty with light-brown skin, black hair in a bun, glasses and a dusty-blue pullover. She smiles kindly and lifts one open hand high to greet somebody.", what=HALF, size=(1024, 1024))

# ---------------------------------------------------------------- the laboratory in America
LAB = "It is a plain modern narrow bed with a low headboard, white sheets and a plain dusty-blue blanket. "; PADS = "a few small round flat cream-coloured pads stick on the forehead and beside the eye, a thin soft red wire and a thin soft blue wire run from them up over the headboard; "
bed("lab-man", LAB + YOUNG.capitalize() + ", " + LIE + PADS + ZZZ + "The blanket covers him up to the chest, both arms are under the blanket.")
bed("lab-woman", LAB + WOMAN.capitalize() + ", " + LIE + PADS + ZZZ + "The blanket covers her up to the chest, both arms are under the blanket.")
again("lab-wake", "lab-woman", HALF + "No bed. The same woman sits upright, wide awake, seen from the front: she laughs with an open mouth and bright open eyes, both hands lifted in surprise; a few round cream pads still stick on her forehead, a fold of the blue blanket lies around her hips.", (832, 1024))
fig("gamer-1", WALK1 + YOUNG.capitalize() + ", dark-blue jeans and white sneakers, walks happily and looks ahead, both hands empty.", ref=["ref/people.png", "ref/walk-1.png"])
fig("sci-sit", "Exact side view facing RIGHT as in the reference picture. A woman scientist of today, about thirty-five, with light skin, a dark-brown ponytail, a grey pullover and dark trousers sits on an office chair at a small plain desk with one flat computer screen seen from the side, one hand on the desk, and looks at the screen.", ref=SIT, size=(1024, 1024))
again("sci-up", "sci-sit", FIG + WALK1 + "The same woman has jumped up and hurries to the right, one arm stretched forward, her face excited. No desk, no chair, no lantern.", pose="walk-1")

# ---------------------------------------------------------------- Greece
COUCH = "It is a low simple wooden couch of ancient Greece with a thin straw mattress and a small cushion instead of the pillow. "; C = dict(plan="ref/couchplan.png")
bed("euph-bed", COUCH + EUPH.capitalize() + ", " + LIE + ZZZ + "A plain cream wool blanket covers him up to the chest.", ref=KID, **C)
bed("hall-1", COUCH + "An old man with a white beard and olive skin " + LIE + ZZZ + "A plain dull-red wool blanket covers him up to the chest.", **C)
bed("hall-2", COUCH + "A woman of thirty with dark hair and olive skin " + LIE + ZZZ + "A plain ochre wool blanket covers her up to the chest.", **C)
fig("euph-stand", SIDE + EUPH.capitalize() + "; he looks up to the right at somebody taller, curious and brave, and holds out one open empty hand in front of him.", ref=KID)
again("euph-walk-1", "euph-stand", FIG + WALK1 + "The boy laughs with joy; one arm is stretched forward with the flat back of the hand on top, he looks at this hand. No lantern.", pose="walk-1")
fig("god", "Standing, turned to the RIGHT in three-quarter view. A tall kind man of fifty in ancient Greece with a full curly grey-brown beard and long curly hair, in a long white robe that leaves one shoulder free, sandals; in one hand a long plain wooden walking staff. He bends his head down to the right as if to a small child and laughs warmly.")
fig("sick-1", SIDE + "An old man in ancient Greece with a white beard and olive skin, in " + GREEK + ", dull red; he leans on a wooden crutch under one arm; in the other hand a small basket covered with a cloth.")
fig("sick-2", "Exact side view, both facing RIGHT. A mother in ancient Greece leads her small daughter of five by the hand; the mother has dark hair in a bun and " + GREEK + ", ochre; the girl has dark braids and a cream robe down to the ankles; the mother carries a small basket covered with a cloth.", what=TWO)
fig("sick-3", SIDE + "A strong man of thirty in ancient Greece with a short dark beard and olive skin, in " + GREEK + ", pale blue; a white bandage around his forehead, one arm in a white sling; in the other hand a small basket covered with a cloth.")
fig("sick-4", SIDE + "An old woman in ancient Greece, a little bent, a grey shawl over her white hair, in " + GREEK + ", brown; she leans on a walking stick and carries a small basket covered with a cloth.")
fig("aristotle", SIDE + "A Greek philosopher of fifty with olive skin, short grey-brown hair, a high forehead and a short trimmed grey beard, in a long pale-blue robe over a cream shirt down to the ankles, sandals. He looks down to the right, one hand at his chin, and thinks.")
AN = ST.replace("the same kind of natural friendly face, but with a different person and different things", "the same soft shading, but with a different animal").replace("and the same soft", "and the same soft")
one("dog-lie-1", "ref/dog.png", W, AN + GR + "One slim light-brown and cream dog with long hanging ears lies stretched out flat on its side on the ground, fast asleep; seen from its belly side: the head lies flat at the LEFT, the back is the upper edge of the body, all four long legs are stretched out away from the body to the lower right, clearly separate, the tail lies at the RIGHT. Eyes closed, mouth closed. It is NOT curled up.")
one("dog-walk-1", "ref/dog.png", (1024, 832), AN + GR + "One slim light-brown and cream dog with long hanging ears, whole, exact side view facing RIGHT, walks calmly: the four legs are spread wide in a long step, the head level, the eyes open, the tail relaxed.")
fig("diner-1", "Exact side view facing RIGHT as in the reference picture. A man of forty in ancient Greece with a dark beard, olive skin and a cream tunic sits on a wooden stool at a small wooden table and eats from a brown clay bowl with a piece of bread in his hand; on the table also a clay cup. He sits upright, eyes open.", ref=SIT, size=(1024, 1024))

# ---------------------------------------------------------------- near New York, Germany
bed("henry-bed", "It is a dark-wood bed of the 1930s with a brown-and-cream checked blanket. " + HENRY.capitalize() + ", " + LIE + "eight small round flat grey pads stick on his head and forehead, and from each one a thin soft dark wire runs up over the headboard; " + ZZZ + "The blanket covers him up to the chest.")
fig("henry-climb", "Exact side view facing RIGHT. " + HENRY.capitalize() + ", barefoot, climbs straight up like on a ladder that is NOT drawn: one knee pulled high, both arms stretched up, the palms flat forward, eyes and mouth wide open, startled but funny. A few loose thin dark wires fly from his head.", ref=KID)
fig("loomis-wires", SIDE + LOOMIS.capitalize() + "; with both hands in front of his chest he holds the loose ends of several thin dark wires and looks at them with great interest.")
again("loomis-tiptoe", "loomis-wires", FIG + "Exact side view facing RIGHT. The same man tiptoes to the right with bent knees and bends far forward and down, one hand beside his mouth, and whispers with a sly smile. No wires.", (1024, 1024))
again("loomis-laugh", "loomis-wires", TWO + "Side by side, seen from the front: the same man laughs loudly and lays his arm around the shoulders of his son, a sixteen-year-old boy with short ruffled dark-blond hair in a white shirt, a dark-red pullover and grey trousers, who laughs too. No wires.", (1024, 1216))
fig("pad", "A doctor of fifty in Germany in the 1920s with a high forehead, a grey moustache and a long white coat stands at the LEFT and gently presses one small round flat silver pad on the forehead of a man of forty in a grey waistcoat and white shirt, who sits on a wooden chair at the RIGHT, facing him, and smiles. From the pad one thin wire hangs down.", what=TWO, size=(1024, 1216))
DOC = "Seen from the front, standing, both arms crossed on the chest, a doubtful face with raised eyebrows. A German doctor of the 1920s: "
fig("doc-1", DOC + "thin, about forty, clean-shaven, short brown hair, round glasses, a long white coat over a dark suit.")
fig("doc-2", DOC + "stout, about sixty, a full grey beard, a black three-piece suit with a watch chain.")
fig("doc-3", DOC + "tall, about fifty, a pointed dark beard, black hair combed back, a long white coat over a brown suit.")

# ---------------------------------------------------------------- the cave
fig("kl-coat", SIDE + KLEIT.capitalize() + ", in a very long thick dark-brown winter coat that reaches down to his ankles, collar up, and a brown felt hat, heavy boots; with one stretched hand he holds up a small brass lantern in front of him.")
fig("st-coat", SIDE + STUD.capitalize() + ", in a very long thick dark-blue winter coat that reaches down to his ankles and a grey knitted cap, heavy boots; with one stretched hand he holds a small brass lantern in front of him.")
again("kl-sun", "kl-coat", FIG + WALK1 + "The same man, now without coat and hat and with a full short dark beard, in a crumpled white shirt with brown braces and brown trousers; he holds one flat hand above his narrowed eyes against the bright sun and smiles. No lantern.", pose="walk-1")
again("st-sun", "st-coat", FIG + WALK1 + "The same young man, now without coat and cap, in a checked shirt and dark trousers; he holds one forearm in front of his forehead against the bright sun and smiles. No lantern.", pose="walk-1")
IRON = "It is a plain dark iron bed of 1938 with thick grey wool blankets. "
bed("st-bed", IRON + STUD.capitalize() + ", " + LIE + ZZZ + "The blanket covers him up to the chin.")
bed("kl-bed", IRON + KLEIT.capitalize() + ", " + LIE + "he is WIDE AWAKE, his eye is open and looks straight up, both hands are folded behind his head on the pillow. The blanket covers him up to the chest.")
fig("kl-yawn", "Exact side view facing RIGHT as in the reference picture. " + KLEIT.capitalize() + ", in a long thick dark-brown winter coat, sits on a wooden chair at a small wooden table with an open book on it and yawns widely, one hand in front of his mouth, his eyes almost closed.", ref=SIT, size=(1024, 1024))

# ---------------------------------------------------------------- Chicago
fig("eu-scratch", "Three-quarter view facing RIGHT, standing. " + EUGENE.capitalize() + ", scratches his head with one hand and looks puzzled.")
again("eu-pull", "eu-scratch", FIG + "Exact side view facing RIGHT. The same man leans back and pulls a big grey dusty cloth towards himself with both hands.", (1024, 1216))
again("eu-sit", "eu-scratch", "Exact side view facing RIGHT as in the second reference picture. The same man sits on a wooden chair at a small wooden table and holds a white coffee cup in one hand, tired but awake; on the table a few brown pretzels lie on a sheet of paper. No glass.", (1024, 1024), pose="sit")
again("eu-ar-back", "eu-scratch", TWO + "Seen from BEHIND, both walk away hand in hand, we see only their backs: the same man at the left and an eight-year-old boy with short brown hair, a mustard-and-cream striped pullover, short brown trousers, long socks and brown shoes at the right.", (1024, 1216))
fig("ar-look", "Exact side view facing RIGHT. " + ARMOND.capitalize() + ", in a mustard-and-cream striped pullover, short brown trousers, long socks and brown shoes, bends a little forward with both hands on his back and looks at something with great curiosity.", ref=KID)
bed("ar-bed", "It is a plain narrow white metal bed of 1951 with a grey-blue wool blanket. " + ARMOND.capitalize() + ", in cream pajamas, " + LIE + "beside his eye sticks a small piece of cream tape, from there two thin dark wires run up over the headboard; " + ZZZ + "The blanket covers him up to the chest.", ref=KID)
one("child-old", KID, W, ST + GR + "A child of six from ten thousand years ago with long tangled dark-brown hair and brown skin sleeps on the ground on a thick brown fur, seen exactly from the side at ground level, lying flat on the back, the head at the LEFT, the face in profile pointing up, " + ZZZ + "A second light-brown fur covers the child up to the chest. The feet are at the RIGHT. No bed, no furniture.")
EYES = "The same very wide narrow close-up strip as the reference picture, with exactly the same framing, size, position of the eyes and drawing style: only both eyebrows, both closed eyes and the upper part of the nose. "
one("eyes-armond", "ref/eyes.png", (1232, 208), EYES + "But now it is the face of an eight-year-old boy with light rosy skin, light-brown hair and thin light-brown eyebrows, fast asleep, smooth rounded lids, calm curved lash lines. No round pads and no red wires: beside each eye there is only a small square piece of cream-coloured tape with one thin dark wire.")
again("eyes-armond-open", "eyes-armond", "Exactly the same close-up strip with the same framing, but now both eyes are wide open: white eyeballs with round brown irises exactly in the middle, looking straight at the viewer.", (1232, 208)); J2[-1]["prompt"] = J2[-1]["prompt"].replace(GR, "")
one("eyes-man", "ref/eyes.png", (1232, 208), EYES + "But now it is the face of a man of fifty with olive skin, grey hair and thick grey eyebrows, fast asleep, smooth rounded lids, calm curved lash lines. No pads, no wires, no tape.")

# ---------------------------------------------------------------- the tomato fight, sleepers
THW = "a cheerful woman of thirty with light skin and a dark-brown ponytail, in a cream blouse, a dusty-blue apron and brown trousers"; THM = "a cheerful man of thirty with dark-brown skin and short black hair, in a mustard-yellow shirt, braces and grey trousers"
T1 = "Facing RIGHT, in exactly the same throwing pose as in the second reference picture: "; T2 = "Facing RIGHT, just after the throw, in exactly the same pose as in the second reference picture: the throwing arm is stretched far forward to the right, the open hand is EMPTY; laughing. "
fig("thr-w1", T1 + THW + ", holds one ripe red tomato in the raised hand behind her head, laughing.", ref=["ref/people.png", "ref/throw-1.png"], size=(1024, 1024))
again("thr-w2", "thr-w1", FIG + T2 + "No tomato.", (1024, 1024), pose="throw-2")
fig("thr-m1", T1 + THM + ", holds one ripe red tomato in the raised hand behind his head, laughing.", ref=["ref/people.png", "ref/throw-1.png"], size=(1024, 1024))
again("thr-m2", "thr-m1", FIG + T2 + "No tomato.", (1024, 1024), pose="throw-2")
SL = "It is a simple light-wood bed with a plain {} blanket. "
for i, (c, who) in enumerate([("dusty-blue", "A young woman with red hair and light skin"), ("ochre", "A man with dark-brown skin and a short black beard"), ("dull-red", "An old woman with light skin and white hair in a bun"), ("grey", "A stout bald man with light skin and a brown moustache"), ("cream dotted", "An eight-year-old girl with brown skin and black braids"), ("dark-blue", "A young man with olive skin and longish black hair")], 1): bed(f"sl-{i}", SL.format(c) + who + " " + LIE + ZZZ + "The blanket goes up to the chest.", ref=KID if i == 5 else "ref/people.png")
again("sl-6-up", "sl-6", "The same bed in exactly the same place, seen from the side. The same young man has woken up: he sits upright in the bed near the pillow at the left, his legs under the dark-blue blanket, eyes open, one hand on his chest, relieved, he smiles a little.", W)
again("ball-1", "sl-5", FIG + T1 + "the same girl with the black braids, now outdoors in a mustard-yellow T-shirt, blue jeans and white sneakers, holds one small red ball in the raised hand behind her head and laughs. No bed.", (1024, 1024), pose="throw-1")
again("ball-2", "ball-1", FIG + T2 + "No ball.", (1024, 1024), pose="throw-2")

# ---------------------------------------------------------------- the child and the monster, the helpers, thirty-six people
BOY = "a boy of eight with light skin, freckles and curly red-blond hair in a cream T-shirt"
one("kid-draw", KID, (1024, 832), ST + GR + BOY.capitalize() + " sits behind a small plain wooden table, seen straight from the front, and draws with a thick dark pencil on a white sheet of paper that lies on the table in front of him; he looks down at it, the tip of his tongue between his lips. Only the upper body and the table top.")
again("kid-blow", "kid-draw", "Only head, shoulders and chest of the same boy, large, in exact side view facing RIGHT; he blows as hard as he can, with round full cheeks and pointed lips. No table.", (832, 832))
again("kid-close", "kid-draw", "The same boy sits behind the same table, seen straight from the front, both eyes closed, his chin on both hands, and smiles as if he sees something beautiful.", (1024, 832))
one("monster", KID, (1024, 1024), ST.replace("the same kind of natural friendly face, but with a different person and different things", "the same soft shading, but with a different creature") + GR + "One single big round fluffy monster as a child would invent it, whole, seen from the front: long shaggy slate-blue fur, two short crooked horns, big round yellow eyes, a wide mouth with only two small round teeth, two short arms lifted like paws; more silly than scary. No person.")
one("nm-table", "ref/group.png", (1344, 832), ST + GR + "Three people at one small wooden table, whole, seen from the side: at the LEFT two doctors of fifty in the 1980s on wooden chairs, one with grey hair and a sand-coloured jacket, one with a dark beard and a checked shirt; at the RIGHT, facing them, a young woman in a dull-red blouse. They talk in a friendly way; one doctor points at an empty sheet of paper on the table.")
one("dr-table", "ref/group.png", (1344, 832), ST + GR + "Three people at one small desk, whole, seen from the side: at the LEFT a friendly woman doctor with black hair and a white coat with a pencil in her hand; at the RIGHT, facing her, a father in a dusty-blue pullover and his small daughter of six, who draws with a crayon on a sheet of paper. The doctor listens and smiles.")
PR = "Seen from the front, sitting upright on a plain wooden chair, both hands in the lap, both feet on the ground, EYES CLOSED, a calm little smile, as if picturing something beautiful. "
for i, who in enumerate(["A young woman with blond hair in a slate-blue pullover and jeans", "A man of forty with a brown beard in an ochre shirt and dark trousers", "A woman of fifty with short grey hair in a dull-red cardigan and a grey skirt", "A young man with black skin and short hair in a cream pullover and blue jeans", "A woman of thirty with a cream headscarf and a dusty-blue long dress", "An old man with light skin, bald, glasses, a brown cardigan and grey trousers", "A young East Asian woman with straight black hair in a mustard-yellow dress", "A stout man of fifty with a grey moustache in a checked shirt and brown trousers", "A young man with olive skin and dark curls in a dark-blue pullover and beige trousers"], 1): fig(f"pr-{i}", PR + who + ".", n=1)

# ---------------------------------------------------------------- Mars time
FAM = "a father of forty with short black hair, a mother with long brown hair, a boy of thirteen, a girl of ten and a boy of eight, the three children with dark-brown hair"
one("fam-table", "ref/group.png", (1536, 768), ST + GR + "A family of five, " + FAM + ", sits in colourful pajamas along the far side of one long breakfast table, seen straight from the front, tired but cheerful; on the table cereal bowls, a milk bottle, bread and glasses. Exactly five people.")
again("fam-jump", "fam-table", "The same family of five in everyday clothes and white-and-red bowling shoes, five full figures side by side in one row, seen from the front; all jump for joy with both arms up in the air and laugh. No table.", (1536, 896)); J2[-1]["prompt"] = J2[-1]["prompt"].replace("The same person as in", "The same people as in").replace("and the same clothes", "")
fig("mars-man", "Exact side view facing RIGHT as in the reference picture. A father of forty of today with short black hair, light skin and a dark-blue polo shirt, jeans, sits on an office chair at a plain desk and works at a computer, one hand on the keyboard, a light headset on his head; the big flat screen is seen from the side.", ref=SIT, size=(1216, 1024))
one("rover", "ref/desk.png", (1216, 896), ST.replace("the same kind of natural friendly face, but with a different person and different things", "the same soft shading, but with a different thing") + GR + "One single machine, whole, exact side view: a Mars rover. A flat white box body with a few black and grey instruments stands on exactly six black wheels in one row with thin white bent legs; at the RIGHT end a tall thin white mast with a white camera head like two eyes, in front of it a folded robot arm; at the LEFT end a small dark-grey box that slopes upward. No person.")
fig("boy-cereal", "Exact side view facing RIGHT as in the reference picture. A boy of thirteen with dark-brown hair in blue pajamas sits on a wooden chair and eats cereal with a spoon from a bowl in his other hand, wide awake and happy. No table.", ref=SIT, size=(832, 1024))
bed("sister-bed", SL.format("dull-red") + "A ten-year-old girl with light skin and long dark-brown hair " + LIE + "she is WIDE AWAKE, her eye is open and looks up, she is annoyed. The blanket goes up to the chest.", ref=KID)

fig("girl-hear", "Exact side view facing RIGHT. A girl of seven with light skin and two short blond pigtails, in a mustard-yellow summer dress and brown sandals, stands on tiptoe and listens with one hand behind her ear, a big happy smile, eyes wide open.", ref=KID)
again("nora-up", "bed-sleep", FIG + SIDE + "No bed. The girl is barefoot in her red pajamas and looks UP high into the sky to the right with big eyes and a surprised happy smile, one arm lifted a little.")
again("nora-stand", "bed-sleep", FIG + "No bed. The girl stands upright, seen straight from the front, barefoot in her red pajamas, both arms down at her sides, very straight and proud, and smiles at the viewer.")

# ---------------------------------------------------------------- the second pictures of figures that move
again("nora-walk-2", "nora-walk-1", FIG + WALK2 + "The same girl with the same toy whale under her arm. No lantern.", pose="walk-2")
again("kl-sun-2", "kl-sun", FIG + WALK2 + "The same man with the short dark beard, one flat hand above his eyes against the sun. No lantern.", pose="walk-2")
again("st-sun-2", "st-sun", FIG + WALK2 + "The same young man, one forearm in front of his forehead against the sun. No lantern.", pose="walk-2")
again("gamer-2", "gamer-1", FIG + WALK2 + "The same young man, both hands empty. No lantern.", pose="walk-2")
again("euph-walk-2", "euph-walk-1", FIG + WALK2 + "The same boy with the same stretched arm. No lantern.", pose="walk-2")
again("dog-walk-2", "dog-walk-1", "The same dog, whole, exact side view facing RIGHT, in the next moment of its walk: the four legs are close together under the body, one front paw lifted.", (1024, 832))
again("dog-lie-2", "dog-lie-1", "The same picture one moment later: the same dog in exactly the same place, still fast asleep on its side with closed eyes, but now it runs in its sleep: the four legs are bent and drawn up to the belly, the mouth is a little open.", W)
again("diner-2", "diner-1", "The same picture one moment later: the same man on the same stool at the same table in exactly the same place, but now he has fallen asleep: his head has sunk forward on his folded arm on the table, eyes closed.", (1024, 1024))
again("henry-open", "henry-bed", "The same picture one moment later: everything stays exactly the same, only the boy's eye is now open and looks up to the ceiling.", W)
for j in J2: j["prompt"] = j["prompt"].replace("The same person as in", "The same animal as in").replace("the same face, the same hair and the same clothes", "the same colours") if j["name"].startswith("dog") else j["prompt"]
FIRST = ["bed-sleep", "lab-man", "gamer-1", "aristotle", "scribe", "thr-w1", "dog-lie-1", "eyes-man", "ar-look", "ar-bed"]; by = {j["name"]: j for j in J1}
def edit(name, of, ref, what): t = by[of]["prompt"]; return {"name": name, "refs": [ref], "w": W[0], "h": W[1], "seed": 11, "n": 1, "prompt": what + t[t.index("It is a"):] + " The background stays plain flat bright green, no text."}
B30 = "Change this picture: the same drawing style, the same view and the same place, but the bed and the person are others. "; BMO = "Change this picture: the same drawing style, the same exact side view and the same place, but it is no hospital bed and the person is another one: no mask, no tube, no wheels, no plastic; the back of the bed is flat. "
Jt = [dict(by[n], n=1) for n in FIRST]; Jt[1:1] = [edit("t-bed-30", "bed-sleep", "ref/bed30.png", B30), edit("t-bed-mo", "bed-sleep", "ref/bed.png", BMO)]
BEDS = {j["name"] for j in J1 if len(j["refs"]) > 1 and "plan" in j["refs"][1]}
for n, q in (("1-test.json", Jt), ("2-figures.json", [j for j in J1 if j["name"] not in BEDS]), ("3-beds.json", [j for j in J1 if j["name"] in BEDS]), ("4-again.json", J2)): (H / "queue").mkdir(exist_ok=True); (H / "queue" / n).write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8"); print(n, len(q), "figures", sum(j["n"] for j in q), "pictures")
names = [j["name"] for j in J1 + J2]; assert len(set(names)) == len(names)
import re
have = set(re.findall(r'"([a-z0-9-]+)": \(', (H / "placeholder.py").read_text(encoding="utf-8"))); print("in the scenes, not in the list:", sorted(have - set(names) - {f"sl-{i}" for i in range(1, 7)})); print("in the list, no stand-in yet:", sorted(set(names) - have - {f"sl-{i}" for i in range(1, 7)}))
