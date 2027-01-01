"""The sounds of chapter three (the rope) and chapter four (the drone). See snd.py."""
from snd import bed, card, dot, go, num, run, tag, turn


def factory(A, B, W, E):
    t5 = W("his test pilot"); r0, r1 = t5 - 1.0, t5 + .42   # he runs to the helicopter
    return [turn(A + .1, "the factory", -12), bed(A, "storm", -11, "the storm", B + .1), tag(W("igor's factory"), "Igor's factory"), dot(W("the police") - .05, "a telephone", -11), (W("called") - .05, "telephone", -3, "it rings"), *[(r0 + .15 * i + .1, "boot", -5 - i % 2, "the pilot runs") for i in range(9)], (r1 + .15, "fridge_door", -13, "the door"), bed(t5 - .4, "rotor_heli", -6, "the blades start", W("flew out") + .2), bed(W("flew out") - .2, "rotor_heli", 0, "it takes off", B + .3), go(W("flew out") + .7, "out over the sea", -10)]


def line1(A, B, W, E):
    return [turn(A + .1, "back again", -13), bed(A, "storm", -12, "the storm", B + .1), bed(A + .1, "rotor_heli", -5, "the helicopter", B + .1), dot(W("something new") + .1, "something new", -10), bed(W("a line") - .1, "crane_motor", -9, "the line goes down", W("pull") + .5), tag(W("a line") + .1, "a line"), go(W("pull") + .2, "up", -12), num(W("stood still") + .1, "it stands still in the air", -11), bed(W("the first") - .1, "crane_motor", -7, "the first man comes up", B + .1), go(W("came up"), "up", -12)]


def stuck(A, B, W, E):
    return [turn(A + .1, "the second man", -13), bed(A, "storm", -11, "the storm", B + .1), bed(A + .1, "rotor_heli", -6, "the helicopter", B + .1), bed(W("came up too") - .1, "crane_motor", -7, "the line comes up", W("thirty feet") + .2), tag(W("thirty feet") + .1, "30 feet"), (W("stuck") - .1, "thud", -5, "the line is stuck"), (W("stuck") - .06, "chain", -8, "the line is stuck"), tag(W("stuck") + .08, "stuck"), bed(W("now he hung"), "ship_creak", -7, "he hangs in the storm", W("go up")), go(W("go up"), "not up", -12), num(W("go up") + .25, "not up", -11), go(W("or down") + .1, "not down", -12), num(W("or down") + .45, "not down", -11)]


C3 = {
    "card3": lambda A, B, W, E: card(W, "the rope"),
    "ask3": lambda A, B, W, E: [turn(A + .1, "the page"), tag(W("can it help"), "the third question", -11)],
    "barge": lambda A, B, W, E: [turn(A + .1, "a storm", -12), bed(A, "storm", -5, "the storm", B + .1), bed(A, "waves", -7, "the sea", B + .1), dot(W("six years") - .1, "six years after", -12), go(W("six years") + .8, "to 1945", -14), bed(W("breaking") - .4, "ship_creak", -1, "the boat breaks", W("apart")), (W("apart") - .02, "tree_fall", -6, "it breaks in two"), (W("the rocks"), "splash", -9, "water over the rocks"), dot(W("two men"), "two men on it", -10)],
    "mile": lambda A, B, W, E: [turn(A + .1, "the beach", -12), bed(A, "storm", -8, "the storm", B + .1), go(W("the beach") + .3, "a line to the beach", -13), tag(W("a mile") + .05, "one mile"), (W("but no boat") + .3, "splash", -9, "the waves throw the boat back"), num(W("get to them") + .1, "no boat", -9)],
    "factory": factory,
    "noland": lambda A, B, W, E: [turn(A + .1, "over the wreck", -13), bed(A, "storm", -9, "the storm", B + .1), bed(A, "rotor_heli", -3, "the helicopter", B + .2), num(W("no place") + .2, "no place to land", -8), go(W("turn round") + .1, "it turns round", -10)],
    "line1": line1,
    "beach1": lambda A, B, W, E: [turn(A + .1, "the beach", -13), bed(A, "storm", -14, "the storm", B + .1), bed(A, "rotor_heli", -6, "the helicopter", B + .1), (W("set down") + .3, "boot", 0, "his feet on the sand"), *run(A + .3, int((W("set down") + .93 - A - .3) / .16), .16, "boot", -10, "people come"), go(W("went back") + .3, "it goes back", -10)],
    "stuck": stuck,
    "safe": lambda A, B, W, E: [turn(A + .1, "to the beach", -13), bed(A, "storm", -11, "the storm", B + .1), bed(A, "rotor_heli", -3, "the helicopter flies", B + .1), go(W("flew him") + .3, "along the coast", -11), tag(W("like that"), "like that", -13)],
    "both": lambda A, B, W, E: [turn(A + .1, "both men", -12), bed(A, "storm", -18, "the storm, far away", B), num(W("safe") + .1, "both are safe", -8)],
    "whyplane": lambda A, B, W, E: [turn(A + .1, "an airplane", -12), bed(A, "storm", -15, "the wind", B), (W("why can't") + .1, "jet_pass", -9, "an airliner passes"), dot(W("do that"), "?", -9)],
    "kite": lambda A, B, W, E: [turn(A + .1, "a field without wind", -11), tag(W("without wind") + .05, "no wind"), *[(W("it flies") - .35 + .2 * i, "boot", -7 - i % 3, "the child runs") for i in range(1, 13)], bed(W("it flies") - .3, "flag", -6, "the kite flies", W("stop") + .3), (W("stop"), "boot", -1, "the child stops"), go(W("it comes down") + .2, "it comes down", -12), (W("it comes down") + .55, "paper_slide", -9, "the kite lies in the grass")],
    "plane": lambda A, B, W, E: [turn(A + .1, "high up", -12), bed(A, "train", -20, "the engines of an airplane", B), go(W("rush") + .1, "always forward", -10), tag(W("all the time"), "always forward")],
    "blades": lambda A, B, W, E: [turn(A + .1, "a helicopter", -12), bed(A, "rotor_heli", -3, "only the blades rush", B), tag(W("only") + .05, "only the blades rush"), go(W("the blades") + .1, "round", -12), num(W("the rest") + .05, "the rest stands still", -11), tag(W("stand still"), "the rest stands still")],
    "today": lambda A, B, W, E: [turn(A + .1, "a warm morning in Africa", -12), bed(A, "crickets", -14, "the grass", B), bed(A + .1, "rotor_heli", -5, "a helicopter with a line", B + .1), dot(W("the line"), "the line", -10), go(W("animals") - .3, "closer to the animals", -14)],
    "horns": lambda A, B, W, E: [turn(A + .1, "a rhino", -12), bed(A, "crickets", -14, "the grass", B), dot(A + .2, "a map", -12), dot(W("the south"), "the south of Africa", -11), num(W("their horns") + .1, "their horns", -10)],
    "safer": lambda A, B, W, E: [turn(A + .1, "a map", -11), dot(W("some rhinos"), "a rhino", -10), *run(W("move") - .1, 6, .2, "boot", -10, "on the way"), dot(W("a safer") + .05, "a safer place", -9), num(W("place") + .3, "safer", -11)],
    "weighs": lambda A, B, W, E: [turn(A + .1, "a pair of scales", -11), tag(W("a rhino weighs") + .05, "a rhino"), (W("small car") + .03, "thud", 0, "the car lands in the pan"), (W("small car") + .08, "chain", -11, "the scales"), tag(W("small car") + .12, "a small car")],
    "noroad": lambda A, B, W, E: [turn(A + .1, "where it lives", -12), bed(A, "engine_run", -10, "a truck", W("there is") + .3), bed(W("there is") - .2, "crickets", -14, "the grass", B), num(W("no road") + .1, "no road", -8)],
    "comes": lambda A, B, W, E: [turn(A + .1, "an evening over the hills", -13), bed(A, "rotor_far", 1, "far away: it flies", B + .1), bed(A, "crickets", -14, "the evening", B)],
    "sleep": lambda A, B, W, E: [turn(A + .1, "a rhino asleep", -12), bed(A, "crickets", -15, "the grass", B), bed(W("sleep") - .3, "sleep_breath", -5, "it sleeps", B), (W("they cover") + .3, "paper_slide", -12, "a cloth over its eyes"), tag(W("its eyes"), "its eyes", -13)],
    "hang": lambda A, B, W, E: [turn(A + .1, "it goes up", -13), bed(A, "rotor_heli", -2, "the helicopter lifts it", B + .1), go(W("it hangs") + .2, "up", -10), bed(W("the line") - .2, "ship_creak", -9, "the line is tight", W("upside down")), *run(W("by its") + .3, 2, .18, "ui_pop", -11, "by its feet"), tag(W("upside down"), "upside down"), go(W("upside down") + .6, "turned round", -13)],
    "test": lambda A, B, W, E: [turn(A + .1, "a test", -11), *run(W("were worried"), 3, .17, "ui_pop", -12, "?"), turn(W("they tested"), "the second picture", -10), bed(W("it breathes") - .1, "sleep_breath", -4, "it breathes", B), tag(W("a little better"), "a little better"), num(W("a little better") + .4, "yes", -13), tag(W("than lying") + .4, "on its side")],
    "truck": lambda A, B, W, E: [turn(A + .1, "a truck", -12), bed(A, "rotor_heli", -4, "it comes back", B + .1), dot(A + .25, "a clock", -13), bed(W("ten minutes") - .2, "clock_tick", -9, "ten minutes", W("ten minutes") + 1.2), tag(W("ten minutes") + .1, "10 minutes"), (W("a truck") + .6, "boot", -4, "down, softly")],
    "home": lambda A, B, W, E: [turn(A + .1, "its new home", -12), bed(A - .1, "engine_run", -5, "the truck drives by", W("a new home") + .4), num(W("a new home") + .55, "home", -9), bed(W("a new home") - .2, "crickets", -13, "a quiet evening", B + .1)],
    "storm4": lambda A, B, W, E: [turn(A + .1, "the storm again", -13), bed(A, "rotor_heli", -4, "a helicopter", B + .1), bed(A, "storm", -14, "the wind", W("even in") + .3), dot(W("to sit") + .1, "somebody sits in it", -10), bed(W("even in") - .1, "storm", -2, "the storm", B + .3), (W("a storm"), "thunder", -12, "thunder")],
    "page3": lambda A, B, W, E: [turn(A + .1, "the page"), dot(A + .3, "the rope", -11), num(A + .65, "the third question is answered", -9), tag(W("too dangerous") - .2, "the fourth question", -9)],
}


def guides(A, B, W, E):
    L = [(A + .52 * i + .04 + d, "boot", g, "a guide's boot in the snow") for i in range(1, int((B - A) / .52)) for d, g in ((0, -6), (.21, -12))]
    return [turn(A + .1, "the guides", -12), bed(A, "storm", -15, "the wind", B + .1), *L, dot(W("oxygen"), "oxygen", -10), dot(W("supplies"), "supplies", -10), go(W("one trip"), "back, to see the whole way", -15), bed(W("one trip"), "clock_tick", -9, "six to seven hours", E("hours") + .3), num(W("six to seven"), "6 to 7 hours", -9)]


def alone(A, B, W, E):
    T = [W("everything") - .1, W("everything") + .35, W("need") - .1]
    return [turn(A + .1, "in the valley", -12), dot(W("was alone") + .05, "alone", -10), (W("he had taken") + .3, "fridge_door", -9, "the door opens"), *[(q + .5, "boot", -2, "a thing lands in the grass") for q in T], *[(W("even the") + .5 + .3 * i, "thud", -7, "a seat lands in the grass") for i in range(3)], tag(W("other seats") + .2, "the other seats")]


def pounds(A, B, W, E):
    t1, t4 = W("in one spring"), W("two small")
    return [turn(A + .1, "a pair of scales", -11), *[(t1 + .05 + i * .3, "thud", -6 + i % 2, "a net full of trash") for i in range(5)], num(W("more than") + .1, "more than 6,000 pounds", -10), (t4 - .05, "thud", 0, "a small car"), (t4 + .3, "thud", 0, "and one more"), (t4 + .35, "chain", -11, "the scales"), tag(t4 + .2, "two small cars")]


C4 = {
    "card4": lambda A, B, W, E: card(W, "the drone"),
    "ask4": lambda A, B, W, E: [turn(A + .1, "the page"), tag(W("can it fly"), "the fourth question", -11)],
    "icefall": lambda A, B, W, E: [turn(A + .1, "Mount Everest", -12), bed(A, "storm", -11, "the wind on Everest", B + .1), tag(W("base camp"), "base camp"), go(W("river"), "a river of ice", -11), tag(W("of ice"), "a river of ice"), (W("of ice") + .3, "ice_crack", -13, "ice")],
    "icemove": lambda A, B, W, E: [turn(A + .1, "the ice", -13), bed(A, "rumble", -8, "it moves", B), go(W("it moves") + .3, "it moves", -12), (W("it breaks") - .3, "ice_crack", -6, "it breaks"), (W("it breaks") + .6, "tree_fall", -5, "a tower of ice falls"), (W("it breaks") + .62, "ice_crack", -5, "ice")],
    "guides": guides,
    "lakpa": lambda A, B, W, E: [turn(A + .1, "one of the guides", -12), bed(A, "storm", -16, "the wind", B + .1), tag(W("lakpa"), "Lakpa Ringi Sherpa"), tag(W("twenty two"), "22", -14), bed(W("carried loads"), "flag", -13, "flags in the wind", B)],
    "wish": lambda A, B, W, E: [turn(A + .1, "the top", -12), bed(A, "storm", -14, "the wind", B + .1), *run(W("helicopter") - .1, 5, .16, "ui_click_soft", -14, "a helicopter in dashes"), go(W("to the top") + .1, "to the top?", -11), dot(W("to the top") + .4, "?", -9)],
    "top2005": lambda A, B, W, E: [turn(A + .1, "the top of Everest", -13), bed(A, "storm", -11, "the wind", B + .1), bed(A, "rotor_heli", -3, "a helicopter comes", B + .1), (E("land there") - .1, "boot", 0, "it touches the snow"), dot(W("it stayed"), "a clock", -11), bed(W("three minutes") - .1, "clock_tick", -6, "3 minutes and 50 seconds", E("seconds") + .2), num(W("that was a test") + .3, "a test", -9)],
    "alone": alone,
    "third": lambda A, B, W, E: [turn(A + .1, "the mountain", -12), bed(A, "storm", -14, "the wind", W("down here") + .2), dot(W("on the top") + .1, "the top", -11), dot(W("only a third") - .4, "a box of air", -12), *run(W("only a third") + .02, 6, .08, "ui_pop", -16, "most of it is gone"), tag(W("only a third") + .2, "a third of the air"), dot(W("down here") - .1, "the air down here", -11), tag(W("down here") + .18, "the air down here")],
    "threeair": lambda A, B, W, E: [turn(A + .1, "three things", -12), *run(W("three things"), 3, .2, "ui_pop", -11, "three things"), go(W("the blades") + .1, "the blades", -12), bed(W("the blades") - .1, "rotor_quiet", -7, "the blades", W("the engine") - .1), tag(W("less to push"), "less to push against"), go(W("the engine") + .1, "the engine", -12), bed(W("the engine") - .1, "fire", -10, "the engine", W("gets weak") + .8), tag(W("gets weak"), "it gets weak"), go(W("and you") + .1, "you", -12), dot(W("think straight"), "?", -12), num(W("two minutes"), "2 minutes", -10), tag(W("without a mask"), "without a mask")],
    "toolittle": lambda A, B, W, E: [turn(A + .1, "a helicopter full of people", -12), bed(A, "rotor_heli", -2, "it tries", B + .1), num(W("too little"), "too little air", -9), go(W("full of people") + .3, "it sinks back", -10)],
    "stillwalk": lambda A, B, W, E: [turn(A + .1, "the snow", -12), bed(A, "storm", -13, "the wind", B + .1), *[(A + .42 * i + .04 + d, "boot", g, "step by step") for i in range(1, int((B - A) / .42)) for d, g in ((0, -5), (.14, -10), (.28, -12))], tag(W("have to walk"), "you still walk")],
    "nobody": lambda A, B, W, E: [turn(A + .1, "three things", -12), *run(A + .3, 3, .1, "ui_pop", -14, "three things"), num(W("two") + .1, "take away", -9), num(W("of the three") + .15, "two", -9), go(W("electric motor"), "an electric motor", -11), bed(W("electric motor"), "drone_small", -11, "an electric motor", W("nobody sits") - .2), tag(W("burns no fuel") + .35, "no fuel"), num(W("without air") + .4, "no air", -12), go(W("nobody sits") + .1, "an empty seat", -12), tag(W("nobody sits") + .35, "nobody"), num(W("nobody has") + .3, "nobody has to breathe", -12), go(W("that is a") + .1, "all together", -11), bed(W("that is a") + .1, "drone_hum", -4, "a drone", B + .1), dot(W("drone") + .05, "a drone", -8)],
    "hums": lambda A, B, W, E: [turn(A + .1, "the guides", -13), *[(A + .5 * i + .04, "boot", -8, "their boots") for i in range(1, 3)], bed(W("something") - .2, "drone_hum", -3, "something hums", W("over the heads")), bed(W("over the heads") - .5, "drone_hum", 2, "over their heads", B + .1)],
    "enough": lambda A, B, W, E: [turn(A + .1, "the mountain", -12), bed(A, "drone_hum", -9, "the drone", B), dot(W("the ice"), "the ice", -11), dot(W("the top"), "the top", -12), go(W("far below") + .2, "far below", -13), num(W("enough air"), "enough air", -10), tag(W("for the blades"), "for the blades", -13)],
    "across": lambda A, B, W, E: [turn(A + .1, "over the ice", -13), bed(A, "drone_hum", -2, "the drone flies across", B + .1), dot(A + .25, "a clock", -13), bed(W("ten minutes") - .2, "clock_tick", -9, "ten minutes", W("is across") + .2), tag(W("ten minutes"), "10 minutes"), dot(W("with oxygen") + .05, "oxygen", -10), (E("climbers") + .1, "boot", -3, "down, softly")],
    "trashdown": lambda A, B, W, E: [turn(A + .1, "down again", -13), bed(A, "drone_hum", -3, "the drone flies down", B + .1), go(W("on the way") + .2, "down", -12), dot(W("their trash") + .05, "their trash", -10)],
    "pounds": pounds,
    "notail": lambda A, B, W, E: [turn(A + .1, "from above", -12), bed(A, "drone_hum", -6, "eight small rotors", B), num(W("no tail") + .15, "no tail", -9), go(W("half of its") + .3, "half one way", -11), tag(W("one way"), "one way"), go(W("and half") + .2, "half the other way", -11), tag(W("the other"), "the other way")],
    "tips": lambda A, B, W, E: [turn(A + .1, "it swings", -12), bed(A, "drone_hum", -4, "it wants to tip over", B), *[(W("it wants") + .476 + .952 * i, "ui_whoosh_short", -11 - i % 2, "over to one side") for i in range(2)], tag(W("tip over"), "it wants to tip over", -10)],
    "broom": lambda A, B, W, E: [turn(A + .1, "a broom on a hand", -12), *[(W("a broom") + .5 + 1.013 * i, "ui_whoosh_short", -13, "the hand runs under it") for i in range(3)], tag(W("you balance"), "the hand", -13)],
    "computer": lambda A, B, W, E: [turn(A + .1, "the drone", -13), bed(A, "drone_hum", -6, "the drone", B), dot(W("a small computer"), "a small computer", -9), num(W("level") + .1, "level", -11), *run(W("many times") - .1, 24, .04, "ui_click_soft", -15, "many small pushes"), tag(W("a second"), "many times a second")],
    "ctrl": lambda A, B, W, E: [turn(A + .1, "something goes wrong", -13), bed(A, "drone_hum", -5, "the drone", B), bed(W("goes wrong") - .2, "storm", -12, "a gust of wind", W("there is a") + .4), (W("goes wrong"), "radio_ping", -9, "!"), dot(W("on the ground") - .3, "somebody on the ground", -11), *run(W("can help") - .2, 3, .16, "key_down", -8, "the controls"), num(W("can help") + .55, "level again", -10)],
    "space": lambda A, B, W, E: [(A + .1, "ui_whoosh_cinematic", -11, "away from the Earth"), bed(A, "deep_sea", -10, "empty space", B + .1), dot(W("millions"), "millions of miles", -11)],
    "page4": lambda A, B, W, E: [turn(A + .1, "the page"), dot(A + .2, "the drone", -11), num(A + .45, "the fourth question is answered", -9), tag(W("no air"), "the fifth question", -9)],
}
