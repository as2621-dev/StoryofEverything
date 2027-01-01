"""The scenes and the sounds of ep-012 cut v1, part by part: where each one starts, by the words that are said. See lib12.py."""
from lib12 import LENG, N, w, we
P, SFX = {}, {}
at = lambda ch, id: next(h["start"] for h in P[ch] if h["id"] == id)
tag = lambda t, note, g=-12: (t, "ui_click_soft", g, note)
dot = lambda t, note, g=-9: (t, "ui_pop", g, note)
num = lambda t, note, g=-8: (t, "stamp", g, note)
turn = lambda t, note, g=-10: (t, "paper_slide", g, note)
go = lambda t, note, g=-12: (t, "ui_whoosh_short", g, note)
card = lambda p, name: [turn(.32, "chapter card", -8), tag(w(p, "chapter"), "chapter"), num(w(p, name), name, -10)]
run = lambda t, n, step, name, g, note: [(t + i * step, name, g - (i % 3), note) for i in range(n)]
walk = lambda t, g, note, sec, k=3.4: [(t + i * k, "march", g, note, min(k + .5, sec - i * k)) for i in range(int((sec - .6) // k) + 1)]   # one recording has a loud stone 4 s in: never longer than k

INTRO = we(2, "city") + .62   # the channel intro, 4.4 s
P["c0"] = [
    N("lake", 0),                                        # an evening by a lake, 23,000 years ago
    N("fire", w(0, "a girl") - .45),                     # the girl by the fire, her family
    N("hut", w(0, "only her mother") - .4),              # the warm light in the hut
    N("fourteen", w(0, "fourteen") - .5),                # 14
    N("nocity", w(0, "on the whole") - .45),             # the dark Earth: not one city
    N("today", w(1, "the same girl") - .6),              # she turns round: Tokyo
    N("lift", w(1, "to see everybody") - .4),            # the elevator, 1,476 feet
    N("tokyo", w(1, "it isn't") - .45),                  # houses to the horizon, 33 million
    N("question", w(2, "how did") - .6),                 # from her fire to this city
    N("intro", INTRO, wipe=.5, own=True),                # the channel intro
    N("roadmap", INTRO + 4.4, wipe=0),                   # five things, five chapters
    N("ages", w(4, "and in every") - .4),                # the highest place of every age
]

P["c1"] = [
    N("card1", 0),
    N("night", w(6, "the women have") - .7),             # night: two women go into the hut
    N("cry", w(6, "then she hears") - .4),
    N("fifteen", w(6, "now they are") - .4),
    N("map1", w(7, "the camp is real") - .5),            # the Sea of Galilee
    N("mud", w(7, "later") - .4),
    N("help", w(8, "almost everywhere") - .5),
    N("foal", w(8, "a baby horse") - .4),
    N("year", w(8, "a child needs") - .4),
    N("cook", w(8, "try to cook") - .45),
    N("turns", w(9, "so the women") - .5),
    N("bayaka", w(9, "the bayaka") - .45),
    N("hadza", w(9, "among the hadza") - .4),
    N("alone", w(9, "maybe") - .45),
    N("circle", w(10, "but a group") - .5),              # the food round the camp
    N("walkon", w(10, "and then everybody") - .35),
    N("gather", w(10, "sometimes") - .4),
    N("tribe", w(10, "that's how many") - .35),
    N("hand1", w(11, "and how many") - .5),              # three grains
    N("palm", w(11, "the girl can") - .5),
    N("long", w(12, "for almost all") - .5),
]
P["c2"] = [
    N("card2", 0),
    N("later", w(14, "the same lake") - .7),
    N("food", w(14, "here they find") - .4),
    N("grind", w(14, "they grind") - .4),
    N("lift", w(14, "you don't carry") - .4),
    N("wild", w(15, "one of the wild") - .5),
    N("stayon", w(15, "but on a few") - .4),             # the grains stay on
    N("years", w(15, "later") - .4),
    N("needs", w(15, "it can't") - .4),
    N("work", w(16, "you would think") - .5),
    N("tame", w(16, "did we") - .4),
    N("carry", w(17, "then why") - .5),
    N("spacing", w(17, "so hunters") - .4),
    N("loop", w(17, "more children") - .4),
    N("crowded", w(17, "soon there") - .4),
    N("hill", w(18, "the girl climbs") - .5),
    N("hand2", w(18, "and on the whole") - .45),
    N("grow", w(18, "but the villages") - .45),
    N("share", w(18, "how do you") - .4),
]
P["c3"] = [
    N("card3", 0),
    N("urukmap", w(20, "uruk") - .7),
    N("canal", w(20, "boats") - .4),
    N("strangers", w(20, "almost everybody") - .45),
    N("potter", w(21, "the girl's father") - .5),
    N("queue", w(21, "so she takes") - .4),
    N("who", w(21, "but who") - .4),
    N("shoplist", w(22, "what do you do") - .5),
    N("tablet", w(22, "the man at the") - .45),
    N("dries", w(22, "then it dries") - .35),
    N("gets", w(22, "that's how writing") - .4),
    N("kushim", w(23, "one of these") - .5),
    N("hero", w(23, "and it isn't") - .4),
    N("tubs", w(23, "enough") - .35),
    N("jobs", w(24, "another list") - .5),
    N("need", w(24, "one person") - .4),
    N("orders", w(24, "but now") - .4),
    N("climb3", w(25, "the temple") - .5),
    N("view3", w(25, "from here") - .4),
    N("hand3", w(25, "and on the whole") - .45),
    N("dirty", w(25, "but all forty") - .45),
]
P["c4"] = [
    N("card4", 0),
    N("bath", w(27, "this is a bathroom") - .7),
    N("drain", w(27, "her little clay ox") - .4),
    N("houses", w(27, "almost every") - .4),
    N("mstreet", w(28, "this is") - .5),
    N("wells", w(28, "there are") - .4),
    N("twobricks", w(29, "and it isn't") - .5),
    N("blocks", w(29, "why") - .4),
    N("thousand", w(29, "they build") - .4),
    N("seal", w(30, "nobody has") - .5),
    N("toys", w(30, "but in the drains") - .4),
    N("kidbath", w(30, "even then") - .4),
    N("view4", w(31, "the girl climbs") - .5),
    N("hand4", w(31, "and on the whole") - .45),
    N("dry", w(31, "but then") - .45),
    N("feed", w(31, "bricks can") - .4),
]
P["c5"] = [
    N("card5", 0),
    N("jam", w(33, "india") - .7),
    N("vmap", w(33, "they carry") - .4),
    N("market", w(33, "the market") - .4),
    N("roses", w(33, "a visitor") - .4),
    N("hillclimb", w(34, "another visitor") - .5),
    N("vview", w(34, "but it goes") - .35),
    N("hand5", w(34, "and on the whole") - .45),
    N("oxeats", w(35, "how do you feed") - .5),
    N("canals", w(35, "so it helps") - .4),
    N("sickle", w(35, "but all the grain") - .4),
    N("football", w(36, "think of") - .5),
    N("nineten", w(36, "so most people") - .4),
    N("reaper", w(37, "virginia") - .5),
    N("twelve", w(37, "in one afternoon") - .4),
    N("jo", w(37, "cyrus") - .4),
    N("credit", w(37, "later") - .4),
    N("tocity", w(38, "now fewer") - .5),
    N("nystreet", w(38, "new york") - .45),
    N("neighbors", w(38, "the neighbors") - .4),
    N("flour", w(38, "the flour") - .4),
    N("skyline", w(39, "in a hundred years") - .5),
    N("singer", w(39, "the girl takes") - .4),
    N("view6", w(39, "from here") - .4),
    N("hand6", w(39, "and on the whole") - .45),
]
P["c6"] = [
    N("combine", 0),
    N("half", w(40, "and almost") - .4),
    N("cities", w(40, "new york") - .45),
    N("five", w(41, "so that's") - .5),
    N("hand7", w(42, "and on the whole") - .5),
    N("bake", w(42, "you can") - .35),
    N("cook2", w(43, "in mumbai") - .5),
    N("bike", w(43, "a man on") - .4),
    N("train2", w(43, "and it goes on") - .35),
    N("desk", w(43, "by lunchtime") - .4),
    N("stranger", w(43, "the girl by") - .4),
    N("babies", w(44, "and it goes on") - .5),
    N("marsgo", w(44, "but maybe") - .4),
    N("marsout", w(44, "then it starts") - .4),
    N("mars", w(45, "a cold evening") - .55),
    N("mars2", w(45, "then behind") - .35),
    N("end", w(46, "this is") - .8, wipe=.5),
]

# ---------------------------------------------------------------- the sounds: (time in the part, name, dB, what it is, longest)
def loop(t, sec, name, g, note, k):
    """one recording again and again, each piece k seconds long, the next one starts a little before the end"""
    out, i = [], 0
    while i * k < sec - .4: out.append((t + i * k, name, g, note, min(k + .35, sec - i * k))); i += 1
    return out
burn = lambda t, sec, g=-14: loop(t, sec, "fire", g, "the fire", 2.5)
night = lambda t, sec, g=-18: loop(t, sec, "crickets", g, "a warm evening", 13.4)
lake = lambda t, sec, g=-16, note="water": [(t, "waves", g, note, sec)]
hoofs = lambda t, sec, g=-12, note="hoofs": loop(t, sec, "hoofs", g, note, 2.9)
step = lambda t, n, v=2.0, g=-13, note="a step": [(t + i / v, "boot", g - i % 2, note) for i in range(n)]
WORLD = [(0, "paper_slide", -11, "the shore"), (.16, "paper_slide", -14, "the hills"), (.42, "paper_slide", -13, "the dunes"), (.46, "ui_pop", -16, "the city"), *[(.6 + .15 * i, "ui_pop", -18 + i % 2, "a tower") for i in range(5)], (.8, "ui_pop", -15, "the stone man"), (.86, "ui_pop", -15, "the elephant"), (.93, "ui_pop", -16, "the igloo"), (1.0, "ui_pop", -16, "the sphinx"), *[(1.1 + .12 * i, "ui_pop", -17, "a pyramid") for i in range(4)], (1.22, "ui_pop", -14, "the moon")]
world = lambda t0, fast=1.0, g=0: [(round(t0 + t / fast, 3), n, v + g, note) for t, n, v, note in WORLD]   # the banner's world jumps up sheet by sheet (ban/ban.js)

def c0():
    s = lambda id: at("c0", id); q = INTRO; a0 = w(4, "in every age") - .1; hop = (we(4, "everybody") - .2 - a0) / 6; W3 = lambda x: w(3, x)
    return [*lake(.05, s("nocity"), -15, "the lake"), *night(.3, s("nocity") - .2, -19), tag(w(0, "twenty"), "23,000 years ago", -15),
        *burn(s("fire") + .1, s("nocity") - s("fire"), -13), tag(w(0, "her grandmother"), "her grandmother"), tag(w(0, "her father"), "her father"), tag(w(0, "her cousins"), "her cousins"), turn(s("hut") + .05, "the hut", -13), num(w(0, "fourteen"), "fourteen people"),
        (s("nocity") + .05, "ui_whoosh_cinematic", -13, "the dark Earth"), (s("nocity") + .3, "glow", -17, "tiny fires"), num(w(0, "there isn't") + .1, "not one city", -9),
        turn(s("today") + .05, "back to the lake", -13), (w(1, "but today") - .12, "ui_whoosh", -10, "the lake becomes a city"), (w(1, "but today") - .02, "paper_slide", -9, "she turns round"), dot(w(1, "in tokyo") - .05, "Tokyo"),
        turn(s("lift") + .05, "the tower", -13), (w(1, "she takes") - .1, "crane_motor", -15, "the elevator", 3.0), (w(1, "she takes") + 2.6, "crane_motor", -16, "the elevator", max(.6, w(1, "feet up") + .5 - w(1, "she takes") - 2.6)), (w(1, "feet up") + .5, "bell", -17, "she is at the top", 1.6),
        (s("tokyo") + .05, "ui_whoosh_cinematic", -12, "houses without an end"), num(w(1, "thirty three") - .05, "33 million"),
        turn(s("question") + .05, "two pictures", -12), dot(w(2, "how"), "how did we get", -11), num(w(2, "from her fire"), "14", -10), (w(2, "from her fire") + .1, "quill", -16, "the long way", w(2, "to this city") + .3 - w(2, "from her fire")), num(w(2, "to this city"), "33 million", -9),
        (q, "waves", -9, "the sea rises", 4.6), (q, "ui_whoosh", -9, "the sea rises"), *world(q + .58, 1.9), (q + 1.75, "rumble", -17, "the rocket", 2.4), *[(q + x, "wing_flap", -11 - i, "the pelican") for i, x in enumerate((.72, 1.1, 1.47, 1.8))], (q + 1.66, "stamp", -5, "the clay ox lands on the compass"), (q + 1.67, "brick", -8, "clay"), (q + 1.86, "ui_whoosh_short", -12, "the name opens"), (q + 2.5, "ui_click_soft", -10, "Interesting"), (q + 2.6, "splash", -6, "the clay ox falls into the sea"), (q + 3.9, "waves", -8, "the sea rises again", 2.0), (q + 3.95, "ui_whoosh", -11, "the sea rises again"),
        *run(s("roadmap") + .12, 5, .09, "paper_slide", -14, "five covers"), tag(W3("five"), "five", -12), tag(W3("chapter"), "chapters", -12), turn(W3("the baby") - .1, "the first cover", -13), dot(W3("the baby") + .05, "the baby", -11), turn(W3("the seed") - .1, "the second cover", -13), *[(W3("the seed") + .05 + .13 * i, "grain_tick", -9 - i, "the seed") for i in range(3)], turn(W3("the list") - .1, "the third cover", -13), (W3("the list") + .1, "clay_press", -8, "the list"), (W3("the list") + .34, "clay_press", -10, "the list"), turn(W3("the brick") - .1, "the fourth cover", -13), (W3("the brick") + .08, "brick", -8, "the brick"), turn(W3("and the bread") + .08, "the fifth cover", -13), (W3("and the bread") + .35, "thud", -11, "the bread"),
        turn(s("ages") + .05, "the highest places", -12), *[x for i in range(6) for x in ((a0 + i * hop + .02, "ui_whoosh_short", -17, "she jumps"), (a0 + i * hop + .6 * hop, "boot", -10, "she lands"), (a0 + i * hop + .6 * hop, "ui_pop", -16, "the clothes of the time"))]]
SFX["c0"] = c0()

def c1():
    s = lambda id: at("c1", id); n, m = s("night"), s("map1"); R = w(9, "there up")
    return [*card(5, "the baby"), turn(n + .05, "night", -12), *night(n + .1, m - n, -17), *burn(n + .2, m - n - .3, -14), *step(n + .25, 6, 2.0, -15, "two women go in"), (w(6, "on the fire"), "thud", -12, "one more branch"), (w(6, "on the fire") + .3, "fire", -8, "the fire flares up", 2.4),
        (we(6, "hears it") + .1, "baby_cry", 6, "a small cry from the hut", 1.0), (we(6, "very small") + .13, "baby_cry", 7, "a small cry from the hut", 1.0), (we(6, "a cry") + .06, "baby_cry", 9, "a small cry from the hut", 1.1), (w(6, "a cry") - .05, "wing_takeoff", -14, "birds fly up"), dot(s("fifteen") + .38, "14", -13), num(w(6, "fifteen") + .1, "fifteen"),
        turn(m + .05, "the map"), *run(w(7, "six huts"), 6, .1, "ui_pop", -14, "a hut"), dot(w(7, "the sea of"), "the Sea of Galilee"), tag(w(7, "in today's"), "Israel today"),
        turn(s("mud") + .05, "the camp by the lake", -14), (w(7, "the lake covered") - .2, "waves", -10, "the water rises", 3.6), (w(7, "with mud"), "deep_sea", -18, "under water", 1.8), (w(7, "and that's why") - .1, "ui_whoosh", -14, "the water is gone"), (w(7, "that's why") + .35, "stone_scratch", -13, "the diggers", 2.2),
        turn(s("help") + .05, "four places", -13), dot(w(8, "almost") - .05, "the first"), dot(w(8, "everywhere") - .05, "the second", -10), dot(w(8, "in the world") - .05, "the third", -11), dot(w(8, "somebody") - .05, "the fourth", -10),
        *hoofs(s("foal") + .05, s("year") - s("foal") + .1, -10, "the foal runs"), turn(s("year") + .05, "one year", -13), *[(w(8, "a child") + x, "ui_pop", -14, "a little bigger") for x in (.05, .55, 1.05, 1.55)], tag(w(8, "about a year"), "about a year"), *step(w(8, "walk"), 3, 2.6, -14, "the first steps"),
        turn(s("cook") + .05, "in the kitchen", -13), (s("cook") + .1, "boil", -13, "the pot", 3.4), (w(8, "with a baby") - .1, "hiss", -12, "the pot boils over", 1.9), num(w(8, "now do it"), "day 1", -11), *run(w(8, "now do it") + .5, 5, .33, "clock_tick", -13, "the days run"), 
        turn(s("turns") + .05, "by the fire", -13), *burn(s("turns") + .1, 4.3, -17), *[(s("turns") + .3 + 1.05 * i, "paper_rustle", -14, "from arm to arm") for i in (0, 1, 2, 3)],
        turn(s("bayaka") + .05, "the forest", -12), tag(w(9, "the bayaka") + .1, "the BaYaka"), *[(R + (w(9, "look after") + .4 - R) * i / 14, "ui_pop", -14 + i % 2, "one more helper") for i in range(15)],
        turn(s("hadza") + .05, "the savanna", -12), tag(w(9, "hadza"), "the Hadza"), (w(9, "dig up") - .1, "stone_scratch", -11, "she digs up roots", 2.2), (w(9, "for the whole"), "paper_rustle", -14, "the basket"),
        turn(s("alone") + .05, "the circle", -13), *burn(s("alone") + .1, 5.2, -17), turn(s("circle") + .05, "the camp from above", -12), *run(w(10, "in most"), 9, .24, "grain_tick", -15, "the food gets less"), *step(w(10, "in most"), 7, 3.2, -18, "longer ways"),
        *walk(s("walkon") + .05, -11, "everybody walks on", s("gather") - s("walkon") + .3), (s("walkon") + .3, "wing_flap", -16, "birds"), turn(s("gather") + .05, "a big fire", -12), *burn(s("gather") + .1, 7.2, -14), (w(10, "more than") - .3, "crowd_cheer", -21, "many people", 4.6), num(w(10, "more than"), "more than 100", -10), *[(w(10, "they make") - 3 + .42 * i, "wood_block", -17 + i % 2, "they dance") for i in range(14)],
        turn(s("tribe") + .05, "the land at night", -13), (w(10, "how many small") - .1, "quill", -17, "from fire to fire", 1.8), (w(10, "how many small") - .1, "glow", -15, "the fires", 2.8), num(w(10, "one tribe"), "one tribe", -9),
        turn(s("hand1") + .05, "the Earth and her hand", -12), tag(w(11, "three million") - .1, "3 million?"), (w(11, "one grain") + .32, "grain_tick", -6, "one grain"), *[(w(11, "three grains") + .1 + .2 * i, "grain_tick", -7, "three grains") for i in range(3)], num(w(11, "three grains"), "three grains", -10), *burn(s("palm") + .1, 4.6, -18),
        *walk(s("long") + .05, -13, "they walk and walk", w(12, "stop") - s("long") + .1), tag(w(12, "for almost") + .4, "300,000 years"), (w(12, "stop") + .15, "ui_impact_bass_1", -15, "they stop")]
SFX["c1"] = c1()

def c2():
    s = lambda id: at("c2", id); T0, YR = s("years") + .4, (s("needs") - s("years") - .2) / 6
    return [*card(13, "the seed"), turn(s("later") + .05, "the lake again", -13), *lake(s("later") + .1, 4.6, -17, "the lake"), (w(14, "eleven") - .2, "ui_whoosh_cinematic", -11, "eleven thousand years race past"), *run(w(14, "eleven") + .1, 12, .16, "clock_tick", -18, "days and nights")[::4], (w(14, "stands a village") - .4, "paper_slide", -10, "the village"), (w(14, "stands a village") - .1, "thud", -14, "houses of stone"), num(w(14, "two hundred people"), "200 people"),
        turn(s("food") + .05, "enough to eat", -12), *hoofs(s("food") + .2, 1.6, -15, "gazelles"), tag(w(14, "gazelles"), "gazelles"), (w(14, "fish") - .1, "splash", -13, "a fish jumps"), tag(w(14, "fish"), "fish"), (w(14, "wild grain") - .1, "grains", -14, "wild grain"), tag(w(14, "wild grain"), "wild grain"),
        turn(s("grind") + .05, "the grinding stone", -13), *[(s("grind") + .4 + .8 * i, "grater", -14 - i % 2, "she grinds the grain", .75) for i in range(5)], num(w(14, "two hundred pounds"), "200 pounds"), (s("lift") + .3, "stone_scratch", -14, "they pull at the stone", 1.6), (s("lift") + 1.9, "thud", -12, "it does not move"),
        turn(s("wild") + .05, "the wild wheat", -13), tag(w(15, "is wheat") + .2, "wheat"), (w(15, "the girl"), "paper_rustle", -16, "her hand on the ear"), *run(w(15, "the grains fall"), 7, .11, "grain_tick", -9, "the grains fall"), (w(15, "spreads"), "wing_flap", -18, "the wind"),
        turn(s("stayon") + .05, "two ears", -13), *run(w(15, "on a few") + .1, 5, .13, "grain_tick", -12, "the grains fall off"), tag(w(15, "on a few") + .4, "falls off"), num(w(15, "stay on"), "stays on", -10), (w(15, "carry home") - .5, "ui_whoosh_short", -14, "into the basket"), (w(15, "carry home") + .35, "paper_rustle", -11, "in the basket"),
        turn(s("years") + .05, "a field", -13), *[x for i in range(6) for x in ((T0 + i * YR, "paper_rustle", -15, "a new year grows"), *[(T0 + (i + .5) * YR + .07 * k, "grain_tick", -13 - i - k, "grains fall") for k in range(3 if i < 3 else 1 if i < 4 else 0)])], tag(w(15, "a very long") - .05, "hundreds or thousands of years"),
        turn(s("needs") + .05, "the soil", -14), (s("needs") + .1, "storm", -23, "the wind", 2.8), (w(15, "now it") + .4, "clay_press", -9, "a hand puts a grain into the ground"), (w(15, "now it") + 1.05, "ui_pop", -15, "a small green plant"),
        turn(s("work") + .05, "the field", -13), *walk(s("work") + .3, -16, "he carries stones", 3.6), (w(16, "to clear") + .9, "thud", -11, "stones on the pile"), (w(16, "pull out") + .1, "paper_rustle", -10, "weeds"), (w(16, "pull out") + .6, "paper_rustle", -11, "weeds"), (w(16, "carry water") - .1, "water_pour", -16, "water", 1.6),
        turn(s("tame") + .05, "who leads whom", -12), *walk(s("tame") + .1, -15, "he walks ahead", 4.6), *[(s("tame") + .3 + .6 * i, "ui_pop", -17, "the wheat hops along") for i in range(7)], (w(16, "or did") - .15, "ui_whoosh_short", -10, "now the wheat leads"),
        turn(s("carry") + .05, "a long walk", -12), *walk(s("carry") + .5, -15, "she walks all day", s("spacing") - s("carry") - 3.2), num(w(17, "about four"), "4 years", -10), dot(w(17, "two are"), "two children", -11), (w(17, "too heavy") + .05, "ui_impact_bass_1", -15, "too heavy"), tag(w(17, "too heavy"), "too heavy"),
        turn(s("spacing") + .05, "two lines of years", -12), tag(w(17, "a child") - .3, "walking"), *run(w(17, "a child"), 3, .44, "ui_pop", -12, "a child"), num(w(17, "three or four"), "every 3 or 4 years", -11), tag(w(17, "in a village") - .3, "in a village"), *run(w(17, "in a village"), 5, .27, "ui_pop", -12, "a child"), num(w(17, "about every two"), "every 2 years", -10),
        turn(s("loop") + .05, "the wheel", -13), dot(w(17, "more children"), "more children"), (w(17, "more bread") - .45, "ui_whoosh_short", -14, "the wheel turns"), dot(w(17, "more bread"), "more bread"), (w(17, "bigger fields") - .45, "ui_whoosh_short", -14, "the wheel turns"), dot(w(17, "bigger fields"), "bigger fields"), (w(17, "bigger fields") + .55, "ui_whoosh_short", -14, "and round again"),
        turn(s("crowded") + .05, "a small patch", -14), *walk(s("crowded") + .1, -12, "more and more people", 3.2), turn(s("hill") + .05, "up the hill", -12), *step(s("hill") + .1, 6, 2.2, -15, "she climbs"), num(w(18, "two hundred"), "200 people"),
        turn(s("hand2") + .05, "the Earth and her hand", -12), *[(w(18, "four grains") + .1 + .16 * i, "grain_tick", -7, "four grains") for i in range(4)], num(w(18, "four grains"), "4 million", -11), turn(s("grow") + .05, "the village", -13), *run(w(18, "villages grow") - .3, 8, .2, "paper_slide", -16, "new houses"), *run(w(18, "nobody knows"), 4, .13, "ui_pop", -14, "who is that?"),
        turn(s("share") + .05, "two strangers", -13), *step(s("share") + .1, 4, 2.6, -14, "they meet"), dot(w(18, "with people") + .2, "a question", -9)]
SFX["c2"] = c2()

def c3():
    s = lambda id: at("c3", id); L0, LE = w(22, "you write"), we(22, "a list"); J = w(24, "a hundred")
    return [*card(19, "the list"), turn(s("urukmap") + .05, "the map", -11), num(w(20, "uruk"), "Uruk", -9), tag(w(20, "today's iraq"), "Iraq today"), tag(w(20, "five thousand"), "5,000 years ago"),
        turn(s("canal") + .05, "the canal", -13), *lake(s("canal") + .1, 5.0, -14, "the canal"), (s("canal") + .6, "ship_creak", -17, "a boat"), num(w(20, "forty thousand"), "40,000 people"), turn(s("strangers") + .05, "in the street", -13), *walk(s("strangers") + .1, -14, "people pass", 2.8), *run(w(20, "stranger") - .5, 5, .13, "ui_pop", -13, "who is that?"),
        turn(s("potter") + .05, "her father's place", -13), *[(s("potter") + .3 + .476 * i, "clay_press", -9 - i % 2, "clay into the mold") for i in range(10)], tag(w(21, "makes bowls"), "bowls, bowls, bowls"), turn(s("queue") + .05, "a long line", -13), *walk(s("queue") + .1, -16, "one step on", 5.0), 
        turn(s("who") + .05, "the storehouse", -13), *run(w(21, "who has") + .1, 5, .16, "ui_pop", -13, "a face"), dot(w(21, "who has") + .3, "who?", -10), dot(w(21, "how much"), "how much?", -9), *run(w(21, "nobody can") - .1, 6, .14, "ui_pop", -14, "more faces"),
        turn(s("shoplist") + .05, "a kitchen of today", -12), (L0 - .1, "quill", -12, "a shopping list", max(1.2, LE - L0 + .3)), turn(s("tablet") + .05, "back to the river", -12), *lake(s("tablet") + .1, 3.2, -16, "the river"), (w(22, "by the river") - .15, "clay_press", -10, "a hand digs out wet clay"), (w(22, "clay") - .1, "ui_whoosh_short", -13, "a lump of clay"),
        *[(w(22, "one for barley") + .02, "clay_press", -6, "the sign for barley"), *[(w(22, "others for") + .1 + .36 * i, "clay_press", -7, "how much") for i in range(3)]], tag(w(22, "one for barley") + .2, "barley"),
        turn(s("dries") + .05, "it dries", -14), (w(22, "it dries"), "ui_whoosh", -15, "the sun goes over"), (w(22, "it won't"), "stone_scratch", -19, "hard and dry", .8), turn(s("gets") + .05, "at the storehouse", -13), (w(22, "her barley") - .25, "grain_pour", -9, "her barley", 1.7),
        turn(s("kushim") + .05, "an old tablet", -12), *[(w(23, "kushim") + .02 + .2 * i, "clay_press", -8, "his name") for i in range(2)], num(w(23, "kushim"), "Kushim", -9), tag(w(23, "the oldest"), "maybe the oldest name"), turn(s("hero") + .05, "not a king", -13), dot(w(23, "a king"), "a king?", -11), dot(w(23, "a hero"), "a hero?", -11), (w(23, "somebody") - .15, "ui_whoosh_short", -12, "somebody else"), num(w(23, "somebody") + .1, "Kushim", -10),
        turn(s("tubs") + .05, "one bathtub", -13), (s("tubs") + .15, "grain_pour", -11, "full of barley", 1.2), *run(w(23, "eight") - .4, 8, .09, "paper_slide", -16, "row after row"), num(w(23, "eight"), "800 bathtubs", -8),
        turn(s("jobs") + .05, "a tablet as high as a house", -11), (J - .3, "stone_scratch", -16, "it rolls up", 1.4), num(J + .1, "more than 100"), dot(w(24, "the city") - .1, "the leader of the city"), dot(w(24, "the plow") - .1, "the leader of the plow"), dot(w(24, "the lambs") - .1, "the leader of the lambs"),
        turn(s("need") + .05, "three jobs", -13), dot(w(24, "one person") - .05, "one bakes"), (w(24, "one builds"), "brick", -9, "one builds"), (w(24, "one builds") + .4, "brick", -10, "one builds"), (w(24, "one makes"), "clay_press", -8, "one makes the bowls"), (w(24, "one makes") + .4, "clay_press", -9, "one makes the bowls"), (w(24, "they all") - .1, "ui_whoosh_short", -13, "round and round"), (w(24, "they all") + 1.1, "ui_whoosh_short", -15, "round and round"),
        turn(s("orders") + .05, "the stairs", -12), dot(w(24, "a few") - .05, "a few point the way", -12), *walk(w(24, "many carry") - .3, -12, "many carry", 2.2), turn(s("climb3") + .05, "the temple", -12), *step(w(25, "the girl") - .1, 7, 1.7, -13, "she climbs the stairs"), (w(25, "as far") + .1, "ui_impact_bass_1", -16, "no farther"),
        turn(s("view3") + .05, "from up here", -12), (s("view3") + .3, "wing_flap", -17, "birds"), turn(s("hand3") + .05, "the Earth and her hand", -12), (w(25, "a pinch") - .5, "grains", -10, "a pinch of grain"), num(w(25, "a pinch"), "a pinch", -10),
        turn(s("dirty") + .05, "the streets", -12), (w(25, "drink") - .1, "drip", -9, "they drink"), tag(w(25, "drink"), "drink"), (w(25, "wash") - .08, "splash", -14, "they wash", 1.2), tag(w(25, "wash"), "wash"), (w(25, "to the toilet") - .02, "water_pour", -16, "toilet", 1.3), tag(w(25, "to the toilet"), "toilet"), (w(25, "if it all") - .1, "water_pour", -13, "dirty water", 2.6), (w(25, "get sick") - .1, "ui_impact_bass_1", -13, "they get sick"), dot(w(25, "where can"), "where?", -9)]
SFX["c3"] = c3()

def c4():
    s = lambda id: at("c4", id); H0 = w(27, "almost every") + .2; tB, tF, tE = w(29, "building blocks"), w(29, "if all the"), we(29, "never meet"); YR = w(31, "move away")
    return [*card(26, "the brick"), turn(s("bath") + .05, "a bathroom", -11), num(w(27, "forty five"), "4,500 years old"), (w(27, "over her hands") - .3, "water_pour", -9, "she pours the water", 3.0), (w(27, "it runs") + .3, "water_pour", -13, "it runs over the floor", 3.0), (w(27, "and out"), "water_pour", -14, "out through the wall", 3.0),
        turn(s("drain") + .05, "under the street", -13), (s("drain") + .1, "water_pour", -13, "the channel", 3.2), (w(27, "slips in") + .3, "splash", -9, "her clay ox falls in"), turn(s("houses") + .05, "house after house", -13), *[x for i in range(4) for x in ((H0 + .5 * i, "ui_pop", -11, "a bathroom"), (H0 + .5 * i + .1, "drip", -13, "water"))],
        turn(s("mstreet") + .05, "the street", -12), *hoofs(s("mstreet") + .1, 5.0, -18, "the oxen"), num(w(28, "mohenjo daro"), "Mohenjo-daro"), dot(w(28, "the river") - .15, "a small map", -12), (w(28, "the river"), "waves", -18, "the river", 1.8),
        turn(s("wells") + .05, "a house cut open", -12), num(w(28, "seven hundred"), "700 wells"), turn(w(28, "clean water") - .8, "the wells slide away", -13), (w(28, "clean water") - .4, "ship_creak", -17, "the rope", 1.8), (w(28, "clean water") + .2, "drip", -10, "the jar"), (w(28, "clean water") + .8, "drip", -12, "the jar"), tag(w(28, "clean water") + .2, "clean water"), (w(28, "dirty water") - .2, "water_pour", -14, "dirty water runs away", 2.6), tag(w(28, "dirty water") + .1, "dirty water"),
        turn(s("twobricks") + .05, "the map", -12), dot(w(29, "harappa"), "Harappa", -9), (w(29, "harappa") + .2, "quill", -17, "from one city to the other", 1.4), tag(w(29, "more than three") + .2, "more than 300 miles"), (w(29, "the bricks") - .5, "paper_slide", -11, "two bricks"), (w(29, "shape") + .2, "brick", -5, "the same shape"), num(w(29, "twice as long"), "two to one", -11),
        turn(s("blocks") + .05, "building blocks", -13), *[(tB - .9 + i * .36 + .3, "wood_block", -12 - i % 3, "a block") for i in range(5)], *[(tF + .15 + i * (tE - .3 - tF) / 13 + .3, "brick", -12 - i % 3, "brick on brick") for i in range(13)], (w(29, "many people") - .4, "ui_whoosh_short", -14, "blocks become bricks"),
        turn(s("thousand") + .05, "the map", -12), *run(s("thousand") + .2, 14, .11, "bead", -15, "town after town"), num(w(29, "a thousand") - .1, "more than 1,000", -8), tag(w(29, "today's india") - .8, "Pakistan today", -13), dot(w(29, "today's india"), "India today", -10),
        turn(s("seal") + .05, "two empty outlines", -13), tag(w(30, "a palace"), "no palace"), tag(w(30, "the grave"), "no grave of a king"), (w(30, "nobody can") - .2, "clay_press", -8, "a small seal"), *run(w(30, "so there"), 5, .14, "ui_pop", -14, "what does it say?"),
        turn(s("toys") + .05, "about 100 years ago", -12), (w(30, "the diggers") - .1, "stone_scratch", -11, "the diggers", 2.2), (w(30, "toys made") - .3, "ui_whoosh_short", -13, "out of the ground"), num(w(30, "toys made"), "toys", -11), *run(w(30, "toys made") + .25, 3, .3, "ui_pop", -11, "one more toy"),
        turn(s("kidbath") + .05, "the bathroom", -13), (s("kidbath") + .2, "water_pour", -13, "she plays with water", 3.0), (w(30, "children"), "splash", -17, "she plays with water", 1.2), turn(s("view4") + .05, "up to the high part", -12), (s("view4") + .1, "ui_whoosh_cinematic", -17, "over the roofs"), (w(31, "the river") - .2, "waves", -18, "the river", 2.0),
        turn(s("hand4") + .05, "the Earth and her hand", -12), (w(31, "still only") - .3, "grains", -11, "a few more grains"), num(w(31, "still only") + .4, "still a pinch", -11), turn(s("dry") + .05, "the fields", -13), (s("dry") + .1, "storm", -15, "rain", 3.4), *[(w(31, "it rains") + 1.0 + .5 * i * (1 + .2 * i), "drip", -12 - i, "less and less rain") for i in range(4)], *walk(YR - 1.3, -13, "the people move away", 4.4), *hoofs(YR - 1.0, 3.8, -18, "the oxcart"),
        turn(s("feed") + .05, "the city", -13), *run(s("feed") + .2, 5, .3, "brick", -15, "house after house"), (w(31, "can't feed") - .3, "thud", -11, "an empty basket"), dot(w(31, "how do you") + .2, "how?", -9), *run(w(31, "that grows") - .4, 7, .24, "brick", -13, "it grows and grows")]
SFX["c4"] = c4()

def c5():
    s = lambda id: at("c5", id); T0, TE = w(36, "with a sickle") + .2, we(36, "a whole day"); J = s("jo"); f = lambda n: w(33, n)
    return [*card(32, "the bread"), (s("jam") + .05, "ui_whoosh", -10, "India"), *hoofs(s("jam") + .1, 7.6, -13, "oxen"), *[(s("jam") + x, "bell", -21, "an ox bell", 1.2) for x in (.9, 2.7, 4.8, 6.6)], num(w(33, "a traffic"), "a traffic jam!"),
        turn(s("vmap") + .05, "the map", -12), *run(s("vmap") + .4, 7, 1.3, "ui_pop", -15, "one more ox"), num(f("vijayanagara"), "Vijayanagara", -9), num(f("more than two"), "250,000 people", -9), dot(f("twice as many"), "or 500,000?", -10),
        turn(s("market") + .05, "the market", -12), dot(f("oranges"), "oranges"), dot(f("limes"), "limes", -10), (f("pearls") - .05, "bead", -7, "pearls"), (f("pearls") + .1, "bead", -9, "pearls"), dot(f("pearls"), "pearls", -12), (f("rubies") - .05, "glass_clink", -13, "rubies"), dot(f("rubies"), "rubies", -12), (f("roses") - .1, "paper_rustle", -9, "roses"), dot(f("roses"), "roses", -11), (f("roses") + .8, "coins", -13, "coins"),
        turn(s("roses") + .05, "two baskets", -12), dot(f("roses as much") - .05, "roses", -10), dot(f("as food"), "bread", -10), turn(s("hillclimb") + .05, "up the hill", -12), tag(w(34, "portugal"), "from Portugal, about 1520"), *step(w(34, "portugal") + .9, 9, 2.0, -13, "up the hill"), (s("vview") + .05, "ui_whoosh_cinematic", -12, "the city goes on"), (s("vview") + .6, "wing_flap", -16, "birds"), (w(34, "the first time") - .1, "ui_impact_bass_1", -17, "for the first time"),
        turn(s("hand5") + .05, "the Earth and her hand", -12), (w(34, "about five hundred") - .3, "grain_pour", -11, "five hundred grains", 1.6), num(w(34, "about five hundred") + .3, "500 million", -10), dot(w(34, "a spoonful"), "a spoonful"),
        turn(s("oxeats") + .05, "the long way", -12), *hoofs(s("oxeats") + .1, 10.6, -14, "the ox"), dot(w(35, "if you carry"), "a sack of grain", -11), (w(35, "you eat"), "grains", -11, "he eats some"), (w(35, "so does"), "grains", -11, "the ox eats some"), (w(35, "the farther") + .4, "grains", -13, "less and less"), (w(35, "less is"), "grains", -14, "less and less"),
        turn(s("canals") + .05, "fields in the city", -12), tag(w(35, "are fields"), "fields"), tag(w(35, "inside the city"), "city wall"), (w(35, "with canals") - .1, "water_pour", -12, "canals", 3.0), turn(s("sickle") + .05, "by hand", -13), *[(s("sickle") + .4 + .7 * i, "grater", -16 - i % 2, "a sickle", .5) for i in range(6)],
        turn(s("football") + .05, "a football field", -12), num(w(36, "a football"), "a football field", -12), (w(36, "full of") - .3, "ui_whoosh_short", -12, "full of grain"), *[(T0 + .35 * i, "grater", -16 - i % 2, "a sickle", .32) for i in range(int((TE - T0) / .35))], num(TE - .3, "one day: not even half", -10),
        turn(s("nineten") + .05, "ten people", -12), *run(w(36, "most people") - .5, 9, .13, "ui_pop", -13, "one more in the fields"), dot(w(36, "most people") + .8, "one in the city", -12), tag(w(36, "around 1800"), "around 1800"), num(w(36, "nine"), "9 of 10", -9), dot(w(36, "live in the") - .1, "1", -12),
        turn(s("reaper") + .05, "Virginia, 1831", -11), *hoofs(s("reaper") + .1, 6.9, -11, "two horses"), *run(s("reaper") + .3, 26, .25, "wood_block", -14, "the machine rattles"), turn(s("twelve") + .05, "the same field", -13), *hoofs(s("twelve") + .1, 4.8, -14, "two horses"), *run(s("twelve") + .2, 17, .26, "wood_block", -17, "the machine rattles"), *run(w(37, "as twelve") - .5, 12, .06, "ui_pop", -16, "twelve people"), num(w(37, "whole day") - .4, "12 people: a whole day", -11),
        turn(J + .05, "in the workshop", -13), *burn(J + .1, 6.0, -19), *[(J + .3 + .8 * i, "spark", -14, "a hammer on iron", .7) for i in range(8)], tag(w(37, "cyrus"), "Cyrus McCormick"), num(w(37, "jo anderson"), "Jo Anderson", -9), turn(s("credit") + .05, "a newspaper", -10), *[(w(37, "gets rich") + .3 + .22 * i, "coins", -13 - i, "rich") for i in range(4)], (we(37, "the credit") + .05, "quill", -8, "the second name", 1.2),
        turn(s("tocity") + .05, "from the field to the city", -12), *walk(s("tocity") + .1, -13, "many go to the city", 5.6), (s("nystreet") + .05, "ui_whoosh", -12, "New York"), *hoofs(s("nystreet") + .3, 8.5, -19, "a horse and cart"), (w(38, "the girl"), "bell", -21, "in the street", 1.2), dot(w(38, "carts with"), "apples", -13), (w(38, "laundry") - .1, "flag", -13, "laundry"), (w(38, "a train") - .5, "train", -11, "the train over her head", 3.2),
        turn(s("neighbors") + .05, "one house", -13), *[(w(38, n) - .1, "fridge_door", -17, "a window opens", .4) for n in ("italy", "russia", "ireland", "china")], dot(w(38, "italy"), "Italy", -11), dot(w(38, "russia"), "Russia", -11), dot(w(38, "ireland"), "Ireland", -11), dot(w(38, "china"), "China", -11), turn(s("flour") + .05, "the map", -13), (w(38, "comes by") - .2, "train", -15, "the flour train", 3.2), num(w(38, "a thousand"), "1,000 miles", -10),
        turn(s("skyline") + .05, "the island", -12), *run(w(39, "about a hundred"), 12, .2, "brick", -16, "houses and houses"), num(w(39, "more than four"), "4 million", -8), turn(s("singer") + .05, "the tallest building", -13), (w(39, "the girl"), "crane_motor", -15, "the elevator", 2.4), num(w(39, "the tallest"), "the tallest building", -11), (s("view6") + .05, "ui_whoosh_cinematic", -14, "over the roofs"),
        turn(s("hand6") + .05, "the Earth and her hand", -12), (w(39, "seventeen") - .4, "grain_pour", -9, "seventeen hundred grains", 2.4), num(w(39, "seventeen") + .4, "1,700 million", -10)]
SFX["c5"] = c5()

def c6():
    s = lambda id: at("c6", id); g = lambda n, p=40: w(p, n); e = s("end"); b = w(46, "subscribe"); M = we(40, "seconds")
    return [(.05, "ui_whoosh", -10, "today"), (.1, "engine_pass", -9, "the machine", 3.2), (2.9, "engine_pass", -11, "the machine", 3.2), *run(g("seventy") - .8, 16, .22, "ui_pop", -17, "loaves of bread"), num(M, "70 loaves in 9 seconds", -9),
        turn(s("half") + .05, "a hundred people", -12), num(g("almost half") + .1, "45 of 100", -10), num(g("most of") + .1, "36 of 100", -11), *[(g(n) - .25, "ui_whoosh_short", -13, n) for n in ("new york", "london", "mumbai", "tokyo")], *[(g(n) + .05, "ui_pop", -11, n) for n in ("new york", "london", "mumbai", "tokyo")], (g("millions") - .3, "glow", -13, "window after window", 3.0), *run(g("millions") - .2, 14, .17, "ui_click_soft", -17, "a light"),
        turn(s("five") + .05, "how we got here", -13), num(w(41, "how we") - .1, "how we got here", -12), *[(w(41, n) - .3, "paper_slide", -12, n) for n in ("a baby", "a seed", "a list", "a brick", "a loaf")], dot(w(41, "a baby"), "a baby", -10), *[(w(41, "a seed") + .05 + .13 * i, "grain_tick", -8 - i, "a seed") for i in range(3)], (w(41, "a list") + .05, "clay_press", -7, "a list"), (w(41, "a brick") + .05, "brick", -7, "a brick"), (w(41, "a loaf") + .1, "thud", -10, "a loaf of bread"),
        turn(s("hand7") + .05, "the Earth and her hand", -12), (w(42, "more than") - .3, "grain_pour", -8, "eight thousand grains", 4.4), num(w(42, "more than") + .5, "8,200 million", -9), (w(42, "they don't"), "grain_pour", -11, "they run over the edge", 2.0), turn(s("bake") + .05, "from grain to bread", -13), *run(w(42, "you can") - .1, 4, .3, "ui_pop", -12, "grain, flour, dough, bread"), (w(42, "small loaf"), "thud", -12, "a small loaf"),
        turn(s("cook2") + .05, "a kitchen in Mumbai", -12), (s("cook2") + .1, "boil", -15, "lunch", 3.6), (w(43, "for her son") + .1, "fridge_door", -13, "the box is closed", .5), turn(s("bike") + .05, "in the street", -12), (s("bike") + .2, "bell", -15, "a bicycle bell", 1.0), (s("bike") + .1, "chain", -19, "the bicycle", 2.5), *[(s("bike") + .6 + .7 * i, "glass_clink", -20, "the boxes swing", .5) for i in range(4)],
        turn(s("train2") + .05, "the station", -13), (s("train2") + .05, "engine_pass", -11, "the train comes in", 2.6), *[(w(43, "hand to hand") - .5 + .68 * i, "ui_whoosh_short", -14, "from hand to hand") for i in range(3)], *[(w(43, "hand to hand") - .18 + .68 * i, "ui_pop", -15, "caught") for i in range(3)], (w(43, "right across") - .1, "engine_pass", -11, "the train leaves", 3.0),
        turn(s("desk") + .05, "an office", -13), (s("desk") + .2, "clock_tick", -14, "until lunchtime", 2.0), (w(43, "stands on") + .05, "thud", -10, "the box on the desk"), (w(43, "still warm") - .3, "hiss", -20, "still warm", 1.2), turn(s("stranger") + .05, "two pictures", -13), *burn(s("stranger") + .2, 4.0, -19), tag(w(43, "people she knew"), "people she knew"), turn(w(43, "here strangers") - .3, "the other picture", -12), num(w(43, "strangers"), "strangers", -11),
        (s("babies") + .05, "ui_whoosh_cinematic", -14, "the Earth"), *[(s("babies") + .6 + .7 * i, "bead", -17 - i % 2, "a birth") for i in range(11)], num(w(44, "more than three"), "more than 3,000 babies", -11), dot(w(44, "all of them"), "all of them on Earth", -12), turn(s("marsgo") + .05, "from the Earth to Mars", -14), (s("marsgo") + .2, "rumble", -15, "a small rocket", 3.6), dot(w(44, "people will"), "Mars", -11), (s("marsout") + .05, "ui_whoosh", -15, "a few houses"), (s("marsout") + .2, "storm", -24, "wind", s("mars") - s("marsout") + .4),
        turn(s("mars") + .05, "by the lamp", -14), (w(45, "by a lamp"), "lamp_click", -13, "the lamp"), num(w(45, "fourteen"), "fourteen", -11), turn(s("mars2") + .05, "the door", -15), (we(45, "hears it") + .1, "baby_cry", 5, "a small cry behind the door", 1.0), (we(45, "very small") + .13, "baby_cry", 6, "a small cry behind the door", 1.0), (we(45, "a cry") + .06, "baby_cry", 9, "a small cry behind the door", 1.1), dot(w(45, "fifteen") - .3, "14", -14), num(w(45, "fifteen") + .1, "fifteen", -9),
        (e, "waves", -9, "the sea sinks", 2.2), (e + .02, "ui_whoosh", -12, "the sea sinks"), (e, "waves", -17, "the sea to the end", LENG["c6"] - e), *world(e + .45), (e + .95, "ui_whoosh_short", -13, "the compass"), tag(w(46, "interesting"), "Interesting", -10), dot(w(46, "twice"), "twice a week", -12), *[(b - 1.75 + i * .47, "wing_flap", -14 + i, "the pelican") for i in range(4)], num(b, "the button", -6), tag(b + .75, "the button is pressed", -9), *[(b + .35 + i * .42, "wing_flap", -13 - 2 * i, "the pelican flies home") for i in range(4)], (e + 2.35, "train", -26, "the train", 4.0), (e + 3.6, "rumble", -14, "the rocket", 5.0)]
SFX["c6"] = c6()
