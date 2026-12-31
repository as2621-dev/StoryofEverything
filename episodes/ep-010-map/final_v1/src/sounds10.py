"""ep-010 The Map: the sounds of every part. Times are asked from the words, as in plan10.py (w = start, we = end, seconds of the part).
  python -X utf8 sounds10.py      writes cN/proj/sfx.json (the pictures stay as they are) and copies them, with plan.json, to final_v1/film/build for tools/score_mix.py
A sound: (time, name, dB, note[, length in seconds for a sound that goes on])."""
import json, shutil
from lib10 import w, we, LENG, MAN, TRIM, EP, R
from plan10 import P, INTRO
at = lambda ch, id: next(h["start"] for h in P[ch] if h["id"] == id)
tag = lambda t, note, g=-12: (t, "ui_click_soft", g, note)
dot = lambda t, note, g=-10: (t, "ui_pop", g, note)
num = lambda t, note, g=-8: (t, "stamp", g, note)
turn = lambda t, note, g=-11: (t, "paper_slide", g, note)
go = lambda t, note, g=-13: (t, "ui_whoosh_short", g, note)
run = lambda t, n, step, name, g, note: [(t + i * step, name, g - (i % 3), note) for i in range(n)]
pen = lambda t, sec, note, g=-12: (t, "quill", g, note, sec)
reed = lambda t, sec, note, g=-13: (t, "stone_scratch", g, note, sec)
sea = lambda t, sec, note="the sea", g=-14: (t, "waves", g, note, sec)
card = lambda p, name: [(.1, "ui_whoosh", -11, "down into the triangle"), tag(w(p, "chapter"), "chapter"), num(w(p, name), name, -10)]
fill = lambda t, note: [(t, "clay_press", -5, note), (t + .1, "glow", -9, "it lights up"), (t + .32, "glass_clink", -12, "it is full")]   # one of the five triangles gets its colour: the same sound every time
feet = lambda t, n, step, note, g=-9: [(t + i * step, "boot", g - i % 2, note) for i in range(n)]


def world(t0, fast=1.0, g=0):
    """the world of the banner jumps up sheet by sheet (as in ep-007): a soft pop for every group of sheets, at the times of BAN.POP (ban/ban.js)"""
    L = [(0, "paper_slide", -11, "the shore"), (.16, "paper_slide", -14, "the hills"), (.42, "paper_slide", -13, "the dunes"), (.46, "ui_pop", -16, "the city"), *[(.6 + .15 * i, "ui_pop", -18 + i % 2, "a tower") for i in range(5)], (.8, "ui_pop", -15, "the stone man"), (.86, "ui_pop", -15, "the elephant"), (.93, "ui_pop", -16, "the igloo"), (1.0, "ui_pop", -16, "the sphinx"), *[(1.1 + .12 * i, "ui_pop", -17, "a pyramid") for i in range(4)], (1.22, "ui_pop", -14, "the moon"), (1.5, "ui_pop", -16, "the satellite"), (1.62, "ui_pop", -13, "the rocket"), *[(1.58 + .1 * i, "ui_pop", -17, "a windmill") for i in range(3)]]
    return [(round(t0 + t / fast, 3), n, v + g, note) for t, n, v, note in L]


def c0():
    s, a, q = (lambda id: at("c0", id)), (lambda x, n=1: w(1, x, n)), INTRO; PR, FL, HD = w(0, "pressed"), w(0, "one hand"), w(0, "wet clay") - .55
    RV, BX, SE, TR, NX, EN = a("a river") + .05, a("the great city"), a("a ring of salt sea"), a("a few triangles") - .1, a("where the sun"), a("the map ends"); TT = max(.42, (a("lands that people") + .7 - TR) / 5)
    DOT, CNT, NOB, ASK = w(2, "the dots on it"), w(2, "count one"), w(2, "and nobody"), w(3, "how did we get"); L0, L3 = w(4, "so let's fill") + .55, w(4, "one by one") + .25
    return [
        (.05, "waves", -18, "the river", 5.3), turn(w(0, "now iraq") - .3, "the land between two rivers", -10), dot(w(0, "now iraq") + .25, "here", -12),
        go(HD + .05, "a hand comes up"), (HD + .7, "splat", -13, "wet clay"), (FL - .5, "clay_press", -7, "pressed flat"), (FL - .15, "clay_press", -6, "pressed flat"), (FL + .15, "clay_press", -8, "pressed flat"),
        (PR + .1, "clay_press", -8, "the reed goes in"), reed(PR + .12, .85, "a line"), reed(PR + .98, 2.0, "a ring"),
        (s("clay") + .02, "ui_whoosh", -15, "the clay, close"), (RV, "clay_press", -9, "the reed goes in"), reed(RV, .6, "one bank"), reed(RV + .68, .57, "the other bank"), (BX, "clay_press", -8, "the city"), reed(BX, .95, "the city"), tag(BX + .95, "Babylon", -14), *run(w(1, "near the middle") - .1, 6, .13, "clay_press", -14, "other towns"),
        (SE, "clay_press", -9, "the ring of sea"), reed(SE, 1.15, "the ring of sea"), reed(SE + 1.26, 1.04, "the ring of sea"), (SE + 2.0, "waves", -17, "salt sea", 2.2),
        *[x for i in range(5) for x in ((TR + i * TT, "clay_press", -10, "a triangle"), reed(TR + i * TT, TT * .8, "a triangle", -14))], *run(NX + .02, 8, .19, "clay_press", -12, "the words beside it"), (NX + .3, "ui_whoosh", -18, "the sun goes down"), (EN - .7, "ui_whoosh", -13, "back, to see all of it"),
        # the stars
        (s("stars") + .05, "ui_whoosh_cinematic", -14, "the ring of sea becomes the sky"), (w(2, "in december 2026") + .45, "glow", -7, "the map of the stars"), tag(w(2, "in december 2026"), "December 2026", -13), dot(DOT, "every dot is a star", -13), num(w(2, "about two billion") + .15, "2,000,000,000", -8),
        (CNT - .15, "clock_tick", -8, "one every second", NOB - CNT), tag(w(2, "more than sixty years") + .3, "more than sixty years"), (NOB - .1, "ui_whoosh", -15, "only the stars"),
        turn(ASK - .05, "the clay comes in", -9), (w(3, "to this"), "glow", -13, "the star map"), go(w(3, "and how") + .2, "the star map leaves"), *run(w(3, "where nobody") - .3, 5, .16, "ui_pop", -11, "a place where nobody can go"),
        # the channel intro
        (q, "waves", -9, "the sea rises", 4.6), (q, "ui_whoosh", -9, "the sea rises"), *world(q + .58, 1.9), (q + 1.75, "rumble", -17, "the rocket", 2.4), (q + .72, "wing_flap", -11, "the pelican"), (q + 1.1, "wing_flap", -11, "the pelican"), (q + 1.47, "wing_flap", -12, "the pelican"), (q + 1.8, "wing_flap", -14, "the pelican"),
        (q + 1.66, "stamp", -5, "the clay lands on the compass"), (q + 1.68, "brick", -9, "clay"), (q + 1.86, "ui_whoosh_short", -12, "the name opens"), (q + 2.5, "ui_click_soft", -10, "Interesting"), (q + 2.6, "splash", -6, "the clay falls into the sea"), (q + 3.9, "waves", -8, "the sea rises again", 1.0), (q + 3.95, "ui_whoosh", -11, "the sea rises again"),
        # old maps with holes in them
        *[turn(s("since") + .1 + i * .7, "an old map", -8) for i in range(3)], *run(s("since") + 2.2, 6, .12, "ui_pop", -14, "a place nobody knew"), (w(4, "but five times") - .25, "ui_whoosh", -13, "the clay again"), go(w(4, "measure one") - .1, "from far away, into the first triangle", -11), dot(w(4, "measure one") + .3, "measured", -12),
        *[x for i in range(4) for x in (go(L0 + i * (L3 - L0) / 3, "one by one", -13), dot(L0 + i * (L3 - L0) / 3 + .42, "a triangle", -12))],
        # the five chapters
        turn(s("roadmap") + .05, "the clay with five empty triangles", -13), tag(w(5, "five"), "five", -11), tag(w(5, "chapters"), "chapters", -12), (w(5, "the shadow"), "clay_press", -7, "chapter one"), (w(5, "the shadow") + .1, "ui_whoosh_short", -11, "the shadow"), (w(5, "the orange"), "clay_press", -7, "chapter two"), (w(5, "the orange") + .15, "splat", -13, "the orange"), (w(5, "the triangle"), "clay_press", -7, "chapter three"), pen(w(5, "the triangle") + .1, .7, "the triangle", -9),
        (w(5, "the echo"), "clay_press", -7, "chapter four"), (w(5, "the echo") + .15, "radio_ping", -10, "the echo"), (w(5, "the blink"), "clay_press", -7, "chapter five"), (w(5, "the blink") + .15, "glass_clink", -9, "the blink"), *run(we(5, "the blink") + 1.65, 5, .05, "ui_click_soft", -14, "five small squares"),
    ]


def c1():
    s = lambda id: at("c1", id); L, Y, T, O, G, K, F, M_ = [(lambda x, n=1, p=p: w(p, x, n)) for p in range(7, 15)]
    return [
        *card(6, "the shadow"),
        turn(s("library") + .05, "the great library", -12), (s("library") + .3, "waves", -20, "the harbor", 6.5), (L("ran the great") - .1, "scroll", -11, "scrolls"), (L("draw a map") - .15, "paper_rustle", -9, "an empty sheet"), pen(L("draw a map") + .15, 1.2, "a map of the whole world"), go(L("it was round") - .6, "a ball", -12), dot(L("it was round") + .1, "it is round", -12), go(L("how big was it") - 1.1, "how big?", -14), tag(L("how big was it"), "how big?"),
        *feet(L("walk around it") - .1, 7, .46, "he counts his steps", -8), *run(L("count your steps") - .1, 4, .46, "ui_click_soft", -14, "one more"), (L("most of the way") + .3, "splash", -12, "after Africa comes water"), sea(L("most of the way") + .3, 2.2, "water", -13),
        # news from the south
        turn(s("syene") + .05, "outside the library", -13), (s("syene") + .15, "hoofs", -14, "a donkey", 1.7), dot(Y("he heard") + .1, "he hears about a town", -13), turn(Y("far in the south") - .55, "the river, from the sea to the south", -11), dot(Y("syene"), "Syene", -10), (Y("at noon") - .35, "ui_whoosh", -13, "a well, cut open"), tag(Y("at noon"), "noon", -13), (Y("the sun shone") + .3, "glow", -11, "the sun shines straight down"), (Y("deep well") - .35, "drip", -5, "the water at the bottom"), (Y("deep well") + .75, "drip", -8, "the water at the bottom"),
        (Y("a stick") + .05, "wood_block", -6, "a stick in the ground"), tag(Y("no shadow"), "no shadow", -10),
        turn(s("two") + .05, "two towns, the same hour", -11), (s("two") + .55, "wood_block", -9, "a stick"), (s("two") + .8, "wood_block", -10, "a stick"), tag(T("at noon"), "noon", -13), go(T("did have") - .15, "a short shadow", -12), tag(T("a short one"), "a short one", -11), dot(T("why"), "why?", -9),
        # two toothpicks in an orange
        turn(s("picks") + .05, "an orange", -11), (s("picks") + .1, "rumble", -20, "it rolls in", .9), (O("two toothpicks") + .15, "bead", -4, "the first toothpick"), (O("into an orange") - .1, "bead", -4, "the second toothpick"), go(O("hold it in") - .15, "up into the sun"), (O("the sun") + .1, "glow", -13, "the sun"), dot(O("points straight") + .1, "this one points at the sun", -13), tag(O("no shadow"), "no shadow", -11), tag(O("the other one does"), "a shadow", -11), go(O("it leans away") - .2, "it leans away"),
        (O("if you moved") + .1, "ui_whoosh", -13, "all the way round"), *run(O("moved it all") - .1, 7, .46, "ui_click_soft", -14, "round it goes"), num(O("one full turn") + .2, "one full turn", -8),
        # the same on the Earth
        (s("earth") + .05, "ui_whoosh", -12, "the orange is the Earth now"), (s("earth") + 1.0, "wood_block", -11, "a stick"), (s("earth") + 1.3, "wood_block", -12, "a stick"), (G("the longer the shadow") + .1, "ui_whoosh", -15, "further round, a longer shadow"), turn(G("he measured") - .5, "his card", -11), pen(G("his shadow") - .1, .8, "he measures his shadow", -11), go(G("worked out") - .1, "the angle", -13), *run(G("worked out") + .1, 8, .21, "ui_click_soft", -15, "how far does it lean?"), num(G("one fiftieth"), "one fiftieth of a turn", -8),
        go(G("so the road") - .1, "the road between the towns", -12), num(G("one fiftieth", 2), "one fiftieth of the way round", -8), *run(G("like one slice") - .1, 12, .15, "ui_click_soft", -14, "a cut"),
        # the slice
        (s("slice") + .05, "ui_whoosh", -12, "one slice, close"), go(K("the road") - .3, "the road", -13), *feet(K("by men") - .2, 12, .42, "they count their steps", -9), num(K("five hundred"), "500 miles", -8), *run(K("three weeks") - .75, 14, .09, "ui_click_soft", -14, "one more day"), tag(K("three weeks") + .1, "three weeks", -11), (K("fifty times") - .4, "ui_whoosh_cinematic", -13, "back, to see all of it"), *run(K("fifty times"), 10, .11, "clay_press", -13, "slice after slice"), num(K("twenty five thousand"), "25,000 miles", -7), tag(K("almost three years"), "almost three years"), dot(K("about right"), "about right", -9),
        (s("first") + .05, "ui_whoosh", -13, "the whole Earth", ), (F("with a stick") + .1, "wood_block", -7, "a stick"), go(F("a shadow") - .1, "and a shadow", -14), turn(F("that filled") - .55, "the clay", -9), *fill(F("filled"), "the first triangle"),
        # almost everything is white
        (s("missing") + .05, "ui_whoosh", -13, "the white rest"), tag(M_("a small part"), "what people around him knew", -12), sea(M_("somebody had to") - .1, 3.6, "a ship sails into the white", -13), (M_("to sail there") - .1, "ship_creak", -12, "the ship"), (M_("with a map that lies") - .3, "ship_creak", -13, "below deck"), (M_("flat on a table") - .4, "paper_slide", -6, "a map, flat on the table"), (M_("make a ball flat") - .1, "paper_rustle", -7, "a ball, made flat?"), dot(M_("flat", 2) + .35, "how?", -10),
    ]


def c2():
    s = lambda id: at("c2", id); C, E_, Q, U, V, X, Y, Z = [(lambda x, n=1, p=p: w(p, x, n)) for p in range(16, 24)]
    return [
        *card(15, "the orange"),
        sea(s("captain") + .05, 15.3, "the open sea", -15), (s("captain") + .9, "ship_creak", -13, "a ship"), *run(C("captains crossed"), 3, .22, "ui_pop", -13, "a ship with a flat map"), turn(C("say one of them") - .1, "his map", -8), (C("say one of them") + .3, "wood_block", -8, "a ruler"), pen(C("draws a straight"), 1.7, "a straight line", -9), dot(C("to a port") + .1, "a port", -11), tag(C("on the other side") + .3, "his line"),
        go(s("voyage") + .1, "out to sea", -14), (C("for weeks") - .8, "ship_creak", -12, "day after day"), (C("for weeks") - .2, "storm", -17, "a night at sea", 1.9), (C("for weeks") + .7, "ship_creak", -14, "day after day"), tag(C("at last"), "six weeks", -13), dot(C("he sees land"), "land", -10), (C("no port"), "thud", -10, "no port"),
        turn(s("wrong") + .05, "his way", -12), pen(s("wrong") + .3, 1.9, "one direction, all the way", -12), tag(C("right"), "everything right"), num(C("wrong"), "the map was wrong", -7), dot(C("why"), "why?", -9),
        # the orange
        turn(s("peel") + .05, "the table", -13), (E_("peel the orange") - .5, "rumble", -17, "it rolls", 1.6), (E_("peel the orange") + .1, "paper_rustle", -4, "the peel comes off"), (E_("press the peel") + .35, "thud", -9, "pressed flat"), (E_("it tears"), "paper_rustle", -3, "it tears"), (E_("it tears") + .02, "ice_crack", -17, "it tears"), *run(E_("you can close"), 3, .16, "ui_click_soft", -13, "a gap"), (E_("only by stretching") - .1, "ship_creak", -9, "it stretches"),
        go(E_("it is the same") - .1, "the Earth", -12), dot(E_("the earth"), "the Earth has a skin, too", -12), turn(E_("every flat map"), "a flat map", -9), num(E_("wrong"), "wrong somewhere", -8),
        # Mercator
        turn(s("mercator") + .05, "a workshop in Duisburg", -12), (s("mercator") + .4, "clock_tick", -18, "the workshop", 9.5), go(Q("a shoemaker's son") + .1, "along the shelves", -15), pen(Q("made maps"), .9, "maps", -13), (Q("and globes") + .1, "wood_block", -12, "globes"), dot(Q("he wanted") - .1, "his thought", -12), sea(Q("bring that captain") - .3, 1.8, "that captain", -18), (Q("his port") + .1, "bell", -17, "his port"),
        turn(Q("it had to be wrong") - .4, "a choice", -9), tag(Q("so he chose"), "where?"), go(Q("the sizes") - .05, "the sizes", -12), num(Q("wrong", 2), "may be wrong", -10), go(Q("but not the directions") - .1, "the directions", -13), num(Q("directions"), "must be right", -7),
        # stretched
        turn(s("stretch") + .05, "the skin of the Earth in strips", -11), (U("sideways") - .9, "ship_creak", -9, "pulled sideways"), *[dot(U(x) - .05, "most of all here", -12) for x in ("near the top", "and the bottom")], go(U("but that turns"), "his line tips over", -11), tag(U("the wrong way"), "the wrong way", -10), (U("stretch the map up") + .2, "ship_creak", -8, "pulled up, just as much"), num(U("points the right way"), "the right way again", -8), go(U("only the land") - .1, "but the land", -13), dot(U("too big"), "too big", -10), tag(U("that is what"), "Mercator"),
        (s("map1569") + .15, "scroll", -6, "the map unrolls"), tag(V("his map was ready"), "1569"), go(V("draw the captain's") - .3, "closer", -14), pen(V("the captain's line") + .3, 1.5, "his line on this map", -8), *run(V("follow the compass"), 6, .23, "ui_click_soft", -14, "follow the compass"), (V("there is the port") + .1, "bell", -12, "there is the port"), dot(V("the port"), "there is the port", -10),
        turn(s("second") + .02, "the clay", -11), *fill(V("second triangle"), "the second triangle"),
        # Greenland and Africa
        turn(s("greenland") + .05, "but up near the top", -11), dot(V("greenland"), "Greenland", -10), dot(V("as africa"), "as big as Africa", -11), (V("slide it down"), "paper_slide", -6, "it slides down"), (V("it shrinks") - .2, "ui_whoosh_short", -10, "it shrinks"), *run(X("fourteen times") - .1, 14, .11, "ui_pop", -12, "one more fits"),
        go(s("phone") + .05, "a phone", -12), (X("on your phone") - .1, "ui_click_soft", -7, "a tap"), go(X("are still made"), "the same map", -13),
        # the North Pole
        turn(s("pole") + .05, "the top of his map", -11), (s("pole") + .2, "storm", -16, "an icy wind", 5.9), tag(Y("was a guess"), "a guess"), go(Y("the north pole"), "to the Pole", -13), dot(Y("the north pole") + .15, "the Pole", -11), pen(Y("from old stories") - .1, 1.7, "from old stories", -10), *run(Y("with four"), 4, .16, "ui_pop", -9, "a big island"), *run(Y("look as real") - .1, 8, .12, "ui_click_soft", -14, "rivers and mountains"), *run(Y("none of them") + .1, 4, .22, "ui_whoosh_short", -12, "gone"), tag(Y("exist"), "none of them exist", -11),
        turn(s("guess") + .05, "what else?", -12), dot(Z("was only a guess"), "a guess", -10), (Z("to find out") - .3, "ui_whoosh", -13, "out into the field"), *feet(Z("to find out"), 5, .4, "a man with a rope", -9), (Z("you have to measure") + .1, "paper_rustle", -9, "the rope is tight"), tag(Z("measure"), "measured", -11), (Z("but how do you") + .1, "ui_whoosh_cinematic", -12, "up, to see the whole country"), dot(Z("country"), "a whole country", -10),
    ]


def c3():
    s = lambda id: at("c3", id); H, K, U, D, N_, B, T = [(lambda x, n=1, p=p: w(p, x, n)) for p in range(25, 32)]
    return [
        *card(24, "the triangle"),
        turn(s("horse") + .05, "France, around 1660", -12), (s("horse") + .1, "hoofs", -10, "a horse", 6.2), (H("the next town"), "bell", -17, "the next town"), *run(H("in days") - .1, 3, .33, "ui_click_soft", -11, "one more day"),
        # the king
        turn(s("camp") + .05, "a camp, 1747", -11), (s("camp") + .15, "fire", -15, "a camp fire", 8.2), (s("camp") + .8, "flag", -11, "tents in the wind"), go(K("the king") - .3, "the king", -13), tag(K("the king") + .1, "the king"), (K("with his army"), "march", -15, "his army", 1.3), (s("camp") + 5.2, "flag", -13, "tents in the wind"), tag(K("cassini"), "Cassini"), (K("a map of the land") - .2, "paper_slide", -6, "his map"), *[dot(K("a map of the land") + .4 + i * .42, x, -11) for i, x in enumerate(("the same hill", "the same mill", "the same stream"))],
        turn(s("family") + .05, "his father and his grandfather", -11), tag(K("cassini's father"), "his father"), tag(K("grandfather"), "his grandfather"), *run(K("had measured") - .25, 17, .095, "ui_click_soft", -14, "one more triangle"), pen(K("had measured") - .25, 1.7, "a chain of triangles", -14),
        (s("kingdom") + .1, "scroll", -7, "his whole kingdom"), dot(K("i put you") - .15, "the king speaks", -12), (K("in charge") - .1, "paper_slide", -9, "the job is his"), num(K("in charge") + .05, "in charge", -10),
        # a ruler over mountains
        turn(s("ruler") + .05, "mountains, forests, rivers", -12), (U("you cannot lay") + .1, "wood_block", -7, "a ruler"), go(U("over mountains") - .8, "down it slides", -11), (U("forests"), "ice_crack", -10, "it breaks"), (U("rivers") - .3, "splash", -9, "it floats away"), sea(U("rivers") - .3, 1.3, "the river", -17), turn(U("but measure") - .3, "a flat field", -10), *run(U("one straight line") - .45, 8, .17, "wood_block", -9, "rod after rod"), tag(U("line") + .15, "one straight line", -10), dot(U("the rest"), "the rest", -11),
        # to try at home
        turn(s("board") + .05, "a field, and a sheet of paper", -11), pen(D("that line") - .3, .9, "a small copy", -9), *feet(D("stand at one end") - .2, 2, .28, "at one end", -9), (D("and lay the paper") + .1, "wood_block", -9, "the paper"), go(D("point the same way") - 1.2, "turn it", -14), tag(D("the same way") + .2, "the same way", -10), pen(D("then draw a line") + .3, 1.4, "straight toward the tower", -9), dot(D("far away"), "far away", -13), *feet(D("walk to the other"), 4, .29, "to the other end", -9), pen(D("and do the same"), .95, "straight toward the tower", -9), dot(D("lines cross") + .3, "they cross", -9),
        num(D("there is the tower") + .05, "there is the tower", -8), (D("there is the tower") + .2, "bell", -16, "the tower"), (D("measure it") + .1, "wood_block", -8, "a ruler"), tag(D("on the paper") + .1, "five inches"), tag(D("work out") + .1, "one mile is two inches"), num(D("how far away"), "two and a half miles", -8), dot(D("nobody had to"), "nobody had to walk", -12),
        # the net
        turn(s("net") + .05, "a triangle", -13), pen(N_("make a triangle"), .6, "a triangle", -10), tag(N_("how long"), "how long"), tag(N_("sides are"), "how long"), *run(N_("and each side") - .1, 11, .3, "ui_click_soft", -11, "the next triangle"), pen(N_("and each side") - .1, 3.0, "the next triangle", -15),
        (s("spread") + .05, "ui_whoosh", -13, "from tower to tower"), (s("spread") + .1, "storm", -20, "wind on the tower", 5.2), *run(s("spread") + .45, 28, .15, "ui_click_soft", -14, "triangle after triangle"), num(N_("country"), "the whole country", -9),
        # his troubles
        turn(s("troubles") + .05, "his promise", -11), tag(B("the map in"), "a promise", -13), num(B("twenty years"), "about twenty years", -10), (B("but some priests") - .4, "storm", -14, "rain", 3.4), (B("would not let") + .1, "thud", -7, "the tower stays shut"), (B("would not let") + .2, "chain", -13, "a lock"), turn(B("then the king") - .5, "the king's chest", -11), (B("stopped paying"), "thud", -6, "the chest shuts"), go(B("and cassini") - .1, "other people", -14), *[(B("other people") - .3 + i * .33, "coins", -9 - i % 2, "their money") for i in range(5)],
        (B("when he died"), "bell", -17, "he dies"), *feet(B("his son"), 5, .36, "his son goes on", -10), *run(B("and cassini") + .8, 18, .29, "ui_click_soft", -17, "one more sheet"), num(B("sixty years"), "forty-three years of sheets", -9),
        turn(s("space") + .05, "a picture from space", -12), (B("but lay the map") + .1, "paper_slide", -5, "the old map, on top"), dot(B("a photo from space"), "today", -13), (B("its roads"), "glow", -14, "the roads run on"), num(B("fit very well"), "they fit", -9),
        turn(s("three") + .05, "the clay", -10), *fill(T("three triangles"), "the third triangle"),
        # the beach
        sea(s("beach") + .05, 6.4, "a beach", -11), (T("the map ended"), "wood_block", -11, "here it ends"), dot(T("church tower") + .1, "no tower out there", -12), (T("so how do you") - .1, "splash", -9, "under the waves"), (T("so how do you"), "deep_sea", -9, "down to the bottom", LENG["c3"] - T("so how do you")), dot(T("the sea") + .1, "how?", -11),
    ]


def c4():
    s = lambda id: at("c4", id); A, F, W_, S, J, R_, E_, D, O, L = [(lambda x, n=1, p=p: w(p, x, n)) for p in range(33, 43)]
    S1, S2 = W_("shout at") + .05, W_("and wait") - .3; D2 = (W_("the longer the echo takes") + 1.0 - S2) / 2; P1, P2 = W_("ping down") - .02, W_("the longer the echo took") + .45; BU = W_("burned its mark") + .02
    TO, EI = E_("it took her") - .1, E_("eight months") + .55
    return [
        *card(32, "the echo"),
        turn(s("marie") + .05, "an attic near New York", -12), tag(A("in 1952"), "1952", -13), tag(A("marie tharp"), "Marie Tharp"), pen(A("began to draw"), 2.6, "she draws", -8),
        turn(s("blue") + .05, "a map of that time", -11), go(A("the sea was just") - .1, "the sea is only blue", -12), sea(A("just blue"), 1.6, "only blue", -18), *run(A("many scientists"), 3, .12, "ui_pop", -11, "all think the same"), (A("flat and"), "ui_whoosh_short", -14, "flat"), (A("boring"), "boil", -10, "a fish yawns", 1.1),
        # her father
        turn(s("father") + .05, "a field, twenty years earlier", -11), *[(s("father") + .55 + i * 1.5, "stone_scratch", -10, "he digs", .6) for i in range(3)], (F("maps of the soil") + .1, "paper_rustle", -11, "a map of the soil"), dot(F("i guess") - .1, "Marie, later", -13), pen(F("map making") - .35, 1.5, "his line runs on into hers", -9),
        sea(s("dock") + .05, 7.8, "the harbor", -13), (s("dock") + .3, "ship_creak", -13, "a research ship"), num(F("were not allowed"), "not allowed", -9), (F("the ship sailed") - .5, "ship_horn", -11, "the ship leaves"), *run(F("and brought her") - .1, 8, .13, "paper_slide", -13, "strips of paper fly in"), *run(F("and brought her"), 4, .3, "wing_flap", -14, "like gulls"),
        # the wall
        turn(s("wall") + .05, "a wall", -12), (S1, "wood_block", -3, "a loud clap"), (S1 + .72, "wood_block", -9, "the echo, at once"), go(W_("far away") - .1, "the wall goes far away", -12), (S2, "wood_block", -3, "a loud clap"), (S2 + 2 * D2, "wood_block", -11, "the echo, much later"), (S2 + .3, "clock_tick", -12, "wait", 2 * D2 - .4), tag(W_("the farther away"), "farther", -12), num(W_("the wall is"), "that far", -11),
        # the ship does the same
        (s("ping") + .05, "splash", -13, "at sea"), sea(s("ping") + .05, 8.6, "at sea", -17), (P1, "radio_ping", -4, "a loud ping"), (P2, "radio_ping", -5, "a loud ping"), (P2 - .85, "ui_whoosh_short", -15, "on to deeper water"), (BU, "radio_ping", -14, "its echo"), (BU, "spark", -8, "the needle burns a mark"), turn(W_("a strip of") - .1, "the paper moves on", -13),
        turn(s("profile") + .05, "the strip of paper", -12), *[(W_("ping after ping") - .3 + i * .42, "radio_ping", -11 - i % 2, "ping after ping") for i in range(6)], *[(W_("ping after ping") - .1 + i * .3, "spark", -17, "a mark") for i in range(8)], pen(W_("the marks became"), 1.3, "they become a line", -9), dot(W_("with mountains"), "mountains", -11), dot(W_("and valleys"), "valleys", -12), (W_("that nobody"), "glow", -12, "nobody had seen them"),
        # six lines
        turn(s("six") + .05, "the Atlantic", -11), *[x for i in range(6) for x in (turn(S("six of those") + i * .29, "a line", -11), pen(S("six of those") + .2 + i * .29, .5, "a line", -14))], *run(S("in the middle") + .5, 6, .15, "ui_pop", -11, "mountains"), go(S("but in the") - .35, "closer", -13), (S("she found") - .1, "ui_whoosh", -12, "a valley"), *run(S("the same deep") - .4, 6, .34, "ui_click_soft", -10, "the same valley"), num(S("every time"), "every time", -8),
        # it cannot be
        turn(s("groan") + .05, "her partner", -13), (J("groaned"), "thud", -13, "he groans"), num(J("it cannot be"), "no!", -8), dot(J("it looks too much") - .2, "a bad idea", -11), (J("continental"), "ship_creak", -10, "the continents slide apart"),
        (s("crack") + .05, "ui_whoosh", -13, "down into the valley"), (J("a crack") + .05, "ice_crack", -5, "a crack"), (J("as if") - .1, "rumble", -9, "it comes apart", 3.4), (J("the continents") - .05, "ship_creak", -11, "the continents move with it"), (J("were moving"), "ship_creak", -13, "the continents move with it"),
        turn(s("nosay") + .05, "the others", -13), *run(s("nosay") + .15, 5, .08, "ui_pop", -13, "a scientist"), *run(J("thought that") - .2, 5, .16, "ui_whoosh_short", -16, "he shakes his head"), num(J("impossible"), "impossible", -8),
        turn(s("talk") + .05, "at her table", -14), dot(J("girl talk"), "girl talk", -11), (J("girl talk") + .6, "paper_rustle", -12, "a slip of paper falls"), pen(J("marie wrote"), 1.5, "she goes on", -10),
        # the earthquakes
        turn(s("dots") + .05, "the next table", -13), go(R_("at the next") - .3, "the next table", -14), *run(R_("earthquakes") + .1, 13, .42, "grain_tick", -4, "an earthquake"), *run(R_("tens of thousands"), 18, .15, "grain_tick", -10, "tens of thousands"), num(R_("tens of thousands") + .1, "tens of thousands", -11),
        turn(s("light") + .05, "two maps", -13), (R_("laid one map") + .2, "paper_slide", -5, "one on top of the other"), (R_("a light") - .1, "lamp_click", -2, "a lamp"), (R_("a light") + .15, "glow", -8, "light from below"), *run(E_("the earthquakes ran") - .4, 16, .16, "grain_tick", -6, "right down her valley"), num(E_("marie's valley") + .1, "right in her valley", -9), (E_("the ground was"), "rumble", -6, "the ground shakes", 2.5), (E_("came apart") - .1, "ice_crack", -9, "it comes apart"),
        *[(TO + (EI - TO) * i / 7, "paper_slide", -8, "a month") for i in range(7)], *[(E_("and then he") + .2, "ui_whoosh_short", -17, "he nods")], num(E_("believed her") + .15, "he believes her", -8),
        # the diver
        sea(s("diver") + .05, 4.6, "a diver's ship", -13), (s("diver") + .2, "ship_creak", -13, "a diver's ship"), tag(D("did not"), "he does not believe it", -10), (D("he towed") + .05, "splash", -9, "a sled with a camera"), (D("he towed") + .2, "chain", -12, "a long rope"), (D("close to") - .2, "deep_sea", -10, "close to the bottom", s("cliffs") - D("close to") + .2), (D("close to") + .3, "boil", -18, "bubbles", 1.6), (D("to see for") - .1, "lamp_click", -8, "a photo"),
        (s("cliffs") + .05, "deep_sea", -10, "down there", s("nails") - s("cliffs") - .1), (D("and there it"), "ui_whoosh_cinematic", -15, "and there it is"), pen(D("right where marie"), 1.0, "her line", -9), num(D("had drawn it"), "it fits", -8), (D("big black") - .1, "glow", -14, "black cliffs in blue water"), (D("in blue") + .1, "lamp_click", -9, "a photo"),
        turn(s("nails") + .05, "the continents move", -12), (D("do move") - .2, "rumble", -14, "slowly", 1.7), go(D("about as fast") - .4, "a hand", -13), tag(D("your fingernails"), "your fingernails", -11), (D("grow") - .6, "ship_creak", -16, "just as fast"),
        turn(s("oceans") + .05, "all the oceans", -12), pen(O("marie went") - .2, 2.2, "ocean after ocean", -7), num(O("oceans") + .3, "1977", -9),
        (s("ball") + .05, "ui_whoosh", -13, "all the way around"), *run(O("run all the way") - .3, 12, .24, "ui_click_soft", -13, "like a seam"), pen(O("she wrote") - .2, 1.0, "she wrote", -13), (O("at least") + .2, "ui_whoosh_cinematic", -9, "back, until it is small"),
        turn(s("four") + .05, "the clay", -10), *fill(L("on the map"), "the fourth triangle"), dot(L("one triangle"), "one is left", -9),
        # no echo
        (s("noecho") + .1, "ui_whoosh_cinematic", -11, "up, to the stars"), (L("from a star") - .1, "radio_ping", -7, "a shout to a star"), (L("from a star") + .7, "radio_ping", -15, "farther and farther"), (L("no echo") + .1, "radio_ping", -23, "nothing comes back"), *run(L("so how do you") - .1, 10, .22, "ui_click_soft", -15, "how far?"), dot(L("away"), "how far?", -10),
    ]


def c5():
    s = lambda id: at("c5", id); B, H, A, G, J, N_, D, K, M_ = [(lambda x, n=1, p=p: w(p, x, n)) for p in range(44, 53)]
    CL, OT, JU = H("close one") + .4, H("now the other") + .75, H("the finger jumps"); ar = s("arm") - .2
    return [
        *card(43, "the blink"),
        (s("back") + .05, "clock_tick", -8, "back in time", 2.2), (B("we have to go") - .1, "ui_whoosh_cinematic", -12, "back in time"), num(B("1837"), "1837", -7),
        turn(s("bremen") + .05, "a trading house in Bremen", -12), tag(B("friedrich"), "Friedrich Bessel"), *feet(s("bremen") + .3, 6, .5, "he carries a sack", -10), (B("at fourteen") - .1, "thud", -8, "the sack is down"), sea(B("he wanted to go") - .3, 2.6, "ships outside the gate", -13), (B("to sea"), "bell", -17, "a ship's bell"),
        turn(s("stars5") + .05, "at night, with a book", -13), (B("himself") - .1, "paper_rustle", -11, "a page"), (B("by the stars"), "glow", -9, "the stars"), sea(B("and he stayed") - .6, 2.4, "the ships leave", -16),
        (s("dome") + .1, "crane_motor", -13, "the roof opens", 1.5), go(B("he wanted to know") + .5, "toward one star", -14), *run(B("how far away"), 6, .11, "ui_click_soft", -13, "how far?"), dot(B("one of them"), "one of them", -10),
        # the finger
        turn(s("finger") + .05, "something to try", -11), go(H("hold up"), "a finger", -12), (CL, "ui_click_soft", -8, "one eye shut"), (CL + .06, "wood_block", -9, "it jumps"), (OT, "ui_click_soft", -8, "the other eye"), (OT + .06, "wood_block", -6, "it jumps"), (JU + .31, "wood_block", -6, "it jumps"), (JU + .86, "wood_block", -6, "it jumps"),
        *[(ar + .52 * i, "wood_block", -8 - 1.1 * i, "it jumps less and less") for i in range(1, 7)], go(H("the farther"), "farther away", -13),
        turn(s("tri5") + .05, "a triangle again", -12), *[dot(H("your two eyes") + i * .22, "an eye", -11) for i in range(2)], dot(H("your finger") + .05, "the finger", -11), pen(H("your finger") + .25, 1.1, "two lines", -10), num(H("a triangle"), "a triangle", -10), go(H("just like") - .1, "like Cassini's", -14), tag(H("cassini's line"), "a line", -12), num(H("the tower"), "and a tower", -10),
        # a star
        (s("close") + .05, "ui_whoosh", -13, "a star, far away"), pen(A("for a star"), 1.4, "two lines", -13), tag(A("your eyes"), "your eyes", -13), num(A("close together"), "too close", -9),
        (A("but in half") - .1, "ui_whoosh_cinematic", -11, "half a year around the sun"), dot(A("other side"), "the other side", -12), (A("look at the star"), "ui_click_soft", -8, "a look"), pen(A("look at the star") + .1, .8, "a line", -13), (A("and look again"), "ui_click_soft", -8, "a look"), pen(A("and look again") + .1, .8, "a line", -13), *[dot(A("one eye") + i * .33, "an eye on each side", -10) for i in range(2)], num(A("side of the sun"), "two eyes, far apart", -9),
        turn(s("gap") + .05, "his star", -13), (B and G("bessel's star"), "glow", -12, "his star"), *[dot(G("two faint") + i * .2, "a faint one", -13) for i in range(2)], (G("jumped") - .1, "wood_block", -8, "if it jumped"), tag(G("the gap"), "the gap", -10), tag(G("change"), "changes", -11),
        # night after night
        turn(s("year") + .05, "night after night", -13), (s("year") + .1, "crickets", -17, "night after night", 5.7), (G("for more than"), "clock_tick", -10, "night after night", 5.2), *[pen(G("he measured") - .1 + i * .34, .28, "a stroke", -12) for i in range(9)], num(G("sixteen"), "sixteen times", -9),
        (J("jumped") - .05, "wood_block", -3, "it jumped"), (J("jumped") + .02, "glass_clink", -9, "it jumped"), tag(J("tiny"), "tiny", -13),
        turn(s("coin") + .05, "a coin", -13), (J("coin") - .1, "coins", -8, "a small coin"), (J("almost four"), "ui_whoosh", -12, "away, almost four miles"), num(J("miles"), "almost four miles", -11),
        go(s("his") + .1, "his triangle", -13), pen(J("now he had") + .1, 1.2, "long and thin", -9), num(J("triangle"), "his triangle", -9), (J("its light takes") - .1, "ui_whoosh", -13, "its light sets out"), *run(J("its light takes") + .1, 11, .2, "ui_click_soft", -11, "one more year"), dot(J("get here"), "here", -10),
        turn(s("born") + .05, "a window at night", -13), tag(J("eleven"), "eleven years old", -12), (J("tonight") - .3, "glow", -13, "tonight's light"), (J("set out") - .1, "ui_whoosh", -11, "back to its star"), *run(J("set out"), 11, .125, "ui_click_soft", -14, "one year younger"), dot(J("born") + .1, "born", -9),
        # one star after another
        turn(s("sixty") + .05, "one star", -14), dot(N_("one star") - .1, "one", -9), tag(N_("by 1900"), "1900"), *run(N_("by 1900") + .15, 16, .13, "ui_pop", -14, "one more star"), num(N_("sixty"), "about sixty", -8),
        turn(s("speed") + .05, "one star a year", -12), *run(N_("two billion stars") - .2, 12, .13, "paper_slide", -13, "one more year"), num(N_("two billion years"), "two billion years", -8),
        # Gaia
        (s("launch") + .1, "storm", -15, "an evening at the launch pad", 1.6), tag(D("december"), "December 2013", -12), (D("a telescope") - .7, "rumble", -5, "lift-off", 3.6), (D("a telescope") - .6, "storm", -9, "lift-off", 3.2), (D("flew into") - .9, "ui_whoosh_cinematic", -11, "into space"), dot(D("space") + .1, "Gaia", -12),
        (s("sweep") + .05, "ui_whoosh", -14, "all around the sky"), dot(D("what bessel"), "one star", -10), *run(D("and again") - .6, 14, .075, "ui_click_soft", -12, "one more star"), *run(D("and again") + .55, 26, .062, "ui_click_soft", -14, "one more star"), (D("all around") - .1, "glow", -11, "the whole sky"),
        (s("cookie") + .05, "ui_whoosh_cinematic", -13, "closer, closer"), dot(D("a cookie"), "a cookie", -8), tag(D("the moon"), "on the Moon", -11),
        # the new map
        turn(s("newmap") + .05, "a new map", -12), tag(K("in december 2026"), "December 2026", -13), *run(K("in december 2026") - .2, 15, .15, "ui_pop", -18, "a star flies in"), (K("in december 2026") - .25, "ui_whoosh_cinematic", -15, "the stars fly in"), (K("the new map"), "glow", -9, "the new map"), (K("and this map") - .05, "ui_whoosh", -12, "it lies down"), *run(K("is not flat") + .1, 22, .11, "ui_pop", -14, "a star rises"), (K("is not flat") + .1, "paper_slide", -9, "like a pop-up book"), tag(K("how far away"), "how far", -13),
        (s("fly") + .1, "ui_whoosh_cinematic", -7, "right through it"), (s("fly") + .2, "deep_sea", -12, "between the stars", 5.4), (s("fly") + 2.4, "ui_whoosh_cinematic", -11, "past the stars"),
        (s("begin") + .1, "ui_whoosh", -14, "the map from the beginning"), (M_("now all five") - .5, "paper_slide", -9, "the clay comes back"), *fill(M_("five triangles"), "the fifth triangle"), *[(M_("full") - .3 + i * .06, "clay_press", -10, "all five") for i in range(5)], (M_("full"), "glow", -6, "all five are full"),
        (s("missing") + .05, "ui_whoosh_cinematic", -13, "far back"), dot(M_("our galaxy"), "what we have", -11), num(M_("still missing"), "most of it is missing", -9),
    ]


def c6():
    s = lambda id: at("c6", id); G, F, M_, Z, Y = [(lambda x, n=1, p=p: w(p, x, n)) for p in range(53, 58)]; e, b = s("end"), w(57, "subscribe")
    return [
        turn(.1, "our galaxy in a hundred pieces", -14), go(G("only about") - .4, "a hundred pieces", -13), *run(G("one percent") - .3, 10, .035, "ui_click_soft", -15, "dark"), num(G("one percent") + .1, "1 percent", -8),
        (s("outside") + .05, "ui_whoosh", -13, "from the outside"), dot(G("outside"), "nobody is up there", -12), go(G("not even"), "a camera on a long stick", -13), (G("a camera") + .15, "lamp_click", -7, "a photo"),
        (s("inside") + .05, "ui_whoosh_cinematic", -11, "down into the picture"), dot(G("people who"), "here we are", -12), go(G("they measured") - .35, "from the inside", -14), *run(G("measured star") - .1, 9, .27, "ui_click_soft", -12, "one more star"), pen(G("and worked out"), 1.1, "the shape", -9), num(G("the shape"), "the shape", -11),
        turn(s("house") + .05, "a house", -12), *[pen(G("it is like drawing") + .7 + i * .52, .45, "a line", -10) for i in range(5)], (G("going out") + .1, "thud", -13, "the door stays shut"),
        # much farther
        (F("goes much") - .2, "ui_whoosh_cinematic", -10, "farther, much farther"), *run(F("goes much") + .3, 22, .13, "ui_click_soft", -15, "a galaxy"), num(F("more than forty") + .2, "more than 47 million", -8), dot(F("every dot"), "a whole galaxy", -10), go(F("ours is") - .7, "closer", -14), dot(F("in the middle"), "ours", -9), (F("because we look"), "ui_whoosh", -14, "we look out from here"), tag(F("from here"), "from here", -11),
        (F("like the person") - .1, "ui_whoosh", -13, "the clay again"), (F("clay") + .1, "clay_press", -8, "the clay"), num(F("babylon"), "Babylon", -11), sea(F("the sea") - .3, 1.9, "the sea", -15), *[(F("the lands") - .1 + i * .2, "clay_press", -10, "a land from stories") for i in range(5)],
        # Mars
        turn(s("marswalk") + .05, "Mars", -12), (s("marswalk") + .1, "storm", -17, "thin wind on Mars", 11.6), *[(s("marswalk") + .2 + i * .571, "boot", -9 - i % 2, "boots on Mars") for i in range(15)], tag(M_("on mars"), "Mars", -11), (M_("water"), "drip", -8, "water"), (M_("nasa"), "radio_ping", -13, "a spacecraft"), (M_("the ice"), "glow", -9, "ice under the ground"), tag(M_("the ice") + .4, "ice", -12), (M_("dig it up") - .05, "stone_scratch", -7, "the shovel", .7), (M_("with a shovel") + .05, "ice_crack", -9, "a piece of ice"), (M_("with a shovel") + .45, "glass_clink", -9, "ice"),
        # the map made on Mars
        (s("marsclay") + .05, "ui_whoosh", -13, "red ground"), (Z("will draw") - .5, "splat", -12, "red clay"), (Z("will draw") - .1, "clay_press", -5, "pressed flat"), (Z("will draw") + .3, "clay_press", -6, "pressed flat"), (Z("their own town") - .2, "clay_press", -8, "their own town"), reed(Z("their own town") - .1, .85, "their own town"), tag(Z("near the middle"), "in the middle", -13), reed(Z("near the middle") + .45, 1.5, "a ring around it"), reed(Z("a triangle") - .05, .8, "a triangle"), (Z("a triangle") - .05, "clay_press", -8, "a triangle"), dot(Z("in it"), "nothing in it yet", -10),
        # the closing card, the same in every film
        (e, "waves", -9, "the sea sinks", 2.2), (e + .02, "ui_whoosh", -12, "the sea sinks"), (e, "waves", -17, "the sea to the end", LENG["c6"] - e), *world(e + .45), (e + .95, "ui_whoosh_short", -13, "the compass"), tag(w(57, "interesting"), "Interesting", -10), dot(w(57, "twice"), "twice a week", -12), *[(b - 1.75 + i * .47, "wing_flap", -14 + i, "the pelican") for i in range(4)], num(b, "the button", -6), tag(b + .75, "the button is pressed", -9), *[(b + .35 + i * .42, "wing_flap", -13 - 2 * i, "the pelican flies home") for i in range(4)], (e + 2.35, "train", -26, "the train", 4.0), (e + 3.6, "rumble", -14, "the rocket", 5.0),
    ]


SFX = dict(c0=c0(), c1=c1(), c2=c2(), c3=c3(), c4=c4(), c5=c5(), c6=c6())

if __name__ == "__main__":
    T = EP / "final_v1/film/build"; T.mkdir(parents=True, exist_ok=True); shutil.copy(R / "plan.json", T / "plan.json"); n = 0
    for ch, sfx in SFX.items():
        D, out = LENG[ch], []
        for q in sfx:
            t, name, g, note = q[:4]; assert name in MAN and name != "light_run" and -.01 <= t < D - .02, (ch, q); e = {"t": round(max(0, t), 3), "sfx": name, "note": note, "gain_db": round(g + TRIM.get(name, 0), 2)}
            if len(q) > 4: assert q[4] >= .15, (ch, q); e["dur"] = round(min(D + .4, t + q[4]) - t, 3)
            out.append(e)
        out.sort(key=lambda e: e["t"]); s = json.dumps(out, indent=1, ensure_ascii=False); n += len(out); (T / ch / "proj").mkdir(parents=True, exist_ok=True); print(ch, len(out))
        for f in (R / ch / "proj" / "sfx.json", T / ch / "proj" / "sfx.json"): f.write_text(s, encoding="utf-8")
    print(n, "sounds")
