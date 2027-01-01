"""The sounds of ep-009 cut v1, part by part: (time, name, gain, note[, length]). plan9.py calls make(). Every time comes from the words, as in the scene files.
Names: assets/sfx/manifest.json; ten of them are made by make_sfx.py. No sound that needs a credit line (gulls, mug, pump) and never light_run."""
from lib9 import LENG, w, we
P, INTRO = {}, 0
at = lambda ch, id: next(h["start"] for h in P[ch] if h["id"] == id)
tag = lambda t, note, g=-12: (t, "ui_click_soft", g, note)
dot = lambda t, note, g=-9: (t, "ui_pop", g, note)
num = lambda t, note, g=-8: (t, "stamp", g, note)
turn = lambda t, note, g=-10: (t, "paper_slide", g, note)
go = lambda t, note, g=-12: (t, "ui_whoosh_short", g, note)
card = lambda p, name: [turn(.32, "chapter card", -8), tag(w(p, "chapter"), "chapter"), num(w(p, name), name, -10)]
run = lambda t, n, step, name, g, note: [(t + i * step, name, g - (i % 3), note) for i in range(n)]
walk = lambda t, g, note, sec, k=3.4: [(t + i * k, "march", g, note, min(k + .5, sec - i * k)) for i in range(max(1, int((sec - .6) // k) + 1))]   # one recording has a loud stone 4 s in: never longer than k


def bed(ch, id, name, g, note, more=0, part=30):
    """one sound under a whole scene; part: how long one recording is"""
    i = next(k for k, h in enumerate(P[ch]) if h["id"] == id); a = max(.05, P[ch][i]["start"]); b = (P[ch][i + 1]["start"] if i + 1 < len(P[ch]) else LENG[ch]) + .3 + more; n = max(1, int((b - a - .6) // part) + 1)
    return [(a + k * part, name, g, note, min(part + .4, b - a - k * part)) for k in range(n)]


def how(ch, id, p, say="how did this"): return [go(at(ch, id) + .05, "the red thread"), dot(w(p, say) - .05, "How did this get here?", -11)]


def world(t0, fast=1.0, g=0):
    """the world of the banner jumps up sheet by sheet: a soft pop for every group of sheets, at the times of BAN.POP (ban/ban.js)"""
    L = [(0, "paper_slide", -11, "the shore"), (.16, "paper_slide", -14, "the hills"), (.42, "paper_slide", -13, "the dunes"), (.46, "ui_pop", -16, "the city"), *[(.6 + .15 * i, "ui_pop", -18 + i % 2, "a tower") for i in range(5)], (.8, "ui_pop", -15, "the stone man"), (.86, "ui_pop", -15, "the elephant"), (.93, "ui_pop", -16, "the igloo"), (1.0, "ui_pop", -16, "the sphinx"), *[(1.1 + .12 * i, "ui_pop", -17, "a pyramid") for i in range(4)], (1.22, "ui_pop", -14, "the moon"), (1.5, "ui_pop", -16, "the satellite"), (1.62, "ui_pop", -13, "the rocket"), *[(1.58 + .1 * i, "ui_pop", -17, "a windmill") for i in range(3)]]
    return [(round(t0 + t / fast, 3), n, v + g, note) for t, n, v, note in L]


def c0():
    s, q = lambda id: at("c0", id), INTRO; tP, tH, tL = w(0, "picks up"), w(3, "each of them fits") - .1, w(3, "and each of them") - .05
    return [
        *bed("c0", "find", "storm", -20, "wind over the grass"), *walk(.1, -12, "somebody walks through dry grass", max(1.2, tP - .3)), (tP - .1, "paper_rustle", -13, "the dry grass"), (tP + .2, "bead", -5, "the black stone"),
        go(s("shine") + .05, "close to the stone"), (w(0, "it is shiny"), "glass_clink", -14, "shiny"), (w(0, "sharp"), "glass_clink", -11, "sharp as glass"), go(w(0, "but there") - .15, "the ground around it", -14),
        turn(s("far55") + .05, "back to the volcanoes"), (s("far55") + .3, "rumble", -20, "the volcanoes", 3.4), num(w(0, "fifty five"), "55 miles"), *how("c0", "how0", 0),
        (s("dollar") + .05, "ui_whoosh_cinematic", -13, "to the Moon"), (s("dollar") + .1, "deep_sea", -17, "quiet on the Moon", s("between") - s("dollar")), (w(1, "one dollar") - .05, "coins", -8, "one dollar"), num(w(1, "one dollar") + .1, "$1", -11), dot(w(1, "but so far"), "the jar is empty", -11),
        turn(s("between") + .05, "from the stone to the Moon"), (w(2, "from a black"), "bead", -7, "the stone"), (w(2, "all the way") - .1, "ui_whoosh", -11, "the thread runs to the Moon"), dot(we(2, "moon"), "the Moon"),
        turn(s("planets") + .05, "a swap on Mars"), (s("planets") + .1, "storm", -23, "wind on Mars", q - s("planets")), (w(2, "when some of us"), "bead", -8, "something for something"),
        (q, "waves", -9, "the sea rises", 4.6), (q, "ui_whoosh", -9, "the sea rises"), *world(q + .58, 1.9), (q + 1.75, "rumble", -17, "the rocket", 2.4), (q + .72, "wing_flap", -11, "the pelican"), (q + 1.1, "wing_flap", -11, "the pelican"), (q + 1.47, "wing_flap", -12, "the pelican"), (q + 1.8, "wing_flap", -14, "the pelican"),
        (q + 1.66, "stamp", -5, "the stone lands on the compass"), (q + 1.68, "bead", -4, "stone"), (q + 1.86, "ui_whoosh_short", -12, "the name opens"), (q + 2.5, "ui_click_soft", -10, "Interesting"), (q + 2.6, "splash", -6, "the stone falls into the sea"), (q + 3.9, "waves", -8, "the sea rises again", 2.0), (q + 3.95, "ui_whoosh", -11, "the sea rises again"),
        *[(w(3, "five small") + .05 + i * .22, "bead", -7 - i % 2, "one small thing") for i in range(5)], go(tH - .1, "a hand"), go(tL, "the hand goes", -15), *[(tL + .35 + i * .1, "ui_whoosh_short", -17, "a thread") for i in range(0, 5, 2)],
        *run(s("roadmap") + .12, 5, .09, "paper_slide", -14, "five covers"), tag(w(4, "five"), "Five chapters", -12), (w(4, "the stone"), "bead", -4, "chapter one, the stone"), (w(4, "the bead"), "bead", -5, "chapter two, the bead"), (w(4, "the bead") + .14, "bead", -8, "chapter two, the bead"), (w(4, "the peppercorn") + .05, "grains", -7, "chapter three, the peppercorn"), (w(4, "the chili") + .05, "hiss", -13, "chapter four, the chili", 1.0), (w(4, "and the grain") + .3, "grains", -7, "chapter five, the grain of rice")]


def c1():
    s = lambda id: at("c1", id); W0, W1 = s("walkfar"), s("meet"); G = w(11, "you give me") - .35
    return [
        *card(5, "the stone"),
        *bed("c1", "walkfar", "storm", -20, "wind over the grass"), *walk(W0 + .1, -11, "he walks for days", W1 - W0), *[(W0 + .3 + (W1 - W0) * i / 3, "ui_whoosh_short", -18, "the sun goes over") for i in range(3)],
        turn(W1 + .05, "people who live there"), (we(6, "lived there") - .2, "bead", -5, "the stone from hand to hand"),
        go(s("nobody") + .05, "the stone again", -14), dot(w(6, "nobody") - .05, "nobody knows", -12), tag(w(6, "one of the oldest"), "one of the oldest signs of trade"),
        turn(s("family") + .05, "at the table"), dot(w(7, "two apples"), "two apples?"), num(w(7, "before you"), "no", -11), (w(7, "dinner"), "glass_clink", -13, "dinner"),
        *bed("c1", "fire", "fire", -12, "the fire", part=2.6), dot(w(7, "people shared"), "they share", -13), (w(7, "strangers") - .4, "march", -15, "a stranger comes", 1.9),
        turn(s("river") + .05, "two groups at a river"), (s("river") + .1, "waves", -20, "the river", s("fish") - s("river")), *walk(s("river") + .2, -14, "they come nearer", 2.6), *[(w(8, "they don't") + .1 + i * .3, "ui_pop", -13, "words nobody understands") for i in range(3)],
        (w(8, "things") - .1, "paper_rustle", -11, "they lay their things down"), (w(8, "things") + .2, "bead", -9, "their things"), dot(w(8, "and point"), "they point", -11),
        turn(s("fish") + .05, "a fish"), dot(w(9, "warm fur"), "a warm fur"), num(w(9, "doesn't like"), "not that", -11), (w(9, "black stone"), "bead", -5, "he wants a black stone"),
        go(s("row") + .05, "along the row", -13), *walk(s("row") + .1, -13, "past everybody", s("smell") - s("row")),
        go(s("smell") + .05, "hurry"), *run(w(9, "hurry"), 4, .22, "march", -16, "fast steps"), (w(9, "starting") - .05, "hiss", -18, "it smells", 1.4),
        turn(s("present") + .05, "another way"), dot(w(10, "you give"), "a present"),
        *bed("c1", "shelter", "storm", -21, "wind in the mountains"), *[(w(10, "tiny white") - .1 + i * .13, "bead", -8, "tiny beads") for i in range(4)], tag(w(10, "ostrich"), "ostrich eggshell"),
        go(s("beads") + .05, "the beads", -14), num(w(10, "thirty three"), "33,000 years"),
        turn(s("map200") + .05, "the map"), go(s("map200") + .3, "the thread"), num(w(10, "two hundred"), "more than 200 miles"),
        turn(s("friends") + .05, "two friends"), (w(11, "a necklace"), "bead", -6, "a necklace"), (w(11, "a necklace") + .12, "bead", -8, "a necklace"), tag(w(11, "today"), "today"), dot(G + .3, "something back"), tag(w(11, "later"), "later"),
        *bed("c1", "hungry", "storm", -22, "a dry year"), *walk(w(11, "i can come") - .3, -13, "to the friend", 2.4),
        go(s("promise1") + .05, "the bead", -14), (w(11, "promise") - .05, "bead", -4, "the bead is a promise"), num(w(11, "promise"), "a promise", -12),
        turn(s("reach") + .05, "the map of the world"), go(w(12, "only gets") - .1, "two short threads"), dot(w(12, "as far as"), "here they end", -11),
        *bed("c1", "never", "waves", -14, "the water"), dot(w(12, "people you will"), "lights far away", -13)]


def c2():
    s = lambda id: at("c2", id); t0, t1 = w(21, "takes forever") - .5, we(21, "to egypt") + .1; t7 = w(18, "seven mountains") - .7; d0 = w(17, "day after day") - .4
    return [
        *card(13, "the bead"),
        turn(s("ur") + .05, "the city of Ur"), *bed("c2", "ur", "storm", -22, "desert wind"), tag(w(14, "the city of ur") + .4, "Ur"), (w(14, "about a hundred"), "stone_scratch", -14, "they dig"), (w(14, "archaeologists") + .6, "stone_scratch", -15, "they dig"),
        *walk(s("stair") + .1, -14, "down the stair", 2.4), num(w(14, "forty five"), "4,500 years"),
        (s("chest") + .15, "ship_creak", -13, "the chest opens"), *[(w(14, "red beads") - .1 + i * .15, "bead", -6, "red beads") for i in range(4)], *how("c2", "how2", 14),
        turn(s("indus") + .05, "the map"), go(w(15, "it comes"), "the thread"), dot(w(15, "indus"), "the Indus"), num(w(15, "fourteen hundred"), "1,400 miles"),
        turn(s("street") + .05, "a straight street"), *walk(s("street") + .1, -15, "people in the street", s("workshop") - s("street")), (s("street") + .3, "bell", -19, "a donkey"),
        go(s("workshop") + .05, "a workshop", -14), (s("workshop") + .1, "bow_drill", -15, "bow drills", 3.0), (w(15, "beads") + .1, "bead", -9, "beads"), num(w(15, "harappa"), "Harappa", -11),
        turn(s("drill") + .05, "the old way"), (s("drill") + .3, "bow_drill", -9, "he drills", 3.0), (s("drill") + 3.4, "bow_drill", -10, "he drills", max(.8, s("nickel") - s("drill") - 3.2)), tag(w(16, "the old way"), "one hour"), (w(16, "the old way"), "clock_tick", -14, "an hour goes by", max(.8, s("nickel") - w(16, "the old way"))),
        turn(s("nickel") + .05, "the bead is cut open"), dot(w(16, "the hole"), "the hole"), (w(16, "nickel") - .05, "coins", -8, "a nickel"), tag(w(16, "thick"), "as thick"),
        (s("days") + .1, "bow_drill", -12, "day after day", 2.4), *[(s("days") + .2 + i * .55, "ui_whoosh_short", -17, "a day") for i in range(3)], num(w(16, "days"), "days"),
        turn(s("why") + .05, "why?"), dot(w(17, "who want them") - .1, "people far away"),
        turn(s("villager") + .05, "in a village"), *[(w(17, "a little") - .1 + i * .28, "ui_pop", -11 - i, "a little of everything") for i in range(4)],
        (s("customers") + .1, "bow_drill", -14, "bead after bead", 3.0), *[(d0 + i * .42, "bead", -7 - i % 2, "the heap grows") for i in range(8)],
        turn(s("twoways") + .05, "the map"), go(w(18, "two ways"), "two ways"), go(w(18, "one goes"), "over the mountains"),
        go(s("blue") + .05, "the chest", -14), (w(18, "shiny") - .05, "glass_clink", -12, "blue stones"), (w(18, "shiny") + .2, "bead", -8, "blue stones"), num(w(18, "afghanistan"), "Afghanistan", -11),
        turn(s("poem") + .05, "a poem on clay"), (s("poem") + .3, "stone_scratch", -15, "the signs in the clay", 1.4), turn(w(18, "a king who") - .1, "the king folds up", -8), (w(18, "stones like these"), "bead", -7, "stones like these"),
        *[(t7 + i * .13, "paper_slide", -13, "a mountain") for i in range(7)], num(w(18, "seven"), "seven mountains", -11), (w(18, "want grain") - .1, "grains", -7, "grain"),
        turn(s("donkeys") + .05, "the donkeys"), (s("donkeys") + .1, "bell", -11, "the bells", 2.2), (s("donkeys") + 1.9, "bell", -13, "the bells", 1.6), (s("donkeys") + .1, "hoofs", -13, "the donkeys go", 2.9),
        *bed("c2", "reed", "waves", -13, "along the coast"), (s("reed") + .6, "ship_creak", -14, "the boat"), *[(w(19, "red beads") - .1 + i * .13, "bead", -7, "the red beads") for i in range(3)],
        *bed("c2", "dock", "waves", -16, "at the dock"), (s("dock") + .5, "ship_creak", -12, "ships at the dock"), (w(19, "tie up"), "thud", -13, "it ties up"),
        turn(s("talk") + .05, "two traders"), *[(w(20, "can't understand") - .2 + i * .25, "ui_pop", -12, "words nobody understands") for i in range(3)], go(w(20, "you bring") - .1, "the translator"), tag(w(20, "translator"), "a translator"),
        turn(s("weigh") + .05, "the scales"), (w(20, "you weigh") + .1, "bead", -6, "a weight"), (w(20, "you weigh") + .4, "glass_clink", -14, "the scales"), (w(20, "even on") - .1, "waves", -18, "the island", 3.0), *[(w(20, "same weights") + i * .16, "bead", -7, "the same weights") for i in range(3)],
        turn(s("complain") + .05, "cheated"), num(w(20, "you complain"), "you complain", -9),
        turn(s("tablet") + .05, "the clay tablet"), (s("tablet") + .4, "stone_scratch", -13, "written on clay", 2.2), (w(20, "bad copper") - .1, "thud", -10, "bad copper"),
        turn(s("coast") + .05, "the map"), (s("coast") + .1, "waves", -18, "along the coast", LENG["c2"] - s("coast")), *[(t0 + (t1 - t0) * i / 15, "ui_click_soft", -17, "another month") for i in range(15)], num(w(21, "thirty months"), "30 months"), go(w(21, "straight across") - .1, "straight across"), dot(w(21, "but who knows"), "who knows the way?", -8)]


def c3():
    s = lambda id: at("c3", id); tE = w(27, "eight times") - .4
    return [
        *card(22, "the peppercorn"),
        turn(s("temple") + .05, "Egypt"), *bed("c3", "temple", "storm", -21, "desert wind"), tag(w(23, "egypt") + .2, "by the Red Sea"), (w(23, "archaeologists"), "stone_scratch", -15, "they dig"), num(w(23, "two thousand"), "2,000 years", -10),
        turn(s("jar") + .05, "the jar"), (s("jar") + .3, "thud", -14, "a heavy jar"), num(w(23, "sixteen"), "16 pounds"), (w(23, "black pepper"), "grains", -6, "pepper"), (w(23, "enough to fill"), "grains", -7, "into the backpack"),
        turn(s("south") + .05, "the map"), go(w(23, "it comes"), "the thread"), dot(w(23, "south of india"), "India"), num(w(23, "three thousand"), "3,000 miles"), *how("c3", "how3", 23),
        (s("castaway") + .05, "scroll", -11, "an old book", 2.4), *bed("c3", "castaway", "waves", -15, "the shore"), (w(24, "find a ship"), "ship_creak", -11, "the ship"), dot(w(24, "one man"), "one man", -12),
        turn(s("greek") + .05, "they teach him"), dot(w(24, "nobody understands"), "nobody understands", -12), *[(w(24, "so they teach") + i * .4, "stone_scratch", -17, "letters on a tablet", .3) for i in range(3)],
        *bed("c3", "way", "waves", -16, "the shore"), dot(w(24, "i'm from india"), "I'm from India", -11), dot(w(24, "i got lost"), "I got lost", -11), go(w(24, "but i can") - .05, "the way"), dot(w(24, "but i can") + .1, "I can show you the way", -11),
        *bed("c3", "sand", "waves", -14, "the beach"), (w(25, "burns") - .1, "hiss", -13, "hot sand", 1.4), *run(w(25, "burns"), 4, .2, "march", -15, "hop, hop"), (w(25, "while the water"), "splash", -12, "cool water"),
        turn(s("wind") + .05, "the map"), (w(25, "gets hotter") - .2, "fire", -18, "the land gets hot", 2.6), (w(25, "a great wind") - .1, "storm", -11, "the great wind", 4.0), (w(25, "in winter") - .05, "storm", -13, "it turns around", 3.4), (w(25, "so you sail"), "ui_whoosh", -13, "out with one wind"), (w(25, "and come home"), "ui_whoosh", -13, "home with the other"), num(w(25, "forty days"), "40 days"),
        *bed("c3", "port", "waves", -14, "the port"), (s("port") + .6, "ship_creak", -13, "the ships"), (s("port") + 3.0, "ship_creak", -15, "the ships"), num(w(26, "a hundred and twenty"), "120 ships"),
        (s("bill") + .05, "scroll", -11, "the old bill", 2.0), dot(w(26, "ivory"), "ivory"), (w(26, "perfume"), "glass_clink", -12, "perfume"), (w(26, "a lot of pepper") - .1, "grains", -6, "a lot of pepper"),
        *walk(s("soldiers") + .05, -9, "seven thousand soldiers", s("korran") - s("soldiers") + .3), num(w(26, "seven thousand"), "7,000 soldiers"),
        turn(s("korran") + .05, "the tomb"), (w(27, "scratches") - .2, "stone_scratch", -9, "he scratches", 2.4), dot(w(27, "cikai"), "Cikai Korran came here and saw", -11), (w(27, "came here"), "stone_scratch", -11, "he scratches", 1.8),
        *[(tE + i * .14, "stone_scratch", -14, "again", .25) for i in range(8)], num(w(27, "eight times"), "eight times", -11), go(w(27, "once") - .05, "up the wall"), tag(w(27, "sixteen feet"), "16 feet"), dot(w(27, "how did he"), "how?", -8),
        turn(s("market") + .05, "Rome"), (s("market") + .1, "crowd_cheer", -26, "a market", 2.6), (w(28, "travels on to"), "grains", -9, "pepper"), (w(28, "rome") + .1, "coins", -13, "coins"),
        *bed("c3", "fort", "storm", -14, "cold wind"), num(w(28, "five thousand"), "5,000 miles"), (w(28, "from home"), "grains", -13, "pepper on the stew"),
        turn(s("clove") + .05, "a clove"), go(w(28, "from even"), "even farther"), (w(28, "from a few small"), "waves", -15, "the islands", 3.4), dot(w(28, "southeast asia"), "Southeast Asia", -11),
        *bed("c3", "outrigger", "waves", -11, "across the ocean"), (s("outrigger") + .1, "storm", -20, "wind in the sail", 3.6), (s("outrigger") + 1.2, "splash", -15, "the boat"),
        turn(s("hello") + .05, "Madagascar"), dot(w(28, "madagascar"), "Madagascar"), go(w(28, "madagascar") + .5, "the way across", -14), dot(w(28, "speak"), "Salama!", -9),
        *bed("c3", "camels", "storm", -21, "wind in the desert"), *[(s("camels") + .2 + i * 2.1, "bell", -13 - i % 2, "the bells") for i in range(max(1, int((s("net") - s("camels") - 1.5) // 2.1)))],
        turn(s("net") + .05, "the map"), num(w(29, "never just one"), "not one road", -10), *[(w(29, "it was a net") - .2 + i * .22, "ui_whoosh_short", -15, "one more way") for i in range(5)], tag(w(29, "over land"), "over land"), tag(w(29, "and over the sea"), "over the sea"),
        go(s("middle") + .05, "closer", -14), num(w(30, "india was"), "India", -9), dot(w(30, "with rome") + .1, "Rome", -11), dot(w(30, "southeast asia"), "Southeast Asia", -11), *[(w(30, "almost seven") - .3 + i * .24, "coins", -10 - i % 3, "Roman coins") for i in range(8)], tag(w(30, "in china"), "China"), (w(30, "hardly any"), "coins", -15, "one coin"),
        turn(s("edge") + .05, "the last shore"), (s("edge") + .1, "waves", -12, "the ocean", LENG["c3"] - s("edge")), dot(w(31, "what is behind"), "what is behind them?", -12)]


def c4():
    s = lambda id: at("c4", id); K = [w(35, "take a toy") + .15, w(35, "twice as long") + .2, w(35, "twice as wide") + .2, w(35, "twice as wide") + .33, *[w(35, "and twice as high") + .25 + .09 * i for i in range(4)]]; W0 = s("winter"); T0 = w(41, "saves") - .35
    chop = [W0 - .1 + .95 * (i + .52) for i in range(1, int((s("fishing") - W0) / .95) + 1)]
    return [
        *card(32, "the chili"),
        turn(s("goa") + .05, "a kitchen in Goa"), *bed("c4", "goa", "fire", -17, "the fire", part=2.6), (s("goa") + .1, "boil", -14, "the pot", 4.6), (w(33, "drops") + .35, "hiss", -9, "the chili falls into the pot"), turn(w(33, "today") - .35, "today", -9), (w(33, "indian food"), "glass_clink", -13, "a full plate"),
        *bed("c4", "granny", "fire", -16, "her grandmother's fire", part=2.6), (s("granny") + .1, "boil", -16, "the pot", 3.0), dot(w(33, "never saw"), "no chili", -11),
        turn(s("tenk") + .05, "the map"), go(w(33, "america") - .1, "the thread"), num(w(33, "ten thousand"), "10,000 miles"), *how("c4", "how4", 33),
        *bed("c4", "cheap", "waves", -14, "on a ship"), (s("cheap") + .4, "ship_creak", -12, "a ship"), (w(34, "a roman") - .3, "scroll", -11, "the price list", 2.4),
        turn(s("wagon") + .05, "the race"), (s("wagon") + .2, "hoofs", -12, "the wagon", 3.0), (s("wagon") + .5, "ship_creak", -15, "the ship"), num(w(34, "thirty miles"), "30 miles", -10), (w(34, "or more than") - .1, "ui_whoosh", -10, "far, far on"), num(w(34, "a thousand"), "1,000 miles"),
        *[(t, "wood_block", -4 - i % 2, "a block") for i, t in enumerate(K)], (s("blocks") + .05, "waves", -17, "a big ship", max(1, K[0] - s("blocks"))), dot(w(35, "how many"), "how many?", -9), num(w(35, "eight"), "eight", -6),
        (s("eightfold") + .05, "wood_block", -8, "eight times"), num(w(35, "eight times") + .1, "8 times", -11), *[(w(35, "eight times as many") + i * .1, "ui_pop", -13, "sailors") for i in range(4)],
        (s("trucks") + .05, "engine_pass", -10, "the trucks", 3.4), num(w(35, "ten thousand"), "10,000 trucks"), (w(35, "and it needs") - .5, "ui_whoosh", -10, "they roll into the ship"), (w(35, "and it needs") - .1, "rumble", -15, "the ship", 3.0), num(w(35, "twenty five"), "25 people", -10),
        *bed("c4", "java", "waves", -12, "the sea"), (s("java") + .5, "ship_creak", -11, "the giant"), tag(w(36, "in 1513"), "1513"), (w(36, "fights"), "cannon", -14, "a fight at sea"), (w(36, "fights") + .7, "cannon", -18, "a fight at sea"),
        *bed("c4", "captain", "waves", -15, "the sea"), go(w(36, "one of his own") - .3, "his own ship"), dot(w(36, "did not look"), "not like a ship at all", -11),
        turn(s("load") + .05, "the camels"), (s("load") + .2, "bell", -12, "the bells", 2.2), (s("load") + 1.6, "bell", -14, "the bells", 2.0), num(w(36, "two thousand"), "2,000 camels"),
        go(s("space") + .05, "into the hold", -14), (w(36, "treasure"), "coins", -9, "treasure"), (w(36, "rice onions"), "grains", -7, "rice"), (w(36, "onions"), "thud", -14, "onions"), *[(w(36, "chickens") + i * .16, "wing_flap", -10 - i, "chickens") for i in range(4)],
        turn(s("atlantic") + .05, "the map"), go(w(37, "ships from europe"), "across the Atlantic"), num(w(37, "now america"), "America", -10), go(w(37, "chilies go"), "chilies", -14), go(w(37, "potatoes"), "potatoes", -14), (w(37, "silver from"), "coins", -10, "silver"), (w(37, "indian cloth"), "flag", -11, "cloth"),
        *bed("c4", "dusk", "waves", -15, "one ship in the dusk"),
        *bed("c4", "boy", "storm", -23, "wind over the grass"), tag(w(39, "in the 1730s") + .2, "the 1730s", -14), (w(39, "take care"), "bell", -18, "the sheep"),
        (s("army") + .1, "rumble", -13, "an army behind the hill", 2.8), (w(39, "and takes him") - .1, "waves", -15, "to the sea", s("rum") - w(39, "and takes him") + .3),
        *bed("c4", "rum", "waves", -20, "on the ship"), (s("rum") + .6, "ship_creak", -15, "the ship"), *[(w(39, "four gallons") + i * .16, "thud", -14, "rum") for i in range(4)], (w(39, "a piece of"), "flag", -13, "a piece of cloth"),
        (w(39, "venture") - .3, "quill", -11, "a name in a book", 1.6),
        *bed("c4", "lights", "waves", -15, "lights on the water"),
        *bed("c4", "winter", "storm", -20, "the seasons go by"), *[(t, "wood_block", -7 - i % 2, "he chops wood") for i, t in enumerate(chop)], *[(t + .02, "ice_crack", -20, "the wood splits", .4) for t in chop], num(w(41, "almost thirty"), "almost thirty years", -12),
        *bed("c4", "fishing", "waves", -18, "at night on the water"), (w(41, "fishing"), "splash", -14, "the line"),
        (s("potatoes") + .1, "stone_scratch", -17, "he digs", 1.2), dot(w(41, "potatoes"), "potatoes", -12),
        *[(T0 + .36 + i * .17, "coins", -10 - i % 3, "every coin") for i in range(9)],
        (s("free") + .05, "ship_creak", -13, "the gate"), *walk(s("free") + .1, -12, "he walks out", s("family2") - s("free")), num(w(41, "himself free"), "free", -10),
        turn(s("family2") + .05, "his family", -13), *[(w(41, "one after") - .2 + i * .33, "ui_pop", -12, "one after the other") for i in range(4)],
        turn(s("book") + .05, "the book", -8), (w(42, "his real name") - .1, "quill", -12, "his name", 1.8), num(w(42, "broteer"), "Broteer", -9)]


def c5():
    s = lambda id: at("c5", id); t0 = w(46, "and sells it on") - .05; b0, b1 = w(50, "one screen") - .1, w(50, "black") + .35; k0, k1 = w(52, "wiped them") + .1, w(52, "all but one") - .05; tC = w(51, "the cranes stop") + .25; tM = w(53, "and the boxes") - .05
    return [
        *card(43, "the grain"),
        turn(s("osaka") + .05, "a street in Osaka"), (s("osaka") + .1, "crowd_angry", -14, "shouting men", s("empty") - s("osaka") + .4), (s("osaka") + 1.0, "crowd_cheer", -20, "shouting men", 6.0),
        (s("empty") + .05, "crowd_angry", -20, "shouting men", 3.0), dot(w(44, "nobody has"), "nobody has any", -11), go(w(44, "and some of it") - .2, "the rice is still far away"),
        go(s("nothere") + .05, "an empty place", -14), dot(w(44, "isn't here"), "?", -8),
        turn(s("promise") + .05, "a promise"), num(w(45, "a promise"), "a promise", -8), go(w(45, "in the fall") - .1, "in the fall", -14), (w(45, "for the price"), "coins", -10, "the price"), dot(w(45, "farmer"), "the farmer"), dot(w(45, "and the buyer"), "the buyer"),
        turn(s("same") + .05, "two sacks"), (s("same") + .5, "thud", -12, "a sack"), (w(45, "is like the next") - .05, "thud", -11, "the next one"), num(w(45, "commodities"), "commodities", -10), (w(45, "rice wheat"), "grains", -8, "rice"), (w(45, "wheat oil"), "grains", -9, "wheat"), (w(45, "oil"), "drip", -7, "oil"),
        turn(s("bread") + .05, "a slice of bread"), *[(w(45, "where the wheat") - .4 + i * .2, "ui_whoosh_short", -16, "a thread") for i in range(3)], dot(w(45, "where the wheat"), "from where?", -9),
        *bed("c5", "silent", "fridge_hum", -13, "a room full of computers", more=s("heaps") - s("again"), part=14), num(w(46, "three times"), "3 of 4", -10), (w(46, "blink"), "key_down", -6, "faster than a blink"), (w(46, "blink") + .1, "key_up", -8, "faster than a blink"),
        *[(t0 + .3 + i * .36, "ui_click_soft", -10 - i % 2, "sold on") for i in range(max(2, int((s("heaps") - t0) / .36)))],
        turn(s("heaps") + .05, "two heaps"), (w(46, "sells promises") - .1, "paper_rustle", -9, "promises"), (w(46, "five times") - .1, "paper_rustle", -8, "more promises"), num(w(46, "five times"), "5 times"), (w(46, "on the whole") - .1, "grains", -9, "all the wheat on Earth"),
        turn(s("plate") + .05, "a plate"), (we(47, "eat a promise") - .04, "glass_clink", -13, "a fork on paper"),
        turn(s("ocean") + .05, "the map"), (s("ocean") + .1, "waves", -17, "the net of today", s("giant") - s("ocean")), *[(w(47, "most of them") + i * .2, "ui_whoosh_short", -16, "one more way") for i in range(3)],
        *bed("c5", "giant", "waves", -15, "the port"), (s("giant") + .5, "ship_horn", -12, "a giant comes in"), num(w(48, "twenty four"), "24,000 boxes"),
        (s("ninety") + .05, "ui_whoosh", -11, "a line of boxes"), num(w(48, "ninety miles"), "90 miles"),
        go(s("shoes") + .05, "a wall of boxes", -13), dot(w(48, "your shoes"), "which one?", -8),
        (s("cranes") + .3, "radio_ping", -15, "the computer knows"), turn(w(48, "and it tells") - .1, "the cranes", -12), (w(48, "and it tells") + .1, "crane_motor", -12, "a crane", 3.0), (w(48, "and it tells") + 2.4, "thud", -13, "a box"), (w(48, "and it tells") + 2.8, "crane_motor", -14, "a crane", 2.6),
        turn(s("joystick") + .05, "a quiet room", -12), *bed("c5", "joystick", "fridge_hum", -18, "a quiet room", part=14), (w(48, "they grab"), "key_down", -5, "a joystick"), (w(48, "they grab") + .3, "crane_motor", -15, "the crane obeys", 1.8), (w(48, "they grab") + .55, "key_up", -7, "a joystick"),
        turn(s("order") + .05, "a phone", -12), (w(49, "you order") + .25, "key_down", -6, "Buy"), (w(49, "you order") + .4, "ui_pop", -9, "Buy"), turn(w(49, "and a few days") - .2, "days go by", -12), (w(49, "and a few days") + .3, "engine_pass", -16, "a van", 2.6), (w(49, "they are at") + .2, "thud", -8, "at your door"), dot(w(49, "computers"), "?", -8),
        *bed("c5", "black", "fridge_hum", -14, "an office", part=14)[:1], (s("black") + .2, "ui_typing", -19, "an office", max(1, b0 - s("black"))), tag(w(50, "maersk"), "Maersk"), *[(b0 + (b1 - b0) * (i / 13) ** .72, "screen_dark", -7 - i % 3, "one screen goes black") for i in range(14)], (b1 + .1, "ui_impact_bass_1", -13, "dark"),
        *bed("c5", "stuck", "waves", -16, "the port"), (s("stuck") + .3, "ship_horn", -16, "a ship comes in"), *[(w(51, "nobody knows") + i * .18, "ui_pop", -12, "?") for i in range(5)], (tC - 2.2, "crane_motor", -13, "a crane", 2.5), (tC + .05, "thud", -9, "it stops"),
        (s("turnback") + .05, "engine_pass", -11, "trucks", 3.2), (s("turnback") + 1.3, "engine_pass", -14, "trucks", 2.4),
        turn(s("copies") + .05, "the address book"), turn(w(52, "there were") - .25, "the map", -12), *[(w(52, "there were") + .1 + i * .12, "ui_pop", -15, "a copy") for i in range(8)], num(w(52, "a hundred and fifty"), "150 copies"), *[(k0 + (k1 - k0) * i / 10, "screen_dark", -10 - i % 3, "a copy is gone") for i in range(10)], (w(52, "all but one") + .05, "glass_clink", -9, "one is left"),
        turn(s("lastone") + .05, "a computer in West Africa", -12), (w(52, "because the power") - .2, "key_up", -7, "no power"), dot(w(52, "off"), "off", -13),
        *[(s("slow") + .3 + i * .7, "ui_click_soft", -12, "very slowly") for i in range(3)], (s("slow") + .1, "clock_tick", -13, "very slowly", max(.8, s("disk") - s("slow"))),
        turn(s("disk") + .05, "the disk"), *[(s("disk") + .1 + i * .42, "boot", -7 - i % 2, "to the plane") for i in range(int((s("waits") - s("disk")) / .42))], (w(53, "a plane") - .5, "rumble", -15, "the plane", 2.4),
        go(s("waits") + .05, "the plane, high up", -14), dot(w(53, "one thing"), "one thing", -12), (tM + .1, "crane_motor", -11, "the cranes start", 3.0), (tM + .5, "ship_horn", -14, "and the ships"), (tM + 1.7, "thud", -12, "a box"),
        *bed("c5", "steer", "waves", -15, "between the islands"), (w(54, "steers itself"), "radio_ping", -14, "it steers itself"), turn(w(54, "the sailor") - .25, "on the bridge", -12), (w(54, "only watches"), "ui_click_soft", -14, "the wheel turns by itself"),
        *bed("c5", "shore", "waves", -16, "Osaka"), num(w(54, "osaka"), "Osaka", -12), (w(54, "where the men") - .1, "crowd_angry", -21, "the men of long ago", 2.6),
        turn(s("wrench") + .05, "on the Space Station"), *bed("c5", "wrench", "fridge_hum", -17, "the station", part=14), dot(w(55, "a wrench"), "a wrench"), (w(55, "and a rocket"), "rumble", -11, "a rocket", 3.0), num(w(55, "months"), "months", -10),
        go(s("print") + .05, "the plan", -14), (w(55, "send only") - .1, "radio_ping", -10, "the plan goes up"), (w(55, "and a 3d"), "printer_3d", -10, "the printer", 3.6), num(w(55, "four hours"), "4 hours"), (w(55, "four hours") + .7, "glass_clink", -11, "the wrench"),
        go(s("how5") + .05, "how did this get here?", -14), dot(w(55, "how did this") - .05, "How did this get here?", -11), (w(55, "by e mail"), "radio_ping", -9, "by e-mail")]


def c6():
    s = lambda id: at("c6", id); tT, tE = w(56, "almost ten") - .35, we(56, "around the earth") + .55; e = s("end"); o, b = w(62, "story of") - .36, w(62, "subscribe"); m0, m1 = w(58, "in the right places") + .2, w(58, "every twenty six") + .9; h0, h1 = w(58, "the trip") - .1, w(58, "half a year") - .1
    return [
        (.05, "deep_sea", -15, "quiet on the Moon", w(56, "the moon is") - .2), dot(w(56, "e mail") - .3, "e-mail"), num(w(56, "e mail") + .15, "no", -8), turn(w(56, "the moon is") - .3, "Earth and Moon", -12), go(w(56, "the moon is") + .3, "all the way"), num(w(56, "two hundred"), "239,000 miles"),
        (tT, "ui_whoosh", -11, "back to the Earth"), *[(tT + .7 + (tE - tT - .7) * (i + 1) / 9.6, "ui_click_soft", -11 - i % 2, "once around") for i in range(9)], num(tE, "9.6 times", -10),
        turn(s("buysell") + .05, "on the Moon", -12), (w(56, "you can buy"), "coins", -8, "a dollar"), (w(56, "and sell"), "glass_clink", -11, "a jar of dust"),
        (s("lander") + .1, "rumble", -11, "the lander comes down", max(1.5, w(57, "arrives") - s("lander") + .6)), (w(57, "arrives") + .1, "thud", -10, "it touches down"), (w(57, "falls on") - .1, "ship_creak", -10, "it tips over"), (w(57, "falls on") + .55, "thud", -6, "it lies on its side"), dot(w(57, "can't get out"), "it can't get out", -11),
        *bed("c6", "waiting", "deep_sea", -15, "quiet"), (w(57, "waiting"), "glass_clink", -15, "the empty jar"),
        *[(w(57, "the red beads") - .1 + i * .2, "bead", -5 - i % 2, "red beads fall into the jar") for i in range(5)], (w(57, "the red beads") + .1, "glass_clink", -14, "the jar"),
        turn(s("mars") + .05, "to Mars", -12), (s("mars") + .2, "rumble", -14, "a rocket", 3.4), *[(h0 + (h1 - h0) * i / 7, "ui_click_soft", -14, "another month") for i in range(7)], num(w(58, "half a year"), "more than half a year", -10),
        turn(s("orbits") + .05, "around the Sun", -12), (m0, "ui_whoosh", -13, "round and round"), *[(m0 + (m1 - m0) * i / 13, "ui_click_soft", -16, "two more months") for i in range(13)], num(w(58, "twenty six"), "26 months"),
        turn(s("wait") + .05, "a port on Mars", -12), (s("wait") + .1, "storm", -20, "wind on Mars", s("plan") - s("wait")), dot(w(58, "as they once") - .1, "as before", -12), (w(58, "as they once"), "waves", -16, "the old port", 2.4),
        turn(s("plan") + .05, "Earth and Mars", -12), (w(58, "gets there") - .35, "radio_ping", -10, "a message"), num(w(58, "half an hour"), "22 minutes", -10),
        turn(s("neighbors") + .05, "neighbors on Mars", -12), (s("neighbors") + .1, "storm", -22, "wind on Mars", s("stars") - s("neighbors")), (w(58, "swap"), "bead", -6, "they swap"), (w(58, "swap") + .2, "bead", -8, "they swap"),
        turn(s("stars") + .05, "the stars", -13), *bed("c6", "stars", "deep_sea", -15, "far, far away", part=11.5), (w(59, "but a message"), "radio_ping", -10, "a message"), num(w(59, "four years"), "4 years and 3 months", -10),
        go(s("songs") + .05, "from world to world", -14), *[(w(59, "songs") - .2 + i * .2, "ui_pop", -14, "a song") for i in range(4)],
        (s("record") + .05, "ui_whoosh_cinematic", -17, "two records leave the Earth"), tag(w(60, "in 1977"), "1977"), *[(w(60, "music") - .1 + i * .16, "ui_pop", -14, "music") for i in range(5)], *[(w(60, "the song of birds") + i * .24, "wing_flap", -12 - i, "birds") for i in range(5)], *[(w(60, "and hello") + i * .17, "ui_pop", -11, "hello") for i in range(6)], num(w(60, "fifty five"), "55 languages"),
        *bed("c6", "found", "deep_sea", -14, "far, far away", part=11.5), go(w(61, "finds one") - .4, "somebody finds it", -13), (w(61, "turns it"), "glass_clink", -13, "it turns"), dot(w(61, "how did this") - .05, "How did this get here?", -10),
        (e + .4, "waves", -14, "the sea rises", 2.4), (e + .8, "waves", -17, "the sea to the end", LENG["c6"] - e - .8), (o - .1, "ui_whoosh_short", -12, "the compass"), (o + .05, "stamp", -7, "the compass"), *[(o + .5 + i * .12, "ui_pop", -14, "one of the five things") for i in range(5)], tag(w(62, "interesting"), "Interesting", -10), dot(w(62, "twice"), "twice a week", -12), num(w(62, "follow us") - .1, "the button", -8), tag(b, "the button is pressed", -7), (o + 1.6, "ship_creak", -16, "the ship sails off")]


def make(scenes, intro):
    global INTRO
    P.update(scenes); INTRO = intro; return {f.__name__: f() for f in (c0, c1, c2, c3, c4, c5, c6)}
